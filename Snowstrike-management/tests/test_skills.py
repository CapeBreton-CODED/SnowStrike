"""Check the portable instructions against the actual CLI parser without executing examples."""
import json
from pathlib import Path
import re
import shlex
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import manage


class SkillTests(unittest.TestCase):
    def test_portable_skill_metadata_and_prompts(self):
        expected = {"snowstrike-"+s for s in manage.SKILLS}
        self.assertEqual(len(expected),10)
        self.assertEqual(expected,{p.parent.name for p in (ROOT/"skills").glob("*/SKILL.md")})
        descriptions = set()
        for name in sorted(expected):
            folder = ROOT/"skills"/name
            content = (folder/"SKILL.md").read_text("utf-8")
            _, front, body = content.split("---",2)
            values = {k:v.strip() for k,v in (s.split(":",1) for s in front.strip().splitlines())}
            self.assertEqual(name,values["name"])
            descriptions.add(json.loads(values["description"]))
            ui = (folder/"agents/openai.yaml").read_text("utf-8")
            self.assertIn("$"+name,ui)
            self.assertNotIn("TODO",content)
            for heading in ["Purpose and activation","Required inputs","Permitted actions",
                            "Prohibited actions","Output","Validation"]:
                self.assertIn("## "+heading,body)
        self.assertEqual(len(descriptions),10)

    def test_all_recommended_commands_are_parseable(self):
        parser = manage.parser()
        seen = set()
        for path in (ROOT/"skills").glob("*/SKILL.md"):
            examples = re.findall(r"\x60python tools/manage\.py ([^\x60]+)\x60",path.read_text("utf-8"))
            self.assertTrue(examples, path)
            for command in examples:
                args = shlex.split(command.replace("STATUS","active"))
                parsed = parser.parse_args(args)
                seen.add(parsed.action)
                if parsed.action in {"inventory","register"}:
                    self.assertFalse(parsed.write)
        self.assertTrue({"verify","search","bootstrap","backup-check","recovery-test","task",
                         "register","test","db-check","duplicates","handover","checkpoint"} <= seen)
