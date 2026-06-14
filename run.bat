@echo off
REM Student Performance Prediction System - Windows Startup Script

echo.
echo ========================================================================
echo   STUDENT PERFORMANCE PREDICTION SYSTEM
echo   Initializing and starting the application...
echo ========================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Step 1: Installing dependencies...
echo.
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo.
    pause
    exit /b 1
)

echo.
echo Step 2: Starting Student Performance Prediction System...
echo.

python main.py

pause
