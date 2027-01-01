"""Install only Snowstrike project entries, with collisions rejected up front."""
import argparse,json,os,shutil,subprocess,sys,tomllib
from pathlib import Path
from manage import ROOT, SKILLS,read

def entries(root,project):
    for filename in ('AGENTS.md','need_info.md'):
        yield root/'integration'/filename, project/filename
    for role in read(root/'TASKS.json')['agents']:
        name=role['role']+'.toml'
        src=root/'integration'/name
        cfg=tomllib.loads(src.read_text(encoding='utf8'))
        if cfg['name']!=role['role'] or not cfg['developer_instructions']:raise ValueError('Invalid Snowstrike agent')
        yield src,project/'.codex'/'agents'/name
    for item in SKILLS:
        rel=Path('snowstrike-'+item)
        for part in ('SKILL.md','agents/openai.yaml'):
            yield root/'skills'/rel/part,project/'.agents'/'skills'/rel/part

def integrate(root,apply=False):
    project=Path(read(root/'config/project.json')['paths']['project']).resolve(strict=True)
    if project!=(root.resolve().parent) or root.name.lower()!='snowstrike-management':
        raise ValueError('Only the verified management checkout may install project entries')
    todo=[]
    pairs=list(entries(root,project))
    for src,dst in pairs:
        if not src.is_file() or not src.resolve().is_relative_to(root.resolve()):raise ValueError('Missing local integration source')
        if not dst.resolve().is_relative_to(project) or any(p.is_symlink() or p.is_junction() for p in [dst,*dst.parents]):
            raise ValueError('Refusing redirected project destination')
        if dst.exists():
            if dst.read_bytes()!=src.read_bytes():raise ValueError('Existing project integration differs. Review '+dst.name)
        else:todo.append((src,dst))
    if apply:
        for src,dst in todo:
            dst.parent.mkdir(parents=True,exist_ok=True)
            with src.open('rb') as f,dst.open('xb') as g:shutil.copyfileobj(f,g)
    return {'ok':all(dst.is_file() and src.read_bytes()==dst.read_bytes() for src,dst in pairs),
            'installed':len(todo) if apply else 0,'expected':len(pairs),'planned':len(todo)}

def discover(root):
    project=Path(read(root/'config/project.json')['paths']['project']).resolve()
    reqs=[
      {'id':1,'method':'initialize','params':{'clientInfo':{'name':'snowstrike_local_audit','title':'Snowstrike local audit','version':'1.0.0'}}},
      {'method':'initialized'},
      {'id':2,'method':'skills/list','params':{'cwds':[str(project)],'forceReload':True}}]
    # Stdio protocol only. No chat, deployment or authentication request.
    proc=subprocess.Popen([shutil.which('codex') or 'codex','app-server'],cwd=project,stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,encoding='utf-8',text=True)
    import threading
    timer=threading.Timer(35,proc.kill)
    timer.start()
    found=set()
    try:
        for req in reqs:
            proc.stdin.write(json.dumps(req)+'\n')
            proc.stdin.flush()
            if 'id' not in req:continue
            for line in proc.stdout:
                msg=json.loads(line)
                if msg.get('id')!=req['id']:continue
                if 'error' in msg:raise ValueError('Local skill listing unavailable')
                if req['id']==2:
                    for group in msg['result']['data']:
                        for skill in group['skills']:
                            if skill['enabled'] and skill['name'].startswith('snowstrike-') and Path(skill['path']).resolve().is_relative_to(project):
                                found.add(skill['name'])
                break
    finally:
        timer.cancel()
        proc.stdin.close()
        try:proc.wait(timeout=4)
        except subprocess.TimeoutExpired:proc.terminate();proc.wait(timeout=5)
    expected={'snowstrike-'+s for s in SKILLS}
    return {'ok':found==expected,'enabled':sorted(found),'missing':sorted(expected-found)}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true')
    p.add_argument('--discover',action='store_true')
    args=p.parse_args()
    try:
        result=integrate(ROOT,args.write)
        if args.discover:
            result['discovery']=discover(ROOT)
            result['ok'] &= result['discovery']['ok']
        print(json.dumps(result,indent=2))
        sys.exit(0 if result['ok'] else 1)
    except (OSError,ValueError,subprocess.SubprocessError,KeyError) as exc:
        print(str(exc) if isinstance(exc,ValueError) else type(exc).__name__,file=sys.stderr)
        sys.exit(2)
