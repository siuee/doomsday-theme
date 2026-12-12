@echo off
title Doomsday Theme setup
cd /d "%~dp0"
where python >nul 2>nul
if %errorlevel%==0 (
  python doomsday_setup.py %*
) else (
  where py >nul 2>nul
  if %errorlevel%==0 (
    py -3 doomsday_setup.py %*
  ) else (
    echo Python is not installed. Install it from https://www.python.org/downloads/ ^(tick "Add python.exe to PATH"^) and run this again.
  )
)
echo.
pause
