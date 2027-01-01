"""Local, versioned Snowstrike knowledge. Inputs are curated management files only."""
import hashlib
import json
import re
import sqlite3
import time
import os
import subprocess
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

APPLICATION = 0x534E574B
FORMAT = b'Snowstrike-index-v1\0'
DOCS = {'PROJECT_STATE':'state', 'ARCHITECTURE':'architecture',
        'REQUIREMENTS':'requirement', 'DECISIONS':'decision', 'KNOWN_ISSUES':'issue',
        'CONTEXT':'context', 'CHANGELOG':'milestone', 'DATABASE_LINKS':'database',
        'RELEASE_HISTORY':'release', 'RECOVERY':'recovery', 'MIGRATION_REPORT':'report'}
MANIFESTS = {'SOURCE_MANIFEST':'source','ASSET_MANIFEST':'asset',
             'RELEASE_MANIFEST':'release','RELEASE_REGISTRY':'release'}
HEADERS = {'Conversation':'conversation', 'Dependencies':'dependency',
           'Environment':'environment', 'Results':'test'}
# The allowlist is the primary boundary. Skip suspect sections even in curated sources.
PRIVATE = re.compile(
    r'-----BEGIN [^\n]*PRIVATE KEY|(?:https?|postgres(?:ql)?|mysql|redis)://[^/\s]*@|'
    r'\b(?:Bearer|Basic)\s+[A-Za-z0-9_+/=-]{12,}|'
    r'(?:password|passphrase|secret|token|api[_ -]?key|sign[_ -]?in[_ -]?code|'
    r'authorization|session[_ -]?id|private[_ -]?key|cookie|email|player[_ -]?(?:id|name))'
    r'["\x27]?\s*[:=]\s*["\x27]?[^\s,}]{3,}|'
    r'\b(?:gh[pousr]_|github_pat_|sk-|AKIA|AIza)[a-z0-9_-]{12,}|'
    r'[\w.+-]+@[\w.-]+\.[a-z]{2,}|ssh-(?:ed25519|rsa)\s+|'
    r'(?<![\w])(?!(?:[0-9a-f]{40}|[0-9a-f]{64})\b)[A-Za-z0-9_+=-]{40,}(?![\w])',
    re.I)
HIDDEN = re.compile(
    r'(^|/)(?:\.git|\.env[^/]*|\.openai|\.ssh|playerdata|credentials?|secrets?|'
    r'private|logs?|backups?|transcripts?|sessions?|node_modules|checks|'
    r'__pycache__|\.gradle)(/|$)|(?:\.db|\.sqlite3?|\.pk8|\.p12|\.pem|\.pfx|\.jks|'
    r'\.keystore|\.key|\.env|\.log|\.jsonl)(?:[.-]|$)', re.I)

def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def _sync_readable(path):
    # Accept only the exact, observed read-only pairing on this project drive.
    # A hardlink to any other path (including another project file) fails closed.
    if os.name!='nt' or path.drive.upper()!='H:' or path.stat().st_nlink!=2:
        return False
    if not path.is_relative_to(Path(r'H:\cbcoded\GAMING\Snowstrike\Snowstrike-management')):
        return False
    exe=Path(os.environ['SystemRoot'])/'System32/fsutil.exe'
    try:
        output=subprocess.run([str(exe),'hardlink','list',str(path)],capture_output=True,
                              text=True,timeout=4,creationflags=subprocess.CREATE_NO_WINDOW)
        if output.returncode:return False
        names={n.strip().casefold() for n in output.stdout.splitlines() if n.strip()}
        names.discard(str(path)[2:].casefold())
        return len(names)==1 and bool(re.fullmatch(r'\\cbcoded\\\.tmp\.driveupload\\[0-9]+',names.pop()))
    except (OSError,subprocess.SubprocessError,UnicodeError):
        return False

