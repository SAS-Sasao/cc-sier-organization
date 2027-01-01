"""generate-daily-digest-html.sh の試験。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "generate-daily-digest-html.sh"


def highlights(separator):
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / ".companies" / "x" / "docs" / "daily-digest"
        d.mkdir(parents=True)
        (d / "2027-01-01.md").write_text(
            f"# 日次ダイジェスト 2027-01-01\n\n## 本日のハイライト\n\n1. **題の一**{separator}本文の一\n2. **題の二**{separator}本文の二\n",
            encoding="utf-8")
        subprocess.run(["bash", str(SCRIPT), "x"], cwd=t, check=True, capture_output=True)
        page = (Path(t) / "docs" / "daily-digest" / "index.html").read_text(encoding="utf-8")
    return page[page.index('<div class="highlights-card card">'):].split("</div>")[0]


class HighlightSeparator(unittest.TestCase):
    def test_every_separator_becomes_one_dash(self):
        for separator in (" — ", " – ", " - ", " -- ", " --- ", " ―― "):
            with self.subTest(separator=separator):
                card = highlights(separator)
                self.assertIn("<li><strong>題の一</strong> — 本文の一</li>", card)
                self.assertIn("<li><strong>題の二</strong> — 本文の二</li>", card)


if __name__ == "__main__":
    unittest.main()
