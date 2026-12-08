# Training runbook: adapter B

Commands to train, test, evaluate and monitor adapter B. Run them in PowerShell from the repository root.
Replace `<time>` with the run folder's timestamp. Background and settings: [training/README.md](../training/README.md).

## Before you start

- **J-1:** steps 3-5 train on client records; approved (confirmed 2026-12-01).
- **Power:** AC power, nothing else on the GPU.
- **vLLM:** `train.bat` stops it for GPU jobs and starts it again. After Ctrl+C, start it yourself:
  `docker compose --profile gpu start vllm`
- **LoRA rank above 16:** package and serve need the override shown in steps 5 and 6.

Paste once per PowerShell window. It waits until vLLM serves a model; an evaluation started earlier fails with
"Connection error":

```powershell
function Wait-Vllm($name, $minutes = 15) {
    $end = (Get-Date).AddMinutes($minutes)
    while ((Get-Date) -lt $end) {
        try { if ((Invoke-RestMethod http://127.0.0.1:8100/v1/models -TimeoutSec 5).data.id -contains $name) { "$name is ready"; return } } catch {}
        Start-Sleep 5
    }
    throw "vLLM did not serve $name in $minutes min (docker logs aap-vllm-1)"
}
```

## 1. Preflight

```powershell
powercfg /overlaysetactive ded574b5-45a0-4f42-8737-46345c09c238   # Best performance
(Get-CimInstance Win32_Battery).BatteryStatus                     # must be 2 (AC)
.\train.bat check
.\train.bat test
.\train.bat smoke
.\train.bat dry configs/b-qlora.yaml
```

`.\train.bat build` is only needed once, and after a change to `training/pyproject.toml` or `training/uv.lock`.

## 2. GPU probe and baselines

```powershell
.\train.bat run configs/probe-b-qlora.yaml                        # about 9 min, made-up data

$DS = "test-data-kk\decide-b-2026-11-23"
$env:VLLM_BASE_URL = "http://127.0.0.1:8100/v1"
$env:LLM_BACKEND = "stub"
uv run python -m aap.decide.evaluate --dataset $DS --split dev    # floor

Wait-Vllm qwen2.5-vl-7b                                           # vLLM needs minutes to load after a GPU job
$env:LLM_BACKEND = "vllm"
uv run python -m aap.decide.evaluate --dataset $DS --split dev --model qwen2.5-vl-7b   # S1, untrained
```

## 3. HPO (optional, about 3 nights)

```powershell
.\train.bat sweep configs/sweeps/b-screen.yaml                    # about 4.5 h (done 2026-11-30: 7 of 9 trials)
.\train.bat sweep configs/sweeps/b-bayes.yaml                     # about 4 h: Bayesian search from the screen
.\train.bat report runs/sweeps/b-bayes-<time>
.\train.bat sweep configs/sweeps/b-promote.yaml                   # about 6 h: the best 2 on the full set
.\train.bat sweep configs/sweeps/b-data.yaml                      # about 4 h: seeds and the real-only control
```

Nothing is copied between the stages: each takes its settings from the finished ones (newest folder of that
name). Add `--dry-run` to a sweep to see its trials (bayes: the next proposal) without training.

Interrupted (power cut, crash): `.\train.bat resume-sweep runs/sweeps/<sweep>-<time>`. The interrupted trial goes
on from its last complete checkpoint.

## 4. Train

Skip this if `b-promote` and `b-data` ran: they train the same two datasets.

```powershell
.\train.bat run configs/b-qlora.yaml                              # about 4.5 h
.\train.bat run configs/b-qlora.yaml --set data.dataset=../test-data-kk/decide-b-2026-11-23-real --set name=b-qlora-real   # control, about 50 min
.\train.bat resume runs/b-qlora-<time>                            # only if interrupted
```

Learning curve: add `--set data.limit_train=500 --set name=b-curve-25`, then 1000 and 2000. Do not use
`aap.decide.curve` on this machine: it trains on the host, where Windows has blocked torch.

## 5. Dev score and package

```powershell
$RUN = "runs/b-qlora-<time>"                                      # or the trial's folder under runs/sweeps/
.\train.bat eval $RUN --checkpoint base
.\train.bat eval $RUN --checkpoint best
.\train.bat package $RUN --slot decide                            # rank 32: add --max-lora-rank 32
```

