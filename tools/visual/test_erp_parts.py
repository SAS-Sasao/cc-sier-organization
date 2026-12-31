#!/usr/bin/env python3
"""erp_parts.py の「製品の名前があるのにアイコンが無い」の検査が、落ちる例で止まるかを確かめる。
Claude のロゴが頁・図・道具に戻っていないことも見る。
文書の立ち位置の図（erp_docmap.py）の、文の位置と読み上げの文も見る。

使い方: python3 tools/visual/test_erp_parts.py
"""
import base64
import pathlib
import re
import unittest
import urllib.parse

from erp_docmap import doc_map, documents
from erp_parts import DG, PRODUCTS, SMALL_OK, Fig, product_icon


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


class ClaudeMark(unittest.TestCase):
    """Claude だけは会社のロゴを使わず、自作の絵と「Claude Code」（モデルの話なら「Claude」）の字で示す。"""

    # 会社のロゴ（Claude・Anthropic。Simple Icons 16.41.0）の線の書き出しと、塗りの色。空白・コンマ・大文字小文字の違いは無視して比べる。
    # 起こりやすい戻り方（前の部品・前の頁・汎用版の写し・画像の参照）を止める物で、桁を丸めた線や拡大した座標、中身が画像の PNG までは見つけない
    LOGOS = ("m4.7144 15.9555", "m17.3041 3.541", "#d97757")
    IMAGE = re.compile(r"simpleicons\.org/(?:claude|anthropic)\w*|[\w./-]*(?:claude|anthropic)[\w-]*\.(?:svg|png|webp|ico)", re.I)

    def logos(self, text: str) -> list:
        """text の中にあるロゴ。画像として埋め込んだ物（data URI）は中を開いて見る。"""
        text += "".join(base64.b64decode(m + "=" * (-len(m) % 4)).decode("utf-8", "ignore")
                        for m in re.findall(r"data:image/svg\+xml[^,\"']*;base64,([A-Za-z0-9+/]+)", text))
        flat = re.sub(r"[\s,]+", "", urllib.parse.unquote(text)).lower()
        return [x for x in self.LOGOS if re.sub(r"[\s,]+", "", x) in flat] + self.IMAGE.findall(text)

    def test_ロゴを見つける(self):
        svg = '<svg><path d="M 17.3041,3.541 h-3.67"/></svg>'
        for t in (svg, "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode(), "data:image/svg+xml," + urllib.parse.quote(svg)):
            self.assertEqual(["m17.3041 3.541"], self.logos(t), t)
        self.assertEqual([], self.logos('<path d="M4 5 H20"/>'))
        for t in ('<img src="https://cdn.simpleicons.org/claude">', '<image href="img/claude-logo.png"/>', "![x](anthropic.svg)"):
            self.assertTrue(self.logos(t), t)
        self.assertEqual([], self.logos('<a href="implementation/01-claude-code.html">Claude Code</a> <a href="https://code.claude.com/docs">'))

    def test_絵は自作でロゴを使わない(self):
        svg = product_icon("Claude", 0, 0)
        self.assertIn("<title>Claude</title>", svg)
        self.assertEqual([], self.logos(svg))

    def test_ほかの製品のアイコンは変えない(self):
        same = lambda svg: re.sub(r"\bic\d+", "ic", svg)          # 絵の中の ID は描くたびに番号が変わる
        for n in ("GitHub", "AWS", "Python"):
            self.assertEqual(same(DG.icon_svg(next(i for i in DG.icons()["icons"] if i["name"] == n), 0, 0, 22)), same(product_icon(n, 0, 0)), n)

    def test_絵だけで名前の字が無い図は止まる(self):
        self.assertIn("Claude の絵があるのに", errors(lambda f: f.box(0, 0, 200, 60, "担当", icon="Claude")))
        self.assertEqual("", errors(lambda f: f.box(0, 0, 200, 60, "担当", "Claude Code", icon="Claude")))

    def test_凡例で名前を示してもよい(self):
        def draw(f):
            f.box(0, 0, 200, 60, "担当", icon="Claude")
            f.legend(120, {"claude": "Claude Code"})
        self.assertEqual("", errors(draw))

    def test_頁と図の道具にロゴが無い(self):
        root = pathlib.Path(__file__).resolve().parents[2]
        files = [p for d in ("docs/erp", "tools/visual") for p in (root / d).rglob("*")
                 if p.suffix in (".md", ".html", ".svg", ".py", ".json", ".yaml") and "node_modules" not in p.parts and p.name != pathlib.Path(__file__).name]
        self.assertGreater(len(files), 100)
        # icons.yaml は汎用版の写しで、色の値とファイルの名前だけを持つ。絵は写さない（sync-harness.py の SKIP）
        got = {str(p.relative_to(root)): x for p in files if (x := self.logos(p.read_text(encoding="utf-8"))) and p.name not in ("icons.yaml", "sync-harness.py")}
        self.assertEqual({}, got)


class OneScreen(unittest.TestCase):
    """どの図も 1 画面に入る高さまで縮み、縮めた後も箱の名前が 9px 以上で読める。"""

    def head(self, **kw):
        f = Fig("T", 200, "試し", **kw)
        f.box(0, 0, 200, 60, "受注")
        f.box(0, 80, 200, 60, "出荷", size=13)
        return f.svg().split(">")[0]

    def test_何も書かなくても縮む印が付く(self):
        self.assertIn(' class="fit"', self.head())

    def test_一番小さい箱の名前の大きさを図に書く(self):
        self.assertIn(' data-name="13"', self.head())

    def test_箱の名前とアイコンの印に検査用の印を付ける(self):
        f = Fig("T", 200, "試し")
        f.box(0, 0, 200, 60, "受注", "補い")
        f.box(0, 80, 200, 60, "取引先", glyph="user_ext")
        svg = f.svg()
        self.assertEqual(["受注", "取引先"], re.findall(r'<text [^>]*class="nm"[^>]*>([^<]*)<', svg))
        self.assertEqual(["外"], re.findall(r'<text [^>]*class="mk"[^>]*>([^<]*)<', svg))
        self.assertIn('fill="var(--bg2)"', re.search(r'<text [^>]*class="mk"[^>]*>', svg)[0])      # 白の決め打ちだと、暗い表示の明るい丸に沈む

    def test_箱の部品を使わない図も名前に印を付ける(self):
        """ER 図のように、名前を字の部品で書く図。印が無いと、撮影の検査が一番小さい名前を見つけられない。"""
        f = Fig("T", 200, "試し")
        f.text(20, 40, "受注", 14, 700)
        f.text(20, 60, "1 件の注文", 12)
        f.text(20, 90, "凡例", 12, 700)
        self.assertEqual(["受注"], re.findall(r'<text [^>]*class="nm"[^>]*>([^<]*)<', f.svg()))

    def test_低い画面で名前が9pxを下回る高さで止まる(self):
        def tall(h):
            f = Fig("T", h, "試し")
            f.box(0, 0, 200, 60, "受注")
            try:
                f.check()
            except SystemExit as e:
                return str(e)
            return ""
        self.assertEqual("", tall(805))
        self.assertIn("9px を下回る", tall(806))

    # 9px を下回ってよい図と、その下限。ここは増やさない・下げない（減らすのと上げるのはよい）
    LIMIT = {"OV": 7.5, "OT": 7.5}

    def test_例外は増やせず下限も下げられない(self):
        self.assertEqual(set(), set(SMALL_OK) - set(self.LIMIT))
        for uid, (px, _) in SMALL_OK.items():
            self.assertGreaterEqual(px, self.LIMIT[uid], uid)

    def test_一番小さい箱の名前で下限を見る(self):
        f = Fig("T", 740, "試し")                      # 14px なら 9.8px に見えて入るが、12px は 8.4px になる
        f.box(0, 0, 200, 60, "受注")
        f.box(0, 80, 200, 60, "出荷", size=12)
        with self.assertRaises(SystemExit) as e:
            f.check()
        self.assertIn("9px を下回る: 8.4px", str(e.exception))

    def test_例外の図には一覧と照らす印を書く(self):
        f = Fig("OV", 200, "試し")
        f.box(0, 0, 200, 60, "受注")
        self.assertIn(' data-small="OV"', f.svg().split(">")[0])
        self.assertNotIn("data-small", self.head())

    def test_例外は決めた大きさまでしか小さくできない(self):
        for uid, (px, why) in SMALL_OK.items():
            with self.subTest(uid):
                self.assertTrue(4 < px < 9 and why)
        uid, (px, _) = next(iter(SMALL_OK.items()))
        f = Fig(uid, int(536 * 14 / px) + 40, "試し")
        f.box(0, 0, 200, 60, "受注")
        with self.assertRaises(SystemExit):
            f.check()

    def test_例外は全体イメージ詳細の2つの版だけ(self):
        self.assertEqual({"OV", "OT"}, set(SMALL_OK))

    def test_広く組んだ図は頁の幅いっぱいに出る(self):
        def wide(w, h):
            f = Fig("T", h, "試し", width=w)
            f.box(0, 0, 200, 60, "受注")
            try:
                f.check()
            except SystemExit as e:
                return str(e)
            return ""
        self.assertEqual("", wide(1600, 740))
        self.assertIn("左右が空く", wide(1300, 760))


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
