"""Bayesian optimisation for aap_train.sweep (strategy: bayes): the next trial to run, from the trials so far.

The surrogate is Optuna's Gaussian process (GPSampler): made for few, expensive, noisy trials over a few
numeric settings, which is what an HPO of one 7B adapter on one GPU is. It minimises log(dev loss), so that
one diverged trial does not flatten the differences between the good ones.

Nothing is stored here: the study is rebuilt from the observations (trials.jsonl and the warm-start sweeps)
for every proposal, and the proposal's seed comes from the trial number. A resumed sweep therefore proposes
the trial it would have proposed.

Dimensions (sweep file, `space`):
    {loguniform: [lo, hi]}, {uniform: [lo, hi]}, {int: [lo, hi]}
    a list of numbers or of dicts of linked keys: ORDERED values (write them small to large); the process
        sees the position, so rank 8, 16, 32 are three equal steps
    a list of anything else: categories
"""

from __future__ import annotations

import math
from typing import Any

DISTRIBUTIONS = ("uniform", "loguniform", "int")
STARTUP = 6                 # below this many observations the proposals are random
DUPLICATE = 0.02            # closer than this (share of the range) in every dimension: the same trial


def is_distribution(value: Any) -> bool:
    return isinstance(value, dict) and len(value) == 1 and next(iter(value)) in DISTRIBUTIONS


def round3(x: float) -> float:
    return float(f"{x:.3g}")


class Dimension:
    """One entry of `space`: parameter value (what the process sees) <-> overrides of the run config."""

    def __init__(self, name: str, spec: Any):
        self.name, self.spec = name, spec
        self.kind = next(iter(spec)) if is_distribution(spec) else None
        if self.kind:
            lo, hi = spec[self.kind]
            if not lo < hi or (self.kind == "loguniform" and lo <= 0):
                raise ValueError(f"dimension {name!r}: bad range {spec}")
            self.lo, self.hi = (int(lo), int(hi)) if self.kind == "int" else (float(lo), float(hi))
        elif not isinstance(spec, list) or len(spec) < 2:
            raise ValueError(f"dimension {name!r}: a range or a list of at least two values (one value belongs in `fixed`)")
        else:
            self.ordered = all(isinstance(v, dict) or (isinstance(v, int | float) and not isinstance(v, bool)) for v in spec)
            self.lo, self.hi = 0, len(spec) - 1

    def sets(self) -> list[str]:
        if self.kind is None and isinstance(self.spec[0], dict):
            return list(dict.fromkeys(k for v in self.spec for k in v))
        return [self.name]

    def distribution(self) -> Any:
        from optuna.distributions import CategoricalDistribution, FloatDistribution, IntDistribution

        if self.kind in ("uniform", "loguniform"):
            return FloatDistribution(self.lo, self.hi, log=self.kind == "loguniform")
        if self.kind == "int" or self.ordered:
            return IntDistribution(self.lo, self.hi)
        return CategoricalDistribution(tuple(range(len(self.spec))))

    def overrides(self, param: Any) -> dict[str, Any]:
        if self.kind == "int":
            return {self.name: int(param)}
        if self.kind:
            return {self.name: min(max(round3(param), self.lo), self.hi)}
        value = self.spec[int(param)]
        return dict(value) if isinstance(value, dict) else {self.name: value}

    def param(self, values: dict[str, Any]) -> Any:
        """The parameter of a trial from its config values (dotted key -> value); None when outside the space."""
        if self.kind:
            v = values.get(self.name)
            if not isinstance(v, int | float) or isinstance(v, bool) or not self.lo <= v <= self.hi:
                return None
            return int(v) if self.kind == "int" else float(v)
        for i, option in enumerate(self.spec):
            wanted = option if isinstance(option, dict) else {self.name: option}
            if all(equal(values.get(k), v) for k, v in wanted.items()):
                return i
        return None

    def unit(self, param: Any) -> float:
        """The parameter on 0..1 (log scale for loguniform)."""
        if self.kind == "loguniform":
            return (math.log(param) - math.log(self.lo)) / (math.log(self.hi) - math.log(self.lo))
        return (param - self.lo) / (self.hi - self.lo)


def equal(a: Any, b: Any) -> bool:
    if isinstance(a, int | float) and isinstance(b, int | float):
        return math.isclose(a, b, rel_tol=1e-9)
    return a == b


def dimensions(space: dict[str, Any]) -> list[Dimension]:
    dims = [Dimension(n, s) for n, s in space.items()]
    if not dims:
        raise ValueError("strategy bayes needs a `space`")
    keys = [k for d in dims for k in d.sets()]
    if twice := {k for k in keys if keys.count(k) > 1}:
        raise ValueError(f"set by two dimensions: {sorted(twice)}")
    return dims


