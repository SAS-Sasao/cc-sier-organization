#!/usr/bin/env python3
"""台帳の頭に置く索引（build-ledger-index.py）を確かめる。

使い方: python3 tools/erp/test_ledger_index.py
"""
import importlib.util
import re
import unittest
from pathlib import Path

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
| 2026-12-31 | 図を替えた | — |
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

## LB-02 02 — 会計の基本

項目は無い。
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

    def test_決定は番号の順に題だけを出す(self):
        t = L.decided_index(DECIDED)
        self.assertEqual(t.splitlines(), ["- D-06: 残したまま出してよいか", "- D-10: 1/31 の期限は何の期限か"])

    def test_飛び先の目印を見出しの下に1つだけ置く(self):
        once = L.anchors(HISTORY)
        self.assertEqual(once, L.anchors(once))
        self.assertEqual(re.findall(r'<a id="([^"]+)"', once), ["pm-01", "ai-03"])
        self.assertRegex(once, r"## PM-01 [^\n]+\n\n<!-- 節の目印 --><a id=\"pm-01\"")

    def test_印の間だけを書き換える(self):
        out = L.fill(HISTORY, "history:index", "中身")
        self.assertIn("<!-- history:index -->\n中身\n<!-- /history:index -->", out)
        self.assertEqual(out.replace("中身\n", ""), HISTORY)

    def test_印が無ければ止まる(self):
        with self.assertRaises(SystemExit):
            L.fill("印が無い文", "history:index", "中身")


class Pages(unittest.TestCase):
    def test_どの索引の飛び先も頁にある(self):
        for name in ("revision-history.md", "verification-items.md"):
            t = (ERP / name).read_text(encoding="utf-8")
            links = re.findall(r"\]\(#([a-z]{2}-\d{2})\)", t)
            heads = [i.lower() for i in re.findall(r"^## ([A-Z]{2}-\d{2}) ", t, re.M)]
            with self.subTest(name):
                self.assertEqual(links, heads)
                self.assertEqual(re.findall(r'<a id="([a-z]{2}-\d{2})"', t), heads)


if __name__ == "__main__":
    unittest.main()
