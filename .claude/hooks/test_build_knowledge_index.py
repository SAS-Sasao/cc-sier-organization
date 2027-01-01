#!/usr/bin/env python3
"""build-knowledge-index.py の方法の記事（kind=method）の行と点検の試験。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HOOK = Path(__file__).resolve().parent / "build-knowledge-index.py"
_spec = importlib.util.spec_from_file_location("knowledge_index", HOOK)
ki = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ki)

FIELD_NAMES = ("原題", "URL", "言語", "要点", "使う時", "限界・反対の意見", "引く語")


def entry(eid="AA01", heading="まずモノリス", orig="MonolithFirst", url="https://example.com/a",
          lang="英語", date="2015-06-03", terms="モノリス monolith first", drop=""):
    head = f"- 言語: {lang}／種別: 専門家の発信／書き手: Writer／日付: {date}／読んだ範囲: 要所／読んだ日: 2027-01-01"
    lines = {
        "原題": f"- 原題: {orig}", "URL": f"- URL: {url}", "言語": head,
        "要点": "- 要点: 最初の文である。2 文目は索引に出さない。", "使う時": "- 使う時: 決める時。",
        "限界・反対の意見": "- 限界・反対の意見: 調査の数字ではない。", "引く語": f"- 引く語: {terms}",
    }
    return "\n".join([f"### {eid} {heading}", ""] + [v for k, v in lines.items() if k != drop]) + "\n"


def doc(*entries, title="システム構成"):
    return f"# {title}\n\n## 一致する点と割れる点\n\n- 一致: 略。\n\n## 記事\n\n" + "\n".join(entries)


class MethodRowsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.dir = self.root / "docs" / "methods"
        self.dir.mkdir(parents=True)
        (self.dir / "README.md").write_text("# 入口\n\n### 見出し（記事ではない）\n", encoding="utf-8")

    def write(self, name, text):
        (self.dir / name).write_text(text, encoding="utf-8")

    def assert_rejected(self, *words):
        with self.assertRaises(ki.MethodError) as cm:
            ki.method_rows(self.root)
        for w in words:
            self.assertIn(w, str(cm.exception))

    def test_one_article_one_row(self):
        self.write("architecture.md", doc(entry(), entry("AA02", "日本の記事", "日本の記事", "https://example.jp/b", "日本語", "未確認")))
        rows = ki.method_rows(self.root)
        self.assertEqual(len(rows), 2)
        a, b = sorted(rows, key=lambda r: r["url"])
        self.assertEqual(a["kind"], "method")
        self.assertEqual(a["title"], "まずモノリス ／ MonolithFirst")
        self.assertEqual(a["url"], "https://example.com/a")
        self.assertEqual(a["source"], "専門家の発信／Writer")
        self.assertEqual(a["section"], "システム構成")
        self.assertEqual(a["theme"], "モノリス monolith first")
        self.assertEqual(a["summary"], "最初の文である。")
        self.assertEqual(a["date"], "2015-06-03")
        self.assertEqual(a["doc"], "docs/methods/architecture.md")
        self.assertEqual(b["title"], "日本の記事")
        self.assertEqual(b["date"], "")

    def test_partial_date_is_blank(self):
        self.write("a.md", doc(entry(date="2019-06")))
        self.assertEqual(ki.method_rows(self.root)[0]["date"], "")

    def test_search_terms_are_not_clipped(self):
        terms = "語 " + " ".join(f"word{i:03d}" for i in range(40))
        self.write("a.md", doc(entry(terms=terms)))
        self.assertEqual(ki.method_rows(self.root)[0]["theme"], terms)

    def test_missing_field_fails(self):
        for name in FIELD_NAMES:
            with self.subTest(name=name):
                self.write("a.md", doc(entry(drop=name)))
                self.assert_rejected("AA01", name)

    def test_empty_field_fails(self):
        self.write("a.md", doc(entry(terms="")))
        self.assert_rejected("AA01", "引く語")

    def test_search_terms_need_japanese_and_english(self):
        """日本語でも英語でも引けるように、引く語は両方を持つ。"""
        for terms in ("労働時間の把握 打刻", "monolith first greenfield"):
            with self.subTest(terms=terms):
                self.write("a.md", doc(entry(terms=terms)))
                self.assert_rejected("AA01", "引く語")

    def test_heading_without_id_fails(self):
        self.write("a.md", doc(entry(), "### 番号の無い記事\n\n- URL: https://example.com/x\n"))
        self.assert_rejected("番号の無い記事")

    def test_file_without_articles_fails(self):
        self.write("a.md", "# 空\n\n本文だけ。\n")
        self.assert_rejected("a.md")

    def test_duplicate_url_in_a_file_fails(self):
        self.write("a.md", doc(entry(), entry("AA02", url="https://example.com/a?utm_source=x#top")))
        self.assert_rejected("URL の重なり", "AA01", "AA02")

    def test_same_url_in_another_field_passes(self):
        """同じ文書（公的な手引きなど）の別の章を、別の分野の 1 本にできる。"""
        self.write("a.md", doc(entry()))
        self.write("b.md", doc(entry("BB01")))
        self.assertEqual(len(ki.method_rows(self.root)), 2)

    def test_duplicate_id_across_files_fails(self):
        self.write("a.md", doc(entry()))
        self.write("b.md", doc(entry(url="https://example.com/b")))
        self.assert_rejected("番号の重なり", "AA01")

    def test_less_than_half_overseas_fails(self):
        self.write("a.md", doc(entry(), entry("AA02", url="https://example.jp/b", lang="日本語"),
                               entry("AA03", url="https://example.jp/c", lang="日本語")))
        self.assert_rejected("海外が半分未満", "a.md")

    def test_half_overseas_passes(self):
        self.write("a.md", doc(entry(), entry("AA02", url="https://example.jp/b", lang="日本語")))
        self.assertEqual(len(ki.method_rows(self.root)), 2)

    def test_build_counts_method_rows(self):
        self.write("a.md", doc(entry()))
        before = ki.ROOT
        ki.ROOT = self.root
        self.addCleanup(setattr, ki, "ROOT", before)
        rows, meta = ki.build()
        self.assertEqual([r["kind"] for r in rows], ["method"])
        self.assertEqual(rows[0]["days"], 1)
        self.assertEqual(meta["kinds"]["method"], 1)


class RepositoryMethodsTest(unittest.TestCase):
    def test_committed_documents_pass(self):
        ki.method_rows(ki.ROOT)


if __name__ == "__main__":
    unittest.main()
