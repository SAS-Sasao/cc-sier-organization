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


def gaps(svg: str) -> list:
    """字と、すぐ上にある札の下の端・箱の上の線との間（表示の px）。(間, 字, 相手) の並び。

    字の上の端は、頁の書体（BIZ UDPゴシック）の漢字の高さ 0.88 で見積もる（ブラウザで描いた字の実測に合わせた）。"""
    k = WIDE / float(re.search(r'viewBox="0 0 (\S+) ', svg)[1])
    num = lambda tag, name: float(re.search(rf' {name}="([-\d.]+)"', tag)[1])
    rect = lambda t: (num(t, "x"), num(t, "y"), num(t, "width"), num(t, "height"))
    tags = [rect(t) for t in re.findall(r'<rect [^>]*rx="9" fill="var\(--bg2\)" stroke="var\(--warn\)"[^>]*>', svg)]
    boxes = [rect(t) for t in re.findall(r'<rect [^>]*rx="4" fill="var\(--bg2\)"[^>]*>', svg)]
    out = []
    for head, body in re.findall(r"<text ([^>]*)>([^<]*)</text>", svg):
        if 'fill="var(--bg2)"' in head:                              # 丸い番号の中の字。箱の角に載せる物
            continue
        head, t = " " + head, unescape(body)
        size, x, y = num(head, "font-size"), num(head, "x"), num(head, "y")
        w = sum(size * (.64 if ord(c) < 0x2000 else 1) for c in t)
        x0 = x - {"start": 0, "middle": w / 2, "end": w}[re.search(r'text-anchor="(\w+)"', head)[1]]
        top, bottom = y - size * .88, y + size * .12
        for a, b, c, d in tags:                                     # 札の中の字は除く。横に離れていれば見ない
            if x0 < a + c + 2 / k and x0 + w > a - 2 / k and not (b < y < b + d):
                out.append((k * max(top - (b + d + .7), b - .7 - bottom), t, "札"))
        for a, b, c, d in boxes:
            if a < x0 + w / 2 < a + c and b < y < b + d:
                out.append((k * (top - b - .6), t, "箱の上の線"))
    return out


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
        for svg, limit in ((self.yoko, 620), (self.tate, 640)):
            w, h = map(float, re.search(r'viewBox="0 0 (\S+) (\S+)"', svg).groups())
            # 枠の余白 30 と切り替えのボタンの段 28 を足した高さ
            self.assertLessEqual(h * WIDE / w + 30 + 28, limit)

    def test_字が札と箱の線から2px以上離れている(self):
        for name, svg in (("横", self.yoko), ("縦", self.tate)):
            with self.subTest(name):
                near = [f"{t}（{to}まで {g:.1f}px）" for g, t, to in gaps(svg) if g < 2]
                self.assertEqual(near, [])

    def test_低い画面で縮む印が付いている(self):
        for svg in (self.yoko, self.tate):
            self.assertRegex(svg.split(">")[0], r' class="fit"')

    def test_idがぶつからない(self):
        ids = re.findall(r'\bid="([^"]+)"', self.yoko + self.tate)
        self.assertEqual([k for k, n in Counter(ids).items() if n > 1], [])


class Switch(unittest.TestCase):
    """切り替えの囲みは、どの図でも使える（名前と図を渡すだけ）。"""

    def test_囲みが頁の部品になる(self):
        from erp_parts import switch
        svg = '<svg viewBox="0 0 10 10" class="fit" role="img" aria-label="{0}" style="max-width:10px">\n  <path d="M0 0"/>\n</svg>'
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
        self.assertRegex(page, r"\.fig>svg\.fit\{[^}]*max-height:[^}]*100dvh")       # 画面の高さの上限


if __name__ == "__main__":
    unittest.main()
