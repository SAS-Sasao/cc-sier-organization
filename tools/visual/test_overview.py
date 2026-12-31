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
import xml.etree.ElementTree as ET
from collections import Counter
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WIDE = 1084          # 頁の本文の幅


# 頁の書体（BIZ UDPゴシック）で、字が取る幅（字の大きさを 1 とする。ブラウザで測り、0.02 刻みに丸めた値）。ここに無い字は 1
WIDTHS = {
    "_": 0.3, "'i": 0.32, " ,.:;": 0.34, "l": 0.36, "!": 0.38, "j": 0.4, "I|": 0.44, "-": 0.48, "()*/^`frt~・「」（）": 0.5,
    "\"": 0.52, "[]{}": 0.54, "J": 0.56, "sz": 0.58, "Lv、。": 0.6, "1x": 0.62, "cy": 0.64, "ak": 0.66, "Feg": 0.68, "ETo": 0.7,
    "Sbdhnpqu": 0.72, "YZ": 0.74, "023456789KPRV": 0.76, "ABト": 0.78, "$?C\\イ": 0.8, "Xョ": 0.82, "+<=>DHNぅょィェォッドノャュヮヵ×": 0.84,
    "GUぇゥリヶ": 0.86, "Oくしゖァ": 0.88, "Qwぃっゃゅりゎエクタヌヒミレ": 0.9, "&ぁぉこじアコシソフムヲ": 0.92, "#うえらゕウオツニネマメヨン": 0.94,
    "mぐそとまんカケゴジスセゾチテナヘベペヤラロワヰー": 0.96, "@けごすちもよるろゔガキグゲサズゼダヅハビピブプホモユヱヴヺ": 0.98,
}
WIDTH = {c: w for cs, w in WIDTHS.items() for c in cs}


def width(t: str, size: float) -> float:
    return sum(size * WIDTH.get(c, 1) for c in t)


def squeeze(t: str) -> str:
    """行の分け方の違いを消す。"""
    return re.sub(r"[\s　・]", "", t)