## 6. Serve and evaluate

```powershell
# rank 32 only: $env:VLLM_MAX_LORA_RANK = "32"
docker compose -f docker-compose.yml -f docker-compose.lora.yml --profile gpu up -d --no-deps vllm
Wait-Vllm qwen2.5-vl-7b-kk-decide

$DS = "test-data-kk\decide-b-2026-11-23"
$env:LLM_BACKEND = "vllm"; $env:VLLM_BASE_URL = "http://127.0.0.1:8100/v1"
uv run python -m aap.decide.evaluate --dataset $DS --split dev --model qwen2.5-vl-7b-kk-decide --json runs\s2-dev.json

# TEST: once, for the chosen adapter only
uv run python -m aap.decide.evaluate --dataset $DS --split test --model qwen2.5-vl-7b-kk-decide --json runs\s2-test.json
```

The adapter must beat S1 (step 2) and the floor. Dev has 52 invoices: small differences are noise.

| Split | Invoices exact | Lines |
|---|---|---|
| dev | 59.6 % | 66.7 % |
| test | 62.4 % | 74.7 % |

## 7. Full-pipeline regression (client test split)

The synthetic invoices (made-up suppliers) were archived on 2026-12-08; the regression runs on the client
replica with the test split of the client gold set (never trained on). `start_container.bat` serves the
adapters when both slots hold one.

```powershell
.\start_container.bat --no-build
docker compose cp test-data-kk/invoices-b-2026-11-23 worker:/app/test-data-kk/invoices-b-2026-11-23
docker compose exec worker python -m aap.eval --dir test-data-kk/invoices-b-2026-11-23 --split test --name regression-s0 --system s0
docker compose exec worker python -m aap.eval --dir test-data-kk/invoices-b-2026-11-23 --split test --name regression-s2 --system s2
```

Report the 17 real files apart from the rendered ones.

**Rollback to the base model:** `DECIDE_MODE=off` in .env, then `docker compose --profile gpu up -d --no-deps vllm`
(the base file alone serves no adapters).

## Monitoring

Each in its own window.

```powershell
# A. Loss, learning rate, dev score, peak GPU memory (start after the first step; rerun for each sweep trial)
$f = Get-ChildItem training\runs -Recurse -Filter metrics.jsonl | Sort-Object LastWriteTime | Select-Object -Last 1
$f.FullName
Get-Content $f.FullName -Wait -Tail 20 | ForEach-Object { $m=$_|ConvertFrom-Json; '{0,-9} step {1,-5} epoch {2,-6:n2} loss {3,-8:n4} lr {4} gpu {5} GB' -f $m.event,$m.step,$m.epoch,$m.loss,$m.learning_rate,$m.peak_gpu_gb }

# B. GPU every 5 s, also saved to a file
nvidia-smi --query-gpu=timestamp,utilization.gpu,memory.used,temperature.gpu,power.draw,pstate,clocks.sm --format=csv -l 5 | Tee-Object runs\gpu.csv

# C. Live training log (disappears with the container)
docker logs -f (docker ps -q --filter "name=train-run" | Select-Object -First 1)

# D. Container CPU and RAM
docker stats

# E. Evaluation history
Get-Content runs\eval-runs.jsonl -Tail 5 | ConvertFrom-Json | Select-Object at,split,backend,model,exact,line_accuracy,failed | Format-Table

# F. Best checkpoint so far / sweep ranking
Get-Content training\runs\b-qlora-<time>\best.json
Get-Content training\runs\sweeps\b-bayes-<time>\leaderboard.md -Wait
```

| Sign | Meaning | Do |
|---|---|---|
| Dev loss rises while training loss falls | Overfitting | Nothing: `best/` keeps the best checkpoint |
| `gpu` near 24 GB (normal: about 21) | Spills into system RAM, half speed | Free the GPU; keep batch size 1 |
| pstate above P0 or low power under load | Throttling | Check AC power and the power mode |
| "Connection error" / "Server disconnected" in an evaluation | vLLM is still loading | `Wait-Vllm`, then run it again |
| "Application Control policy has blocked this file" | Windows blocked a DLL on the host | Run the command again |
