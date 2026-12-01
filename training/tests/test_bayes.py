"""aap_train.bayes and the bayes sweeps, without a GPU: proposals, warm start and its refusals, resuming after
a power cut, failures, patience, picking settings from finished sweeps. Training is a fake runner."""

import json
import math
import random
import statistics
import struct
import zipfile
from pathlib import Path

import pytest
import yaml

from aap_train import bayes
from aap_train.sweep import (
    SweepError,
    _patience_used,
    _read_jsonl,
    leaderboard,
    paired,
    pick,
    rescore,
    run_sweep,
)
from aap_train.train import is_better, last_checkpoint

pytest.importorskip("scipy")
optuna = pytest.importorskip("optuna")
pytest.importorskip("torch")

SPACE = {"train.learning_rate": {"loguniform": [5e-5, 6e-4]},
         "lora": [{"method.rank": 8, "method.alpha": 16}, {"method.rank": 16, "method.alpha": 32},
                  {"method.rank": 32, "method.alpha": 64}],
         "method.dropout": {"uniform": [0.0, 0.1]}}


# ---------------------------------------------------------------- dimensions
def test_parameters_and_overrides_are_inverse():
    lr, lora, drop = bayes.dimensions(SPACE)
    assert lora.overrides(2) == {"method.rank": 32, "method.alpha": 64}
    values = {"train.learning_rate": 2e-4, "method.rank": 16, "method.alpha": 32, "method.dropout": 0.05}
    assert bayes.params_of([lr, lora, drop], values) == {"train.learning_rate": 2e-4, "lora": 1, "method.dropout": 0.05}
    assert lr.overrides(6.0049e-4) == {"train.learning_rate": 6e-4}        # rounded, never past the range
    assert lr.unit(5e-5) == 0 and math.isclose(lr.unit(6e-4), 1)


def test_settings_outside_the_space_have_no_parameters():
    dims = bayes.dimensions(SPACE)
    values = {"train.learning_rate": 2e-4, "method.rank": 16, "method.alpha": 32, "method.dropout": 0.05}
    for change in ({"train.learning_rate": 1e-3}, {"method.alpha": 16}, {"method.dropout": None}):
        assert bayes.params_of(dims, {**values, **change}) is None


@pytest.mark.parametrize("space", [{}, {"a": [1]}, {"a": {"uniform": [1, 1]}}, {"a": {"loguniform": [0, 1]}},
                                   {"a.b": [1, 2], "x": [{"a.b": 1}, {"a.b": 2}]}])
def test_bad_spaces_are_refused(space):
    with pytest.raises(ValueError):
        bayes.dimensions(space)


def test_a_failed_trial_counts_as_the_worst_one():
    assert bayes.targets([0.01, None, 0.02, float("nan")]) == [math.log(0.01), math.log(0.02), math.log(0.02), math.log(0.02)]


# ----------------------------------------------------------------- proposals
def _true_loss(lr: float, rank: int) -> float:
    """A valley in log(learning rate) whose floor moves with the rank: lowest near 3.5e-4 / rank 8."""
    best_lr = {0: 3.5e-4, 1: 2.5e-4, 2: 1.5e-4}[rank]
    return 0.005 * math.exp(1.2 * math.log(lr / best_lr) ** 2 + 0.25 * rank)


def test_proposals_are_reproducible_in_range_and_new():
    dims = bayes.dimensions(SPACE)
    rnd = random.Random(1)
    seen = [({"train.learning_rate": lr, "lora": r, "method.dropout": 0.05}, _true_loss(lr, r) * rnd.uniform(0.95, 1.05))
            for lr in (1e-4, 2e-4, 4e-4) for r in (0, 1, 2)]
    a, b = bayes.propose(dims, seen, seed=4), bayes.propose(dims, seen, seed=4)
    assert a == b and 5e-5 <= a["train.learning_rate"] <= 6e-4 and a["lora"] in (0, 1, 2)
    again = bayes.propose(dims, [*seen, (a, 0.001), (a, 0.001)], seed=5)
    assert not bayes._is_duplicate(dims, again, [a])


