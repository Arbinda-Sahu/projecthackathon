@echo off
echo 🤖 Intelligent Access Management System - Local Setup
echo ============================================================

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo 📝 Creating .env file...
    copy env.example .env >nul
    echo ✅ .env file created
) else (
    echo ✅ .env file already exists
)

REM Install requirements
echo 📦 Installing requirements...
python -m pip install -r requirements_simple.txt
if errorlevel 1 (
    echo ❌ Failed to install requirements
    pause
    exit /b 1
)

REM Start the application
echo 🚀 Starting Intelligent Access Management System...
echo 📖 API Documentation will be available at: http://localhost:8000/docs
echo 🏥 Health check will be available at: http://localhost:8000/health
echo 🔗 Root endpoint: http://localhost:8000/
echo.
echo ============================================================
echo.

python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause 