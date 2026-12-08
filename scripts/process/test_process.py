import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import check
import guard


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def write(self, rel, text=""):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


class GuardTest(Base):
    def blocked(self, rel):
        return guard.decide(self.root, rel) is not None

    def test_locked_by_default(self):
        self.assertTrue(self.blocked("src/app.py"))
        self.assertTrue(self.blocked("docs/../src/app.py"))
        self.assertFalse(self.blocked("docs/product/04-prd.md"))
        self.assertFalse(self.blocked("README.md"))

    def test_authorized_but_guard_stays_protected(self):
        self.write(guard.MARKER)
        self.assertFalse(self.blocked("src/app.py"))
        for rel in (guard.MARKER, ".claude/settings.json", "scripts/process/guard.py"):
            self.assertTrue(self.blocked(rel), rel)

    def test_hook_exit_codes(self):
        script = Path(guard.__file__)
        for stdin, code in (("not json", 2),
                            (json.dumps({"cwd": str(self.root), "tool_input": {"file_path": "a.py"}}), 2),
                            (json.dumps({"cwd": str(self.root), "tool_input": {"file_path": "docs/a.md"}}), 0)):
            done = subprocess.run([sys.executable, str(script)], input=stdin, text=True,
                                  capture_output=True, env={})
            self.assertEqual(done.returncode, code, done.stderr)


class CheckTest(Base):
    def product(self, strategy):
        self.write("docs/product/PROJECT-PROFILE.md", "| Directory slug (`<product-slug>`) | demo |\n")
        self.write("docs/product/04-prd.md", "AC-001 and AC-002\n")
        self.write("docs/technical/demo/09-test-strategy.md", strategy)

    def test_complete_mapping_passes(self):
        self.product("| AC-001 | domain/unit |\n| AC-002 | ui-interaction |\n")
        self.assertEqual(check.run(self.root), [])

    def test_missing_duplicate_and_auxiliary_layers_fail(self):
        self.product("| AC-001 | typecheck |\n")
        self.assertEqual(len(check.run(self.root)), 2)
        self.product("| AC-001 | domain/unit |\n| AC-001 | domain/unit |\n| AC-002 | ui-interaction |\n")
        self.assertEqual(len(check.run(self.root)), 1)

    def test_empty_sketch_passes(self):
        self.assertEqual(check.run(self.root), [])

    def test_mirror_drift_and_sync(self):
        self.write(".agents/skills/x/SKILL.md", "a")
        self.write(".claude/skills/x/SKILL.md", "b")
        self.assertEqual(len(check.run(self.root)), 1)
        self.assertEqual(check.run(self.root, sync=True), [])


if __name__ == "__main__":
    unittest.main()
