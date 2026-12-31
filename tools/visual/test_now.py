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

    def test_検査は人の承認より前にある(self):
        """人が承認した後で、顧客名の残りが見つかる流れにしない。2 枚とも同じ順にする。"""
        def at(svg, name, low=0):
            return next((float(x), float(y)) for x, y, t in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]*)</text>', svg) if t == name and float(y) > low)
        x = [at(self.now, n, 800)[0] for n in ("渡す知識", "自動の検査", "人が PR で承認", "変換して登録", "AWS Glue", "次の案件が引く")]
        self.assertEqual(x, sorted(x, reverse=True))                      # 右から左へ読む
        self.assertLess(at(self.glue, "自動の検査")[1], at(self.glue, "人が PR で承認")[1])

    def test_右から左へ読む帯に番号がある(self):
        band = [t for y, t in re.findall(r'<text [^>]*?y="([\d.]+)"[^>]*>([^<]*)</text>', self.now) if float(y) > 794]
        self.assertEqual([n for n in "123456" if n not in band], [])
        self.assertTrue(any("右から左" in t for t in band))

    def test_将来像に使っている印が無い(self):
        t = words(self.glue)
        self.assertIn("将来像。まだ作っていない", t)
        self.assertEqual([x for x in t if x in ("使っている", "一部")], [])


class Text(unittest.TestCase):
    OLD = ("どれもまだ作っていない", "どちらの段もまだ作っていない", "AI 駆動開発の輪は、まだ作っていない",
           "直近（AI 駆動開発のブループリント）もまだ作っていない", "検査が入る前の 73 件")

    def test_古い断りが残っていない(self):
        left = [f"{p.relative_to(ERP)}: {w}" for p in sorted(ERP.rglob("*.md")) if p.name != "revision-history.md"
                for w in self.OLD if w in p.read_text(encoding="utf-8")]
        self.assertEqual(left, [])

    # Glue の業務文脈と検索は、東京で使えることを公式の表で確かめた（2027-01-01）
    TOKYO = re.compile(r"東京[^。、（]{0,16}(未確認|確かめていない|確認していない|見ていない)")
    LATER = ("implementation/", "system-implementation-design")           # 書き直しの後に直す頁

    @classmethod
    def old_glue(cls, text: str) -> list:
        """Glue の業務文脈・検索について、東京は未確認と書いた所。図の字は、同じ箱の前の 3 つと合わせて見る。"""
        out, figure = [], []
        for line in text.splitlines():
            t = re.findall(r"<text [^>]*>([^<]*)</text>", line)
            figure = (figure + t)[-4:] if t else []
            near = " ".join(figure) if t else line
            if cls.TOKYO.search(t[0] if t else line) and re.search(r"Glue|業務文脈|SearchAssets|AWS Context を除く", near) and "Entity Resolution" not in near:
                out.append((t[0] if t else line)[:80])
        return out

    def test_Glueが東京で使えることを未確認のままにしない(self):
        left = []
        for p in sorted(ERP.rglob("*.md")):
            name = str(p.relative_to(ERP))
            if p.name == "revision-history.md" or name.startswith(self.LATER):
                continue
            s = p.read_text(encoding="utf-8")
            if p.name == "verification-items.md":
                s = re.sub(r"(?ms)^## AI-.*?(?=^## (?!AI-))", "", s)
            left += [f"{name}: {x}" for x in self.old_glue(s)]
        self.assertEqual(left, [])

    def test_未確認の探し方が当たる物と当たらない物(self):
        box = '<text x="1">{0}</text>\n<text x="1">（東京は未確認）</text>'
        self.assertEqual(len(self.old_glue("業務文脈の機能が東京で使えるかは**未確認**")), 1)
        self.assertEqual(len(self.old_glue(box.format("SearchAssets → GetAsset"))), 1)
        self.assertEqual(self.old_glue(box.format("Entity Resolution")), [])
        self.assertEqual(self.old_glue("業務文脈は東京で使える"), [])


if __name__ == "__main__":
    unittest.main()
