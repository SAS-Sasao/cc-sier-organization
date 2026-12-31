#!/usr/bin/env python3
"""いまの汎用版の形（図 A-36）と、知識を AWS Glue へ渡す仕組み（図 A-37）を確かめる。

使い方: python3 tools/visual/test_now.py
"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ERP = ROOT / "docs/erp"
WIDE = 1084          # 頁の本文の幅
sys.path.insert(0, str(Path(__file__).resolve().parent))


def block(page: str, did: str) -> str:
    """頁の図の印の間にある図。"""
    s = (ERP / f"{page}.md").read_text(encoding="utf-8")
    m = re.search(rf"<!-- diagram:{did} -->\n\n(.*?)\n\n<!-- /diagram:{did} -->", s, re.S)
    return m[1] if m else ""


def words(svg: str) -> list:
    return re.findall(r"<text [^>]*>([^<]*)</text>", svg)


class Figures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from erp_figs_now import glue_future, now_loops
        cls.now, cls.glue = now_loops(), glue_future()

    def test_頁の図が作図の元と同じ(self):
        """同じ図を何頁に載せても、片方だけ古くなるのを止める。"""
        for did, svg in (("a-36", self.now), ("a-37", self.glue)):
            pages = [str(p.relative_to(ERP))[:-3] for p in sorted(ERP.rglob("*.md")) if f"<!-- diagram:{did} -->" in p.read_text(encoding="utf-8")]
            self.assertIn("architecture/06-ai-driven-future", pages)
            for page in pages:
                with self.subTest(page=page, did=did):
                    self.assertTrue(block(page, did) == svg, "図が無いか、作図の元とずれている（gen-erp-diagrams.py を回す）")

    def test_1画面に収まり箱の名前が9px以上(self):
        for svg in (self.now, self.glue):
            w, h = map(float, re.search(r'viewBox="0 \S+ (\S+) (\S+)"', svg).groups())
            self.assertLessEqual(h * WIDE / w, 535)                     # 1366×768 の画面で、上の帯と枠を引いた高さ
            self.assertGreaterEqual(15.5 * WIDE / w, 9)
            self.assertRegex(svg.split(">")[0], r' class="fit"')
            self.assertIn('font-size="15.5"', svg)

    def test_3つの輪と起動の印が見える(self):
        t = words(self.now)
        for head in ("内の輪", "中の輪", "外の輪"):
            self.assertTrue(any(x.startswith(head) for x in t), head)
        self.assertIn("自動は 0 回", t)                                   # 全部が自動に見えないこと
        for s in ("使っている", "一部", "これから"):
            self.assertGreaterEqual(t.count(s), 2, s)                     # 凡例のほかにも使っている

    def test_将来像に使っている印が無い(self):
        t = words(self.glue)
        self.assertIn("将来像。まだ作っていない", t)
        self.assertEqual([x for x in t if x in ("使っている", "一部")], [])


class Text(unittest.TestCase):
    OLD = ("どれもまだ作っていない", "どちらの段もまだ作っていない", "AI 駆動開発の輪は、まだ作っていない")

    def test_古い断りが残っていない(self):
        left = [f"{p.relative_to(ERP)}: {w}" for p in sorted(ERP.rglob("*.md")) if p.name != "revision-history.md"
                for w in self.OLD if w in p.read_text(encoding="utf-8")]
        self.assertEqual(left, [])


if __name__ == "__main__":
    unittest.main()
