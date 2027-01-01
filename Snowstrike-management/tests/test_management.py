"""Local fixture coverage for persistent records, safety checks and rollback."""
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import sys
from tempfile import TemporaryDirectory
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import checkpoints as cp
import knowledge as k
import inventory
import manage

class Management(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        r=self.r=Path(tmp.name).resolve()
        for d in ['docs','database','reports','config','handover','manifests']:(r/d).mkdir()
        shutil.copyfile(ROOT/'database/schema.sql',r/'database/schema.sql')
        (r/'TASKS.json').write_text(json.dumps({'agents':[{'id':'01-context'}],'tasks':[]}))
        (r/'config/project.json').write_text((ROOT/'config/project.json').read_text())
    def test_incremental_decisions(self):
        p=self.r/'docs/DECISIONS.md'
        p.write_text('## Repair\nProvisional test rule')
        self.assertTrue(k.index(self.r)['fts5'])
        self.assertEqual(k.index(self.r)['added'],0)
        p.write_text('## Repair\nApproved test correction')
        self.assertEqual(k.index(self.r)['retired'],1)
        self.assertEqual(k.search(self.r,'correction')[0]['version'],2)
        self.assertEqual(k.search(self.r,'provisional'),[])
        self.assertEqual(k.status(self.r)['history'],1)
    def test_private_section_and_unlisted_file(self):
        (self.r/'docs/REQUIREMENTS.md').write_text('## Public\nVisible text\n## Fixture\npassword=privatefixture')
        (self.r/'docs/PRIVATE.md').write_text('## Ignore\nPrivatefixture')
        self.assertEqual(k.index(self.r)['skipped'],1)
        self.assertFalse(k.search(self.r,'privatefixture'))
        self.assertTrue(k.search(self.r,'visible'))
    def test_refuse_foreign_sqlite(self):
        p=self.r/'database/knowledge.sqlite'
        con=sqlite3.connect(p)
        con.execute('create table fixture(x)')
        con.close()
        original=p.read_bytes()
        with self.assertRaises(ValueError):k.index(self.r)
        self.assertEqual(original,p.read_bytes())
    def test_tasks_and_history(self):
        manage.task(self.r,'SS-900','01-context','active','Check winter rules')
        manage.task(self.r,'SS-900','01-context','done')
        data=manage.read(self.r/'TASKS.json')['tasks']
        self.assertEqual(data[0]['history'][0]['status'],'active')
        self.assertEqual(manage.active(self.r),[])
        with self.assertRaises(ValueError):manage.task(self.r,'SS-900','unassigned','active','token=privatefixture')
        with self.assertRaises(ValueError):manage.task(self.r,'SS-900','unknown','done')
        self.assertEqual(manage.read(self.r/'TASKS.json')['tasks'],data)
    def test_handovers_retained(self):
        manage.handover(self.r,'First record','Investigate')
        manage.handover(self.r,'Second record','Validate')
        texts=[p.read_text(encoding='utf8') for p in (self.r/'handover').glob('*.md')]
        self.assertEqual(len(texts),2)
        self.assertTrue(any('First record' in t for t in texts))
    def test_checkpoint_safety(self):
        for entry in ('../escape','a/../c','C:/bad','/root','k\\evil','x:stream','a//b'):
            self.assertFalse(cp.valid_name(entry))
        for rel in ('.env','PlayerData/accounts.sqlite','keys/owner.pk8','mobile/android/build/cloud-check/avd/copy'):
            self.assertFalse(cp.allowed('source',Path(rel)))
        self.assertTrue(cp.allowed('source',Path('src/battle.js')))
        f=self.r/'manifest.json'
        f.write_text('{}')
        (self.r/'complete.json').write_text(json.dumps({'manifest_sha256':hashlib.sha256(b'{}').hexdigest()}))
        self.assertEqual(cp.read_index(self.r),{})
        f.write_text('{"tampered":true}')
        with self.assertRaises(ValueError):cp.read_index(self.r)
    def test_release_barriers(self):
        for member in ['../unsafe','Game/.env','Game/Snowstrike-management/README.md','code/knowledge.sqlite','Game/owner.pk8','Game/private.zip','Game/transcripts/raw.txt']:
            p=self.r/'release.zip'
            with zipfile.ZipFile(p,'w') as arc:arc.writestr(member,'fixture')
            with self.assertRaises(ValueError):inventory.check_package(p)
        with self.assertRaises(ValueError):inventory.register(self.r,'../1.0')
    def test_historical_release_frozen(self):
        with self.assertRaisesRegex(ValueError,'already registered'):inventory.register(ROOT,'3.4')
    def test_selective_retrieval_no_duplicates(self):
        p=self.r/'docs/REQUIREMENTS.md'
        p.write_text('## Snowman\nGlacier Cup victory')
        (self.r/'docs/RELEASE_HISTORY.md').write_text('## Test\nDifferent evidence')
        k.index(self.r)
        self.assertEqual(len(k.search(self.r,'Glacier Cup',1)),1)
        self.assertEqual(k.search(self.r,'!!!'),[])
        self.assertTrue(k.status(self.r)['ok'])


    def test_arbitrary_hardlink_is_rejected(self):
        from unittest.mock import patch
        hidden=self.r/'fixture.md'
        hidden.write_text('Private fixture')
        (self.r/'docs/DECISIONS.md').hardlink_to(hidden)
        with patch.object(k.time,'sleep'),self.assertRaisesRegex(ValueError,'Hardlinked'):
            k.index(self.r)
    def test_stale_curated_sources(self):
        k.index(self.r)
        self.assertEqual(k.stale_sources(self.r),0)
        (self.r/'docs/CONTEXT.md').write_text('## Added\nRead this section')
        self.assertEqual(k.stale_sources(self.r),1)
        k.index(self.r)
        self.assertEqual(k.stale_sources(self.r),0)
    def test_alias_normalization(self):
        for prefix,ending in [('Storm','strike'),('Storm','stike'),('Snow','stike')]:
            self.assertEqual(manage.safe(prefix+ending,128),'Snowstrike')
