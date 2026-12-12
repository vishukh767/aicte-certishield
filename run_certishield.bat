@echo off
title AICTE CertiShield - Production Scrutiny Engine
cd /d "%~dp0"
echo =====================================================================
echo           AICTE CertiShield: Statutory Scrutiny Engine
echo      AI-Powered Document Authentication & APH 2024-25 Validation
echo =====================================================================
echo.
echo [1/2] Verifying sample test assets...
if not exist "samples\sample1_fire_noc_forged.png" (
    echo Generating benchmark synthetic test certificates...
    python backend\generate_samples.py
)

echo [2/2] Starting CertiShield FastAPI Server on http://127.0.0.1:8000 ...
echo Press Ctrl+C to terminate server.
echo.

python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
pause
