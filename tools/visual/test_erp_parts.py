#!/usr/bin/env python3
"""erp_parts.py の「製品の名前があるのにアイコンが無い」の検査が、落ちる例で止まるかを確かめる。
文書の立ち位置の図（erp_docmap.py）の、文の位置と読み上げの文も見る。

使い方: python3 tools/visual/test_erp_parts.py
"""
import unittest

from erp_docmap import doc_map, documents
from erp_parts import PRODUCTS, Fig, product_icon


def errors(draw) -> str:
    f = Fig("T", 200, "試し")
    draw(f)
    try:
        f.check()
    except SystemExit as e:
        return str(e)
    return ""


class ProductIcon(unittest.TestCase):
    def test_名前の製品にアイコンが無いと止まる(self):
        self.assertIn("アイコンが無い: GitHub（GitHub）", errors(lambda f: f.box(0, 0, 200, 60, "GitHub")))

    def test_補いの字の製品も見る(self):
        self.assertIn("Amazon Aurora", errors(lambda f: f.box(0, 0, 200, 60, "データ", "Aurora に置く")))

    def test_二つのうち一つだけでも止まる(self):
        got = errors(lambda f: f.box(0, 0, 260, 60, "Aurora PostgreSQL", icon="PostgreSQL"))
        self.assertIn("（Amazon Aurora）", got)

    def test_アイコンがあれば通る(self):
        self.assertEqual("", errors(lambda f: f.box(0, 0, 200, 60, "GitHub", icon="GitHub")))

    def test_理由を書けば外せて記録に残る(self):
        f = Fig("T", 200, "試し")
        f.box(0, 0, 200, 60, "GitHub", noicon="隣に同じ製品が並ぶ")
        f.check()
        self.assertEqual([("GitHub", "GitHub", "隣に同じ製品が並ぶ")], f.noicon)

    def test_要らない理由は残さない(self):
        self.assertIn("要らない noicon", errors(lambda f: f.box(0, 0, 200, 60, "受注", noicon="小さい")))

    def test_箱の外の太字(self):
        self.assertIn("太字", errors(lambda f: f.text(10, 40, "Claude Code", 14, 700)))

    def test_名前の途中の改行はつないで読む(self):
        self.assertEqual("", errors(lambda f: f.box(0, 0, 200, 70, "GitHub\nActions", icon="GitHub Actions")))
        self.assertIn("（GitHub Actions）", errors(lambda f: f.box(0, 0, 200, 70, "GitHub\nActions", icon="GitHub")))

    def test_横断のサービスと道具も見る(self):
        for t, n in (("CloudTrail", "AWS CloudTrail"), ("KMS", "AWS KMS"), ("前段は ALB", "Elastic Load Balancing"), ("IAM ロール", "AWS IAM"),
                     ("AWS WAF", "AWS WAF"), ("GuardDuty", "Amazon GuardDuty"), ("Playwright", "Playwright"), ("DuckDB", "DuckDB"),
                     ("CloudFormation", "AWS CloudFormation"), ("DynamoDB", "Amazon DynamoDB"), ("Aurora MySQL", "MySQL"),
                     ("Entity Resolution", "AWS Entity Resolution"), ("Fargate", "AWS Fargate")):
            self.assertIn(n, errors(lambda f: f.box(0, 0, 300, 60, t)), t)
        self.assertEqual("", errors(lambda f: f.box(0, 0, 300, 60, "SES・受託", "要員の提供")))

    def test_一覧の製品は全部アイコンを持つ(self):
        for _, n in PRODUCTS:
            self.assertIsNotNone(product_icon(n, 0, 0), n)

    def test_似た字では止まらない(self):
        self.assertEqual("", errors(lambda f: f.box(0, 0, 200, 60, "JavaScript", "ecsite と reactions")))


class DocMap(unittest.TestCase):
    def test_分けた頁は元の文書の説明が図の上にある(self):
        for d in documents().values():
            m = doc_map(d["slug"])
            fig, note = m.index("<svg "), m.index("**この文書**: " if d["parent"] else "</svg>")
            (self.assertLess if d["parent"] else self.assertGreater)(note, fig, d["slug"])

    def test_読み上げの文は太い枠の文書と合う(self):
        for d in documents().values():
            label = doc_map(d["slug"]).split('aria-label="')[1].split('"')[0]
            self.assertTrue(label.endswith("太い枠は、この頁の元の文書" if d["parent"] else "太い枠がこの文書"), d["slug"])


if __name__ == "__main__":
    unittest.main()