def _search(propose, seed: int, trials: int) -> float:
    """The true loss of the best-looking trial after a 7-trial screen and `trials` more, with 10 % noise."""
    dims = bayes.dimensions({k: SPACE[k] for k in ("train.learning_rate", "lora")})
    rnd = random.Random(seed)
    seen = [({"train.learning_rate": lr, "lora": r}, _true_loss(lr, r) * math.exp(rnd.gauss(0, 0.1)))
            for lr, r in ((1e-4, 0), (1e-4, 1), (1e-4, 2), (2e-4, 0), (2e-4, 1), (2e-4, 2), (4e-4, 2))]
    for i in range(trials):
        p = propose(dims, seen, seed * 100 + i)
        seen.append((p, _true_loss(p["train.learning_rate"], p["lora"]) * math.exp(rnd.gauss(0, 0.1))))
    best = min(seen, key=lambda x: x[1])[0]
    return _true_loss(best["train.learning_rate"], best["lora"])


def test_the_search_beats_random_search_at_the_same_budget():
    seeds = range(10)
    gp = [_search(lambda d, o, s: bayes.propose(d, o, seed=s), s, 8) for s in seeds]
    rand = [_search(lambda d, o, s: bayes.propose(d, o, seed=s, startup=999), s, 8) for s in seeds]
    print(f"mean true loss: GP {statistics.mean(gp):.5f}, random {statistics.mean(rand):.5f} (best possible 0.00500)")
    assert statistics.mean(gp) < statistics.mean(rand)


def test_the_expected_loss_pulls_a_lucky_trial_to_its_neighbours():
    dims = bayes.dimensions({"train.learning_rate": SPACE["train.learning_rate"]})
    points = [({"train.learning_rate": x}, 0.010) for x in (6e-5, 1e-4, 1.5e-4, 2.2e-4, 3.2e-4, 5e-4)]
    points[2] = (points[2][0], 0.006)
    got = bayes.smoothed(dims, points)
    assert 0.006 < got[2][0] < 0.010 and all(lo < e < hi for e, lo, hi in got)
    assert bayes.smoothed(dims, points[:4]) is None


# ------------------------------------------------------------------- sweeps
class Fake:
    """Leaves what a training run leaves. fail: trial ids that exit 1; nan: ids without a finite score;
    cut: ids that raise KeyboardInterrupt after their first checkpoint (the power goes)."""

    def __init__(self, fail=(), nan=(), cut=()):
        self.fail, self.nan, self.cut, self.calls = set(fail), set(nan), set(cut), []

    def __call__(self, cmd: list[str]) -> int:
        self.calls.append(cmd)
        if "--resume" in cmd:
            run = Path(cmd[cmd.index("--resume") + 1])
            cfg = yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8"))
        else:
            sets = {k: json.loads(v) if v[:1] in '0123456789.[{"nt-' else v
                    for k, v in (cmd[i + 1].split("=", 1) for i, x in enumerate(cmd)
                                 if x == "--set" and not cmd[i + 1].startswith(("name=", "logging")))}
            name, runs = (next(x.split("=", 1)[1] for x in cmd if x.startswith(p)) for p in ("name=", "logging.runs_dir="))
            from aap_train.config import load_config

            cfg = json.loads(load_config(Path(cmd[cmd.index("--config") + 1]), {**sets, "name": name}).model_dump_json())
            run = Path(runs) / f"{name}-20261201T00000{len(self.calls) % 10}Z"
            run.mkdir(parents=True)
            (run / "config.yaml").write_text(yaml.safe_dump(cfg), encoding="utf-8")
            (run / "run.json").write_text(json.dumps({"dataset": {"fingerprint": FINGERPRINT}}), encoding="utf-8")
        trial = cfg["name"].rsplit("-", 1)[-1]
        if trial in self.fail:
            return 1
        if trial in self.cut:
            self.cut.discard(trial)
            checkpoint(run / "checkpoints" / "checkpoint-25")
            raise KeyboardInterrupt
        rank = {8: 0, 16: 1, 32: 2}[cfg["method"]["rank"]]
        loss = float("nan") if trial in self.nan else _true_loss(cfg["train"]["learning_rate"], rank)
        (run / "best.json").write_text(json.dumps({"score": -loss, "step": 50, "exact": 0.5}), encoding="utf-8")
        (run / "metrics.jsonl").write_text(json.dumps({"event": "dev", "step": 50, "loss": loss}) + "\n", encoding="utf-8")
        (run / "dev_scores.jsonl").write_text(json.dumps({"step": 50, "nll": [loss, 2 * loss], "exact": [1, 0]}) + "\n",
                                              encoding="utf-8")
        return 0


