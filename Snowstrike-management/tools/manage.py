"""Snowstrike local management. Run from any directory with Python 3.12+."""
import argparse
from contextlib import contextmanager
import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
sys.dont_write_bytecode=True
import checkpoints
import inventory
import knowledge
import player_check
import regression

ROOT=Path(__file__).resolve().parent.parent
SKILLS=('bootstrap','context-retrieval','project-audit','asset-management','database-validation',
        'swarm-coordination','regression-testing','release-management','session-handover','project-recovery')
STATES=('pending','active','blocked','deferred','done')
def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
def load(p):
    return p.read_text(encoding='utf-8-sig').strip()
def read(p):
    return json.loads(load(p))
def write(p,text):
    if p.is_symlink() or p.parent.is_symlink() or p.parent.is_junction():raise ValueError('Refusing redirected management output')
    with tempfile.NamedTemporaryFile('w',dir=p.parent,suffix='.tmp',encoding='utf-8',newline='\n',delete=False) as f:
        f.write(text.rstrip()+'\n')
    os.replace(f.name,p)
@contextmanager
def lock(root):
    path=root/'logs/management.lock'
    path.parent.mkdir(exist_ok=True)
    try:handle=path.open('x')
    except FileExistsError:raise ValueError('Another management edit is in progress. Check logs/management.lock.') from None
    try:
        with handle:handle.write(str(os.getpid()))
        yield
    finally:path.unlink(missing_ok=True)

def safe(value,maxlen):
    text=' '.join(value.split())
    if not text or len(text)>maxlen or knowledge.PRIVATE.search(text) or re.search(r'(?i)playerdata[/\\]|\.pk8\b|\.env\b|(?:passcode|login code|signing key)\s*[:=]',text):
        raise ValueError('Use a short public description. Keep private data and credentials out of management.')
    return re.sub(r'(?i)\b(?:s[t]ormstr?ike|sno[w]sti[k]e)\b','Snowstrike',text)

def task(root,ident,owner,status,title=None):
    if not re.fullmatch(r'[A-Z][A-Z0-9-]{1,32}',ident):raise ValueError('Use a task ID such as SS-006')
    if status not in STATES:raise ValueError('Unknown status')
    with lock(root):
        data=read(root/'TASKS.json')
        if owner not in [a['id'] for a in data['agents']]+['coordinator','unassigned']:
            raise ValueError('Unknown owner. Use an ID from tasks.')
        row=next((x for x in data['tasks'] if x['id']==ident),None)
        if row is None:
            if not title:raise ValueError('New tasks require --title')
            row={'id':ident,'history':[]}
            data['tasks'].append(row)
        else:
            row['history'].append({k:row[k] for k in ('owner','status','title','updated')})
        row.update(title=safe(title or row.get('title',''),180),updated=now(),status=status,owner=owner)
        write(root/'TASKS.json',json.dumps(data,indent=2,ensure_ascii=False))
        return {k:v for k,v in row.items() if k!='history'}

def latest(root):
    reports=sorted((root/'reports').glob('regression-*.json'))
    if not reports:return 'No isolated run recorded'
    result=read(reports[-1])
    return f"{reports[-1].name} · {result['summary']}"

def checkpoint_info(root):
    try:
        path=checkpoints.location(root,None)
        data=checkpoints.read_index(path)
        if (path/'snapshot.zip').stat().st_size!=data['archive_bytes']:raise ValueError('Archive length mismatch')
        return f"{path.name} · {data['source_files']} entries · recorded SHA-256 {data['archive_sha256'][:16]}…"
    except (FileNotFoundError,KeyError,ValueError):return 'Unavailable or unverified. Run backup-check.'
def active(root):
    return [f"{x['id']} [{x['status']}] {x['owner']} — {x['title']}" for x in read(root/'TASKS.json')['tasks'] if x['status']!='done']