def _input(root, name, write=False):
    """Reject links and hardlinks to keep files from outside the allowlist out."""
    path = root
    for part in PurePosixPath(name).parts:
        path = path / part
        if path.is_symlink() or getattr(path, 'is_junction', lambda:False)():
            raise ValueError('Linked path refused in management knowledge input')
    if path.is_file() and path.stat().st_nlink != 1:
        # Some Windows file monitors create short-lived links while saving files.
        # Wait briefly, then reject any linked input that remains.
        if not write and _sync_readable(path):return path
        for delay in (.15,.35,.5,1,2,2,3,4,5):
            time.sleep(delay)
            if path.is_symlink() or path.is_junction():raise ValueError('Linked management input refused')
            if path.stat().st_nlink==1:break
        else:raise ValueError('Hardlinked management input refused. Wait for file monitoring to finish and retry.')
    return path

def _connect(root, write=False):
    path = _input(root,'database/knowledge.sqlite',write=write)
    # Never initialize an existing, unrelated database.
    if path.exists() and path.stat().st_size:
        with path.open('rb') as f:
            header = f.read(100)
        if (header[:16] != b'SQLite format 3\0' or
                int.from_bytes(header[68:72], 'big') != APPLICATION or
                int.from_bytes(header[60:64], 'big') != 1):
            raise ValueError('Unrecognized database or schema version at knowledge.sqlite')
    elif not write:
        raise ValueError('Run index before querying knowledge')
    conn = sqlite3.connect(path.as_uri()+('?mode=rwc' if write else '?mode=ro'),
                           uri=True, timeout=10)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys=ON')
    return conn

def _allowlist(root):
    for name in DOCS:
        yield 'docs/'+name+'.md'
    yield 'handover/CURRENT_SESSION.md'
    for role in ('01-context','02-infrastructure','03-validation'):
        yield 'agents/'+role+'.md'
    for name in MANIFESTS:
        yield 'manifests/'+name+'.json'
    yield 'config/database_connections.example.json'
    yield 'TASKS.json'
    for stem in ('01','02','03','baseline','acceptance'):
        yield 'reports/'+stem+'.json'
    for path in sorted(_input(root,'reports').glob('regression-*.json')):
        if re.fullmatch(r'regression-[0-9TZ_.+-]+\.json',path.name):
            yield 'reports/'+path.name

def _sections(name, text):
    category = DOCS.get(name,'handover')
    seen = {}
    for part in re.split(r'(?m)(?=^#{1,3}\s+)', text.strip()):
        if not part.strip():
            continue
        heading, _, body = part.partition('\n')
        heading = heading.lstrip('# ').strip()
        kind = HEADERS.get(heading.split(' ',1)[0], category)
        slug = re.sub(r'\W+', '-', heading.lower()).strip('-')
        n = seen[slug] = seen.get(slug,0)+1
        # Stable headings make each decision independently versioned and attributable.
        yield slug+'-'+str(n), kind, heading, body.strip(), {'heading':heading}

def _subset(row, fields):
    return {k:row[k] for k in fields.split() if k in row}

def _entries(source, text):
    file = PurePosixPath(source)
    name = file.stem
    if file.suffix == '.md':
        if file.parent.name=='agents':
            yield 'role', 'agent', text.splitlines()[0].strip('# '), text, {'role':name}
        else:
            yield from _sections(name, text)
        return
    data = json.loads(text)
    if name == 'TASKS':
        for row in data['tasks']:
            fields = _subset(row,'id title owner status updated')
            yield str(row['id']),'task', row['title'], f"{row['owner']} • {row['status']}", fields
        for row in data.get('agents',[]):
            if isinstance(row,dict) and 'id' in row:
                fields = _subset(row,'id name role scope')
                yield 'agent-'+str(row['id']), 'agent', row.get('name',str(row['id'])), _json(fields), fields
    elif name in MANIFESTS:
        for row in data.get('files',[]):
            path = row['path'].replace('\\','/')
            if ((HIDDEN.search(path) and path not in {'.openai/hosting.json','dist/.openai/hosting.json'}) or '..' in PurePosixPath(path).parts or
                    path.startswith('/') or ':' in path):
                continue
            fields = _subset(row,'root path sha256 size modified_utc')
            if not re.fullmatch(r'[a-fA-F0-9]{64}', row['sha256']):
                raise ValueError('Invalid SHA-256 in '+source)
            key = row['root']+'/'+path
            yield key, MANIFESTS[name], PurePosixPath(path).name, key, fields
        for row in data.get('releases',[]):
            fields = _subset(row,'version path root sha256 modified_utc commit status')
            title = 'Snowstrike '+str(row['version'])
            yield 'release/'+row['root']+'/'+str(row['path']), 'release', title, _json(fields), fields
    elif name == 'database_connections.example':
        for row in data['environments']:
            fields = {k:v for k,v in _subset(row,'id purpose connection backup status').items()
                      if isinstance(v,(str,int,float,bool))}
            yield str(row['id']),'database',row['id'],_json(fields),fields
    elif file.parent.name == 'reports':
        # Only short summaries, scalar results and aggregate counts are eligible.
        fields = _subset(data,'ok role agent timestamp at status summary passed failed total')
        fields = {k:v for k,v in fields.items() if isinstance(v,(str,int,float,bool))}
        for sub in ('tests','build','visual','test','verification'):
            value = data.get(sub)
            if isinstance(value,dict):
                fields[sub] = _subset(value,'ok pass fail passed failed total tests skipped duration_ms status')
            elif isinstance(value,(bool,int)):
                fields[sub] = value
        yield 'summary','test', 'Verification '+name, _json(fields), fields