FINGERPRINT = "set by the fixture"


@pytest.fixture
def project(tmp_path, monkeypatch):
    from aap_train.data import Dataset

    global FINGERPRINT
    monkeypatch.chdir(tmp_path)
    data = tmp_path / "ds"
    data.mkdir()
    meta = {"files": {"train.jsonl": "abc"}}
    (data / "dataset.json").write_text(json.dumps(meta), encoding="utf-8")
    FINGERPRINT = Dataset(root=data, meta=meta).fingerprint
    write(tmp_path / "base.yaml", {"name": "b", "task": "decide", "data": {"dataset": str(data)}})
    write(tmp_path / "screen.yaml", {
        "name": "screen", "base": "base.yaml", "strategy": "grid", "fixed": {"train.epochs": 1},
        "space": {"train.learning_rate": [1e-4, 2e-4, 4e-4], "lora": SPACE["lora"]}})
    write(tmp_path / "bayes.yaml", {
        "name": "bay", "base": "base.yaml", "strategy": "bayes", "trials": 4, "seed": 3, "warm_start": ["screen"],
        "fixed": {"train.epochs": 1}, "space": SPACE})
    return tmp_path


def write(path: Path, data: dict) -> Path:
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def edit(path: Path, **change) -> Path:
    return write(path, {**yaml.safe_load(path.read_text(encoding="utf-8")), **change})


def checkpoint(path: Path) -> Path:
    path.mkdir(parents=True)
    header = json.dumps({"w": {"dtype": "U8", "shape": [2], "data_offsets": [0, 2]}}).encode()
    (path / "adapter_model.safetensors").write_bytes(struct.pack("<Q", len(header)) + header + b"ab")
    with zipfile.ZipFile(path / "optimizer.pt", "w") as z:
        z.writestr("x", "y")
    (path / "trainer_state.json").write_text(json.dumps({"global_step": int(path.name.split("-")[-1])}), encoding="utf-8")
    return path


def test_a_bayes_sweep_starts_from_the_screen_and_records_its_trials(project, capsys):
    run_sweep(project / "screen.yaml", runner=Fake())
    run_sweep(project / "bayes.yaml", dry_run=True)
    out = capsys.readouterr().out
    assert "9 warm-start observations" in out and "next: train.epochs=1" in out
    runner = Fake()
    folder = run_sweep(project / "bayes.yaml", runner=runner)
    rows = _read_jsonl(folder / "trials.jsonl")
    assert [r["id"] for r in rows] == ["t01", "t02", "t03", "t04"] and all(r["status"] == "ok" for r in rows)
    assert all(r["overrides"]["method.alpha"] == 2 * r["overrides"]["method.rank"] for r in rows)
    board = (folder / "leaderboard.md").read_text(encoding="utf-8")
    assert "screen/t01" in board and "| t04 |" in board and "50.0%" in board and " ± " in board
    frozen = yaml.safe_load((folder / "sweep.yaml").read_text(encoding="utf-8"))["resolved"]["warm_start"]
    assert len(frozen) == 1 and Path(frozen[0]).name.startswith("screen-")


def test_an_interrupted_trial_is_continued_with_the_same_settings(project):
    run_sweep(project / "screen.yaml", runner=Fake())
    whole = run_sweep(project / "bayes.yaml", runner=Fake())
    expected = [r["overrides"] for r in _read_jsonl(whole / "trials.jsonl")]
    for f in sorted(whole.rglob("*"), reverse=True):
        f.unlink() if f.is_file() else f.rmdir()
    whole.rmdir()
    with pytest.raises(KeyboardInterrupt):
        run_sweep(project / "bayes.yaml", runner=Fake(cut={"t02"}))
    folder = next((project / "runs" / "sweeps").glob("bay-*"))
    assert [r["id"] for r in _read_jsonl(folder / "trials.jsonl")] == ["t01"]
    later = Fake()
    run_sweep(project / "bayes.yaml", resume=folder, runner=later)
    rows = _read_jsonl(folder / "trials.jsonl")
    assert [r["overrides"] for r in rows] == expected
    assert "--resume" in later.calls[0] and rows[1]["resumed"] and "--resume" not in later.calls[1]


