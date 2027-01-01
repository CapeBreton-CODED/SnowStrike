"""Management isolation and reporting tests. No game, browser or player connection required."""
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"tools"))
import regression


class RegressionTests(unittest.TestCase):
    def make_source(self, root):
        source = root / "source"
        source.mkdir()
        (source/"node_modules").mkdir()
        (source/"package.json").write_text(json.dumps({"name":"snowstrike", "scripts":regression.EXPECTED}))
        return source

    def test_skip_private_material_and_skip_live_flows(self):
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            src = self.make_source(root)
            work = root/"test"
            for name in ["tests/liveCloud.mjs","tests/good.test.js","account-service/owner.pk8",
                         "checks/mobile.sqlite","node_modules/plugin/.env","mobile/android/build/key.jks",
                         "node_modules/plugin/code.js","account-service/sqlite.mjs"]:
                p = src/name
                p.parent.mkdir(parents=True,exist_ok=True)
                p.write_text("fixture")
            regression._copy(src, work)
            copied = sorted(f.relative_to(work).as_posix() for f in work.rglob("*") if f.is_file())
            self.assertEqual(copied, ["account-service/sqlite.mjs","node_modules/plugin/code.js",
                                      "package.json","tests/good.test.js"])

    def test_changed_scripts_require_review(self):
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            src = self.make_source(root)
            (src/"package.json").write_text('{"name":"snowstrike","scripts":{"test":"changed"}}')
            with self.assertRaises(ValueError):
                regression._copy(src,root/"new")

    def test_profile_and_environment_are_isolated(self):
        with TemporaryDirectory() as folder:
            work = Path(folder).resolve()
            with patch.dict(os.environ, {"TEST_PRIVATE_SECRET":"example", "NODE_OPTIONS":"--inspect"}):
                env = regression._env(work)
            self.assertNotIn("TEST_PRIVATE_SECRET",env)
            self.assertNotIn("--inspect",env["NODE_OPTIONS"])
            self.assertEqual(env["NPM_CONFIG_OFFLINE"],"true")
            for k in ["LOCALAPPDATA","HOME","TEMP","USERPROFILE","APPDATA","NPM_CONFIG_CACHE"]:
                self.assertTrue(Path(env[k]).is_relative_to(work))

    def test_reports_are_distinct_and_do_not_include_exception_content(self):
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root/"config").mkdir()
            (root/"config/project.json").write_text(json.dumps({"paths":{"source":str(root)}}))
            with patch.object(regression,"_copy",side_effect=ValueError("sensitive-example")):
                a,b = regression.run(root),regression.run(root)
            self.assertFalse(a["ok"])
            self.assertFalse(b["ok"])
            self.assertNotEqual(a["report"],b["report"])
            for r in [a,b]:
                text = (root/r["report"]).read_text()
                self.assertNotIn("sensitive-example",text)
                self.assertEqual(r,json.loads(text))

    def test_node_summary_counts_exclude_unrelated_text(self):
        self.assertEqual(regression._counts("# tests 2\n# pass 1\n# fail 1\nhidden pass 44"),
                         {"tests":2,"pass":1,"fail":1})
        self.assertEqual(regression._counts("ℹ tests 147\nℹ pass 147\nℹ fail 0"),
                         {"tests":147,"pass":147,"fail":0})
