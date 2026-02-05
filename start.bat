@echo off
REM Windows Startup Script for AI Cyber Defense API

echo ===================================
echo AI Cyber Defense - Threat Detection
echo ===================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo Virtual environment not found. Creating...
    python -m venv venv
    echo [OK] Virtual environment created
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if dependencies are installed
echo Checking dependencies...
python -c "import fastapi" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install fastapi uvicorn scikit-learn numpy pandas pydantic requests
    echo [OK] Dependencies installed
) else (
    echo [OK] Dependencies already installed
)

echo.
echo Starting API server...
echo Access the API at: http://127.0.0.1:8000
echo Interactive docs: http://127.0.0.1:8000/docs
echo.
echo Press CTRL+C to stop the server
echo.

REM Start the server
python main.py
