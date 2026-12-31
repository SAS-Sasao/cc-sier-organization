#!/usr/bin/env python3
"""撮影の検査（capture.mjs）が、1 画面に入らない図と、縮みすぎて読めない図を知らせるかを確かめる。

使い方: python3 tools/visual/test_capture.py（playwright が要る。capture-visual.sh を 1 度動かすと入る）
"""
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOOK = (HERE.parents[1] / ".claude/hooks/generate-erp-html.sh").read_text(encoding="utf-8")


def part(name: str) -> str:
    """頁を作る道具から、実際に使う CSS か JavaScript を取り出す。"""
    return re.search(rf'^{name} = """(.*?)"""', HOOK, flags=re.S | re.M)[1]


FIT = part("FIT_CSS")
ROOM = part("ROOM_CSS") if "ROOM_CSS = " in HOOK else ""
PAGE = """<!doctype html><html lang="ja"><meta charset="utf-8"><title>試し</title><style>@STYLE@ @FIT@ @SWITCH@</style>
<div class="wrap"><div class="topbar" style="height:49px"></div><p>本文</p>@BODY@</div>@JS@</html>"""


def fig(height: int, attrs: str, label: str = "試し", inner: str = "", size: float = 14, width: int = 1084) -> str:
    frame = '"fig"' if width == 1084 else f'"fig wide" style="--vb:{width}"'
    return (f'<div class={frame}><svg fill="var(--text)" viewBox="0 0 {width} {height}" {attrs} role="img" aria-label="{label}" '
            f'style="width:100%;min-width:1084px;max-width:1084px;height:auto"><text x="20" y="40" font-size="{size}" font-weight="700" class="nm">受注</text>{inner}</svg></div>')


def switch(*figs) -> str:
    return f'<div class="fig-switch" data-labels="{"|".join("横縦"[:len(figs)])}">{"".join(figs)}</div>'