def handover(root,summary,next_action):
    with lock(root):
        target=root/'handover/CURRENT_SESSION.md'
        lines=['# Snowstrike handover',now(),'## Outcome',safe(summary,560),'## Next action',safe(next_action,360),
            '## Open work',*['- '+x for x in active(root)[:8]],'## Evidence',latest(root),
            'Latest local checkpoint at handover time',checkpoint_info(root),
            'Run bootstrap for the newest checkpoint. Read need_info.md at the project root for access gaps.']
        text='\n\n'.join(lines)
        if target.exists():
            stamp=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
            with (target.parent/(stamp+'.md')).open('x',encoding='utf8') as f:f.write(load(target)+'\n')
        write(target,text)
        return text

def bootstrap(root,topic=''):
    cfg=read(root/'config/project.json')
    state=load(root/'docs/PROJECT_STATE.md').split('<!-- detail -->')[0].strip()
    lines=[state[:1600],load(root/'handover/CURRENT_SESSION.md')[:1350],'## Latest local checkpoint',checkpoint_info(root),
           '## Assigned roles',*[a['id']+' — '+a['name'] for a in read(root/'TASKS.json')['agents']],
           '## Open tasks',*active(root)[:6]]
    if topic:
        rows=knowledge.search(root,topic,4)
        lines+=['## Relevant records',*[f"{r['title']} ({r['source']})\n{r['snippet']}" for r in rows]]
        if not rows:lines.append('No relevant results. Inspect current source before making assumptions.')
    status=knowledge.status(root)
    missing=[k for k,d in cfg['paths'].items() if not Path(d).is_dir()]
    if missing:lines.append('Unavailable roots — '+', '.join(missing))
    stale=knowledge.stale_sources(root)
    if stale:lines.append(f"{stale} curated inputs have changed. Run index before relying on search results.")
    lines.append(f"Knowledge · {status['records']} current records · FTS5 {status['fts5']}. Inspect current source for your assigned task.")
    return '\n\n'.join(lines)

def health(root):
    cfg=read(root/'config/project.json')
    skills_home=Path(cfg['paths']['project'])/'.agents'/'skills'
    local=[]
    matched=[]
    for suffix in SKILLS:
        rel=Path('snowstrike-'+suffix)/'SKILL.md'
        src=root/'skills'/rel
        dest=skills_home/rel
        if not src.is_file():continue
        local.append(suffix)
        if dest.is_file() and dest.read_bytes()==src.read_bytes():matched.append(suffix)
    status=knowledge.status(root)
    checks={'knowledge':status['ok'],'local_skills':len(local)==10,
             'skill_registration':len(matched)==10,
             'roles':len(read(root/'TASKS.json')['agents'])==3 and all(
                (root/'agents'/(a['id']+'.md')).is_file() and
                (Path(cfg['paths']['project'])/'.codex'/'agents'/(a['role']+'.toml')).is_file()
                for a in read(root/'TASKS.json')['agents']),'roots':all(Path(p).is_dir() for p in cfg['paths'].values()),
             'checkpoint_record':not checkpoint_info(root).startswith('Unavailable'),
             'handover':(root/'handover/CURRENT_SESSION.md').is_file(),
             'baseline':all((root/'manifests'/(k+'_MANIFEST.json')).is_file() for k in ('ASSET','SOURCE','RELEASE'))}
    return {'ok':all(checks.values()),'checks':checks,'local_skill_copies':len(matched),
            'knowledge':status,'latest_regression':latest(root),'version':cfg['management_version']}