def test_a_continuation_that_fails_starts_the_trial_again(project):
    with pytest.raises(KeyboardInterrupt):
        run_sweep(project / "screen.yaml", runner=Fake(cut={"t01"}))
    folder = next((project / "runs" / "sweeps").glob("screen-*"))
    good = Fake()
    calls = []

    def runner(cmd):
        calls.append(cmd)
        return 1 if "--resume" in cmd else good(cmd)

    good.calls.append("offset")            # another start second than the interrupted run
    run_sweep(project / "screen.yaml", resume=folder, runner=runner, max_trials=1)
    rows = _read_jsonl(folder / "trials.jsonl")
    assert "--resume" in calls[0] and "--resume" not in calls[1] and rows[0]["status"] == "ok" and "resumed" not in rows[0]


def test_a_warm_start_with_another_budget_or_dataset_is_refused(project):
    folder = run_sweep(project / "screen.yaml", runner=Fake())
    edit(project / "bayes.yaml", fixed={"train.epochs": 2})
    with pytest.raises(SweepError, match="train.epochs 1 .here 2.0"):
        run_sweep(project / "bayes.yaml", dry_run=True)
    edit(project / "bayes.yaml", fixed={"train.epochs": 1})
    run = folder / _read_jsonl(folder / "trials.jsonl")[0]["run"].split("/")[-1]
    (run / "run.json").write_text(json.dumps({"dataset": {"fingerprint": "other"}}), encoding="utf-8")
    with pytest.raises(SweepError, match="another dataset"):
        run_sweep(project / "bayes.yaml", dry_run=True)


def test_a_missing_warm_start_and_a_key_set_twice_are_refused(project):
    with pytest.raises(SweepError, match="no finished trials"):
        run_sweep(project / "bayes.yaml", dry_run=True)
    edit(project / "bayes.yaml", fixed={"method.rank": 8}, warm_start=[])
    with pytest.raises(ValueError, match="both"):
        run_sweep(project / "bayes.yaml", dry_run=True)


def test_one_failure_goes_on_two_in_a_row_stop(project):
    run_sweep(project / "screen.yaml", runner=Fake())
    folder = run_sweep(project / "bayes.yaml", runner=Fake(nan={"t02"}))
    rows = _read_jsonl(folder / "trials.jsonl")
    assert [r["status"] for r in rows] == ["ok", "failed (no dev score)", "ok", "ok"]
    assert rows[2]["overrides"] != rows[1]["overrides"]
    with pytest.raises(SweepError, match="2 trials in a row failed"):
        run_sweep(edit(project / "bayes.yaml", name="bay2"), runner=Fake(fail={"t01", "t02"}))


def test_patience_counts_only_real_improvements():
    assert _patience_used([], 0.01) == 0
    assert _patience_used([0.012, 0.00995], 0.01) == 2                # 0.5 % better is not an improvement
    assert _patience_used([0.012, 0.008, None, 0.009], 0.01) == 2
    assert _patience_used([0.01], None) == 0


def test_patience_stops_the_sweep(project):
    run_sweep(project / "screen.yaml", runner=Fake())
    edit(project / "bayes.yaml", trials=30, patience=2)
    folder = run_sweep(project / "bayes.yaml", runner=Fake())
    assert 2 <= len(_read_jsonl(folder / "trials.jsonl")) < 30


# --------------------------------------------------------------------- pick
def test_pick_takes_the_best_distinct_trials_over_the_sweeps(project):
    run_sweep(project / "screen.yaml", runner=Fake())
    run_sweep(project / "bayes.yaml", runner=Fake())
    conf = {"from": ["screen", "bay"], "top": 2, "distinct": {"train.learning_rate": 1.5, "method.rank": 1.5}}
    a, b = pick(conf)
    assert "train.epochs" not in a
    ratio = max(a["train.learning_rate"], b["train.learning_rate"]) / min(a["train.learning_rate"], b["train.learning_rate"])
    assert a["method.rank"] != b["method.rank"] or ratio >= 1.5
    promote = write(project / "promote.yaml", {"name": "promote", "base": "base.yaml", "strategy": "grid", "pick": conf,
                                               "fixed": {"train.epochs": 2}})
    with pytest.raises(KeyboardInterrupt):
        run_sweep(promote, runner=Fake(cut={"t02"}))
    folder = next((project / "runs" / "sweeps").glob("promote-*"))
    # the picks stay as they were, whatever the source sweeps gain later
    src = next((project / "runs" / "sweeps").glob("bay-*")) / "trials.jsonl"
    src.write_text(json.dumps({"id": "t99", "overrides": {"train.epochs": 1, "train.learning_rate": 9e-5, "method.rank": 32},
                               "score": -1e-6, "run": None}) + "\n", encoding="utf-8")
    run_sweep(promote, resume=folder, runner=Fake())
    got = [{k: v for k, v in r["overrides"].items() if k != "train.epochs"} for r in _read_jsonl(folder / "trials.jsonl")]
    assert got == [a, b]