def _fts(conn):
    return bool(conn.execute("SELECT 1 FROM sqlite_master WHERE name='search_fts'").fetchone())

def _counts(conn):
    return dict(conn.execute('SELECT category,count(*) FROM current_records GROUP BY category'))

def index(root):
    """Reconcile changes transactionally. FTS contains current rows only."""
    root = Path(root).resolve()
    schema = _input(root,'database/schema.sql').read_text(encoding='utf-8-sig')
    stamp = datetime.now(timezone.utc).isoformat(timespec='seconds')
    result = dict(added=0, retired=0, changed_sources=0, skipped=0, duplicates=0)
    with closing(_connect(root,True)) as db, db:
        db.executescript(schema)
        db.execute('BEGIN IMMEDIATE')
        try:
            if not _fts(db):
                db.execute('CREATE VIRTUAL TABLE search_fts USING fts5(title,body,category)')
                db.execute('INSERT INTO search_fts(rowid,title,body,category) '
                           'SELECT id,title,body,category FROM current_records')
        except sqlite3.OperationalError as exc:
            if 'no such module: fts5' not in str(exc):
                raise
        fts = _fts(db)
        sources = dict(db.execute('SELECT source,digest FROM sources'))
        allowed = set(_allowlist(root))
        for source in sorted(allowed | sources.keys()):
            path = _input(root,source) if source in allowed else None
            raw = path.read_bytes() if path and path.is_file() else None
            digest = hashlib.sha256(FORMAT+raw).hexdigest() if raw is not None else ''
            if sources.get(source,'') == digest:
                continue
            result['changed_sources'] += 1
            db.execute('INSERT INTO sources VALUES (?,?,?) ON CONFLICT(source) DO UPDATE '
                       'SET digest=excluded.digest, observed_utc=excluded.observed_utc',
                       (source,digest,stamp))
            current = {r['item_key']:r for r in db.execute(
                'SELECT id,item_key,fingerprint FROM current_records WHERE source=?',(source,))}
            versions = dict(db.execute('SELECT item_key,max(version) FROM records '
                                      'WHERE source=? GROUP BY item_key',(source,)))
            seen = {}
            additions = []
            entries = _entries(source,raw.decode('utf-8-sig')) if raw else ()
            for key, kind, title, body, fields in entries:
                payload = _json([kind,title,body,fields])
                if PRIVATE.search(payload):
                    result['skipped'] += 1
                    continue
                fingerprint = hashlib.sha256(payload.encode()).hexdigest()
                if key in seen:
                    if seen[key] != fingerprint:
                        raise ValueError('Conflicting identifiers in '+source)
                    result['duplicates'] += 1
                    continue
                seen[key] = fingerprint
                if key in current and current[key]['fingerprint']==fingerprint:
                    del current[key]
                    continue
                additions.append((source,key,kind,title,body,_json(fields),fingerprint,
                                  versions.get(key,0)+1,stamp))
            ids = [(r['id'],) for r in current.values()]
            db.executemany('UPDATE records SET active=0 WHERE id=?', ids)
            if fts:
                db.executemany('DELETE FROM search_fts WHERE rowid=?', ids)
            result['retired'] += len(ids)
            for row in additions:
                cur = db.execute('INSERT INTO records(source,item_key,category,title,body,'
                    'metadata,fingerprint,version,observed_utc,active) VALUES (?,?,?,?,?,?,?,?,?,1)',row)
                if fts:
                    db.execute('INSERT INTO search_fts(rowid,title,body,category) VALUES(?,?,?,?)',
                               (cur.lastrowid, row[3], row[4], row[2]))
            result['added'] += len(additions)
        result.update(fts5=fts,counts=_counts(db))
        return result

