@echo off
set "PROJECT_ROOT=%~dp0.."
cd /d "%PROJECT_ROOT%"
if not exist ".venv\Scripts\python.exe" (
    echo Virtual environment not found. Follow the setup steps in README.md first.
    pause
    exit /b 1
)
".venv\Scripts\python.exe" run.py
pause
