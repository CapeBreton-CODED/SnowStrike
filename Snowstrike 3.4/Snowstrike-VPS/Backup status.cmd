@echo off
setlocal
node "%~dp0status.mjs"
set "statusCode=%errorlevel%"
powershell.exe -NoProfile -NonInteractive -Command "try { $ErrorActionPreference='Stop'; $t=Get-ScheduledTask -TaskName 'Snowstrike Player Backup' -TaskPath '\'; $info=$t | Get-ScheduledTaskInfo; Write-Output ('Windows task         '+$t.State); if ($t.State -ne 'Disabled' -and $info.NextRunTime -gt (Get-Date)) { Write-Output ('Next run             '+$info.NextRunTime.ToString('g')) } } catch { Write-Output 'Windows task         Status unavailable' }"
echo.
pause
exit /b %statusCode%