def search(root, query, limit=6):
    """Read-only. Match literal prefixes and return compact evidence, never raw SQL."""
    limit = max(1,min(int(limit),30))
    tokens = list(dict.fromkeys(re.findall(r'[^\W_]+', str(query)[:256].casefold())))[:12]
    if not tokens or PRIVATE.search(str(query)):
        return []
    terms = [t for t in tokens if t not in {'the','is','of','on','for','and','with','to','how','do','i','a','or'}] or tokens
    with closing(_connect(Path(root).resolve())) as db:
        fts = _fts(db)
        for operator in (' AND ',' OR '):
            if fts:
                expression = operator.join('"'+t+'"*' for t in terms)
                rows = db.execute("""
                    SELECT r.*,snippet(search_fts,1,'','',' … ',36) AS excerpt
                    FROM search_fts JOIN current_records r ON r.id=search_fts.rowid
                    WHERE search_fts MATCH ?
                    ORDER BY CASE WHEN r.category IN ('source','asset') OR (r.category='release' AND json_extract(r.metadata,'$.size') IS NOT NULL) THEN 1 ELSE 0 END,
                             bm25(search_fts,5,1,0.5),r.id DESC LIMIT ?
                    """,(expression, limit*3))
            else:
                like = operator.join(["lower(title||' '||body||' '||category) LIKE ?"]*len(terms))
                rows = db.execute('SELECT *,body AS excerpt FROM current_records WHERE '+like+
                    " ORDER BY category IN ('source','asset'),id DESC LIMIT ?",
                    [*('%'+t+'%' for t in terms), limit*3])
            out, seen = [], set()
            for row in rows:
                if row['fingerprint'] in seen:
                    continue
                seen.add(row['fingerprint'])
                result = {k:row[k] for k in ('source','title','category','version')}
                result['snippet'] = ' '.join(row['excerpt'].split())[:320]
                if row['category'] in ('source','asset','release'):
                    sha = json.loads(row['metadata']).get('sha256')
                    if sha:
                        result['sha256']=sha
                out.append(result)
                if len(out) >= limit:
                    break
            if out:
                return out
    return []

def status(root):
    """Read only aggregate health and index coverage."""
    with closing(_connect(Path(root).resolve())) as db:
        counts = _counts(db)
        fts = _fts(db)
        total = sum(counts.values())
        integrity = db.execute('PRAGMA quick_check').fetchone()[0]=='ok'
        if fts:
            integrity &= total==db.execute('SELECT count(*) FROM search_fts').fetchone()[0]
        history = db.execute('SELECT count(*) FROM records WHERE active=0').fetchone()[0]
        return dict(ok=bool(integrity and total),fts5=fts,records=total,counts=counts,
                    history=history,duplicate_file_groups=db.execute(
                        'SELECT count(*) FROM duplicates').fetchone()[0])


def stale_sources(root):
    # Keep bootstrap read-only while detecting edits made directly in a text editor.
    root=Path(root).resolve()
    with closing(_connect(root)) as db:
        recorded=dict(db.execute('SELECT source,digest FROM sources'))
    names=set(_allowlist(root))
    count=0
    for name in names|recorded.keys():
        p=_input(root,name) if name in names else None
        current=hashlib.sha256(FORMAT+p.read_bytes()).hexdigest() if p and p.is_file() else ''
        count+=recorded.get(name,'')!=current
    return count
