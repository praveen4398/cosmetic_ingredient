@echo off
echo ========================================
echo  Ingredient Inspector - Starting Server
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

echo Python found!
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created!
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Checking dependencies...
pip install -r requirements.txt --quiet
echo.

REM Check if harmful_ingredients.xlsx exists
if not exist "harmful_ingredients.xlsx" (
    echo WARNING: harmful_ingredients.xlsx not found!
    echo Please ensure the file exists in the current directory.
    pause
    exit /b 1
)

REM Create uploads directory if it doesn't exist
if not exist "uploads" (
    mkdir uploads
    echo Created uploads directory
)

echo.
echo ========================================
echo  Starting Flask Application...
echo ========================================
echo.
echo Access the application at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

REM Run the Flask application
python app.py

pause
