#!/usr/bin/env python3
"""build-knowledge-index.py の方法の記事（kind=method）の行と点検の試験。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HOOK = Path(__file__).resolve().parent / "build-knowledge-index.py"
_spec = importlib.util.spec_from_file_location("knowledge_index", HOOK)
ki = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ki)

FIELD_NAMES = ("原題", "URL", "言語", "要点", "使う時", "限界・反対の意見", "引く語")


def entry(eid="AA01", heading="まずモノリス", orig="MonolithFirst", url="https://example.com/a",
          lang="英語", date="2015-06-03", terms="モノリス monolith first", drop="", author="Writer", read="要所"):
    head = f"- 言語: {lang}／種別: 専門家の発信／書き手: {author}／日付: {date}／読んだ範囲: {read}／読んだ日: 2027-01-01"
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

    SE_URLS = ("https://stackoverflow.com/questions/1/a", "https://ja.stackoverflow.com/questions/2/b",
               "https://softwareengineering.stackexchange.com/questions/3/c")

    def test_stack_exchange_needs_answerer(self):
        """CC BY-SA の出所の表示には、質問者だけでなく回答者の名前が要る。"""
        for url in self.SE_URLS:
            for author in ("質問 asker（Stack Overflow）", "質問 asker・回答 未確認（Stack Overflow）"):
                with self.subTest(url=url, author=author):
                    self.write("a.md", doc(entry(url=url, author=author)))
                    self.assert_rejected("AA01", "回答者")

    def test_stack_exchange_with_answerer_passes(self):
        for url in self.SE_URLS:
            with self.subTest(url=url):
                self.write("a.md", doc(entry(url=url, author="質問 asker・回答 candied_orange ほか（SE）")))
                self.assertEqual(len(ki.method_rows(self.root)), 1)

    def test_reading_scope_is_full_or_key_parts(self):
        """読んだ範囲は全文か要所。狭く読んだ時は（ ）で何を読んだかを添える。"""
        for read in ("全文", "要所", "要所（要約のみ）", "要所（移行の節）"):
            with self.subTest(read=read):
                self.write("a.md", doc(entry(read=read)))
                self.assertEqual(len(ki.method_rows(self.root)), 1)
        for read in ("要約", "未読", "要所の一部", "要所（）"):
            with self.subTest(read=read):
                self.write("a.md", doc(entry(read=read)))
                self.assert_rejected("AA01", "読んだ範囲")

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


class KeepMethodsOnErrorTest(unittest.TestCase):
    """毎朝の作り直し（--keep-methods-on-error）は、方法の記事の誤りで止まらない。手元と --check は不合格にする。"""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.methods = self.root / "docs" / "methods"
        self.methods.mkdir(parents=True)
        self.digests = self.root / ".companies" / ki.ORG / "docs" / "daily-digest"
        self.digests.mkdir(parents=True)
        self.out = self.root / "docs" / "knowledge"
        for name, value in (("ROOT", self.root), ("OUT_DIR", self.out)):
            patcher = mock.patch.object(ki, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.article = self.methods / "a.md"
        self.article.write_text(doc(entry()), encoding="utf-8")
        self.digest("2027-01-01", "https://example.com/news1")

    def digest(self, date, url):
        (self.digests / f"{date}.md").write_text(f"## 技術\n\n- **[記事]({url})** — 要約\n", encoding="utf-8")

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(ki.sys, "argv", ["x", *args]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ki.main()
        return code, out.getvalue(), err.getvalue()

    def index(self):
        text = (self.out / "index.jsonl").read_text(encoding="utf-8")
        return [json.loads(ln) for ln in text.split("\n") if ln]

    def of_kind(self, kind):
        return [r for r in self.index() if r["kind"] == kind]

    def breakages(self):
        return {
            "欄の欠け": doc(entry(drop="要点")).encode(),
            "URL の重なり": doc(entry(), entry("AA02")).encode(),
            "UTF-8 でない": b"# \xff\xfe\n",
            "URL が読めない": doc(entry(url="https://[")).encode(),
        }

    def test_error_keeps_previous_method_rows_and_updates_the_rest(self):
        for name, broken in self.breakages().items():
            with self.subTest(name=name):
                self.article.write_text(doc(entry()), encoding="utf-8")
                self.assertEqual(self.run_main()[0], 0)
                before = self.of_kind("method")
                self.article.write_bytes(broken)
                self.digest("2027-01-02", "https://example.com/news2")
                code, out, _ = self.run_main("--keep-methods-on-error")
                self.assertEqual(code, 0)
                self.assertEqual(self.of_kind("method"), before)
                self.assertEqual(len(self.of_kind("digest")), 2)
                warnings = [ln for ln in out.splitlines() if ln.startswith("::warning")]
                self.assertEqual(len(warnings), 1, out)
                self.assertIn("a.md", warnings[0])
                meta = json.loads((self.out / "meta.json").read_text(encoding="utf-8"))
                self.assertEqual(meta["kinds"]["method"], 1)

    def test_without_the_flag_an_error_writes_nothing(self):
        self.run_main()
        before = (self.out / "index.jsonl").read_bytes()
        for name, broken in self.breakages().items():
            with self.subTest(name=name):
                self.article.write_bytes(broken)
                code, out, err = self.run_main()
                self.assertEqual(code, 1)
                self.assertIn("a.md", err)
                self.assertNotIn("::warning", out)
                self.assertEqual((self.out / "index.jsonl").read_bytes(), before)

    def test_check_stays_strict_even_with_the_flag(self):
        self.run_main()
        self.article.write_text(doc(entry(drop="要点")), encoding="utf-8")
        self.assertEqual(self.run_main("--check")[0], 1)
        self.assertEqual(self.run_main("--check", "--keep-methods-on-error")[0], 1)

    def test_no_previous_index(self):
        """前回の索引が無ければ、method の行は 0 行にして、ほかの行は作る。"""
        self.article.write_text(doc(entry(drop="要点")), encoding="utf-8")
        code, out, _ = self.run_main("--keep-methods-on-error")
        self.assertEqual(code, 0)
        self.assertEqual(self.of_kind("method"), [])
        self.assertEqual(len(self.of_kind("digest")), 1)
        self.assertIn("前回の索引が無い", out)

    def test_broken_previous_index(self):
        """前回の索引が壊れていれば、読める method の行だけを残す。読める行が無ければ 0 行。"""
        self.run_main()
        good = [ln for ln in (self.out / "index.jsonl").read_bytes().split(b"\n") if b'"kind":"method"' in ln]
        junk = [b"<<<<<<< HEAD", b"\xff\xfe", b"[1]", b'{"kind":"method"}']
        self.article.write_text(doc(entry(drop="要点")), encoding="utf-8")
        for name, lines, kept in (("読める行あり", junk + good, 1), ("読める行なし", junk, 0)):
            with self.subTest(name=name):
                (self.out / "index.jsonl").write_bytes(b"\n".join(lines) + b"\n")
                code, out, _ = self.run_main("--keep-methods-on-error")
                self.assertEqual(code, 0)
                self.assertEqual(len(self.of_kind("method")), kept)
                self.assertEqual(len(self.of_kind("digest")), 1)
                self.assertIn("読めない行", out)

    def test_flag_changes_nothing_without_errors(self):
        self.run_main()
        plain = (self.out / "index.jsonl").read_bytes()
        code, out, _ = self.run_main("--keep-methods-on-error")
        self.assertEqual(code, 0)
        self.assertNotIn("::warning", out)
        self.assertEqual((self.out / "index.jsonl").read_bytes(), plain)


class RepositoryMethodsTest(unittest.TestCase):
    def test_committed_documents_pass(self):
        ki.method_rows(ki.ROOT)

    def test_daily_workflow_keeps_method_rows(self):
        """毎朝の作り直しだけが --keep-methods-on-error を使う。外すと、記事 1 本の誤りで朝の PR が出なくなる。"""
        flows = ki.ROOT / ".github" / "workflows"
        calls = {p.name: ln.strip() for p in flows.glob("*.yml") for ln in p.read_text(encoding="utf-8").splitlines()
                 if "build-knowledge-index.py" in ln and ln.strip().startswith("python3")}
        self.assertTrue(calls["daily-digest-automation.yml"].endswith("--keep-methods-on-error"))
        self.assertEqual([n for n, c in calls.items() if "--keep-methods-on-error" in c], ["daily-digest-automation.yml"])


if __name__ == "__main__":
    unittest.main()
