#!/usr/bin/env python3
"""台帳の頭に置く索引（build-ledger-index.py）を確かめる。

使い方: python3 tools/erp/test_ledger_index.py
"""
import contextlib
import importlib.util
import io
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
ERP = HERE.parents[1] / "docs/erp"
spec = importlib.util.spec_from_file_location("ledger", HERE / "build-ledger-index.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

HISTORY = """# 改版履歴

<!-- history:index -->
<!-- /history:index -->

## PM-01 PJ 運営ガイド（AI 駆動開発前提）

文書: [PJ 運営ガイド](pj-operation-guide.md)

| 日付 | 変更 | 指示・経緯 |
|---|---|---|
| — | 作成 | — |
| 2026-12-31 夕 | 図を替えた | — |
| 2026-12-10 | 切り出した | — |

## AI-03 インプリメント設計 03 GitHub

| 日付 | 変更 | 指示・経緯 |
|---|---|---|
| 2026-12-16 | 作成 | — |

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-17 |
"""

ITEMS = """# 確認事項一覧

<!-- items:index -->
<!-- /items:index -->

## AR-04 04 データモデル — 整理する枠

1. 一つ目
2. 二つ目（1. は数えない）

## AR-14 14 エンティティの一覧 — 引く

この頁はデータモデルから分けた。中身の確認事項は、上の「データモデル」の節の 1・3〜5 にある。

1. 一つ目

## LB-02 02 — 会計の基本

項目は無い。

## PM-08 図の描き方 — 決まり

この頁はデータモデルから分けた。中身の確認事項は、上の「データモデル」の節にある。

1. 一つ目
"""

DECIDED = """## 2. 決定済み

<!-- decided:index -->
<!-- /decided:index -->

| ID | 問い | 決定 | 決定日 | 決めた人 |
|---|---|---|---|---|
| D-10 | 1/31 の期限は何の期限か | 答え | 2026-12-15 | オーナー |
| D-06 | 残したまま出してよいか（旧 Q-9。[頁](a.md) §1） | 答え | 2026-12-07 | オーナー |

---
"""


class Index(unittest.TestCase):
    def test_改版履歴は文書の名前と最後の日付と件数を出す(self):
        t = L.history_index(HISTORY)
        self.assertIn("| [PJ 運営ガイド](#pm-01) | 2026-12-31 | 3 |", t)
        self.assertIn("| [インプリメント設計「GitHub」](#ai-03) | 2026-12-16 | 1 |", t)

    def test_確認事項は件数を出し無い頁は無しと書く(self):
        t = L.items_index(ITEMS)
        self.assertIn("| [データモデル](#ar-04) | 2 |", t)
        self.assertIn("| [ERP 入門「会計の基本」](#lb-02) | 無し |", t)

    def test_分けた頁は元の頁の節にある件数も出す(self):
        t = L.items_index(ITEMS)
        self.assertIn("| [エンティティの一覧](#ar-14) | 1（ほかに [データモデル](#ar-04) の節に 4） |", t)
        self.assertIn("| [図の描き方](#pm-08) | 1（ほかに [データモデル](#ar-04) の節） |", t)

    def test_読めない行や見出しがあれば止まる(self):
        """黙って落とすと、索引の件数だけが少なくなる。"""
        for bad in (HISTORY.replace("| 2026-12-10 |", "| 12/10 |"), HISTORY.replace("## AI-03 ", "## AI-03\u3000"), HISTORY.replace("## AI-03 ", "## AI-03—")):
            with self.assertRaises(SystemExit):
                L.history_index(bad)
        for bad in (DECIDED.replace("| D-10 |", "| **D-10** |"), DECIDED.replace("| D-10 |", "| D-100 |"), DECIDED.replace("## 2. 決定済み", "## 2. 決定")):
            with self.assertRaises(SystemExit):
                L.decided_index(bad)
        with self.assertRaises(SystemExit):
            L.items_index(ITEMS.replace("上の「データモデル」の節の", "上の「無い頁」の節の"))

    def test_頁の更新日を改版履歴の最後の日にそろえる(self):
        page = "| 作成日 | 2026-12-08 |\n| 更新日 | 2026-12-10 |\n"
        self.assertEqual(L.updated(page, "2027-01-01"), "| 作成日 | 2026-12-08 |\n| 更新日 | 2027-01-01 |\n")
        self.assertEqual(L.updated("| 作成日 | 2026-12-08 |\n", "2027-01-01"), "| 作成日 | 2026-12-08 |\n")
        self.assertEqual(L.updated(page, "—"), page)
        two = "| 更新日 | 例 |\n\n## この文書の管理\n\n" + page
        self.assertEqual(L.updated(two, "2027-01-01"), two.replace("2026-12-10", "2027-01-01"))

    def test_更新日が読めないか履歴より新しければ止まる(self):
        """履歴の行の書き忘れを、日付を戻して隠さない。"""
        for v in ("2027-01-05", "2026-12-10（図だけ）", "**2026-12-10**", "2026/12/10", ""):
            with self.assertRaises(SystemExit, msg=v):
                L.updated(f"| 更新日 | {v} |\n", "2027-01-01")
        with self.assertRaises(SystemExit):
            L.updated("| **更新日** | 2026-12-10 |\n", "2027-01-01")

    def test_先の日付が履歴にあれば止まる(self):
        with self.assertRaises(SystemExit):
            L.history_index(HISTORY.replace("| 2026-12-10 |", "| 2072-12-10 |"))

    def test_決定は番号の順に題だけを出す(self):
        t = L.decided_index(DECIDED)
        self.assertEqual(t.splitlines(), ["- D-06: 残したまま出してよいか", "- D-10: 1/31 の期限は何の期限か"])

    def test_飛び先の目印を見出しの直前に1つだけ置く(self):
        once = L.anchors(HISTORY)
        self.assertEqual(once, L.anchors(once))
        self.assertEqual(re.findall(r'<a id="([^"]+)"', once), ["pm-01", "ai-03"])
        self.assertRegex(once, r'<!-- 節の目印 --><a id="pm-01" [^\n]+</a>\n\n## PM-01 ')

    def test_印の間だけを書き換える(self):
        out = L.fill(HISTORY, "history:index", "中身")
        self.assertIn("<!-- history:index -->\n中身\n<!-- /history:index -->", out)
        self.assertEqual(out.replace("中身\n", ""), HISTORY)

    def test_印が無ければ止まる(self):
        with self.assertRaises(SystemExit):
            L.fill("印が無い文", "history:index", "中身")
        with self.assertRaises(SystemExit):
            L.fill(HISTORY * 2, "history:index", "中身")


class Dates(unittest.TestCase):
    def run_dates(self, page="| 文書 ID | **PM-01** |\n| 更新日 | 2026-12-01 |\n", name="a.md", extra=None):
        with tempfile.TemporaryDirectory() as d:
            erp = Path(d)
            (erp / "h.md").write_text(f"## PM-01 頁\n\n文書: [頁]({name})\n\n| 日付 | 変更 |\n|---|---|\n| 2026-12-10 | 直した |\n", encoding="utf-8")
            (erp / "a.md").write_text(page, encoding="utf-8")
            if extra:
                (erp / "b.md").write_text(extra, encoding="utf-8")
            with mock.patch.multiple(L, ERP=erp, HISTORY=erp / "h.md"):
                return {p.name: new for p, (_, new) in L.with_dates({}).items()}

    def test_古い頁だけを直す(self):
        self.assertIn("| 更新日 | 2026-12-10 |", self.run_dates()["a.md"])
        self.assertEqual(self.run_dates("| 文書 ID | **PM-01** |\n| 更新日 | 2026-12-10 |\n"), {})

    def test_頁と履歴の節が対にならなければ止まる(self):
        for kw in (dict(name="無い.md"), dict(page="| 文書 ID | **PM-02** |\n"), dict(extra="| 文書 ID | **PM-03** |\n")):
            with self.assertRaises(SystemExit, msg=str(kw)):
                self.run_dates(**kw)

    def test_書き出しは更新日も通る(self):
        with mock.patch.object(L, "with_dates", side_effect=RuntimeError("通った")), self.assertRaisesRegex(RuntimeError, "通った"):
            os.chdir(ERP.parents[1])
            L.build()


class Pages(unittest.TestCase):
    def setUp(self):
        self.cwd = os.getcwd()
        os.chdir(ERP.parents[1])
        self.addCleanup(os.chdir, self.cwd)

    def test_頁の索引が書き出したものと同じ(self):
        out = L.build()
        self.assertLessEqual({"open-questions.md", "revision-history.md", "verification-items.md"}, {p.name for p in out})
        for p, (old, new) in out.items():
            self.assertTrue(old == new, f"{p.name} の索引が古い")

    def test_更新日の行がある頁は改版履歴の最後の日と同じ(self):
        n = 0
        for _, _, body in L.sections((ERP / "revision-history.md").read_text(encoding="utf-8")):
            t = (ERP / re.search(r"文書: \[[^\n]*\]\(([^)]+)\)", body)[1]).read_text(encoding="utf-8")
            m = re.search(r"^\| 更新日 \| (\S+)", t, re.M)
            if m:
                n += 1
                self.assertEqual(m[1], max(re.findall(r"^\| (\d{4}-\d{2}-\d{2})", body, re.M)), t.splitlines()[0])
        self.assertGreater(n, 20)

    def test_決定の一覧の件数が表と同じ(self):
        t = (ERP / "open-questions.md").read_text(encoding="utf-8")
        body = re.search(r"<!-- decided:index -->\n(.*?)\n<!-- /decided:index -->", t, re.S)[1]
        self.assertEqual(sorted(re.findall(r"^- (D-\d{2}): .", body, re.M)), sorted(re.findall(r"^\| (D-\d{2}) \|", t[t.index("## 2. 決定済み"):t.index("## 3. ")], re.M)))

    def test_古い索引は検査で落ちる(self):
        with mock.patch.object(L, "build", return_value={Path("x.md"): ("古い", "新しい")}), mock.patch.object(sys, "argv", ["x", "--check"]):
            with self.assertRaises(SystemExit) as e, contextlib.redirect_stdout(io.StringIO()):
                L.main()
        self.assertEqual(e.exception.code, 1)

    def test_どの索引の飛び先も頁にある(self):
        for name in ("revision-history.md", "verification-items.md"):
            t = (ERP / name).read_text(encoding="utf-8")
            links = re.findall(r"^\| \[[^\]]+\]\(#([a-z]{2}-\d{2})\) \|", t, re.M)
            heads = [i.lower() for i in re.findall(r"^## ([A-Z]{2}-\d{2}) ", t, re.M)]
            with self.subTest(name):
                self.assertEqual(links, heads)
                self.assertEqual(re.findall(r'<a id="([a-z]{2}-\d{2})"', t), heads)


if __name__ == "__main__":
    unittest.main()
