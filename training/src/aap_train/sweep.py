"""Hyperparameter search (HPO) for a run config: grid, random or Bayesian, trial after trial on the one GPU.

    python -m aap_train.sweep --sweep configs/sweeps/b-bayes.yaml [--dry-run] [--max-trials N]
    python -m aap_train.sweep --resume runs/sweeps/<sweep folder> [--max-trials N]
    python -m aap_train.sweep --report runs/sweeps/<sweep folder>
    python -m aap_train.sweep --rescore runs/sweeps/<sweep folder>

Sweep file (configs/sweeps/*.yaml):

    name: b-bayes
    base: ../b-qlora.yaml              # the run config every trial starts from (relative to this file)
    strategy: bayes                    # grid: every combination; random: `trials` samples; bayes: see below
    trials: 8                          # random, bayes
    seed: 7
    fixed: {train.epochs: 1}           # overrides for every trial (any key of the run config)
    space:
      train.learning_rate: {loguniform: [5.0e-5, 6.0e-4]}  # random, bayes; also {uniform: ...}, {int: ...}
      method.dropout: [0.0, 0.05, 0.1]                     # a list of values
      lora:                            # a named dimension whose values set several keys together
        - {method.rank: 8, method.alpha: 16}
        - {method.rank: 16, method.alpha: 32}

strategy bayes (aap_train.bayes: a Gaussian process proposes each trial from the ones before it):
    warm_start: [b-screen]             # sweeps whose trials count as observations (a name = its newest folder)
    patience: 4                        # stop after this many trials in a row without improvement (2 %)
A warm-start sweep must have run the same dataset and the same settings outside the space, or it is refused:
losses of different training budgets cannot be compared.

Settings taken from finished sweeps instead of copied by hand (grid):
    pick: {from: [b-screen, b-bayes], top: 2, distinct: {train.learning_rate: 1.5, method.rank: 1.5}}
The `top` best trials, over all the named sweeps, become a dimension; a trial whose `distinct` keys are all
within that ratio of one already picked is passed over.

Each trial is an ordinary run (`python -m aap_train.train --config <base> --set ...`) in its own process,
so the GPU is freed between trials, under runs/sweeps/<sweep>-<time>/. That folder holds sweep.yaml (the
sweep as run, with the warm-start folders and the picked settings), trials.jsonl (one line per finished or
failed trial) and leaderboard.md. A resumed sweep skips the trials already in trials.jsonl (delete a failed
trial's line to run it again) and continues an interrupted trial from its last complete checkpoint.

The objective is the run's best dev score (best.json): -(answer-token loss on dev) with eval.mode loss.
It only ranks trials. Which adapter is used is decided by serving the top trials and scoring them with the
application (aap.decide.evaluate on dev), and the test split is scored once, at the end, never per trial.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import os
import random
import re
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml

from . import bayes
from .bayes import is_distribution, round3
from .config import apply_overrides, load_config

SWEEPS = Path("runs/sweeps")
MIN_IMPROVEMENT = 0.02      # patience: a smaller relative gain in dev loss does not count
MAX_FAILURES = 2            # bayes: failed trials in a row before the sweep stops (a broken setup, not a bad trial)


class SweepError(SystemExit):
    pass


# ------------------------------------------------------------------ trials (grid, random)
def _flat(dimension: str, value: Any) -> dict[str, Any]:
    """The overrides one value of a dimension sets: a dict of dotted keys, or {dimension: value}."""
    return dict(value) if isinstance(value, dict) and not is_distribution(value) else {dimension: value}


def _sample(value: Any, rnd: random.Random) -> Any:
    if isinstance(value, list):
        return rnd.choice(value)
    if is_distribution(value):
        kind, (lo, hi) = next(iter(value.items()))
        if kind == "int":
            return rnd.randint(int(lo), int(hi))
        x = math.exp(rnd.uniform(math.log(lo), math.log(hi))) if kind == "loguniform" else rnd.uniform(lo, hi)
        return round3(x)
    return value


def trials(spec: dict[str, Any]) -> list[dict[str, Any]]:
    """The trials of a grid or random sweep, each {"id": "t01", "overrides": {...}} (fixed included)."""
    space: dict[str, Any] = dict(spec.get("space") or {})
    fixed = dict(spec.get("fixed") or {})
    strategy = spec.get("strategy", "grid")
    if spec.get("pick"):
        if strategy != "grid":
            raise ValueError("pick needs strategy grid")
        if not spec.get("picked"):
            raise ValueError("pick is not resolved yet (run the sweeps it picks from first)")
        space = {"picked": spec["picked"], **space}
    combos: list[dict[str, Any]] = []
    if strategy == "grid":
        dims = list(space.items())
        for name, values in dims:
            if not isinstance(values, list):
                raise ValueError(f"grid dimension {name!r} must be a list of values (distributions are random / bayes only)")
        for picked in itertools.product(*(values for _, values in dims)) if dims else [()]:
            o: dict[str, Any] = {}
            for (name, _), value in zip(dims, picked, strict=True):
                o.update(_flat(name, value))
            combos.append(o)
    elif strategy == "random":
        rnd = random.Random(spec.get("seed", 7))
        seen: set[str] = set()
        n = int(spec.get("trials", 8))
        for _ in range(n * 20):
            if len(combos) == n:
                break
            o = {}
            for name, values in space.items():
                o.update(_flat(name, _sample(values, rnd)))
            key = json.dumps(o, sort_keys=True)
            if key not in seen:
                seen.add(key)
                combos.append(o)
    else:
        raise ValueError(f"strategy {strategy!r}: the trials of grid and random are known beforehand, bayes proposes "
                         "them one by one")
    return [{"id": f"t{i:02d}", "overrides": {**fixed, **o}} for i, o in enumerate(combos, start=1)]


def _key(overrides: dict[str, Any]) -> str:
    return json.dumps(overrides, sort_keys=True, default=str)


# ------------------------------------------------------------------ files
def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    lines = [x.strip(" \0") for x in path.read_text(encoding="utf-8", errors="replace").splitlines()]
    lines = [x for x in lines if x]
    out = []
    for i, line in enumerate(lines):
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            if i < len(lines) - 1:          # only the last line can be cut by a power failure
                raise
    return out


def _write(path: Path, text: str) -> None:
    """Written whole or not at all (power failure): a temporary file, flushed, then swapped in."""
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(path)


def _append(path: Path, row: dict[str, Any]) -> None:
    _write(path, "".join(json.dumps(r, default=str) + "\n" for r in [*_read_jsonl(path), row]))


def _spec(folder: Path) -> dict[str, Any]:
    path = folder / "sweep.yaml"
    return (yaml.safe_load(path.read_text(encoding="utf-8")) or {}) if path.exists() else {}


def _flat_config(data: dict[str, Any], prefix: str = "") -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in data.items():
        if isinstance(v, dict):
            out.update(_flat_config(v, f"{prefix}{k}."))
        else:
            out[f"{prefix}{k}"] = v
    return out


def _basename(path: str) -> str:
    return re.split(r"[\\/]", str(path))[-1]


def _run_of(row: dict[str, Any], folder: Path) -> Path | None:
    """The trial's run folder (found by name: the path was written in the container or on the host)."""
    return folder / _basename(row["run"]) if row.get("run") else None


