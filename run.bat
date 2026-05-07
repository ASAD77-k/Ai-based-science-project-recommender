@echo off
title ScienceLab Presentation Server
echo ==============================================
echo ScienceLab AI Project - Presentation Mode
echo ==============================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH. Please install Python to continue.
    pause
    exit /b
)

:: Install dependencies
echo [1/2] Checking requirements...
pip install -r requirements.txt -q

:: Run the server
echo [2/2] Starting local web server...
python app.py

pause
