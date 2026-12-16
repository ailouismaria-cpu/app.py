@echo off
title Student Academic Success Predictor
echo ========================================================
echo   Starting Student Academic Success Predictor...
echo ========================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not added to PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b
)

:: Check if Streamlit is installed; if not, install from requirements.txt
python -c "import streamlit" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing required packages for the first time. Please wait...
    pip install -r requirements.txt
    echo.
)

:: Launch the Streamlit app
echo Opening the app in your web browser...
python -m streamlit run academic_success_app.py

pause
