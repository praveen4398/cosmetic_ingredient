@echo off
echo ========================================
echo  Starting Ingredient Inspector
echo ========================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo ERROR: Virtual environment not found!
    echo Please run clean_setup.bat first to create the environment.
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Verify we're using venv Python
echo Using Python from:
where python
echo.

echo ========================================
echo  Starting Flask Application
echo ========================================
echo.
echo Access at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

REM Run the application
python app.py

pause
