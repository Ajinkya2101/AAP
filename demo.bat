@echo off
REM  AAP Module - the demo stack: the application on the client replica (ebs_kk / aap_kk) with
REM  adapter B (Oracle fields) served by vLLM and applied (DECIDE_MODE in .env.kk).
REM
REM    demo.bat start     replica + adapters (docker-compose.kk.yml, docker-compose.lora.yml)
REM    demo.bat status    which databases, adapter mode and models the running stack uses
REM    demo.bat stop      adapters off: the replica with the default vLLM (start_container.bat --no-build)
REM
REM  Needs: .env.kk (from .env.kk.example), the replica loaded (python -m aap.clientdata.replica),
REM  both adapter slots filled (training\adapters\read, training\adapters\decide). Script: docs/DEMO.md.
setlocal EnableDelayedExpansion
cd /d "%~dp0"

set "FILES=-f docker-compose.yml -f docker-compose.lora.yml -f docker-compose.kk.yml"
if not defined VLLM_HOST_PORT set "VLLM_HOST_PORT=8100"

if /i "%~1"=="start"  goto :start
if /i "%~1"=="status" goto :status
if /i "%~1"=="stop"   goto :stop
findstr /b /c:"REM    demo.bat" "%~f0"
exit /b 1

:start
if not exist ".env.kk" (echo [ERROR] .env.kk not found: copy .env.kk.example & exit /b 1)
for %%s in (read decide) do (
    if not exist "training\adapters\%%s\adapter_model.safetensors" (
        echo [ERROR] training\adapters\%%s is empty: python -m aap_train.package --run ^<run^> --slot %%s
        exit /b 1
    )
)
set "LLM_BACKEND=vllm"
if not defined VLLM_MAX_LORA_RANK set "VLLM_MAX_LORA_RANK=32"
echo [INFO] Starting the demo stack: client replica, adapters, LLM_BACKEND=vllm, max LoRA rank !VLLM_MAX_LORA_RANK!
docker compose %FILES% --profile gpu up -d --remove-orphans
if errorlevel 1 (echo [ERROR] docker compose up failed & exit /b 1)
echo [INFO] Waiting for vLLM to load the base model and the adapters (2-4 min)...
powershell -NoProfile -Command "$u='http://127.0.0.1:%VLLM_HOST_PORT%/v1/models'; for($i=0;$i -lt 60;$i++){ try { if((Invoke-RestMethod $u -TimeoutSec 5).data.id -contains 'qwen2.5-vl-7b-kk-decide'){ exit 0 } } catch {}; Start-Sleep 5 }; exit 1"
if errorlevel 1 (echo [WARN] vLLM is not ready yet: demo.bat status, or docker logs aap-vllm-1) else (echo [INFO] vLLM ready)
goto :status

:status
echo.
for /f "tokens=*" %%v in ('docker exec aap-api-1 printenv AAP_DSN 2^>nul') do set "DSN=%%v"
if not defined DSN (echo [ERROR] the api container is not running & exit /b 1)
echo !DSN! | findstr /c:"/aap_kk" >nul && (echo   Data      client replica ^(aap_kk / ebs_kk^)) || (echo   Data      NOT the client replica: !DSN:*@=!)
for /f "tokens=*" %%v in ('docker exec aap-api-1 printenv DECIDE_MODE 2^>nul') do echo   Adapter B DECIDE_MODE=%%v
for /f "tokens=*" %%v in ('docker exec aap-api-1 printenv LLM_BACKEND 2^>nul') do echo   LLM       %%v
powershell -NoProfile -Command "try { '  Models    ' + ((Invoke-RestMethod 'http://127.0.0.1:%VLLM_HOST_PORT%/v1/models' -TimeoutSec 5).data.id -join ', ') } catch { '  Models    vLLM not answering yet' }"
echo   UI        http://localhost:8080
exit /b 0

:stop
echo [INFO] Adapters off: the replica with the default vLLM...
call start_container.bat --no-build
exit /b %ERRORLEVEL%
