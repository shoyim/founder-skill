"""The tools must print UTF-8 even where the console default is a legacy code page (Windows)."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from _load import SKILLS_DIR, example


def run(args, cwd, stdin=None):
    env = dict(os.environ, PYTHONIOENCODING="cp1252")  # what a Windows pipe gets by default
    return subprocess.run([sys.executable] + args, cwd=cwd, env=env, input=stdin, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE)


class LegacyCodePage(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, "founder"))
        shutil.copy(example("founder-cfo", "example.json"), os.path.join(self.tmp, "founder", "numbers.json"))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_compile_check_prints_ticks(self):
        p = run([os.path.join(SKILLS_DIR, "founder-plan", "compile.py"), "--dir", "founder", "--check"], self.tmp)
        self.assertNotIn(b"UnicodeEncodeError", p.stderr)
        self.assertIn("✓", p.stdout.decode("utf-8"))

    def test_unit_economics_prints_accents(self):
        p = run([os.path.join(SKILLS_DIR, "founder-cfo", "unit_economics.py"), "founder/numbers.json"], self.tmp)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("café", p.stdout.decode("utf-8"))

    def test_panel_save_reads_utf8_stdin(self):
        panel = os.path.join(SKILLS_DIR, "founder-consumer", "panel.py")
        p = run([panel, "init", "--customer", example("founder-consumer", "customer.example.json"),
                 "--pitch", example("founder-consumer", "pitch.example.md"), "--n", "2", "--seed", "1"], self.tmp)
        self.assertEqual(p.returncode, 0, p.stderr)
        with open(os.path.join(self.tmp, "founder", "panel", "personas.json"), encoding="utf-8") as fh:
            pid = json.load(fh)[0]["id"]
        reason = "6,50 $ ✗ juda qimmat 🍵"  # outside cp1252
        reply = json.dumps({"id": pid, "buys": False, "reason_code": "price", "reason": reason}, ensure_ascii=False)
        p = run([panel, "save", pid], self.tmp, stdin=reply.encode("utf-8"))
        self.assertEqual(p.returncode, 0, p.stderr)
        with open(os.path.join(self.tmp, "founder", "panel", "answers", pid + ".json"), encoding="utf-8") as fh:
            self.assertEqual(json.load(fh)["reason"], reason)