def drawing(svg: str) -> dict:
    """図を、箱ごと・枠ごと・線ごと・升ごとの中身に戻す。横の版と縦の版で、場所と大きさのほかは同じになる。

    箱: 名前・補い・段の番号・札・アイコン・印・枠の線と塗り・入っている枠。線: 始まり・終わり・破線・両向き。
    見ていない物: 線に添えた言葉が、どの線の物か。"""
    top = 36                                                          # これより上は凡例と断り
    rects, texts, lines, icons, inner, dots = [], [], [], [], [], []
    pair = lambda s: tuple(map(float, re.findall(r"-?[\d.]+", s)[:2]))
    for e in ET.fromstring(svg):
        a, tag = e.attrib, e.tag
        look = tuple(a.get(k) for k in ("fill", "stroke", "stroke-width", "stroke-dasharray"))
        if tag == "rect":
            rects.append(((float(a["x"]), float(a["y"]), float(a["width"]), float(a["height"])), a.get("rx"), look))
        elif tag == "text":
            texts.append((float(a["x"]), float(a["y"]), a["text-anchor"], float(a["font-size"]), a["font-weight"], a["fill"], e.text))
        elif tag == "circle":
            dots.append((float(a["cx"]), float(a["cy"])))
        elif tag == "path" and (m := re.match(r"M(\S+),(\S+) A\S+?,(\S+) 0 0 1 (\S+),\S+ V(\S+)", a["d"])):      # 円柱
            x, y, ry, x1, y1 = map(float, m.groups())
            rects.append(((x, y - ry, x1 - x, y1 - y + 2 * ry), "db", look))
        elif tag == "path" and "transform" in a:
            inner.append((pair(a["transform"]), a["d"]))
        elif tag == "path" and a.get("fill") == "none" and (pts := [pair(q) for q in re.findall(r"[ML]\S+ \S+", a["d"])]):
            lines.append((pts, "破線" if a.get("stroke-dasharray") else "実線", "両向き" if "marker-start" in a else "片向き"))
        elif tag == "g":
            title, r = e.find(".//title"), e.find("rect")
            at = pair(a["transform"].split("(")[1]) if "transform" in a else (float(r.get("x")), float(r.get("y")))
            icons.append((at, title.text if title is not None else "".join(ET.tostring(c, "unicode") for c in e)))
    inside = lambda r, x, y, m=0: r[0] - m <= x <= r[0] + r[2] + m and r[1] - m <= y <= r[1] + r[3] + m
    rects = [r for r in rects if r[0][1] >= top - 1]
    tags = [(r, "".join(t[6] for t in texts if inside(r, t[0], t[1]))) for r, rx, _ in rects if rx == "9"]
    frames = [(r, look) for r, rx, look in rects if rx == "4" and look[0] in ("var(--bg3)", "var(--bg4)")]
    boxes = [(r, rx, look) for r, rx, look in rects if rx in ("4", "db") and (r, look) not in frames]
    tagged = lambda r: sorted(s for t, s in tags if r[0] <= t[0] + t[2] / 2 <= r[0] + r[2] and abs(t[1] + t[3] / 2 - r[1]) < 10)

    def title(r):
        """枠の名前: 箱の外の太字のうち、一番大きく、上にある物。"""
        t = [(-t[3], t[1], t[6]) for t in texts if t[4] == "700" and t[3] > 12 and t[5] != "var(--bg2)" and r[1] < t[1] < r[1] + 28
             and inside(r, t[0], t[1]) and not any(inside(b[0], t[0], t[1]) for b in boxes)]
        return squeeze(min(t)[2]) if t else "名前の無い枠"
    named = [(r, title(r), look) for r, look in frames]
    out = {"箱": [], "枠": [(n, look, tuple(tagged(r))) for r, n, look in named], "升": [], "線": []}
    ends = [(r, n) for r, n, _ in named]
    for r, rx, look in boxes:
        ts = sorted((t for t in texts if inside(r, t[0], t[1]) and not any(inside(g, t[0], t[1]) for g, _ in tags)), key=lambda t: (t[1], t[0]))
        say = lambda f: squeeze("".join(t[6] for t in ts if f(t)))
        name = say(lambda t: t[4] == "700" and t[5] != "var(--bg2)")
        frame = tuple(n for g, n, _ in sorted(named, key=lambda g: -g[0][2] * g[0][3]) if inside(g, r[0] + r[2] / 2, r[1] + r[3] / 2))
        nums = "".join(t[6] for t in sorted(texts, key=lambda t: t[1]) if t[5] == "var(--bg2)" and inside(r, t[0], t[1], 6))
        out["箱"].append((name, say(lambda t: t[4] != "700"), "段の番号 " + nums, tuple(tagged(r)), tuple(sorted(s for p, s in icons if inside(r, p[0] + 8, p[1] + 8))),
                         tuple(d for p, d in inner if inside(r, *p)), rx, look, frame))
        ends.append((r, "/".join((*frame[-1:], name))))
    for r, rx, look in rects:
        if rx == "3":
            out["升"].append((squeeze("".join(t[6] for t in texts if inside(r, t[0], t[1]))), look[0]))

    def touch(p):
        """線の端が辺に着いている、一番小さい箱か枠。円柱は上下のふちの丸みの分を見込む。"""
        hit = [(r[2] * r[3], n) for r, n in ends if inside(r, *p, 1.5)
               and (min(abs(p[0] - r[0]), abs(p[0] - r[0] - r[2])) < 1.6 or min(abs(p[1] - r[1]), abs(p[1] - r[1] - r[3])) < 9)]
        return min(hit)[1] if hit else None

    def on(p, pts):
        return any(min(a[0], b[0]) - 1 <= p[0] <= max(a[0], b[0]) + 1 and min(a[1], b[1]) - 1 <= p[1] <= max(a[1], b[1]) + 1 for a, b in zip(pts, pts[1:]))
    for pts, dash, both in lines:
        if max(p[1] for p in pts) < top:
            continue
        start = touch(pts[0]) or next((touch(q[0]) for q, *_ in lines if q is not pts and on(pts[0], q)), None)      # 途中で分かれる線は、元の線の始まり
        out["線"].append((start, touch(pts[-1]), dash, both))
    return out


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


