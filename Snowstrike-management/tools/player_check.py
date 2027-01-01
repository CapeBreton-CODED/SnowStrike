"""Inspect only the owner's local recovery replica. No network, writes, sign-in or row output."""
import datetime as dt
import hashlib
import json
import os
import sqlite3
import subprocess
from pathlib import Path

def file_digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()

def inspect_replica(folder):
    db=folder/'Snowstrike.sqlite'
    if not db.is_file():return {'ok':False,'issue':'Recovery copy unavailable on this PC'}
    if db.is_symlink() or folder.is_symlink() or folder.is_junction():raise ValueError('Unexpected player path redirection')
    def idle():
        return not any(Path(str(db)+n).exists() for n in ('-wal','-shm','-journal'))
    if not idle():return {'ok':False,'issue':'Active SQLite sidecars detected. Retry when idle.'}
    status=json.loads((folder/'backup-status.json').read_text(encoding='utf-8-sig'))
    before=file_digest(db)
    # The existing backup program swaps a closed database atomically. Read immutable
    # pages only while idle, compare file digests on both sides of the inspection.
    con=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True,timeout=1)
    try:
        con.execute('PRAGMA query_only=ON')
        con.execute('PRAGMA trusted_schema=OFF')
        required={'players','player_sessions','player_moves','online_results','matches','request_limits'}
        schema={r[0] for r in con.execute("SELECT name FROM sqlite_schema WHERE type='table'")}
        if not required<=schema:return {'ok':False,'issue':'Unexpected recovery schema'}
        safety={'integrity':con.execute('PRAGMA integrity_check').fetchall()==[('ok',)],
             'references':con.execute('PRAGMA foreign_key_check').fetchone() is None,
             'progress':con.execute('SELECT 1 FROM players WHERE NOT json_valid(progress) OR rev!=(SELECT count(*) FROM player_moves WHERE player_id=players.id) LIMIT 1').fetchone() is None,
             'transient_tables_empty':all(con.execute('SELECT 1 FROM '+t+' LIMIT 1').fetchone() is None for t in ('player_sessions','matches','request_limits')),
             'copy_matches_backup_receipt':before==status.get('sha256')}
    finally:con.close()
    safety['unchanged_during_check']=idle() and file_digest(db)==before
    last=dt.datetime.fromisoformat(status['lastSuccess'])
    age=(dt.datetime.now(dt.timezone.utc)-last).total_seconds()
    safety['recent_success']=0<=age<=720 and status.get('state')!='failed' and not status.get('lastError')
    return dict(ok=all(safety.values()),checks=safety,verified_at=last.isoformat(),mode='local read-only')

def schedule():
    script=r"""
$ErrorActionPreference='Stop'
$t=Get-ScheduledTask -TaskName 'Snowstrike Player Backup'
[ordered]@{
 enabled=[bool]$t.Settings.Enabled
 boot=[bool]($t.Triggers|Where-Object {$_.CimClass.CimClassName -eq 'MSFT_TaskBootTrigger' -and $_.Enabled})
 interval=[bool]($t.Triggers|Where-Object {$_.Repetition.Interval -eq 'PT5M' -and $_.Enabled})
 unattended=($t.Principal.LogonType -in @('S4U','Password','ServiceAccount'))
 last_ok=(($t|Get-ScheduledTaskInfo).LastTaskResult -in @(0,267009))
} | ConvertTo-Json -Compress
"""
    result=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],
        capture_output=True,text=True,timeout=35)
    if result.returncode:return {'ok':False,'issue':'Windows task status unavailable'}
    values=json.loads(result.stdout)
    return {'ok':all(values.values()),**values}

def run():
    path=Path(os.environ['LOCALAPPDATA'])/'Snowstrike'/'PlayerData'
    copy=inspect_replica(path)
    task=schedule()
    return {'ok':copy['ok'] and task['ok'],'recovery':copy,'task':task,'hosted_database':'No connection opened'}