def run(body: str, fit: str = FIT) -> tuple:
    page = PAGE
    for k, v in (("@STYLE@", part("STYLE")), ("@FIT@", fit), ("@SWITCH@", part("SWITCH_CSS")), ("@BODY@", body), ("@JS@", part("ZOOM_JS") + part("SWITCH_JS"))):
        page = page.replace(k, v)
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "a.html").write_text(page, encoding="utf-8")
        r = subprocess.run(["node", str(HERE / "capture.mjs"), t, str(Path(t) / "out")], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr


OV = '<defs><marker id="aOV"></marker></defs>'         # 例外の図（全体イメージ詳細の横の版。下限 7.5px）の印


class OneScreen(unittest.TestCase):
    def test_縮む図は通る(self):
        code, out = run(fig(800, 'class="fit" data-name="14"'))
        self.assertEqual((code, "FAIL" in out, "WARN" in out), (0, False, False), out)

    def test_縮む印が無い背の高い図は両方の画面で止まる(self):
        code, out = run(fig(800, 'data-name="14"', "背の高い図"))
        self.assertEqual(code, 1)
        for v in ("1366×625", "1536×785"):
            self.assertRegex(out, rf"FAIL a\.html \[{v}\] 図「背の高い図」が 1 画面に入らない")

    def test_小さい画面だけで入らない図も止まる(self):
        code, out = run(fig(600, 'data-name="14"'))
        self.assertEqual(code, 1)
        self.assertIn("[1366×625] 図「試し」が 1 画面に入らない", out)
        self.assertNotIn("[1536×785] 図", out)

    def test_縮めて名前が9pxを下回ると止まる(self):
        code, out = run(fig(1000, 'class="fit" data-name="14"'))
        self.assertEqual(code, 1)
        self.assertIn("箱の名前が 7.5px", out)

    def test_例外は知らせるだけで決めた大きさを下回ると止まる(self):
        code, out = run(fig(1000, 'class="fit" data-name="14" data-small="OV"', inner=OV))
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"WARN .*箱の名前が 7\.5px")
        code, out = run(fig(1100, 'class="fit" data-name="14" data-small="OV"', inner=OV))
        self.assertEqual(code, 1)

    def test_名前の大きさが書いていない図は止まる(self):
        code, out = run(fig(400, 'class="fit"'))
        self.assertEqual(code, 1)
        self.assertIn("箱の名前の大きさ（data-name）が無い", out)

    def test_拡大のボタンが字に重なると止まる(self):
        code, out = run(fig(400, 'class="fit" data-name="14"', inner='<text x="1026" y="12" font-size="14">右上の字</text>'))
        self.assertEqual(code, 1)
        self.assertIn("「拡大」のボタンが図の字に重なる（試し: 右上の字）", out)

    def test_上に余白の無い図は狭い画面でボタンの段が空く(self):
        """図の上の端まで字がある図（viewBox が 0 から始まる）。狭い画面では横に送って見るので、どの字もボタンの下に来うる。"""
        body = fig(400, 'class="fit" data-name="14"', inner="".join(f'<text x="{x}" y="14" font-size="14">上の端の字</text>' for x in range(0, 900, 90)))
        code, out = run(body, FIT + ROOM)
        self.assertEqual(code, 0, out)

    def test_上の帯と枠を足すと入らない図は止まる(self):
        code, out = run(fig(560, 'data-name="14"'))           # 図だけなら 560px、枠を足して 590px、上の帯も足して 639px
        self.assertEqual(code, 1, out)
        self.assertIn("[1366×625] 図「試し」が 1 画面に入らない（上の帯を含めて 639px）", out)

    def test_切り替えのボタンを足すと入らない図は止まる(self):
        one = fig(530, 'data-name="14"')                      # ボタンが無ければ 609px
        self.assertEqual(run(one)[0], 0)
        code, out = run(switch(one, fig(300, 'data-name="14"', "2 つ目")))
        self.assertEqual(code, 1, out)
        self.assertIn("[1366×625] 図「試し」が 1 画面に入らない", out)

    def test_切り替えで隠れている図も測る(self):
        code, out = run(switch(fig(300, 'data-name="14"'), fig(800, 'data-name="14"', "2 つ目")))
        self.assertEqual(code, 1, out)
        self.assertIn("図「2 つ目」が 1 画面に入らない", out)

    def test_名前が9pxに少し足りない図も止まる(self):
        code, out = run(fig(883, 'class="fit" data-name="14"'))
        self.assertEqual(code, 1, out)
        self.assertIn("箱の名前が 8.5px", out)

    def test_例外の一覧に無い図は例外を名乗れない(self):
        for uid, inner in (("ZZ", '<defs><marker id="aZZ"></marker></defs>'), ("OV", "")):       # 一覧に無い図・一覧の図のふり
            with self.subTest(uid):
                code, out = run(fig(1000, f'class="fit" data-name="14" data-small="{uid}"', inner=inner))
                self.assertEqual(code, 1, out)
                self.assertIn("例外の一覧（small-ok.json）に無い", out)

    def test_書いた名前の大きさが実際の字と違うと止まる(self):
        code, out = run(fig(1500, 'class="fit" data-name="40"'))
        self.assertEqual(code, 1, out)
        self.assertIn("data-name=40 の太字が図に無い", out)

    def test_12より小さい字がある図は止まる(self):
        code, out = run(fig(400, 'class="fit" data-name="14"', inner='<text x="20" y="80" font-size="6">小さい字</text>'))
        self.assertEqual(code, 1, out)
        self.assertIn("12px より小さい字", out)

    def small(self, inner: str) -> tuple:
        return run(fig(400, 'class="fit" data-name="14"', inner=inner))

    def test_アイコンの印だけは小さくてよい(self):
        icon = '<g><rect width="10" height="10"/><text x="20" y="80" font-size="7" class="mk">外</text></g>'       # 社外の人の印。意味は凡例にある
        code, out = self.small(icon)
        self.assertEqual(code, 0, out)
        for name, bad in (("印の名乗りが無い 1 文字", icon.replace(' class="mk"', "")), ("2 文字の印", icon.replace("外", "社外")),
                          ("囲みの外の 1 文字", icon.replace("<g>", "").replace("</g>", ""))):
            with self.subTest(name):
                self.assertEqual(self.small(bad)[0], 1)

    def test_一部だけ小さい字と縮める変形も止まる(self):
        for name, bad in (("tspan", '<text x="20" y="80" font-size="14">大きい<tspan font-size="6">小さい</tspan></text>'),
                          ("変形", '<g transform="scale(0.4)"><text x="50" y="200" font-size="14">縮めた字</text></g>')):
            with self.subTest(name):
                code, out = self.small(bad)
                self.assertEqual(code, 1, out)
                self.assertIn("12px より小さい字", out)

    def test_一番小さい箱の名前より大きく書くと止まる(self):
        code, out = self.small('<text x="20" y="80" font-size="12" font-weight="700" class="nm">出荷</text>')
        self.assertEqual(code, 1, out)
        self.assertIn("一番小さい箱の名前は 12px", out)

    def test_広い画面では横長の図を本文より広く見せる(self):
        one = fig(700, 'class="fit" data-name="14"', width=1600)
        code, out = run(one)
        self.assertEqual(code, 0, out)
        code, out = run(one, FIT.split("/* 広い画面")[0])
        self.assertEqual(code, 1, out)
        self.assertIn("[1536×785] 図「試し」が広い画面でも本文の幅のまま", out)

    def test_縮めない画面では横長の図も14pxのまま横に送る(self):
        one = fig(700, 'class="fit" data-name="14"', width=1600)
        code, out = run(one, FIT.split("/* 縮めない画面")[0] + "/* 広い画面" + FIT.split("/* 広い画面")[-1])
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"\[1366×625・倍率 150%\] 図「試し」の字が大きくならない（14px の字が 14\.2px。縮めなければ 21\.0px）")
        self.assertIn("/* 縮めない画面", FIT)

    def test_広い画面でも文章の幅は広げない(self):
        code, out = run(fig(700, 'class="fit" data-name="14"', width=1600), FIT + "@media (min-width:1367px){.wrap{padding-left:32px;padding-right:32px}}")
        self.assertEqual(code, 1, out)
        self.assertIn("[1536×785] 文章の幅が", out)

    def test_拡大の初めの字は前の幅の図より小さくならない(self):
        """幅 1084 の図を画面の幅いっぱいに出した大きさが、横長に組み直す前の初めの大きさ。スマートフォンでも、頁の中より大きく出る。"""
        for width in (1084, 1684):
            with self.subTest(width):
                code, out = run(fig(700, 'class="fit" data-name="14"', width=width))
                self.assertEqual(code, 0, out)

    def test_拡大の初めと最大の字が小さいと止まる(self):
        one = fig(700, 'class="fit" data-name="14"', width=1684)
        code, out = run(one, FIT + "#figOverlay svg{width:100% !important}")                         # 図の幅を見ずに、画面の幅に合わせる
        self.assertEqual(code, 1, out)
        for at in ("1366×625", "1536×785", "390×844"):
            self.assertIn(f"[{at}] 図「試し」の「拡大」の初めの字が小さい", out)
        code, out = run(one, FIT + "#figOverlay svg{max-width:2600px !important}")                   # 初めは足りるが、それ以上はほとんど大きくならない
        self.assertEqual(code, 1, out)
        self.assertNotIn("初めの字が小さい", out)
        self.assertIn("[1366×625] 図「試し」の「拡大」の最大の字が小さい", out)

    def test_縮小しても図の全体が見えないと止まる(self):
        code, out = run(fig(700, 'class="fit" data-name="14"', width=1684), FIT + "#figOverlay svg{min-width:500px !important}")
        self.assertEqual(code, 1, out)
        self.assertIn("[390×844] 図「試し」が「縮小」を押し切っても画面の幅に入らない", out)

    def test_図の無い頁も白い紙の幅がそろう(self):
        code, out = run("", "")
        self.assertEqual(code, 0, out)
        code, out = run("", "@media (min-width:1367px){.wrap{max-width:1180px}}")
        self.assertEqual(code, 1, out)
        self.assertIn("[1536×785] 白い紙の幅が 1180px（ほかの頁は 1440px）", out)

    def test_幅1440の画面では紙の左右の余白を狭くする(self):
        """1366 と 1536 の間は、高さに余りがあって図の大きさが幅で決まる。余白が広いと、横長の図の字が前より小さくなる。"""
        code, out = run(fig(700, 'class="fit" data-name="14"', width=1600), FIT + "@media (min-width:1367px){.wrap{--sheet:min(100vw - 96px,1780px)}}")
        self.assertEqual(code, 1, out)
        self.assertIn("[1440×813] 白い紙の幅が 1344px（ほかの頁は 1400px）", out)

    def test_箱の名前の印が無い図は止まる(self):
        """印が無いと、一番小さい名前を見つけられない。"""
        code, out = run(fig(400, 'class="fit" data-name="14"').replace(' class="nm"', ""))
        self.assertEqual(code, 1, out)
        self.assertIn('図「試し」に箱の名前の印（class="nm"）が無い', out)

    def test_枠の外に置いた図は止まる(self):
        code, out = run('<figure><svg viewBox="0 0 300 1500" role="img" aria-label="枠の無い図" style="width:300px"></svg></figure>')
        self.assertEqual(code, 1, out)
        self.assertIn("図「枠の無い図」が図の枠（.fig）の外にある", out)

    def test_ブラウザの倍率を上げると字も大きくなる(self):
        one = fig(800, 'class="fit" data-name="14"')
        self.assertEqual(run(one)[0], 0)
        code, out = run(one, FIT.replace("(min-width:1125px) and (min-height:560px)", "(min-width:721px)"))
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"\[1366×625・倍率 150%\] 図「試し」の字が大きくならない")
        self.assertIn("(min-width:1125px) and (min-height:560px)", FIT)