def sides(svg: str) -> list:
    """箱の中の字と、右の線との間（表示の px）。(間, 字) の並び。"""
    k = WIDE / float(re.search(r'viewBox="0 0 (\S+) ', svg)[1])
    num = lambda tag, name: float(re.search(rf' {name}="([-\d.]+)"', tag)[1])
    boxes = [[num(t, n) for n in ("x", "y", "width", "height")] for t in re.findall(r'<rect [^>]*rx="4" fill="var\(--bg2\)"[^>]*>', svg)]
    for m in re.finditer(r'<path d="M(\S+),(\S+) A\S+ 0 0 1 (\S+),\S+ V(\S+)', svg):          # 円柱
        x, y, x1, y1 = map(float, m.groups())
        boxes.append([x, y, x1 - x, y1 - y])
    out = []
    for head, body in re.findall(r"<text ([^>]*)>([^<]*)</text>", svg):
        head, t = " " + head, unescape(body)
        x, y, w = num(head, "x"), num(head, "y"), width(t, num(head, "font-size"))
        right = x + {"start": w, "middle": w / 2, "end": 0}[re.search(r'text-anchor="(\w+)"', head)[1]]
        out += [(k * (a + c - .6 - right), t) for a, b, c, d in boxes if a < x < a + c and b < y < b + d]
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

    def test_横と縦で箱と枠と線が1つずつ同じ(self):
        a, b = drawing(self.yoko), drawing(self.tate)
        self.assertEqual((len(a["箱"]), len(a["升"])), (69, 20))                      # 取り出しそこねて、空どうしを比べていないこと
        self.assertEqual([x for x in a["線"] + b["線"] if None in x], [])           # どの線も、両端が箱か枠に着く
        self.assertEqual(a["升"], b["升"])                                        # 表は並びの順も同じ
        for k in ("箱", "枠", "線"):
            with self.subTest(k):
                x, y = Counter(a[k]), Counter(b[k])
                self.assertEqual((list((x - y).elements()), list((y - x).elements())), ([], []), "（横だけにある物, 縦だけにある物）")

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

    def test_字が箱の右の線から2px以上離れている(self):
        for name, svg in (("横", self.yoko), ("縦", self.tate)):
            with self.subTest(name):
                self.assertEqual([f"{t}（{g:.1f}px）" for g, t in sides(svg) if g < 2], [])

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

    def test_横長の図だけ広い枠に入る(self):
        svg = '<svg viewBox="0 -28 {0} 628" class="fit" role="img" aria-label="図" style="max-width:1084px">\n  <path d="M0 0"/>\n</svg>'
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "docs" / "erp"
            d.mkdir(parents=True)
            shutil.copy(ROOT / "docs/index.html", d.parent / "index.html")
            for n in ("requirements-deliverables.md", "open-questions.md"):
                shutil.copy(ROOT / "docs/erp" / n, d / n)
            (d / "a.md").write_text("# 試し\n\n" + svg.format(1684) + "\n\n文\n\n" + svg.format(1084) + "\n", encoding="utf-8")
            subprocess.run(["bash", str(ROOT / ".claude/hooks/generate-erp-html.sh")], cwd=t, check=True, capture_output=True,
                           env={**os.environ, "CLAUDE_PROJECT_DIR": t})
            page = (d / "a.html").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r'<div class="(fig[^"]*)"([^>]*)>\s*<svg viewBox="0 -28 (\d+)', page),
                         [("fig wide", ' style="--vb:1684"', "1684"), ("fig", "", "1084")])


if __name__ == "__main__":
    unittest.main()
