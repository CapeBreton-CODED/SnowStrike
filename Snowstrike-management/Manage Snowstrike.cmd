@echo off
setlocal
pushd "%~dp0" || exit /b 2
python -B tools\manage.py %*
set "result=%errorlevel%"
popd
if "%~1"=="" pause
exit /b %result%