class Readable(unittest.TestCase):
    """字と背景の明るさの比（WCAG 2.x の AA。4.5 以上）と、スマートフォンの幅での図の字。"""

    def test_背景に近い色の本文は止まる(self):
        code, out = run('<p style="color:#888;background:#999">薄い本文</p>')
        self.assertEqual(code, 1, out)
        self.assertRegex(out, r"FAIL a\.html \[desktop-light\] 字「薄い本文」の色が背景に近い（比 1\.\d+")

    def test_図の箱の塗りに近い色の字は止まる(self):
        box = '<rect x="0" y="80" width="300" height="60" fill="#777"/><text x="20" y="115" font-size="14" fill="#666">沈む字</text>'
        code, out = run(fig(400, 'class="fit" data-name="14"', inner=box))
        self.assertEqual(code, 1, out)
        self.assertIn("字「沈む字」の色が背景に近い", out)

    def test_暗い表示だけで沈む字も止まる(self):
        code, out = run('<p style="color:#222;background:var(--bg2)">暗いと沈む</p>')
        self.assertEqual(code, 1, out)
        self.assertIn("[desktop-dark] 字「暗いと沈む」", out)
        self.assertNotIn("[desktop-light] 字「暗いと沈む」", out)

    def test_止める境目は比4_5(self):
        for color, stop in (("#777777", True), ("#757575", False)):          # 白地で 4.48 と 4.60
            with self.subTest(color):
                code, out = run(f'<p style="color:{color};background:#fff">境目の字</p>')
                self.assertEqual((code, "字「境目の字」" in out), (int(stop), stop), out)

    def test_切り替えで隠れている図の薄い字も止まる(self):
        pale = '<text x="20" y="115" font-size="14" fill="var(--bg3)">隠れた薄い字</text>'
        code, out = run(switch(fig(400, 'class="fit" data-name="14"'), fig(400, 'class="fit" data-name="14"', inner=pale)))
        self.assertEqual(code, 1, out)
        self.assertIn("字「隠れた薄い字」", out)

    def test_透かした箱は下の色と重ねて判定する(self):
        def two(top): return ('<rect x="0" y="80" width="300" height="60" fill="#000"/>' + top +
                              '<text x="20" y="115" font-size="14" fill="#fff">重なりの字</text>')
        for name, top, stop in (("薄く透かした白", '<rect x="0" y="80" width="300" height="60" fill="#fff" fill-opacity=".1"/>', False),
                                ("濃い白", '<rect x="0" y="80" width="300" height="60" fill="#fff" fill-opacity=".9"/>', True),
                                ("組ごと透かした白", '<g opacity=".1"><rect x="0" y="80" width="300" height="60" fill="#fff"/></g>', False)):
            with self.subTest(name):
                code, out = run(fig(400, 'class="fit" data-name="14"', inner=two(top)))
                self.assertEqual((code, "字「重なりの字」" in out), (int(stop), stop), out)

    def test_透かして薄くした字も止まる(self):
        t = '<text x="20" y="115" font-size="14" %s>透かした字</text>'
        for name, body in (("本文", '<p style="opacity:.2">透かした字</p>'), ("図の字", fig(400, 'class="fit" data-name="14"', inner=t % 'opacity=".2"')),
                           ("塗り", fig(400, 'class="fit" data-name="14"', inner=t % 'fill-opacity=".2"')),
                           ("組", fig(400, 'class="fit" data-name="14"', inner='<g opacity=".2">' + t % "" + "</g>")),
                           ("一部だけ", fig(400, 'class="fit" data-name="14"', inner='<text x="20" y="115" font-size="14">濃い<tspan fill="var(--bg3)">透かした字</tspan></text>'))):
            with self.subTest(name):
                code, out = run(body)
                self.assertEqual(code, 1, out)
                self.assertIn("字「透かした字」", out)

    def test_箱の端をまたぐ字も止まる(self):
        half = '<rect x="0" y="80" width="40" height="60" fill="var(--text)"/><text x="20" y="115" font-size="14">端をまたぐ長い字の例</text>'
        code, out = run(fig(400, 'class="fit" data-name="14"', inner=half))
        self.assertEqual(code, 1, out)
        self.assertIn("字「端をまたぐ長い字の例」", out)

    def test_絵や色の移り変わりの上の字は測れないと知らせる(self):
        grad = '<defs><linearGradient id="g"><stop stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient></defs><rect x="0" y="80" width="300" height="60" fill="url(#g)"/>'
        pic = '<image x="0" y="80" width="300" height="60" href="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"/>'
        for name, under in (("色の移り変わり", grad), ("絵", pic)):
            with self.subTest(name):
                code, out = run(fig(400, 'class="fit" data-name="14"', inner=under + '<text x="20" y="115" font-size="14">上の字</text>'))
                self.assertEqual(code, 1, out)
                self.assertIn("字「上の字」の下が絵か色の移り変わりで、比を測れない", out)

    def test_絵文字だけの印は色を見ない(self):
        code, out = run('<p><span style="color:#999;background:#999">🔴</span></p>')
        self.assertEqual((code, "背景に近い" in out), (0, False), out)

    def test_頁の色の組は明暗のどちらでも読める(self):
        names = ("ok", "ng", "warn", "accent", "info", "muted", "accent2", "code")
        tint = "".join(f'<p style="color:var(--{n});background:color-mix(in srgb,var(--{n}) 15%,var(--bg3))">札 {n}</p>' for n in names)
        band = "".join(f'<p style="color:var(--{n});background:var(--bg4)">帯 {n}</p>' for n in names)
        code, out = run(tint + band + '<p style="color:var(--muted);background:color-mix(in srgb,var(--accent) 14%,var(--bg2))">段の補足</p>')
        self.assertEqual(code, 0, out)

    def test_全体を1枚で見せる図もスマートフォンでは字を縮めない(self):
        css = re.sub(r"\s+", " ", FIT)
        self.assertRegex(css, r"@media screen and \(max-width:6\d\dpx\)\{ \.fig\.wide>svg\.fit\[data-small\]\{min-width:calc\(var\(--vb\)\*1px\) !important;max-width:calc\(var\(--vb\)\*1px\) !important;\}")


if __name__ == "__main__":
    unittest.main()
