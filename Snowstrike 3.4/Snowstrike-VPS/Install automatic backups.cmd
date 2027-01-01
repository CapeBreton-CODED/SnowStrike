@echo off
setlocal
powershell.exe -NoProfile -NonInteractive -File "%~dp0Manage backups.ps1" -Action Install
set "result=%errorlevel%"
if not "%result%"=="0" echo The operation did not complete. Check Backup status.
pause
exit /b %result%
