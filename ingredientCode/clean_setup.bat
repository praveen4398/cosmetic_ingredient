@echo off
echo ========================================
echo  Clean Setup - Ingredient Inspector
echo ========================================
echo.

REM Remove old virtual environment
if exist "venv" (
    echo Removing old virtual environment...
    rmdir /s /q venv
    echo.
)

REM Create fresh virtual environment with no system packages
echo Creating fresh virtual environment...
python -m venv venv --clear
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Verify we're using venv Python
echo Verifying Python location...
where python
echo.

REM Upgrade pip in venv
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install requirements in isolated environment
echo Installing requirements (this may take 5-10 minutes)...
pip install --no-cache-dir --force-reinstall -r requirements.txt
echo.

echo ========================================
echo  Installation Complete!
echo ========================================
echo.
echo Starting application...
echo Access at: http://localhost:5000
echo Press Ctrl+C to stop
echo.

REM Run the application
python app.py

pause
