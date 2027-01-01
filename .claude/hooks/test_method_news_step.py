"""候補収集が毎朝のダイジェストを止めないことと、設定の決まりの試験（外へ出ない）。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

HOOKS = Path(__file__).resolve().parent
ROOT = HOOKS.parent.parent
ORG = ROOT / ".companies" / "domain-tech-collection"
WRAPPER = HOOKS / "collect-method-news.sh"
WORKFLOW = ROOT / ".github" / "workflows" / "daily-digest-automation.yml"

# 代わりの収集の台本。引数の --out に書く中身と終了コードだけが違う
FAKE = """import sys, time
out = sys.argv[sys.argv.index("--out") + 1]
{body}
"""
ITEM = '{"items": [{"field": "erp", "title": "t", "url": "https://a.example/1", "lead": "l"}], "failed": []}'


class Wrapper(unittest.TestCase):
    def run_wrapper(self, body, timeout="30"):
        with tempfile.TemporaryDirectory() as t:
            fake, out = Path(t) / "fake.py", Path(t) / "c.json"
            fake.write_text(FAKE.format(body=body), encoding="utf-8")
            out.write_text(ITEM, encoding="utf-8")  # 前の回の残りを今回の結果にしない
            env = dict(os.environ, METHOD_COLLECTOR=str(fake), METHOD_TIMEOUT=timeout)
            p = subprocess.run(["bash", "-e", str(WRAPPER), str(out), "2027-01-01"], env=env, cwd=ROOT,
                               capture_output=True, text=True, timeout=60)
            return p, json.loads(out.read_text(encoding="utf-8"))

    def assert_empty_but_alive(self, p, data):
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(data["items"], [])
        self.assertIn("::warning::", p.stdout)

    def test_crash(self):
        p, data = self.run_wrapper("raise RuntimeError('boom')")
        self.assert_empty_but_alive(p, data)
        self.assertTrue(data["failed"])

    def test_zero_candidates(self):
        p, data = self.run_wrapper("""open(out, "w").write('{"items": [], "failed": []}'); sys.exit(2)""")
        self.assert_empty_but_alive(p, data)

    def test_broken_json(self):
        p, data = self.run_wrapper("""open(out, "w").write('{"items": [')""")
        self.assert_empty_but_alive(p, data)
        self.assertTrue(data["failed"])

    def test_timeout(self):
        p, data = self.run_wrapper("time.sleep(20)", timeout="1")
        self.assert_empty_but_alive(p, data)
        self.assertIn("時間切れ", data["failed"][0]["reason"])

    def test_success_keeps_the_result(self):
        p, data = self.run_wrapper(f"open(out, 'w').write({ITEM!r})")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(len(data["items"]), 1)
        self.assertNotIn("::warning::", p.stdout)


class Workflow(unittest.TestCase):
    def test_collect_step_cannot_stop_the_digest(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        start = text.index("- name: Collect method news candidates")
        step = text[start:text.index("- name:", start + 10)]
        self.assertIn("continue-on-error: true", step)
        self.assertIn("timeout-minutes:", step)
        self.assertIn("collect-method-news.sh", step)


class Settings(unittest.TestCase):
    def config(self):
        spec = importlib.util.spec_from_file_location("collect_method_news", HOOKS / "collect-method-news.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m.load_config(ORG / "masters" / "digest-method-keywords.tsv")

    def test_fields_map_to_the_four_new_sections(self):
        self.assertEqual({f["section"] for f in self.config()["fields"].values()}, {"A7", "A8", "A9", "A10"})

    def test_sites_we_do_not_use_are_not_fetched(self):
        c = self.config()
        for host in ("techblog.zozo.com", "monoist.itmedia.co.jp"):
            self.assertIn(host, c["deny"])
            self.assertFalse([q for q in c["queries"] if host in q["value"]])
        self.assertFalse([q for q in c["queries"] if "monoist" in q["value"].lower()])

    def test_zozo_is_not_listed_as_a_patrol_source(self):
        master = (ORG / "docs" / "info-source-master.md").read_text(encoding="utf-8")
        rows = [ln for ln in master.splitlines() if ln.startswith("|") and "https://techblog.zozo.com" in ln]
        self.assertEqual(rows, [])

    def test_skill_copies_are_identical(self):
        for rel in ("SKILL.md", "references/review-prompt.md"):
            a = ROOT / ".claude" / "skills" / "company-daily-digest" / rel
            b = ROOT / "plugins" / "cc-sier" / "skills" / "company-daily-digest" / rel
            self.assertEqual(a.read_bytes(), b.read_bytes(), rel)


if __name__ == "__main__":
    unittest.main()
