[CmdletBinding()]
param([ValidateSet('Install','Pause','Resume')][string]$Action='Install')
$ErrorActionPreference='Stop'
$name='Snowstrike Player Backup'
$description='Snowstrike owner backup. Verifies and refreshes the portable player database from the shared game host every five minutes.'
$root=Join-Path ([Environment]::GetFolderPath('LocalApplicationData')) 'Snowstrike\PlayerData'
$bin=Join-Path $root 'BackupTools'
$existing=Get-ScheduledTask -TaskName $name -TaskPath '\' -ErrorAction SilentlyContinue
if ($existing -and $existing.Description -ne $description) {throw 'This task name is already in use by a different job.'}
$identity=[System.Security.Principal.WindowsIdentity]::GetCurrent()
function Invoke-SnowstrikeRegistration {
  $helper=Join-Path $bin 'Register startup.ps1'
  if(-not (Test-Path -LiteralPath $helper -PathType Leaf)){throw 'Reinstall the startup tools first.'}
  $power=Join-Path $env:SystemRoot 'System32\WindowsPowerShell\v1.0\powershell.exe'
  $arguments='-NoProfile -NonInteractive -File "'+$helper+'" -OwnerSid '+$identity.User.Value+' -Action '+$Action
  Write-Output 'Windows may request one-time approval to manage the startup task.'
  $p=Start-Process -FilePath $power -ArgumentList $arguments -Verb RunAs -WindowStyle Hidden -WorkingDirectory $bin -Wait -PassThru -ErrorAction Stop
  $failures=@{
    11='Run setup from the same owner account that holds the signing key.'
    12='Windows needs administrator approval to register a startup trigger.'
    13='The task name belongs to another job.'
    14='The task was not found.'
    15='Check the installed Node.js and backup tool locations.'
    16='Another backup is in progress. Retry when it finishes.'
    21='Windows could not create the limited background verification task.'
    22='The background verification could not reach or verify the game database. Check the Internet connection and Backup status.'
    23='Windows could not register the final startup task.'
    24='The final task failed its live backup test. Check the restored task using Verify startup.'
  }
  if($p.ExitCode -ne 0){
    if($failures.ContainsKey($p.ExitCode)){throw $failures[$p.ExitCode]}
    throw "Windows could not apply the task change. Exit code $($p.ExitCode)."
  }
}
if ($Action -in @('Pause','Resume')) {
  if(-not $existing){throw 'Install automatic backups first.'}
  try{
    if($Action -eq 'Pause'){
      Disable-ScheduledTask -InputObject $existing -ErrorAction Stop | Out-Null
    }else{
      Enable-ScheduledTask -InputObject $existing -ErrorAction Stop | Out-Null
      Start-ScheduledTask -TaskName $name -TaskPath '\' -ErrorAction Stop
    }
  }catch{Invoke-SnowstrikeRegistration}
  if($Action -eq 'Pause'){Write-Output 'Backups paused. Let any active check finish before taking the final manual snapshot.'}
  else {Write-Output 'Backups enabled. Requested a check now.'}
  return
}
if($existing -and $existing.State -eq 'Running'){throw 'A check is running. Try installation again after it finishes.'}
if(-not (Test-Path -LiteralPath (Join-Path $root 'owner.pk8') -PathType Leaf)){throw 'This PC does not have the Snowstrike owner key.'}
$node=Join-Path $env:ProgramFiles 'nodejs\node.exe'
if(-not (Test-Path -LiteralPath $node -PathType Leaf) -or [int](& $node -p 'parseInt(process.versions.node)') -lt 24){throw 'Install Node.js 24 or newer in Program Files.'}
New-Item -ItemType Directory -Path $bin -Force | Out-Null
$files=@('maintenance.mjs','sqlite.mjs','0000_matches.sql','0001_players.sql','0002_limits.sql','status.mjs','Backup status.cmd','Refresh player database.cmd','Register startup.ps1','Verify startup.cmd','Verify startup.ps1','copy.mjs')
foreach($file in $files){
  $origin=Join-Path $PSScriptRoot $file
  $target=Join-Path $bin $file
  if($target -ne $origin){
    Copy-Item -LiteralPath $origin -Destination $target -Force
    if((Get-FileHash -LiteralPath $origin).Hash -ne (Get-FileHash -LiteralPath $target).Hash){throw "Copy failed for $file"}
  }
}
Invoke-SnowstrikeRegistration
Write-Output 'Verified the Windows startup task with a fresh background check.'
& (Join-Path $bin 'Verify startup.ps1')
exit $LASTEXITCODE
