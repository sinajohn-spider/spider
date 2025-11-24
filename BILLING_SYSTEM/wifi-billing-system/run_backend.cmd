@echo off
REM ------------------------------
REM WiFi Billing System Backend Launcher
REM ------------------------------

REM 1️⃣ Kill any old Uvicorn/Python processes (prevents locked DB or port issues)
taskkill /F /IM python.exe /T 2>NUL
taskkill /F /IM uvicorn.exe /T 2>NUL

REM 2️⃣ Determine the script folder (so it works from anywhere)
SET SCRIPT_DIR=%~dp0
cd /d %SCRIPT_DIR%

REM 3️⃣ Activate the venv
call "C:\Users\moses\Desktop\BILLING_SYSTEM\.venv\Scripts\activate.bat"

REM 4️⃣ Start FastAPI backend with Uvicorn
python -m uvicorn backend.main:app --reload

REM 5️⃣ Keep window open after Ctrl+C
pause
