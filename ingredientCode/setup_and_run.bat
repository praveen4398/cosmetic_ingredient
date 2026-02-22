@echo off
echo ========================================
echo  Setting up Virtual Environment
echo ========================================
echo.

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo Installing requirements...
pip install --force-reinstall --no-cache-dir -r requirements.txt

echo.
echo ========================================
echo  Starting Application
echo ========================================
echo.
echo Access at: http://localhost:5000
echo Press Ctrl+C to stop
echo.

REM Run the application
python app.py

pause
