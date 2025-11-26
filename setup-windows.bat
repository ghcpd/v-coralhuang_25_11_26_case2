@echo off
REM ============================================================================
REM Windows Setup Script for Modernized Python Dependency Stack
REM Supports Python 3.11+
REM ============================================================================

setlocal enabledelayedexpansion

echo.
echo ============================================================================
echo PYTHON DEPENDENCY MODERNIZATION - WINDOWS SETUP
echo ============================================================================
echo.

REM Check for Python installation
echo Checking for Python 3.11+...
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found in PATH
    echo Please install Python 3.11 or later from https://www.python.org/
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo [OK] Found Python %PYTHON_VERSION%

REM Verify Python 3.11+
for /f "tokens=1,2 delims=." %%a in ("%PYTHON_VERSION%") do (
    set MAJOR=%%a
    set MINOR=%%b
)

if %MAJOR% lss 3 (
    echo [ERROR] Python 3.11 or later required, found %PYTHON_VERSION%
    exit /b 1
)

if %MAJOR% equ 3 if %MINOR% lss 11 (
    echo [ERROR] Python 3.11 or later required, found %PYTHON_VERSION%
    exit /b 1
)

echo [OK] Python version is compatible
echo.

REM Create virtual environment
echo Creating virtual environment...
if exist venv (
    echo [WARNING] Virtual environment already exists
    echo Removing old environment...
    rmdir /s /q venv
)

python -m venv venv
if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment
    exit /b 1
)
echo [OK] Virtual environment created
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    exit /b 1
)
echo [OK] Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip, setuptools, and wheel...
python -m pip install --upgrade pip setuptools wheel >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Some upgrades may have failed, continuing anyway...
)
echo [OK] Package tools upgraded
echo.

REM Install dependencies
echo Installing modernized dependencies...
echo.

if exist requirements-upgraded.txt (
    pip install -r requirements-upgraded.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies from requirements-upgraded.txt
        exit /b 1
    )
) else (
    echo [ERROR] requirements-upgraded.txt not found
    exit /b 1
)

echo.
echo [OK] All dependencies installed successfully
echo.

REM Display installed packages
echo ============================================================================
echo INSTALLED PACKAGES
echo ============================================================================
pip list
echo.

REM Run tests
echo ============================================================================
echo RUNNING REGRESSION TESTS
echo ============================================================================
echo.

if exist test_modernized_dependencies.py (
    python test_modernized_dependencies.py
    if errorlevel 1 (
        echo [WARNING] Some tests failed. See output above for details.
    ) else (
        echo [OK] All regression tests passed!
    )
) else (
    echo [WARNING] test_modernized_dependencies.py not found, skipping tests
)

echo.
echo ============================================================================
echo SETUP COMPLETE
echo ============================================================================
echo.
echo To activate the environment in future sessions, run:
echo   venv\Scripts\activate.bat
echo.
echo To run tests:
echo   python test_modernized_dependencies.py
echo.

endlocal
