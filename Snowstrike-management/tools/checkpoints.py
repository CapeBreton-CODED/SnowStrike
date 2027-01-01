"""Local preservation only. Never restores files to their original locations."""
import hashlib, json, os, shutil, sqlite3, stat, subprocess, tempfile, zipfile
from pathlib import Path, PurePosixPath
from datetime import datetime, timezone

def sha(stream):
    return hashlib.file_digest(stream,'sha256').hexdigest()

def digest(path):
    with path.open('rb') as stream:
        return sha(stream)

def settings(root):
    c=json.loads((root/'config/project.json').read_text(encoding='utf-8'))
    base=Path(os.path.expandvars(c['checkpoint_base'])).resolve()
    if 'LOCALAPPDATA' not in os.environ or base!=(Path(os.environ['LOCALAPPDATA'])/'Snowstrike-Management'/'checkpoints').resolve():
        raise ValueError('Use the protected local checkpoint directory.')
    return c,base

def git(path,*args):
    return subprocess.check_output(['git','--no-optional-locks','-C',str(path),*args],
        text=True, encoding='utf8',stderr=subprocess.PIPE).strip()

def repository(path):
    return dict(head=git(path,'rev-parse','HEAD'),branch=git(path,'branch','--show-current'),
                branches=git(path,'branch','-a','--format=%(refname:short) %(objectname)').splitlines(),
                status=git(path,'status','--short','--untracked-files=all').splitlines())

SKIP={'.git','node_modules','__pycache__','.cache','playerdata','signing','credentials','.ssh',
      'phone-avd','phone-user','cloud-check','pw1248','qrtool','avd','emu','logs','.gradle',
      'userdata','xcuserdata','snowstrike-management','.venv','.pytest_cache','private'}
EXT={'.log','.db','.sqlite','.sqlite3','.pk8','.key','.p12','.pfx','.pem','.jks','.keystore','.token','.cer','.mobileprovision','.bak'}
def allowed(label,rel):
    parts=rel.as_posix().lower().split('/')
    name=parts[-1]
    if SKIP.intersection(parts) or any(n.startswith('.env') for n in parts):return False
    if label=='project' and parts[0] in {'.codex','.agents'}:return False
    if label=='project' and len(parts)==1 and name in {'agents.md','need_info.md'}:return False
    if name.endswith(('-wal','-shm','-journal','.tmp')) or name in {'.snowstrike-host.json','.npmrc','credentials.json','backup-status.json','local.properties'}:return False
    if any(w in name for w in ('private-key','secret.','credential.','password.','service-account.')):return False
    if label=='management' and parts==['database','knowledge.sqlite']:return True
    return rel.suffix.lower() not in EXT

def files(label,src):
    if not src.is_dir():raise ValueError('Missing source tree '+label)
    for bottom,dirs,names in os.walk(src,onerror=lambda e: (_ for _ in ()).throw(e)):
        here=Path(bottom)
        def ok(p):
            return allowed(label,p.relative_to(src)) and not p.is_symlink() and not p.is_junction()
        dirs[:]=sorted(d for d in dirs if ok(here/d))
        for name in sorted(names):
            f=here/name
            if ok(f) and f.is_file():
                yield f, label+'/'+f.relative_to(src).as_posix()

def roots(c):
    return {k:Path(c['paths'][k]) for k in ('project','source','mirror')}

def location(root,path):
    c,base=settings(root)
    if path:
        folder=Path(path)
        if not folder.is_absolute():folder=base/folder
    else:
        folder=next((p.parent for p in sorted(base.glob('*/complete.json'),reverse=True)),None)
        if folder is None:raise ValueError('No completed checkpoint found')
    if folder.resolve().parent!=base or folder.is_symlink() or folder.is_junction():raise ValueError('Unknown checkpoint location')
    return folder