def _values(row: dict[str, Any], folder: Path) -> dict[str, Any]:
    """Every setting a trial ran with: its run's config.yaml, else what the sweep set."""
    run = _run_of(row, folder)
    path = run / "config.yaml" if run else None
    data = yaml.safe_load(path.read_text(encoding="utf-8")) if path and path.exists() else {}
    return {**_flat_config(data), **row["overrides"]}


def _loss(row: dict[str, Any]) -> float | None:
    s = row.get("score")
    return -s if isinstance(s, int | float) and math.isfinite(s) else None


def _find_sweep(ref: str) -> Path:
    """A sweep folder, or the newest folder of the sweep with that name."""
    if (Path(ref) / "trials.jsonl").exists():
        return Path(ref)
    stamped = re.compile(re.escape(ref) + r"-\d{8}T\d{6}Z")
    found = sorted(p for p in SWEEPS.glob(f"{ref}-*") if stamped.fullmatch(p.name) and (p / "trials.jsonl").exists())
    if not found:
        raise SweepError(f"[sweep] no finished trials of a sweep {ref!r} under {SWEEPS}")
    return found[-1]


# ------------------------------------------------------------------ results
def summarise_run(run: Path | None) -> dict[str, Any]:
    """Score and costs of a finished run folder (best.json, metrics.jsonl)."""
    if run is None or not run.exists():
        return {}
    best = json.loads((run / "best.json").read_text(encoding="utf-8")) if (run / "best.json").exists() else {}
    metrics = _read_jsonl(run / "metrics.jsonl")
    losses = [m["loss"] for m in metrics if m.get("event") == "log" and isinstance(m.get("loss"), int | float)]
    peaks = [m["peak_gpu_gb"] for m in metrics if isinstance(m.get("peak_gpu_gb"), int | float)]
    devs = {m.get("step") for m in metrics if m.get("event") == "dev"}      # a resumed run repeats some
    score = best.get("score")
    return {"score": score if score is not None and math.isfinite(score) else None, "exact": best.get("exact"),
            "best_step": best.get("step"), "train_loss_last": losses[-1] if losses else None,
            "dev_evals": len(devs), "peak_gpu_gb": max(peaks) if peaks else None}