def test_pick_refuses_sweeps_of_different_budgets(project):
    run_sweep(project / "screen.yaml", runner=Fake())
    run_sweep(edit(project / "screen.yaml", name="longer", fixed={"train.epochs": 2}), runner=Fake())
    with pytest.raises(SweepError, match="different `fixed`"):
        pick({"from": ["screen", "longer"], "top": 1})


# ----------------------------------------------------- scores and checkpoints
def test_paired_difference_and_the_leaderboard_without_folders():
    mean, se = paired([1.0, 2.0, 3.0], [0.5, 1.5, 2.5])
    assert mean == 0.5 and se == 0
    assert paired([1.0], [1.0, 2.0]) is None
    assert "| 1 | t01 | 0.25000 |" in leaderboard([{"id": "t01", "overrides": {}, "score": -0.25}])


def test_rescore_fills_in_the_older_trials_and_notices_a_different_loss(project, capsys):
    folder = run_sweep(project / "screen.yaml", runner=Fake())
    runs = [folder / r["run"].split("/")[-1] for r in _read_jsonl(folder / "trials.jsonl")]
    for run in runs[:2]:
        (run / "dev_scores.jsonl").unlink()

    def scorer(factor):
        def run_cmd(cmd):
            run = Path(cmd[cmd.index("--run") + 1])
            loss = -json.loads((run / "best.json").read_text(encoding="utf-8"))["score"] * factor
            with (run / "metrics.jsonl").open("a", encoding="utf-8") as f:
                f.write(json.dumps({"event": "evaluate", "loss": loss}) + "\n")
            (run / "dev_scores.jsonl").write_text(json.dumps({"step": 50, "nll": [loss, loss], "exact": [1, 1]}) + "\n",
                                                  encoding="utf-8")
            return 0
        return run_cmd

    assert rescore(folder, runner=scorer(1.0)) == 0
    assert capsys.readouterr().out.count("again") == 2                # only the two without scores
    (runs[0] / "dev_scores.jsonl").unlink()
    assert rescore(folder, runner=scorer(1.5)) == 1


def test_a_nan_score_is_never_kept_and_never_blocks_a_better_one():
    nan = float("nan")
    assert not is_better(nan, None) and not is_better(None, None) and is_better(-5.0, None) and is_better(-5.0, nan)
    assert is_better(-0.1, -0.2) and not is_better(-0.2, -0.1) and not is_better(0.4, 0.5) and not is_better(-0.5, 0.0)


def test_the_last_checkpoint_is_the_newest_complete_one(tmp_path):
    for step in (25, 50, 75, 100):
        checkpoint(tmp_path / f"checkpoint-{step}")
    assert last_checkpoint(tmp_path).name == "checkpoint-100"
    (tmp_path / "checkpoint-100" / "trainer_state.json").unlink()                       # cut before the last file
    (tmp_path / "checkpoint-75" / "optimizer.pt").write_bytes(b"\0" * 100)              # zero-filled after a power cut
    weights = tmp_path / "checkpoint-50" / "adapter_model.safetensors"
    weights.write_bytes(weights.read_bytes()[:-1])
    assert last_checkpoint(tmp_path).name == "checkpoint-25"
    assert last_checkpoint(tmp_path / "none") is None


def test_a_cut_last_line_of_the_log_is_dropped(tmp_path):
    path = tmp_path / "trials.jsonl"
    path.write_text('{"id": "t01"}\n{"id": "t0', encoding="utf-8")
    assert _read_jsonl(path) == [{"id": "t01"}]
    path.write_text('{"id"\n{"id": "t02"}\n', encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        _read_jsonl(path)
