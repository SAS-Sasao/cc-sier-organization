"""TODO 同期の、AI の段から書き込む段へ渡す物の検査の試験（外へ出ない）。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HOOKS = Path(__file__).resolve().parent
ROOT = HOOKS.parent.parent
TOOL = HOOKS / "todo-result.py"
FILES = {
    "storcon-preparation-wbs.md": ".companies/domain-tech-collection/docs/secretary/storcon-preparation-wbs.md",
    "standardization-project-wbs.md": ".companies/standardization-initiative/docs/pm/projects/standardization-project-wbs.md",
    "proposal-std-wbs.md": ".companies/standardization-initiative/docs/pm/projects/proj-proposal-std/wbs.md",
}
WBS = """# WBS

## 3. 学習

| WBS | タスク | 期間 | 成果物 | Issue | ステータス |
|---|---|---|---|---|---|
| 3.1.1 | 基礎 [ ] の話 | W1 | メモ | — | [ ] |
| 3.1.2 | DB | W2 | 図 | #12 | [~] |
| 3.1.3 | 済み | W2 | 図 | — | [x] |

| 項目 | 内容 |
|---|---|
| 目的 | [ ] |
"""
STORCON = "storcon-preparation-wbs.md"
TOP = {"wbs_id": "3.1.2", "task": "DB", "org": "domain-tech-collection", "priority": 1, "type": "learning",
       "iteration": "W2", "reason": "理由"}


class Accept(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root, self.box, self.top = Path(t.name) / "repo", Path(t.name) / "box", Path(t.name) / "out" / "top-n.json"
        self.box.mkdir()
        self.top.parent.mkdir()
        for name, path in FILES.items():
            (self.root / path).parent.mkdir(parents=True)
            (self.root / path).write_text(WBS)
            (self.box / name).write_text(WBS)
        (self.box / "top-n.json").write_text(json.dumps([TOP], ensure_ascii=False))
        self.out = Path(t.name) / "output"

    def tool(self, *args):
        self.out.write_text("")
        return subprocess.run([sys.executable, "-B", str(TOOL), *args, "--box", str(self.box), "--top-n-file", str(self.top)],
                              cwd=self.root, env=dict(os.environ, GITHUB_OUTPUT=str(self.out)),
                              capture_output=True, text=True, timeout=30)

    def accept(self):
        p = self.tool("accept", "--top-n", "5")
        return p, dict(ln.split("=", 1) for ln in self.out.read_text().splitlines())

    def placed(self, name=STORCON):
        return (self.root / FILES[name]).read_text()

    def test_no_change(self):
        p, out = self.accept()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(out, {"applied": "0", "rejected": "0", "top_n": "1"})
        self.assertEqual(self.placed(), WBS)
        self.assertEqual(json.loads(self.top.read_text()), [TOP])

    def test_status_only_is_applied(self):
        new = WBS.replace("| — | [ ] |", "| — | [x] |").replace("| #12 | [~] |", "| #12 | [x] |")
        (self.box / STORCON).write_text(new)
        p, out = self.accept()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual((out["applied"], out["rejected"]), ("2", "0"))
        self.assertEqual(self.placed(), new)

    def test_anything_else_throws_the_file_away_and_tells(self):
        for name, new in {
            "ほかの列": WBS.replace("| メモ |", "| 別 |").replace("| — | [ ] |", "| — | [x] |"),
            "タスクの中の括弧": WBS.replace("基礎 [ ] の話", "基礎 [x] の話"),
            "別の表": WBS.replace("| 目的 | [ ] |", "| 目的 | [x] |"),
            "行の追加": WBS + "| 9.9.9 | x | W1 | y | — | [x] |\n",
            "行の削除": WBS.replace("| 3.1.3 | 済み | W2 | 図 | — | [x] |\n", ""),
            "済みを戻す": WBS.replace("| — | [x] |", "| — | [ ] |"),
            "知らない印": WBS.replace("| — | [ ] |", "| — | 完了 |"),
            "空白だけ": WBS.replace("| メモ |", "|  メモ |"),
            "最後の改行": WBS.rstrip("\n"),
            "空": "",
        }.items():
            with self.subTest(name):
                self.assertNotEqual(new, WBS)
                (self.box / STORCON).write_text(new)
                p, out = self.accept()
                self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
                self.assertEqual((out["applied"], out["rejected"]), ("0", "1"))
                self.assertEqual(self.placed(), WBS)
                self.assertIn("::warning::", p.stdout)

    def test_one_bad_file_does_not_stop_the_others(self):
        (self.box / STORCON).write_text("")
        good = WBS.replace("| — | [ ] |", "| — | [x] |")
        (self.box / "proposal-std-wbs.md").write_text(good)
        _, out = self.accept()
        self.assertEqual((out["applied"], out["rejected"]), ("1", "1"))
        self.assertEqual(self.placed("proposal-std-wbs.md"), good)

    def test_an_extra_file_or_a_link_stops_everything(self):
        (self.box / STORCON).write_text(WBS.replace("| — | [ ] |", "| — | [x] |"))
        (self.box / "extra").write_text("x")
        p, _ = self.accept()
        self.assertEqual(p.returncode, 1)
        self.assertEqual(self.placed(), WBS)
        (self.box / "extra").unlink()
        (self.box / "top-n.json").unlink()
        (self.box / "top-n.json").symlink_to("/etc/hostname")
        self.assertEqual(self.accept()[0].returncode, 1)
        self.assertFalse(self.top.exists())

    def test_a_bad_list_is_dropped_and_the_rest_goes_on(self):
        for name, text in {
            "壊れた JSON": "[",
            "配列でない": "{}",
            "多すぎる": json.dumps([TOP] * 6),
            "深い入れ子": "[" * 100_000,
            "長すぎる": json.dumps([dict(TOP, reason="あ" * 200_000)]),
            "項目が文字": '["x"]',
        }.items():
            with self.subTest(name):
                (self.box / "top-n.json").write_text(text)
                p, out = self.accept()
                self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
                self.assertEqual(out["top_n"], "0")
                self.assertFalse(self.top.exists())
                self.assertIn("::warning::", p.stdout)

    def test_a_missing_list_is_only_a_warning(self):
        (self.box / "top-n.json").unlink()
        p, out = self.accept()
        self.assertEqual((p.returncode, out["top_n"]), (0, "0"))

    def test_an_unknown_task_is_dropped_and_text_cannot_become_a_log_command(self):
        (self.box / "top-n.json").write_text(json.dumps([dict(TOP, wbs_id="9.9.9"), dict(TOP, reason="a\n::error::x", extra="y")]))
        _, out = self.accept()
        got = json.loads(self.top.read_text())
        self.assertEqual(out["top_n"], "1")
        self.assertEqual(set(got[0]), set(TOP))
        self.assertNotIn("\n", got[0]["reason"])

    def test_stage_takes_only_the_named_files(self):
        for f in self.box.iterdir():
            f.unlink()
        self.top.write_text("[]")
        (self.root / FILES[STORCON]).parent.joinpath("other.md").write_text("x")
        p = self.tool("stage")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual({f.name for f in self.box.iterdir()}, set(FILES) | {"top-n.json"})

    def test_the_real_files_can_be_read(self):
        for path in FILES.values():
            text = (ROOT / path).read_text()
            self.assertIn("| [ ] |", text, path)


if __name__ == "__main__":
    unittest.main()
