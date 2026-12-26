@echo off
cd /d "%~dp0"
where py >nul 2>&1
if %errorlevel% equ 0 (
  py -3 "%~dp0start_offline.py"
  if not errorlevel 1 exit /b
)
where python >nul 2>&1
if %errorlevel% equ 0 (
  python "%~dp0start_offline.py"
  if not errorlevel 1 exit /b
)
start "" "%~dp0index.html"
