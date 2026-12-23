@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo GhostScreen needs 64-bit Python 3.11, 3.12 or 3.13.
    py -3.12 -m venv .venv 2>nul || py -3.13 -m venv .venv 2>nul || py -3.11 -m venv .venv 2>nul || python -m venv .venv
    if errorlevel 1 goto setup_error
)
".venv\Scripts\python.exe" -c "import sys,struct; sys.exit(not ((3, 11) <= sys.version_info[:2] <= (3, 13) and struct.calcsize('P') == 8))"
if errorlevel 1 goto setup_error
if not exist ".venv\installed-requirements.txt" goto install
fc /b requirements.txt ".venv\installed-requirements.txt" >nul
if not errorlevel 1 goto run
:install
echo Installing dependencies from PyPI. The first launch needs internet.
".venv\Scripts\python.exe" -m pip install --disable-pip-version-check --only-binary=:all: -r requirements.txt
if errorlevel 1 goto setup_error
copy /Y requirements.txt ".venv\installed-requirements.txt" >nul
if errorlevel 1 goto setup_error
:run
if /i "%~1"=="--check" goto check
if /i "%~1"=="--samples" goto samples
".venv\Scripts\python.exe" -B ghostscreen.py
if errorlevel 1 goto setup_error
exit /b 0
:samples
".venv\Scripts\python.exe" -B samples.py
exit /b %errorlevel%
:check
set "QT_QPA_PLATFORM=offscreen"
".venv\Scripts\python.exe" -B -m unittest -v
exit /b %errorlevel%
:setup_error
echo Use 64-bit Python 3.11, 3.12 or 3.13. See the README for setup help.
if /i "%~1"=="--check" exit /b 1
if /i "%~1"=="--samples" exit /b 1
pause
exit /b 1
