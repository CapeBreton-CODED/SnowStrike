@echo off
setlocal
title Snowstrike - Friends Host
cd /d "%~dp0"
node SnowstrikeHost.cjs --share --open
if errorlevel 1 pause
endlocal