def parser():
    p=argparse.ArgumentParser(description='Snowstrike management • local mode, no deployment')
    s=p.add_subparsers(dest='action')
    for name,helptext in [('health','Check local management readiness'),('db-check','Read local replica and task health'),
             ('index','Initialize or incrementally refresh the local index'),('tasks','List owners and current work'),
             ('test','Build and test disposable copies only'),('duplicates','Find repeated asset hashes'),
             ('verify','Rehash tracked originals and check Git state'),('audit','Compare full preservation scope with original checkpoint'),
             ('checkpoint','Create and verify a new external local checkpoint')]:
        s.add_parser(name,help=helptext)
    for name in ('backup-check','recovery-test'):
        s.add_parser(name).add_argument('path',nargs='?')
    s.add_parser('inventory').add_argument('--write',action='store_true',help='Initialize missing baseline once')
    s.add_parser('bootstrap').add_argument('topic',nargs='?',default='')
    q=s.add_parser('search')
    q.add_argument('query')
    q.add_argument('--limit',type=int,default=5,choices=range(1,13))
    a=s.add_parser('task')
    a.add_argument('id')
    a.add_argument('--owner',required=True)
    a.add_argument('--status',choices=STATES,required=True)
    a.add_argument('--title')
    h=s.add_parser('handover')
    h.add_argument('--summary')
    h.add_argument('--next')
    r=s.add_parser('register')
    r.add_argument('version',help='Existing version such as 3.6 or its full directory')
    r.add_argument('--write',action='store_true')
    r.add_argument('--commit')
    return p

def run(args,root=ROOT):
    cmd=args.action or 'bootstrap'
    if cmd=='bootstrap':return bootstrap(root,getattr(args,'topic',''))
    if cmd=='search':return knowledge.search(root,safe(args.query,256),args.limit)
    if cmd=='index':return knowledge.index(root)
    if cmd=='inventory':return inventory.inventory(root,write=args.write)
    if cmd=='verify':return inventory.verify(root)
    if cmd=='duplicates':return inventory.duplicates(root)
    if cmd=='audit':return checkpoints.compare(root)
    if cmd=='checkpoint':return checkpoints.create(root)
    if cmd in ('backup-check','recovery-test'):return checkpoints.check(root,args.path,cmd=='recovery-test')
    if cmd=='health':return health(root)
    if cmd=='tasks':return read(root/'TASKS.json')
    if cmd=='task':return task(root,args.id,args.owner,args.status,args.title)
    if cmd=='test':return regression.run(root)
    if cmd=='db-check':return player_check.run()
    if cmd=='handover':
        if not args.summary and not args.next:return load(root/'handover/CURRENT_SESSION.md')
        if not args.summary or not args.next:raise ValueError('Provide both --summary and --next to save a handover')
        return handover(root,args.summary,args.next)
    if cmd=='register':
        version=args.version
        if Path(version).is_absolute():
            p=Path(version)
            if p.parent.resolve()!=inventory.paths(root)['project'] or not p.name.startswith('Snowstrike '):
                raise ValueError('Use a version folder directly under the project')
            version=p.name.removeprefix('Snowstrike ')
        return inventory.register(root,version,args.commit,args.write)
    raise ValueError('Unknown command')

if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8',errors='replace')
    try:
        args=parser().parse_args()
        result=run(args)
        refresh=(args.action in ('task','test') or (args.action=='handover' and args.summary)
                 or (args.action in ('register','inventory') and args.write))
        if refresh:
            try:knowledge.index(ROOT)
            except Exception:
                print('Management record saved. Refresh with index before the next search.',file=sys.stderr)
                sys.exit(2)
        print(result if isinstance(result,str) else json.dumps(result,indent=2,ensure_ascii=False))
        if isinstance(result,dict) and result.get('ok') is False:sys.exit(1)
    except (OSError,ValueError,RuntimeError,KeyError,subprocess.SubprocessError,knowledge.sqlite3.Error) as exc:
        detail=str(exc) if isinstance(exc,(ValueError,RuntimeError)) else type(exc).__name__
        if knowledge.PRIVATE.search(detail):detail='Sensitive value refused'
        print('Snowstrike management stopped. '+detail+' Check configuration and local access.',file=sys.stderr)
        sys.exit(2)