def params_of(dims: list[Dimension], values: dict[str, Any]) -> dict[str, Any] | None:
    out = {d.name: d.param(values) for d in dims}
    return None if any(v is None for v in out.values()) else out


def targets(losses: list[float | None]) -> list[float]:
    """log(loss) per observation. A failed trial (None) counts as the worst loss seen, so that the search
    moves away from it instead of proposing it again."""
    ok = [x for x in losses if x is not None and math.isfinite(x) and x > 0]
    worst = max(ok) if ok else 1.0
    return [math.log(x if x is not None and math.isfinite(x) and x > 0 else worst) for x in losses]


def _is_duplicate(dims: list[Dimension], params: dict[str, Any], seen: list[dict[str, Any]]) -> bool:
    return any(all(abs(d.unit(params[d.name]) - d.unit(s[d.name])) < DUPLICATE for d in dims) for s in seen)


def propose(dims: list[Dimension], observed: list[tuple[dict[str, Any], float | None]], *, seed: int,
            startup: int = STARTUP) -> dict[str, Any]:
    """The next trial's parameters; `observed` holds (params, loss), the loss None for a failed trial."""
    import warnings

    import optuna

    optuna.logging.set_verbosity(optuna.logging.WARNING)
    warnings.filterwarnings("ignore", category=optuna.exceptions.ExperimentalWarning)
    dist = {d.name: d.distribution() for d in dims}
    values = targets([loss for _, loss in observed])
    seen = [p for p, _ in observed]
    finished = sum(loss is not None for _, loss in observed)
    params: dict[str, Any] = {}
    for attempt in range(8):                        # a repeat of a trial says little: ask again, at last at random
        s = seed + 1000 * attempt
        if finished < startup or attempt >= 5:
            sampler: Any = optuna.samplers.RandomSampler(seed=s)
        else:
            sampler = optuna.samplers.GPSampler(seed=s, n_startup_trials=0, deterministic_objective=False)
        study = optuna.create_study(direction="minimize", sampler=sampler)
        for (p, _), v in zip(observed, values, strict=True):
            study.add_trial(optuna.trial.create_trial(params=p, distributions=dist, value=v))
        params = dict(study.ask(dist).params)
        if not _is_duplicate(dims, params, seen):
            break
    return params


# ------------------------------------------------------------------ what the trials say (for the leaderboard)
def smoothed(dims: list[Dimension], observed: list[tuple[dict[str, Any], float]]) -> list[tuple[float, float, float]] | None:
    """Per observed trial the loss a Gaussian process expects there, with a 68 % range (loss, low, high):
    a lucky single trial is pulled towards its neighbours. A separate, small process (Matern 5/2, one length
    scale per dimension, maximum a posteriori), not Optuna's internals. None below 5 trials. Informational."""
    import numpy as np
    from scipy.optimize import minimize

    if len(observed) < 5:
        return None
    x = np.array([[d.unit(p[d.name]) for d in dims] for p, _ in observed], dtype=float)
    y = np.array(targets([loss for _, loss in observed]))
    mean, scale = y.mean(), y.std() or 1.0
    z = (y - mean) / scale
    eye = np.eye(len(z))

    def kernel(theta: Any) -> Any:
        r = np.sqrt((((x[:, None, :] - x[None, :, :]) / np.exp(theta[2:])) ** 2).sum(-1) + 1e-12) * math.sqrt(5)
        return np.exp(2 * theta[0]) * (1 + r + r * r / 3) * np.exp(-r)

    def objective(theta: Any) -> float:
        c = np.linalg.cholesky(kernel(theta) + (np.exp(2 * theta[1]) + 1e-6) * eye)
        a = np.linalg.solve(c, z)
        prior = 0.5 * ((theta[0] / 1.0) ** 2 + ((theta[1] - math.log(0.4)) / 0.7) ** 2
                       + (((theta[2:] - math.log(0.6)) / 0.8) ** 2).sum())
        return float(0.5 * a @ a + np.log(np.diag(c)).sum() + prior)

    start = np.array([0.0, math.log(0.4), *([math.log(0.6)] * len(dims))])
    theta = minimize(objective, start, method="L-BFGS-B", bounds=[(-4, 4)] * len(start)).x
    k = kernel(theta)
    solve = np.linalg.solve(k + (np.exp(2 * theta[1]) + 1e-6) * eye, eye)
    mu = k @ solve @ z
    sd = np.sqrt(np.clip(np.diag(k - k @ solve @ k), 0, None))
    return [(math.exp(mean + scale * m), math.exp(mean + scale * (m - s)), math.exp(mean + scale * (m + s)))
            for m, s in zip(mu, sd, strict=True)]
