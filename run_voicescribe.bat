@echo off
title VoiceScribe Launcher
echo.
echo ==========================================
echo   VoiceScribe - Voice-to-Text Book Writer
echo ==========================================
echo.

cd /d "%~dp0"

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

echo Checking VoiceScribe installation...
if not exist "main.py" (
    echo ERROR: main.py not found
    echo Please ensure you are in the VoiceScribe directory
    pause
    exit /b 1
)

echo Starting VoiceScribe...
echo.
python main.py

if errorlevel 1 (
    echo.
    echo VoiceScribe exited with an error
    pause
)

echo.
echo VoiceScribe has been closed
pause
