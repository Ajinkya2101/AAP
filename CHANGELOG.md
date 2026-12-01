# Changelog

Versions follow [semantic versioning](https://semver.org). The version is in `pyproject.toml` and
`src/aap/__init__.py` (shown by the API health check); each release is a git tag `v<version>`.
The training project (`training/`) has its own version (0.1.0).

## Unreleased

### Added
- HPO: Bayesian search (Gaussian process) started from the trials of earlier sweeps, settings picked from
  finished sweeps, paired differences and exact-match rate in the leaderboard, `train.bat rescore`.
- A sweep continues an interrupted trial from its last complete checkpoint.

### Changed
- `b-refine.yaml` (4 random trials) is replaced by `b-bayes.yaml` and `b-promote.yaml`; `b-data.yaml` takes its
  settings from `b-promote`. The training image needs a rebuild (optuna, scipy).

### Fixed
- A NaN dev score at the first checkpoint no longer keeps every later checkpoint from being the best one.
- `best/` and the sweep log can no longer be left half-written by a power cut.

## 0.2.0 - 2026-11-30

### Added
- Client-data intake, replica databases, account layout by segment, Oracle-ready JSON and its schema.
- Payables lookups and rule V-LOV; shadow comparison, GL metrics and the per-supplier report.
- Adapter B (Oracle fields): context pack, schema, request, pipeline node, evaluation systems s0 / s1 / s2,
  dataset builder with synthetic copies and a real-only control, offline score, learning curve.
- Invoice files for keyed and synthetic invoices in each supplier's layout.
- Training pipeline: QLoRA training, dev-loss checkpoint choice, packaging, vLLM LoRA serving.
- Training container (compose service `train`, `train.bat`), HPO sweeps, length probe.
- Determinism check for the extraction under concurrent load.
- Demo video source (`marketing/demo-video`).

## 0.1.0 - 2026-10-19

- First version: invoice pipeline, agent layer, mock Oracle EBS, review screens.
