#!/usr/bin/env python3
"""全体イメージ詳細（図 A-20）の横の版と縦の版が同じ中身か、切り替えの囲みが頁になるかを確かめる。

使い方: python3 tools/visual/test_overview.py
"""
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from collections import Counter
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WIDE = 1084          # 頁の本文の幅


def parts(svg: str) -> dict:
    """図の部品。字は、行の分け方が違ってもよいように 1 字ずつ数える（空白と、行のつなぎの「・」は除く）。"""
    text = "".join(unescape(t) for t in re.findall(r"<text [^>]*>([^<]*)</text>", svg))
    lines = re.findall(r'<path d="M[^"]*" fill="none" stroke="var\(--muted\)" stroke-width="1.6"([^>]*)/>', svg)
    return {
        "字": Counter(re.sub(r"[\s　・]", "", text)),
        "アイコン": Counter(re.findall(r"<title>([^<]*)</title>", svg)),
        "箱": len(re.findall(r'<rect [^>]*rx="4" fill="var\(--bg2\)"', svg)),
        "表の升": len(re.findall(r'rx="3" fill="[^"]*" stroke="var\(--border2\)"', svg)),
        "札": len(re.findall(r'rx="9" fill="var\(--bg2\)" stroke="var\(--warn\)"', svg)),
        "線": (len(lines), sum("dasharray" in x for x in lines), sum("marker-start" in x for x in lines)),
    }


class Overview(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from erp_figs_overview import overview_tate, overview_yoko
        cls.yoko, cls.tate = overview_yoko(), overview_tate()

    def test_横と縦で部品が同じ(self):
        a, b = parts(self.yoko), parts(self.tate)
        for k in a:
            with self.subTest(k):
                self.assertEqual(a[k], b[k])

    def test_1画面の高さに収まる(self):
        for svg in (self.yoko, self.tate):
            w, h = map(float, re.search(r'viewBox="0 0 (\S+) (\S+)"', svg).groups())
            # 枠の余白 30 と切り替えのボタンの段 28 を足して 620 まで
            self.assertLessEqual(h * WIDE / w + 30 + 28, 620)

    def test_idがぶつからない(self):
        ids = re.findall(r'\bid="([^"]+)"', self.yoko + self.tate)
        self.assertEqual([k for k, n in Counter(ids).items() if n > 1], [])


class Switch(unittest.TestCase):
    """切り替えの囲みは、どの図でも使える（名前と図を渡すだけ）。"""

    def test_囲みが頁の部品になる(self):
        from erp_parts import switch
        svg = '<svg viewBox="0 0 10 10" role="img" aria-label="{0}" style="max-width:10px">\n  <path d="M0 0"/>\n</svg>'
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "docs" / "erp"
            d.mkdir(parents=True)
            shutil.copy(ROOT / "docs/index.html", d.parent / "index.html")
            for n in ("requirements-deliverables.md", "open-questions.md"):       # 一覧の頁を作るのに要る
                shutil.copy(ROOT / "docs/erp" / n, d / n)
            (d / "a.md").write_text("# 試し\n\n前の文\n\n<!-- diagram:x -->\n\n" + switch(("横", svg.format("い")), ("縦", svg.format("ろ")))
                                    + "\n\n<!-- /diagram:x -->\n\n後の文\n", encoding="utf-8")
            subprocess.run(["bash", str(ROOT / ".claude/hooks/generate-erp-html.sh")], cwd=t, check=True, capture_output=True,
                           env={**os.environ, "CLAUDE_PROJECT_DIR": t})
            page = (d / "a.html").read_text(encoding="utf-8")
        m = re.search(r'<div class="fig-switch" data-labels="横\|縦">(.*?)</div>\s*</div>\s*<!-- /diagram:x -->', page, re.S)
        self.assertIsNotNone(m, "切り替えの囲みが無いか、閉じていない")
        self.assertEqual(m[1].count('<div class="fig">'), 2)
        self.assertIn("<p>後の文</p>", page)


if __name__ == "__main__":
    unittest.main()