def dev_scores(run: Path | None, step: int | None) -> dict[str, Any] | None:
    """The per-example dev scores of a run's best checkpoint (dev_scores.jsonl), when they were recorded."""
    rows = [r for r in _read_jsonl(run / "dev_scores.jsonl") if r.get("step") == step] if run else []
    return rows[-1] if rows else None


def paired(a: list[float], b: list[float]) -> tuple[float, float] | None:
    """Mean difference a - b over the same examples and its standard error."""
    if len(a) != len(b) or len(a) < 2:
        return None
    d = [x - y for x, y in zip(a, b, strict=True)]
    mean = sum(d) / len(d)
    return mean, math.sqrt(sum((x - mean) ** 2 for x in d) / (len(d) - 1) / len(d))


def with_warm_start(folder: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """A sweep's rows, preceded by its warm-start trials (id b-screen/t03), and its spec."""
    spec = _spec(folder)
    rows = []
    for ref in (spec.get("resolved") or {}).get("warm_start") or []:
        src = Path(ref)
        rows += [{**r, "id": f"{_spec(src).get('name', src.name)}/{r['id']}", "_folder": src}
                 for r in _read_jsonl(src / "trials.jsonl") if _loss(r) is not None]
    return rows + [{**r, "_folder": folder} for r in _read_jsonl(folder / "trials.jsonl")], spec


def leaderboard(rows: list[dict[str, Any]], spec: dict[str, Any] | None = None) -> str:
    done = sorted((r for r in rows if _loss(r) is not None), key=lambda r: r["score"], reverse=True)
    other = [r for r in rows if _loss(r) is None]
    scores = {r["id"]: dev_scores(_run_of(r, r["_folder"]), r.get("best_step")) for r in done if r.get("_folder")}
    expected: dict[str, str] = {}
    if spec and spec.get("strategy") == "bayes":
        dims = bayes.dimensions(spec["space"])
        points = []
        for r in done:
            params = bayes.params_of(dims, _values(r, r["_folder"]) if r.get("_folder") else r["overrides"])
            if params is not None:
                points.append((r["id"], params, _loss(r)))
        for (rid, _, _), e in zip(points, bayes.smoothed(dims, [(p, x) for _, p, x in points]) or [], strict=False):
            expected[rid] = f"{e[0]:.5f} ({e[1]:.5f}-{e[2]:.5f})"
    out = ["| Rank | Trial | Dev loss | Exact | Nats per example vs rank 1 | Expected loss (GP, 68 %) | Best step | "
           "Last train loss | Peak GPU GB | Minutes | Overrides |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    fixed = (spec or {}).get("fixed") or {}
    for i, r in enumerate(done, start=1):
        s, lead = scores.get(r["id"]), scores.get(done[0]["id"])
        share = sum(s["exact"]) / len(s["exact"]) if s and s["exact"] else r.get("exact")
        diff = paired(s["nll"], lead["nll"]) if s and lead and i > 1 else None
        out.append(f"| {i} | {r['id']} | {_loss(r):.5f} | {'' if share is None else f'{share:.1%}'} | "
                   f"{f'{diff[0]:+.2f} ± {diff[1]:.2f}' if diff else ''} | {expected.get(r['id'], '')} | "
                   f"{r.get('best_step')} | {_fmt(r.get('train_loss_last'))} | {_fmt(r.get('peak_gpu_gb'))} | "
                   f"{_fmt(r.get('minutes'))} | `{_short(r['overrides'], fixed)}` |")
    for r in other:
        out.append(f"| - | {r['id']} | {r.get('status')} | | | | | | | {_fmt(r.get('minutes'))} | "
                   f"`{_short(r['overrides'], fixed)}` |")
    return "\n".join(out) + "\n"


def _board(folder: Path) -> str:
    rows, spec = with_warm_start(folder)
    return leaderboard(rows, spec)


def _fmt(v: Any) -> str:
    return "" if v is None else f"{v:.3g}" if isinstance(v, float) else str(v)


def _short(overrides: dict[str, Any], fixed: dict[str, Any] | None = None) -> str:
    return ", ".join(f"{k}={v}" for k, v in overrides.items() if k not in (fixed or {}))


# ------------------------------------------------------------------ settings taken from finished sweeps
def pick(conf: dict[str, Any]) -> list[dict[str, Any]]:
    """The best trials of finished sweeps as override dicts (without those sweeps' fixed settings)."""
    folders = [_find_sweep(ref) for ref in conf["from"]]
    specs = [_spec(f) for f in folders]
    if any((s.get("fixed") or {}) != (specs[0].get("fixed") or {}) for s in specs[1:]):
        raise SweepError("[sweep] pick: the sweeps have different `fixed` settings; their losses cannot be compared")
    rows = []
    for folder, spec in zip(folders, specs, strict=True):
        ok = [r for r in _read_jsonl(folder / "trials.jsonl") if _loss(r) is not None]
        print(f"[sweep] pick: {len(ok)} finished trials in {folder}")
        rows += [(r, {k: v for k, v in r["overrides"].items() if k not in (spec.get("fixed") or {})}) for r in ok]
    top = int(conf.get("top", 1))
    distinct: dict[str, float] = conf.get("distinct") or {}
    picked: list[dict[str, Any]] = []
    for r, o in sorted(rows, key=lambda x: x[0]["score"], reverse=True):
        if len(picked) == top:
            break
        if o in picked or (distinct and any(_alike(o, p, distinct) for p in picked)):
            continue
        print(f"[sweep] picked {_basename(r.get('run') or r['id'])} (dev loss {_loss(r):.5f}): {_short(o)}")
        picked.append(o)
    if len(picked) < top:
        raise SweepError(f"[sweep] pick: only {len(picked)} distinct finished trials, {top} wanted")
    return picked


def _alike(a: dict[str, Any], b: dict[str, Any], distinct: dict[str, float]) -> bool:
    for key, ratio in distinct.items():
        x, y = a.get(key), b.get(key)
        if x is None or y is None:
            raise SweepError(f"[sweep] pick: `distinct` names {key}, which the trials do not set")
        if max(x, y) >= ratio * min(x, y):
            return False
    return True


def _fingerprint(dataset: Path) -> str | None:
    from .data import Dataset

    meta = dataset / "dataset.json"
    return Dataset(root=dataset, meta=json.loads(meta.read_text(encoding="utf-8"))).fingerprint if meta.exists() else None


def warm_observations(base: Path, spec: dict[str, Any], dims: list[bayes.Dimension],
                      folders: list[Path]) -> list[tuple[dict[str, Any], float]]:
    """(params, loss) of the warm-start trials; refuses trials run with other data or another budget."""
    cfg = load_config(base, dict(spec.get("fixed") or {}))
    ignore = {"name", "data.dataset", "model.base", *(k for d in dims for k in d.sets())}

    def comparable(values: dict[str, Any]) -> dict[str, Any]:
        return {k: v for k, v in values.items() if k not in ignore and not k.startswith("logging.")}

    mine = comparable(_flat_config(json.loads(cfg.model_dump_json())))
    data = _fingerprint(cfg.data.dataset)
    out = []
    for folder in folders:
        for row in _read_jsonl(folder / "trials.jsonl"):
            loss, run = _loss(row), _run_of(row, folder)
            if loss is None or run is None or not (run / "config.yaml").exists():
                continue
            where = f"[sweep] warm start {folder.name} {row['id']}"
            values = _values(row, folder)
            theirs = comparable(values)
            other = sorted(k for k in {*mine, *theirs} if not bayes.equal(mine.get(k), theirs.get(k)))
            if other:
                raise SweepError(f"{where} was run with other settings: "
                                 + ", ".join(f"{k} {theirs.get(k)} (here {mine.get(k)})" for k in other))
            info = json.loads((run / "run.json").read_text(encoding="utf-8")) if (run / "run.json").exists() else {}
            if data is None or (info.get("dataset") or {}).get("fingerprint") != data:
                raise SweepError(f"{where}: another dataset than {cfg.data.dataset}")
            if _basename(values["model.base"]) != _basename(cfg.model.base):
                raise SweepError(f"{where}: another base model")
            params = bayes.params_of(dims, values)
            if params is None:
                print(f"{where} is outside the space, left out")
                continue
            out.append((params, loss))
    return out


# ------------------------------------------------------------------ running
def _train_command(base: Path, name: str, runs_dir: Path, overrides: dict[str, Any], skip_envcheck: bool) -> list[str]:
    cmd = [sys.executable, "-m", "aap_train.train", "--config", str(base), "--set", f"name={name}",
           "--set", f"logging.runs_dir={runs_dir.as_posix()}"]
    for k, v in overrides.items():
        cmd += ["--set", f"{k}={json.dumps(v)}"]
    return cmd + (["--skip-envcheck"] if skip_envcheck else [])


def _newest_run(runs_dir: Path, name: str) -> Path | None:
    found = sorted(runs_dir.glob(f"{name}-*"), key=lambda p: p.name)        # the name ends with the start time
    return found[-1] if found else None


def _interrupted(run: Path | None, overrides: dict[str, Any]) -> Path | None:
    """The run folder of an interrupted trial that can be continued: same settings, a complete checkpoint."""
    from .train import last_checkpoint

    if run is None or not (run / "config.yaml").exists():
        return None
    values = _flat_config(yaml.safe_load((run / "config.yaml").read_text(encoding="utf-8")) or {})
    same = all(_basename(values.get(k)) == _basename(v) if k == "data.dataset" else bayes.equal(values.get(k), v)
               for k, v in overrides.items())
    return run if same and last_checkpoint(run / "checkpoints") else None


class _Sweep:
    """One sweep folder and the runner of its trials."""

    def __init__(self, name: str, base: Path, folder: Path, runner: Any):
        self.name, self.base, self.folder, self.runner = name, base, folder, runner
        self.log = folder / "trials.jsonl"
        self.ran = 0

    def rows(self) -> list[dict[str, Any]]:
        return _read_jsonl(self.log)

    def run(self, trial: dict[str, Any]) -> dict[str, Any]:
        trial_name = f"{self.name}-{trial['id']}"
        skip = ["--skip-envcheck"] if self.ran else []
        old = _interrupted(_newest_run(self.folder, trial_name), trial["overrides"])
        print(f"[sweep] {trial['id']}: {_short(trial['overrides'])}", flush=True)
        t0 = time.monotonic()
        code, resumed = 1, False
        if old is not None:
            print(f"[sweep] {trial['id']}: continuing the interrupted run {old.name}", flush=True)
            code = self.runner([sys.executable, "-m", "aap_train.train", "--config", (old / "config.yaml").as_posix(),
                                "--resume", old.as_posix(), *skip])
            resumed = code == 0
            if not resumed:
                print(f"[sweep] {trial['id']}: could not continue ({code}), starting it again", flush=True)
        if not resumed:
            code = self.runner(_train_command(self.base, trial_name, self.folder, trial["overrides"], bool(skip)))
        self.ran += 1
        run_dir = _newest_run(self.folder, trial_name)
        summary = summarise_run(run_dir if code == 0 else None)
        status = f"failed ({code})" if code else "ok" if summary.get("score") is not None else "failed (no dev score)"
        row = {"id": trial["id"], "overrides": trial["overrides"], "status": status,
               "minutes": round((time.monotonic() - t0) / 60, 1), "run": run_dir.as_posix() if run_dir else None,
               **({"resumed": True} if resumed else {}), **summary}
        _append(self.log, row)
        _write(self.folder / "leaderboard.md", _board(self.folder))
        return row


def _patience_used(losses: list[float | None], best: float | None) -> int:
    """Trials in a row, at the end, that did not improve the best loss by MIN_IMPROVEMENT."""
    used = 0
    for loss in losses:
        improved = loss is not None and (best is None or loss < best * (1 - MIN_IMPROVEMENT))
        used = 0 if improved else used + 1
        if loss is not None:
            best = loss if best is None else min(best, loss)
    return used


def _bayes_next(folder: Path | None, spec: dict[str, Any], dims: list[bayes.Dimension],
                warm: list[tuple[dict[str, Any], float]], rows: list[dict[str, Any]]) -> dict[str, Any]:
    trial_id = f"t{len(rows) + 1:02d}"
    pending = folder / "next.json" if folder else None
    if pending and pending.exists():            # proposed before an interruption, not finished
        trial = json.loads(pending.read_text(encoding="utf-8"))
        if trial.get("id") == trial_id:
            return trial
    observed: list[tuple[dict[str, Any], float | None]] = list(warm)
    for r in rows:
        params = bayes.params_of(dims, r["overrides"])
        if params is not None:
            observed.append((params, _loss(r)))
    params = bayes.propose(dims, observed, seed=int(spec.get("seed", 7)) + len(rows),
                           startup=int(spec.get("startup", bayes.STARTUP)))
    overrides = dict(spec.get("fixed") or {})
    for d in dims:
        overrides.update(d.overrides(params[d.name]))
    trial = {"id": trial_id, "overrides": overrides}
    if pending:
        _write(pending, json.dumps(trial) + "\n")
    return trial


def _run_bayes(sweep: _Sweep, spec: dict[str, Any], dims: list[bayes.Dimension],
               warm: list[tuple[dict[str, Any], float]], max_trials: int | None) -> None:
    total, patience = int(spec.get("trials", 8)), int(spec.get("patience") or 0)
    best = min((x for _, x in warm), default=None)
    failures = 0
    while True:
        rows = sweep.rows()
        if len(rows) >= total or (max_trials is not None and sweep.ran >= max_trials):
            return
        if patience and _patience_used([_loss(r) for r in rows], best) >= patience:
            print(f"[sweep] {patience} trials in a row without an improvement of {MIN_IMPROVEMENT:.0%}: stopping")
            return
        trial = _bayes_next(sweep.folder, spec, dims, warm, rows)
        load_config(sweep.base, {**trial["overrides"], "name": f"{sweep.name}-{trial['id']}"})
        row = sweep.run(trial)
        failures = 0 if _loss(row) is not None else failures + 1
        if failures >= MAX_FAILURES:
            raise SweepError(f"[sweep] {failures} trials in a row failed: check the last run, then resume the sweep "
                             f"(delete their lines from {sweep.log} to run them again)")


def _check_bayes(spec: dict[str, Any], base: Path, name: str) -> list[bayes.Dimension]:
    dims = bayes.dimensions(spec.get("space") or {})
    fixed = dict(spec.get("fixed") or {})
    if both := sorted({k for d in dims for k in d.sets()} & set(fixed)):
        raise ValueError(f"in both `fixed` and `space`: {both}")
    for d in dims:                                  # both ends of every dimension must be valid run configs
        for end in (d.lo, d.hi):
            cfg = load_config(base, {**fixed, **d.overrides(end), "name": f"{name}-t01"})
            if cfg.eval.mode != "loss" or not cfg.eval.enabled:
                raise ValueError("strategy bayes minimises the dev loss: it needs eval.enabled and eval.mode loss")
    return dims


def run_sweep(sweep_file: Path, *, resume: Path | None = None, dry_run: bool = False, max_trials: int | None = None,
              runner: Any = None) -> Path:
    spec = yaml.safe_load(sweep_file.read_text(encoding="utf-8"))
    name, strategy = spec["name"], spec.get("strategy", "grid")
    base = (sweep_file.parent / spec["base"]).resolve() if not Path(spec["base"]).is_absolute() else Path(spec["base"])
    # what was taken from other sweeps stays as it was when this sweep started
    resolved: dict[str, Any] = (_spec(resume).get("resolved") if resume else None) or {}
    dims: list[bayes.Dimension] = []
    warm: list[tuple[dict[str, Any], float]] = []
    todo: list[dict[str, Any]] = []
    if strategy == "bayes":
        if spec.get("pick"):
            raise ValueError("pick needs strategy grid")
        dims = _check_bayes(spec, base, name)
        resolved.setdefault("warm_start", [_find_sweep(r).as_posix() for r in spec.get("warm_start") or []])
        warm = warm_observations(base, spec, dims, [Path(p) for p in resolved["warm_start"]])
    else:
        if spec.get("pick"):
            resolved.setdefault("picked", pick(spec["pick"]))
            spec["picked"] = resolved["picked"]
        todo = trials(spec)
        for t in todo:                              # every trial must be a valid run config before the first starts
            load_config(base, {**t["overrides"], "name": f"{name}-{t['id']}"})
    if dry_run:
        if strategy == "bayes":
            print(f"[sweep] {name}: up to {spec.get('trials', 8)} trials from {base.name} (bayes), "
                  f"{len(warm)} warm-start observations")
            for params, loss in sorted(warm, key=lambda x: x[1]):
                print(f"  seen {loss:.5f}: " + _short({k: v for d in dims for k, v in d.overrides(params[d.name]).items()}))
            rows = _read_jsonl(resume / "trials.jsonl") if resume else []
            print(f"  next: {_short(_bayes_next(None, spec, dims, warm, rows)['overrides'])}")
        else:
            print(f"[sweep] {name}: {len(todo)} trials from {base.name} ({strategy})")
            for t in todo:
                print(f"  {t['id']}: {_short(t['overrides'])}")
        return sweep_file
    folder = resume or SWEEPS / f"{name}-{datetime.now(UTC).strftime('%Y%m%dT%H%M%SZ')}"
    folder.mkdir(parents=True, exist_ok=True)
    if not (folder / "sweep.yaml").exists():
        _write(folder / "sweep.yaml", yaml.safe_dump(
            {**spec, "base_resolved": str(base), **({"resolved": resolved} if resolved else {})}, sort_keys=False))
    sweep = _Sweep(name, base, folder, runner or (lambda cmd: subprocess.run(cmd, check=False).returncode))
    if strategy == "bayes":
        print(f"[sweep] {name}: {len(sweep.rows())} of up to {spec.get('trials', 8)} trials done, "
              f"{len(warm)} warm-start observations, in {folder}")
        _run_bayes(sweep, spec, dims, warm, max_trials)
    else:
        done = {_key(r["overrides"]) for r in sweep.rows()}
        pending = [t for t in todo if _key(t["overrides"]) not in done][:max_trials]
        print(f"[sweep] {name}: {len(todo)} trials, {len(done)} done, running {len(pending)} in {folder}")
        for t in pending:
            sweep.run(t)
    board = _board(folder)
    _write(folder / "leaderboard.md", board)
    print(board)
    return folder


def rescore(folder: Path, runner: Any = None) -> int:
    """Per-example dev scores for the trials that were run before they were recorded: each best/ checkpoint
    is scored again (no training). The loss must come out as recorded."""
    run_cmd = runner or (lambda cmd: subprocess.run(cmd, check=False).returncode)
    bad = 0
    for row in _read_jsonl(folder / "trials.jsonl"):
        run, recorded = _run_of(row, folder), _loss(row)
        if recorded is None or run is None or dev_scores(run, row.get("best_step")):
            continue
        print(f"[sweep] scoring {row['id']} again ({run.name})", flush=True)
        code = run_cmd([sys.executable, "-m", "aap_train.evaluate", "--run", run.as_posix(), "--checkpoint", "best"])
        if code or not dev_scores(run, row.get("best_step")):
            print(f"[sweep] {row['id']}: failed ({code})", flush=True)
            bad += 1
            continue
        now = [m for m in _read_jsonl(run / "metrics.jsonl") if m.get("event") == "evaluate"][-1]["loss"]
        same = abs(now - recorded) <= 0.05 * recorded
        print(f"[sweep] {row['id']}: dev loss {now:.5f}, recorded {recorded:.5f}{'' if same else '  <- DIFFERENT'}",
              flush=True)
        bad += not same
    board = _board(folder)
    _write(folder / "leaderboard.md", board)
    print(board)
    return int(bad > 0)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m aap_train.sweep", description=__doc__.split("\n")[0])
    ap.add_argument("--sweep", type=Path, help="a sweep file (configs/sweeps/*.yaml)")
    ap.add_argument("--resume", type=Path, default=None, help="a sweep folder: run the trials not done yet")
    ap.add_argument("--dry-run", action="store_true", help="list and validate the trials; no training")
    ap.add_argument("--max-trials", type=int, default=None, help="stop after this many trials (resume later)")
    ap.add_argument("--report", type=Path, default=None, help="a sweep folder: print its leaderboard")
    ap.add_argument("--rescore", type=Path, default=None, help="a sweep folder: per-example dev scores for its older trials")
    a = ap.parse_args(argv)
    if a.report:
        print(_board(a.report))
        return 0
    if a.rescore:
        return rescore(a.rescore)
    sweep_file = a.sweep or (a.resume / "sweep.yaml" if a.resume else None)
    if sweep_file is None:
        ap.error("--sweep or --resume is required")
    if a.resume and not a.sweep:
        spec = yaml.safe_load(sweep_file.read_text(encoding="utf-8"))
        spec["base"] = spec.pop("base_resolved", spec["base"])
        sweep_file = a.resume / "sweep.resolved.yaml"
        sweep_file.write_text(yaml.safe_dump(spec, sort_keys=False), encoding="utf-8")
    run_sweep(sweep_file, resume=a.resume, dry_run=a.dry_run, max_trials=a.max_trials)
    return 0


__all__ = ["apply_overrides", "leaderboard", "pick", "rescore", "run_sweep", "summarise_run", "trials"]

if __name__ == "__main__":
    sys.exit(main())