def create(root,initial=False):
    c,base=settings(root)
    folder=base/(c['baseline'] if initial else datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
    scope=roots(c)
    if not initial:scope['management']=root
    if any(folder.resolve().is_relative_to(p.resolve()) for p in scope.values()):raise ValueError('The recovery directory must be external')
    folder.mkdir(exist_ok=False,parents=True)
    cloud=Path(c['paths']['cloud'])
    state=repository(cloud)
    sources=[entry for k,tree in scope.items() for entry in files(k,tree)]
    size=sum(p.stat().st_size for p,n in sources)
    free=shutil.disk_usage(folder).free
    if free < 2*size+500_000_000:raise OSError('Insufficient free space for backup and recovery drill')
    bundle=folder/'cloud.bundle'
    git(cloud,'bundle','create',str(bundle),'--all')
    git(cloud,'bundle','verify',str(bundle))
    sources.append((bundle,'history/cloud.bundle'))
    if not initial and (root/'.git').exists():
        b=folder/'management.bundle'
        git(root,'bundle','create',str(b),'--all')
        git(root,'bundle','verify',str(b))
        sources.append((b,'history/management.bundle'))
    manifest={}
    with tempfile.TemporaryDirectory(dir=folder) as td, zipfile.ZipFile(folder/'snapshot.zip','x',zipfile.ZIP_DEFLATED,compresslevel=1,strict_timestamps=False) as out:
        for source,arc in sources:
            if arc=='management/database/knowledge.sqlite':
                # Capture a consistent database without relying on sidecar timing.
                target=Path(td)/'knowledge.sqlite'
                con=sqlite3.connect(source.as_uri()+'?mode=ro',uri=True)
                dst=sqlite3.connect(target)
                try: con.backup(dst)
                finally:dst.close();con.close()
                source=target
            data=digest(source)
            out.write(source,arc)
            manifest[arc]=data
    archive=folder/'snapshot.zip'
    result=dict(created=datetime.now(timezone.utc).isoformat(),roots={k:str(p) for k,p in scope.items()},
        free_bytes=free,source_bytes=size,archive_bytes=archive.stat().st_size,source_files=len(sources),
        cloud=state,archive_sha256=digest(archive),sha256=manifest)
    index=folder/'manifest.json'
    index.write_text(json.dumps(result,indent=2),encoding='utf-8')
    if repository(cloud)!=state:raise ValueError('Cloud worktree changed during checkpoint')
    outcome=check(root,folder,creating=True)
    if outcome['ok']:
        (folder/'complete.json').write_text(json.dumps({'manifest_sha256':digest(index)}),encoding='utf-8')
    return {**outcome,'source_bytes':size,'free_before':free,'archive_bytes':archive.stat().st_size}

def valid_name(name):
    p=PurePosixPath(name)
    return bool(p.parts) and not p.is_absolute() and '..' not in p.parts and ':' not in name and '\\' not in name and p.as_posix()==name and all(t and not getattr(os.path,'isreserved',lambda p:False)(t) and not t.endswith(('.', ' ')) for t in p.parts)

def read_index(folder,creating=False):
    p=folder/'manifest.json'
    if not creating and digest(p)!=json.loads((folder/'complete.json').read_text(encoding='utf-8'))['manifest_sha256']:
        raise ValueError('Checkpoint manifest checksum mismatch')
    return json.loads(p.read_text(encoding='utf-8'))

def check(root,path=None,drill=False,creating=False):
    folder=location(root,path)
    index=read_index(folder,creating)
    arc=folder/'snapshot.zip'
    if digest(arc)!=index['archive_sha256']:raise ValueError('Archive integrity failed')
    seen=set()
    with tempfile.TemporaryDirectory(dir=folder) as d,zipfile.ZipFile(arc) as z:
        if drill and shutil.disk_usage(folder).free < index['source_bytes']+500_000_000:raise OSError('Insufficient space for isolated restore')
        for entry in z.infolist():
            name=entry.filename
            if not valid_name(name) or name.casefold() in seen or name not in index['sha256'] or stat.S_ISLNK(entry.external_attr>>16):
                raise ValueError('Unexpected checkpoint entry')
            seen.add(name.casefold())
            with z.open(entry) as stream:
                if drill:
                    target=Path(d)/name
                    if not target.resolve().is_relative_to(Path(d).resolve()):raise ValueError('Unsafe restore path')
                    target.parent.mkdir(parents=True,exist_ok=True)
                    with target.open('xb') as dest:shutil.copyfileobj(stream,dest)
                    actual=digest(target)
                else:actual=sha(stream)
            if actual!=index['sha256'][name]:raise ValueError('Backup entry checksum mismatch')
        if len(seen)!=len(index['sha256']):raise ValueError('Missing backup entries')
        if drill:
            git(Path(d),'init','--quiet')
            for b in (Path(d)/'history').glob('*.bundle'):git(Path(d),'bundle','verify',str(b))
            db=Path(d)/'management/database/knowledge.sqlite'
            if db.exists():
                con=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)
                try:
                    if con.execute('pragma integrity_check').fetchone()!=('ok',):raise ValueError('Restored index is corrupt')
                finally:con.close()
    return dict(ok=True,checkpoint=folder.name,files=len(seen),archive_sha256=index['archive_sha256'],isolated_restore=drill)

def compare(root):
    c,_=settings(root)
    index=read_index(location(root,c['baseline']))
    previous={k:v for k,v in index['sha256'].items() if not k.startswith('history/')}
    current={name:digest(p) for k,tree in roots(c).items() for p,name in files(k,tree)}
    changed=sum(previous.get(k)!=v for k,v in current.items())
    missing=len(previous.keys()-current.keys())
    same=repository(Path(c['paths']['cloud']))==index['cloud']
    return dict(ok=not changed and not missing and same,compared=len(current),changed_or_added=changed,missing=missing,cloud_git_unchanged=same)
