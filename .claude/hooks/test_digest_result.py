"""日次ダイジェストの、AI の段から書き込む段へ渡す 2 つのファイルの検査の試験（外へ出ない）。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parent / "digest-result.py"
ORG, DATE, TASK = "x", "2027-01-02", "20270102-073000-daily-digest-actions"
EMPTY = "該当する記事はありませんでした"


def digest(rows="| 1 | [題](https://a.example/1) | Zenn | 要約。 |", method=EMPTY, head=f"# 日次ダイジェスト {DATE}"):
    a = "".join(f"### A{n}. 節\n\n{method if n == 7 else EMPTY}\n\n" for n in (7, 8, 9, 10))
    return (f"{head}\n\n> **組織**: x\n\n## 本日のハイライト\n\n1. **題** — 文\n\n## A. 技術スタック\n\n### A1. 節\n\n"
            f"| # | 記事 | ソース | 要約 |\n|---|---|---|---|\n{rows}\n\n{a}## B. 小売ドメイン\n\n{EMPTY}\n\n"
            "## C. クロスドメイン分析\n\n### 1. 題\n\n文。\n\n## D. 巡回メタデータ\n\n" + "文。\n\n" * 30)


def task_log(**over):
    f = {"task_id": f'"{TASK}"', "org": f'"{ORG}"', "status": "completed", "completed": '"いつか"',
         "l1_gate": "pass", "l1_retries": "0", "l2_composite": "0.96", **over}
    return ("---\n" + "".join(f"{k}: {v}\n" for k, v in f.items() if v is not None) +
            '---\n\n## 実行計画\n文\n\n## judge\n\n```yaml\ntotal: 0.96\njudged_at: "いつか"\n```\n')


class Base(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root, self.box = Path(t.name) / "repo", Path(t.name) / "box"
        self.org = self.root / ".companies" / ORG
        self.md = self.org / "docs" / "daily-digest" / f"{DATE}.md"
        self.log = self.org / ".task-log" / f"{TASK}.md"
        for d in (self.md.parent, self.log.parent, self.box):
            d.mkdir(parents=True)
        self.out = Path(t.name) / "output"

    def tool(self, *args):
        self.out.write_text("")
        return subprocess.run([sys.executable, "-B", str(TOOL), *args, "--org", ORG, "--date", DATE, "--task-id", TASK],
                              cwd=self.root, env=dict(os.environ, GITHUB_OUTPUT=str(self.out)),
                              capture_output=True, text=True, timeout=30)

    def outputs(self):
        return dict(ln.split("=", 1) for ln in self.out.read_text().splitlines())


class Stage(Base):
    def test_only_the_two_files_are_taken_and_the_time_is_filled(self):
        self.md.write_text(digest())
        self.log.write_text(task_log())
        (self.md.parent / "extra.md").write_text("x")
        p = self.tool("stage", "--box", str(self.box), "--now", "2027-01-02T12:34:56+09:00")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(sorted(f.name for f in self.box.iterdir()), ["digest.md", "task-log.md"])
        text = (self.box / "task-log.md").read_text()
        self.assertIn('completed: "2027-01-02T12:34:56+09:00"', text)
        self.assertIn('judged_at: "2027-01-02T12:34:56+09:00"', text)
        self.assertNotIn("いつか", text)

    def test_a_missing_file_stops(self):
        self.md.write_text(digest())
        p = self.tool("stage", "--box", str(self.box))
        self.assertEqual(p.returncode, 1)
        self.assertIn("::error::task-log 未生成", p.stdout)


class L1(Base):
    def check(self, text, items=()):
        (self.box / "digest.md").write_text(text)
        (self.box / "task-log.md").write_text(task_log())
        cand, self.report = self.root / "c.json", self.root / "report.txt"
        cand.write_text(json.dumps({"items": list(items)}))
        p = self.tool("l1", "--box", str(self.box), "--candidates", str(cand), "--report", str(self.report))
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        return self.outputs()

    def test_good(self):
        self.assertEqual(self.check(digest()), {"l1": "pass", "again": "false"})

    def test_escaped_bar_in_a_title_is_good(self):
        self.assertEqual(self.check(digest(r"| 1 | [Pi 1.0 \| E](https://a.example/1) | はてブ | 文。 |"))["l1"], "pass")

    def test_bad_ones(self):
        for name, text in {
            "リンクなし": digest("| 1 | 題だけ | Zenn | 文。 |"),
            "http": digest("| 1 | [題](http://a.example/1) | Zenn | 文。 |"),
            "半角の括弧": digest("| 1 | [[速報] 題](https://a.example/1) | Zenn | 文。 |"),
            "リスト": digest("- [題](https://a.example/1) — 文。"),
            "見出し": digest().replace("## C. クロスドメイン分析", "## まとめ"),
            "順": digest().replace("## A. 技術スタック", "## 仮").replace("## B. 小売ドメイン", "## A. 技術スタック").replace("## 仮", "## B. 小売ドメイン"),
        }.items():
            with self.subTest(name):
                self.assertEqual(self.check(text), {"l1": "fail", "again": "true"})
                self.assertTrue(self.report.read_text().strip())

    def test_method_sections_ask_for_a_fix_but_never_fail_the_gate(self):
        rows = "| # | 記事 | ソース | 要約 |\n|---|---|---|---|\n| 1 | [【PM】題](https://a.example/9) | はてブ | 99件。 |"
        self.assertEqual(self.check(digest(method=rows)), {"l1": "pass", "again": "true"})
        self.assertEqual(self.check(digest().replace("### A9. 節", "")), {"l1": "pass", "again": "true"})


class Accept(Base):
    def accept(self, md=None, log=None):
        (self.box / "digest.md").write_text(digest() if md is None else md)
        (self.box / "task-log.md").write_text(task_log() if log is None else log)
        return self.tool("accept", "--box", str(self.box))

    def assert_refused(self, p):
        self.assertEqual(p.returncode, 1, p.stdout + p.stderr)
        self.assertIn("::error::", p.stdout)
        self.assertFalse(self.md.exists() or self.log.exists(), "断ったのに置いた")

    def test_good_is_placed_as_it_is(self):
        p = self.accept()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.md.read_text(), digest())
        self.assertEqual(self.log.read_text(), task_log())
        self.assertEqual(self.outputs(), {"l2_composite": "0.96"})

    def test_an_extra_file_is_refused(self):
        for name in ("extra.md", ".hidden", "sub/digest.md"):
            with self.subTest(name):
                f = self.box / name
                f.parent.mkdir(exist_ok=True)
                f.write_text("x")
                self.assert_refused(self.accept())
                f.unlink()
                if f.parent != self.box:
                    f.parent.rmdir()

    def test_a_link_is_refused(self):
        (self.box / "task-log.md").write_text(task_log())
        (self.box / "digest.md").symlink_to("/etc/hostname")
        self.assert_refused(self.tool("accept", "--box", str(self.box)))

    def test_a_missing_file_is_refused(self):
        (self.box / "digest.md").write_text(digest())
        self.assert_refused(self.tool("accept", "--box", str(self.box)))

    def test_bad_digests_are_refused(self):
        for name, md in {
            "別の日": digest(head="# 日次ダイジェスト 2027-01-01"),
            "長すぎる": digest() + "あ" * 400_000,
            "見出しの欠け": digest().replace("## D. 巡回メタデータ", ""),
            "制御文字": digest() + "\x1b[31m",
            "鍵の形": digest() + "sk-ant-" + "oat01-" + "a" * 40,
            "https でないリンク": digest() + "[x](ftp://a.example/)",
            "引用符のある URL": digest() + '[x](https://a.example/"b)',
        }.items():
            with self.subTest(name):
                self.assert_refused(self.accept(md=md))

    def test_bad_task_logs_are_refused(self):
        for name, log in {
            "別の仕事": task_log(task_id='"20270101-000000-other"'),
            "別の組織": task_log(org='"y"'),
            "頭が無い": "本文だけ\n",
            "鍵の形": task_log() + "ghs_" + "a" * 36,
        }.items():
            with self.subTest(name):
                self.assert_refused(self.accept(log=log))

    def test_html_in_the_digest_is_made_harmless(self):
        p = self.accept(md=digest("| 1 | [題](https://a.example/1) | Zenn | <img>の話。 |"))
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertNotIn("<img", self.md.read_text())
        self.assertIn("＜img", self.md.read_text())
        self.assertIn("::warning::", p.stdout)

    def test_a_score_that_is_not_a_number_is_not_passed_on(self):
        for bad in ("0.9 くらい", "0.9)x", "1e9", None):
            with self.subTest(bad):
                p = self.accept(log=task_log(l2_composite=bad))
                self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
                self.assertEqual(self.outputs(), {"l2_composite": ""})
                self.assertIn("::warning::", p.stdout)


if __name__ == "__main__":
    unittest.main()
