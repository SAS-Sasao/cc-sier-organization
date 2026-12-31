#!/usr/bin/env python3
"""撮影の検査（capture.mjs）が、1 画面に入らない図と、縮みすぎて読めない図を知らせるかを確かめる。

使い方: python3 tools/visual/test_capture.py（playwright が要る。capture-visual.sh を 1 度動かすと入る）
"""
import subprocess
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = """<!doctype html><html lang="ja"><meta charset="utf-8"><title>試し</title><style>
body{{margin:0}} .topbar{{height:49px}} .fig{{position:relative;padding:14px;border:1px solid}} .fig-zoom{{position:absolute;top:8px;right:10px}} .fig>svg{{display:block}}
@media (min-width:721px){{.fig>svg.fit{{max-height:calc(100vh - 89px)}}}}
@media (max-width:720px){{.fig{{overflow-x:auto}}}}
</style><div class="topbar"></div>{0}</html>"""


def fig(height: int, attrs: str, label: str = "試し", inner: str = "") -> str:
    return (f'<div class="fig"><svg viewBox="0 0 1084 {height}" {attrs} aria-label="{label}" '
            f'style="width:100%;min-width:1084px;max-width:1084px;height:auto"><rect width="9" height="9"/>{inner}</svg><button class="fig-zoom">拡大</button></div>')


def run(body: str) -> tuple:
    with tempfile.TemporaryDirectory() as t:
        (Path(t) / "a.html").write_text(PAGE.format(body), encoding="utf-8")
        r = subprocess.run(["node", str(HERE / "capture.mjs"), t, str(Path(t) / "out")], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr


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
        code, out = run(fig(1000, 'class="fit" data-name="14" data-min="7.5"'))
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"WARN .*箱の名前が 7\.5px")
        code, out = run(fig(1100, 'class="fit" data-name="14" data-min="7.5"'))
        self.assertEqual(code, 1)

    def test_名前の大きさが書いていない図は止まる(self):
        code, out = run(fig(400, 'class="fit"'))
        self.assertEqual(code, 1)
        self.assertIn("箱の名前の大きさ（data-name）が無い", out)

    def test_拡大のボタンが字に重なると止まる(self):
        code, out = run(fig(400, 'class="fit" data-name="14"', inner='<text x="1040" y="12" font-size="14">右上の字</text>'))
        self.assertEqual(code, 1)
        self.assertIn("「拡大」のボタンが図の字に重なる（試し: 右上の字）", out)


if __name__ == "__main__":
    unittest.main()
