"""Check migration evidence without publishing, changing baselines or reading player records."""
import json, os, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode=True
import manage as m
import knowledge
import integrations
import inventory
import checkpoints
import player_check

def evaluate(root):
    settings=m.read(root/'config/project.json')
    base=m.read(root/'reports/baseline.json')
    old=m.read(root/base['regression'])
    current=sorted((root/'reports').glob('regression-*.json'))[-1]
    new=m.read(current)
    if old['report']==new['report']:raise ValueError('Run the isolated test after installation')
    matched={k:old.get(k)==new.get(k) and bool(old.get(k)) for k in ('tests','build','visual')}
    results=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s','tests'],cwd=root,capture_output=True,text=True)
    count=next((int(x.split()[1]) for x in results.stderr.splitlines() if x.startswith('Ran ')),0)
    checks=inventory.verify(root)
    broad=checkpoints.compare(root)
    db=player_check.run()
    support=integrations.integrate(root)
    discovery=integrations.discover(root)
    history=checkpoints.location(root,settings['baseline'])/'history-private'
    images=m.read(history/'verified.json')
    history_ok=len(images)==8 and all(Path(t['name']).name==t['name'] and checkpoints.digest(history/t['name'])==t['sha256'] for t in images)
    indexed=knowledge.status(root)
    retrieval={topic:any(expected.lower() in row['title'].lower() for row in knowledge.search(root,topic,5))
       for topic,expected in [('War Page','ready check'),('snowman repair','repair'),('startup backup','backup')]}
    clean_index=not knowledge.stale_sources(root)
    bootstrap=m.bootstrap(root,'War Page')
    brief='3.4' in bootstrap and '3.5.0' in bootstrap and 'SS-005' in bootstrap and len(bootstrap)<6200
    passed=all([*matched.values(),results.returncode==0,count>0,checks['ok'],broad['ok'],db['ok'],support['ok'],
              history_ok,discovery['ok'],indexed['ok'],*retrieval.values(),brief,old['ok'],new['ok'],clean_index])
    return dict(ok=passed,timestamp=m.now(),scope='Local migration only',summary=(
        f"Local migration checks {'passed' if passed else 'require review'}. {count} management tests run. "
        f"{checks['verified']} manifest files verified. Production parity and physical device testing excluded."),
        original=checks,archive_comparison=broad,private_history_verified=history_ok,
        baseline=old['report'],post_install=new['report'],matched=matched,management_tests={'run':count,'ok':results.returncode==0},
        local_db=db,installed=support,discovery=discovery,knowledge_at_check=indexed,up_to_date=clean_index,
        selective_retrieval=retrieval,compact_bootstrap=brief,independent_role_files=3,
        limitations=['No production-write or direct production row access','No physical devices, actual boot, remote match or VPS inspection',
                     'Native agent selection in a new chat unverified. Roles are registered by TASKS.json and project TOML.'])

if __name__=='__main__':
    report=evaluate(m.ROOT)
    print(json.dumps(report,indent=2))
    if sys.argv[1:]==['--record'] and report['ok']:
        with (m.ROOT/'reports/acceptance.json').open('x',encoding='utf-8') as f:
            json.dump(report,f,indent=2)
            f.write('\n')
    sys.exit(0 if report['ok'] else 1)
