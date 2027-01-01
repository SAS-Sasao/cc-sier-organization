"""候補収集が毎朝のダイジェストを止めないことと、設定の決まりの試験（外へ出ない）。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import importlib.util
import json
import os
import shutil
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


    def test_how_many_candidates_and_how_much_text(self):
        body = "import json; open(out, 'w').write(json.dumps({'items': [], 'failed': [], 'argv': sys.argv}))"
        _, data = self.run_wrapper(body)
        argv = data.get("argv", [])
        self.assertEqual([argv[argv.index(k) + 1] for k in ("--top", "--lead") if k in argv], ["5", "900"])


def step_script(name):
    """workflow の step の run: を取り出す（標準の部品だけで読む）。"""
    lines = WORKFLOW.read_text(encoding="utf-8").split("\n")
    i = next(n for n, ln in enumerate(lines) if ln.strip() == f"- name: {name}")
    i = next(n for n in range(i, len(lines)) if lines[n] == "        run: |") + 1
    body = []
    while i < len(lines) and (not lines[i].strip() or lines[i].startswith(" " * 10)):
        body.append(lines[i][10:])
        i += 1
    return "\n".join(body) + "\n"


class VerifyStep(unittest.TestCase):
    """検証の段を、本番と同じ bash -e で流す。A7〜A10 の不備では止まらず、警告だけが出る。"""

    def run_step(self, sections):
        with tempfile.TemporaryDirectory() as t:
            repo, temp = Path(t) / "repo", Path(t) / "temp"
            org = repo / ".companies" / "x"
            for d in (org / "docs" / "daily-digest", org / ".task-log", repo / ".claude" / "hooks", temp):
                d.mkdir(parents=True)
            shutil.copy(HOOKS / "collect-method-news.py", repo / ".claude" / "hooks")
            git = ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.invalid"]
            subprocess.run(git + ["init", "-q"], check=True)
            subprocess.run(git + ["add", "-A"], check=True)
            subprocess.run(git + ["commit", "-qm", "base"], check=True)
            md = "\n".join(["# 日次ダイジェスト 2027-01-01", "## 本日のハイライト", "## A. 技術スタック", sections,
                            "## B. 小売ドメイン", "## C. クロスドメイン分析", "## D. 巡回メタデータ"] + ["."] * 60)
            (org / "docs" / "daily-digest" / "2027-01-01.md").write_text(md, encoding="utf-8")
            (org / ".task-log" / "t.md").write_text("l1_gate: pass\nl2_composite: 0.90\n", encoding="utf-8")
            (temp / "method-candidates.json").write_text(ITEM, encoding="utf-8")
            (temp / "step.sh").write_text(step_script("Verify output & enforce scope"), encoding="utf-8")
            env = dict(os.environ, ORG_SLUG="x", DATE_JST="2027-01-01", TASK_ID="t", RUNNER_TEMP=str(temp),
                       GITHUB_OUTPUT=str(temp / "out"))
            return subprocess.run(["bash", "-e", str(temp / "step.sh")], env=env, cwd=repo,
                                  capture_output=True, text=True, timeout=60)

    def assert_warns_and_passes(self, p, warning):
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn(warning, p.stdout)
        self.assertIn("verify OK", p.stdout)

    def test_rows_that_disagree_with_the_candidates_only_warn(self):
        rows = "".join(f"### A{n}. x\n\n該当する記事はありませんでした\n\n" for n in (8, 9, 10))
        row = "| 1 | [t](https://a.example/made-up) | s | 99件。 |"
        p = self.run_step(f"### A7. x\n\n{row}\n\n{rows}")
        self.assert_warns_and_passes(p, "::warning::A7〜A10 に候補と食い違う行があります")

    def test_missing_headings_only_warn(self):
        p = self.run_step("### A1. x")
        self.assert_warns_and_passes(p, "::warning::見出しがありません")


class Workflow(unittest.TestCase):
    def test_collect_step_cannot_stop_the_digest(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        start = text.index("- name: Collect method news candidates")
        step = text[start:text.index("- name:", start + 10)]
        self.assertIn("continue-on-error: true", step)
        self.assertIn("timeout-minutes:", step)
        self.assertIn("collect-method-news.sh", step)


class PromptRules(unittest.TestCase):
    """AI への指示のうち、毎朝の実行を止めないための決め。"""

    SKILLS = [ROOT / base / "skills" / "company-daily-digest" for base in (".claude", "plugins/cc-sier")]

    def instructions(self):
        return [WORKFLOW] + [d / "SKILL.md" for d in self.SKILLS]

    def assert_everywhere(self, paths, phrase):
        for p in paths:
            with self.subTest(str(p.relative_to(ROOT)), phrase=phrase):
                self.assertIn(phrase, p.read_text(encoding="utf-8"))

    def test_missing_headings_are_added_and_never_fail_the_gate(self):
        self.assert_everywhere(self.instructions(), "見出しが無ければ「該当する記事はありませんでした」の行と一緒に足す")
        self.assert_everywhere(self.instructions(), "どれも L1 の不合格の理由にしない")

    def test_status_of_the_collection_in_chapter_d(self):
        self.assert_everywhere(self.instructions(), "items も failed も空なら「0件」")
        self.assert_everywhere(self.instructions(), "候補の JSON が無ければ「失敗」")

    def test_rows_with_findings_are_removed_without_a_third_scoring(self):
        paths = self.instructions() + [d / "references" / "review-prompt.md" for d in self.SKILLS]
        self.assert_everywhere(paths, "直そうとせずに外す")
        for p in paths:
            self.assertNotIn("採点し直す", p.read_text(encoding="utf-8"), str(p.relative_to(ROOT)))

    def test_the_whole_candidate_file_is_read(self):
        paths = self.instructions() + [d / "references" / "review-prompt.md" for d in self.SKILLS]
        self.assert_everywhere(paths, "offset と limit で最後まで読む")


class Settings(unittest.TestCase):
    def config(self):
        spec = importlib.util.spec_from_file_location("collect_method_news", HOOKS / "collect-method-news.py")
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m.load_config(ORG / "masters" / "digest-method-keywords.tsv")

    def test_fields_map_to_the_four_new_sections(self):
        self.assertEqual({f["section"] for f in self.config()["fields"].values()}, {"A7", "A8", "A9", "A10"})

    def test_no_query_is_listed_twice(self):
        queries = [(q["kind"], q["value"]) for q in self.config()["queries"]]
        self.assertEqual(sorted(q for q in set(queries) if queries.count(q) > 1), [])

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
