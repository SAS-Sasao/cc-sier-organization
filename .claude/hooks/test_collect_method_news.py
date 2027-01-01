"""collect-method-news.py の試験（外へ出ない）。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import datetime
import gzip
import importlib.util
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

_spec = importlib.util.spec_from_file_location(
    "collect_method_news", Path(__file__).resolve().parent / "collect-method-news.py")
collect = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(collect)

D = datetime.date(2027, 1, 1)

HB = """<?xml version="1.0" encoding="UTF-8"?>
<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns="http://purl.org/rss/1.0/"
 xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:hatena="http://www.hatena.ne.jp/info/xmlns#">
<item rdf:about="https://a.example/1"><title>ERP 導入の &amp; 進め方</title><link>https://a.example/1</link>
<dc:date>2026-12-30T01:00:00Z</dc:date><hatena:bookmarkcount>7</hatena:bookmarkcount></item>
</rdf:RDF>"""

ATOM = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>テスト設計の話</title>
<link rel="alternate" type="text/html" href="https://qiita.com/x/items/1?utm_source=a"/>
<published>2026-12-29T09:00:00+09:00</published></entry></feed>"""

RSS2 = """<?xml version="1.0"?><rss version="2.0"><channel><item><title>販売管理の移行</title>
<link>https://b.example/2</link><pubDate>Thu, 31 Dec 2026 23:30:00 +0000</pubDate></item></channel></rss>"""

ZENN = json.dumps({"articles": [{"title": "入力フォームの設計", "path": "/u/articles/abc",
                                 "published_at": "2026-12-31T10:00:00.000+09:00", "liked_count": 3}]})

DADS = """<main><h1>お知らせ</h1><div>2026年12月24日</div><p>基本デザイン：代替テキスト</p>
<div>2026年12月9日</div><p>古い更新</p></main>"""

TSV = """# 種類\t分野\t値\t備考
field\terp\tERP\tA9
field\ttest\tテスト\tA7
field\tsales\t販売管理\tA9
hatena\terp\tERP\t
qiita\ttest\tテスト\t
word\terp\tERP\t
word\ttest\tテスト\t
word\tsales\t販売管理\t
feed\t*\thttps://b.example/feed\t例のブログ
ng\t*\t求人\t
deny\t*\tnote.com\t
"""


def config():
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "k.tsv"
        p.write_text(TSV, encoding="utf-8")
        return collect.load_config(p)


def item(title, url, field="erp", date="2026-12-30", source="s"):
    return {"field": field, "title": title, "url": url, "source": source, "date": date, "reactions": None}


class Parse(unittest.TestCase):
    def test_hatena(self):
        self.assertEqual(collect.parse_feed(HB), [
            {"title": "ERP 導入の & 進め方", "url": "https://a.example/1", "date": "2026-12-30", "reactions": 7}])

    def test_atom_and_rss_use_jst_date(self):
        self.assertEqual(collect.parse_feed(ATOM)[0]["date"], "2026-12-29")
        self.assertEqual(collect.parse_feed(RSS2)[0]["date"], "2027-01-01")

    def test_control_characters_in_body_do_not_lose_the_feed(self):
        bad = RSS2.replace("</title>", "</title><description>a\x08b</description>")
        self.assertEqual(collect.parse_feed(bad)[0]["url"], "https://b.example/2")

    def test_bare_ampersand_does_not_lose_the_feed(self):
        bad = RSS2.replace("</title>", "</title><description><img src=\"a.png?x=1&ssl=1\" /></description>")
        self.assertEqual(collect.parse_feed(bad)[0]["url"], "https://b.example/2")

    def test_zenn(self):
        self.assertEqual(collect.parse_zenn(ZENN), [
            {"title": "入力フォームの設計", "url": "https://zenn.dev/u/articles/abc", "date": "2026-12-31", "reactions": 3}])

    def test_update_page(self):
        got = collect.parse_updates(DADS, "https://design.example/u/", "デザインの更新")
        self.assertEqual([g["date"] for g in got], ["2026-12-24", "2026-12-09"])
        self.assertIn("代替テキスト", got[0]["title"])
        self.assertNotEqual(got[0]["url"], got[1]["url"])

    def test_broken_input_raises(self):
        with self.assertRaises(ValueError):
            collect.parse_feed("<html>blocked</html>")


    def test_decode_follows_declared_charset(self):
        jp = '<meta charset="shift_jis"><p>製造業</p>'.encode("cp932")
        self.assertIn("製造業", collect.decode(jp, "text/html"))
        self.assertIn("製造業", collect.decode("製造業".encode("euc-jp"), "text/html; charset=EUC-JP"))
        self.assertIn("製造業", collect.decode("製造業".encode("utf-8"), ""))

    def test_lead_takes_article_text_without_menus(self):
        page = "<body><nav>メニュー</nav><article><script>x()</script><p>本文の&amp;一行目</p>" + "あ" * 900 + "</article></body>"
        got = collect.lead_text(page, 20)
        self.assertTrue(got.startswith("本文の&一行目"))
        self.assertEqual(len(got), 20)


class Filter(unittest.TestCase):
    def test_past_digest_urls_are_dropped_within_30_days(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "2026-12-31.md").write_text("| 1 | [a](https://a.example/1?utm_source=x) | s | m |", encoding="utf-8")
            (Path(t) / "2026-11-01.md").write_text("| 1 | [b](https://a.example/old) | s | m |", encoding="utf-8")
            seen = collect.past_urls(Path(t), D, 30)
        self.assertIn(collect.norm_url("https://a.example/1"), seen)
        self.assertNotIn(collect.norm_url("https://a.example/old"), seen)

    def test_zenn_publication_and_user_paths_are_the_same_article(self):
        self.assertEqual(collect.norm_url("https://zenn.dev/org_blog/articles/82dab5"),
                         collect.norm_url("https://zenn.dev/someone/articles/82dab5"))

    def test_window_ng_deny_and_duplicates(self):
        items = [item("ERP 一", "https://a.example/1"),
                 item("ERP 一の写し", "https://a.example/1?utm_medium=rss"),
                 item("ERP  一", "https://a.example/other"),
                 item("ERP 求人", "https://a.example/2"),
                 item("ERP 三", "https://note.com/x/n/1"),
                 item("ERP 古い", "https://a.example/3", date="2026-12-01"),
                 item("ERP 未来", "https://a.example/4", date="2027-01-02"),
                 item("ERP 既出", "https://a.example/seen")]
        kept, dropped = collect.filter_items(items, config(), D, 7, {collect.norm_url("https://a.example/seen")})
        self.assertEqual([k["url"] for k in kept], ["https://a.example/1"])
        self.assertEqual(dropped, {"重複": 2, "除く語": 1, "除くサイト": 1, "期間外": 2, "掲載済み": 1})

    def test_thin_field_can_use_a_wider_window(self):
        c = config()
        c["fields"]["sales"]["days"] = 30
        items = [item("販売管理の話", "https://a.example/s", field="sales", date="2026-12-10"),
                 item("ERP の話", "https://a.example/e", date="2026-12-10")]
        kept, _ = collect.filter_items(items, c, D, 7, set())
        self.assertEqual([k["field"] for k in kept], ["sales"])

    def test_classify_by_title_word(self):
        c = config()
        self.assertEqual(collect.classify("販売管理の作り直し", None, c), "sales")
        self.assertEqual(collect.classify("何の話か分からない", None, c), None)
        self.assertEqual(collect.classify("SwiftUI の小技", "test", c), None)
        self.assertEqual(collect.classify("テストの小技", "erp", c), "test")


class Robots(unittest.TestCase):
    def test_ai_names_and_ai_input_no(self):
        self.assertTrue(collect.robots_ok("User-agent: *\nDisallow: /search\n", "/articles/1"))
        self.assertFalse(collect.robots_ok("User-agent: *\nDisallow: /search\n", "/search?q=1"))
        self.assertFalse(collect.robots_ok("User-agent: ClaudeBot\nDisallow: /\n", "/a"))
        self.assertFalse(collect.robots_ok("User-agent: *\nContent-Signal: ai-input=no\nAllow: /\n", "/a"))


class Run(unittest.TestCase):
    def fetch(self, fail=(), empty=False):
        def f(url):
            if url.endswith("/robots.txt"):
                return 200, ""
            if any(x in url for x in fail):
                raise OSError("timeout")
            if "hatena" in url:
                return 200, HB if not empty else HB.replace("<item", "<skip").replace("</item>", "</skip>")
            if "qiita" in url:
                return 200, ATOM if not empty else '<feed xmlns="http://www.w3.org/2005/Atom"></feed>'
            return (503, "") if not empty else (200, "<rss><channel></channel></rss>")
        return f

    def test_one_source_failing_does_not_stop(self):
        r = collect.run(config(), self.fetch(fail=("hatena",)), D, 7, set(), pause=False)
        self.assertEqual([i["field"] for i in r["items"]], ["test"])
        self.assertEqual({f["source"] for f in r["failed"]}, {"はてなブックマーク", "例のブログ"})
        self.assertEqual(collect.exit_code(r), 0)

    def test_zero_is_not_success(self):
        r = collect.run(config(), self.fetch(empty=True), D, 7, set(), pause=False)
        self.assertEqual(r["items"], [])
        self.assertNotEqual(collect.exit_code(r), 0)
        self.assertEqual(r["counts"], {"erp": 0, "test": 0, "sales": 0})

    def test_article_site_refusing_ai_is_dropped(self):
        base = self.fetch()

        def f(url):
            return (200, "User-agent: anthropic-ai\nDisallow: /\n") if url == "https://a.example/robots.txt" else base(url)
        r = collect.run(config(), f, D, 7, set(), pause=False)
        self.assertNotIn("https://a.example/1", [i["url"] for i in r["items"]])
        self.assertEqual(r["dropped"]["robots"], 1)
        self.assertEqual(r["robots_hosts"], {"a.example": 1})


    def test_lead_drops_unreadable_articles_and_keeps_the_limit(self):
        rows = [item(f"ERP {n}", f"https://a.example/{n}") for n in range(4)]

        def f(url):
            if url.endswith("robots.txt"):
                return 200, ""
            return (403, "") if url.endswith("/0") else (200, "<article>" + "本文" * 100 + "</article>")
        got, unread = collect.add_leads(rows, f, limit=2, chars=10, pause=False)
        self.assertEqual([g["url"][-1] for g in got], ["1", "2"])
        self.assertEqual(got[0]["lead"], "本文本文本文本文本文")
        self.assertEqual([u["url"][-1] for u in unread], ["0"])


class Safety(unittest.TestCase):
    """外の人が書いた題と本文は、そのまま表と公開の頁（HTML を逃がさない）に入るので、ここで無害にする。"""

    def test_markup_in_titles_and_leads_is_neutralised(self):
        self.assertEqual(collect.clean_text('<img src=x> [a] | `b`\n c'), '＜img src=x＞ 【a】 ｜ \'b\' c')

    def test_url_cannot_break_out_of_a_link(self):
        self.assertEqual(collect.clean_url('https://a.example/x"y(z)<w> q'), "https://a.example/x%22y%28z%29%3Cw%3E%20q")
        self.assertEqual(collect.clean_url("https://a.example/a?b=1&c=%E3%81%82#20261201"),
                         "https://a.example/a?b=1&c=%E3%81%82#20261201")

    def test_run_output_is_cleaned(self):
        def f(url):
            if url.endswith("/robots.txt"):
                return 200, ""
            if "hatena" in url:
                return 200, HB.replace("ERP 導入の &amp; 進め方", "ERP &lt;script&gt; [x]")
            return 503, ""
        r = collect.run(config(), f, D, 7, set(), pause=False)
        self.assertEqual([i["title"] for i in r["items"]], ["ERP ＜script＞ 【x】"])

    def test_lead_is_cleaned(self):
        got, _ = collect.add_leads([item("ERP", "https://a.example/1")],
                                   lambda u: (200, "<article>&lt;b&gt; [x] | y</article>"), limit=1, pause=False)
        self.assertEqual(got[0]["lead"], "＜b＞ 【x】 ｜ y")


class Deadline(unittest.TestCase):
    """遅い源があっても、時間の上限までに取れた分を出して終わる。"""

    def test_sources_left_after_the_deadline_are_recorded_as_failed(self):
        now = [0.0]

        def f(url):
            if url.endswith("/robots.txt"):
                return 200, ""
            now[0] += 100
            return 200, HB
        c = config()
        c["queries"] = [q for q in c["queries"] if q["kind"] == "hatena"] * 3
        r = collect.run(c, f, D, 7, set(), pause=False, deadline=150, clock=lambda: now[0])
        self.assertEqual([x["reason"] for x in r["failed"]], ["時間切れ"])

    def test_leads_stop_at_the_deadline(self):
        now = [0.0]

        def f(url):
            now[0] += 100
            return 200, "<article>本文</article>"
        rows = [item(f"ERP {n}", f"https://a.example/{n}") for n in range(5)]
        got, unread = collect.add_leads(rows, f, limit=5, pause=False, deadline=150, clock=lambda: now[0])
        self.assertEqual(len(got), 2)
        self.assertEqual(unread, [])


class Limits(unittest.TestCase):
    """壊れた頁や大きすぎる応答で、時間と記憶を使い切らない。"""

    def test_pages_with_unclosed_tags_stay_fast(self):
        pages = {"nav": "<nav>" * 20000, "article": "<article >" * 10000, "lt": "<" * 50000}
        for name, page in pages.items():
            with self.subTest(name):
                start = time.monotonic()
                collect.lead_text(page, 500)
                self.assertLess(time.monotonic() - start, 2.0)
        start = time.monotonic()
        with self.assertRaises(ValueError):
            collect.parse_updates("<main " * 20000 + "<" * 50000, "https://a.example/", "x")
        self.assertLess(time.monotonic() - start, 2.0)

    def test_closed_blocks_are_removed_and_unclosed_ones_keep_their_text(self):
        page = "<body><nav>x</nav><p>a</p><nav>y <p>b</p><script>z</script></body>"
        self.assertEqual(collect.lead_text(page, 100), "a y b")

    def test_gzip_is_not_expanded_without_limit(self):
        resp = mock.MagicMock(status=200, headers={})
        resp.__enter__.return_value = resp
        resp.read.return_value = gzip.compress(b"a" * (collect.MAX_BYTES + 1_000_000))
        with mock.patch.object(collect.urllib.request, "urlopen", return_value=resp):
            _, text = collect.http_fetch("https://a.example/")
        self.assertEqual(len(text), collect.MAX_BYTES)

    def test_article_robots_checks_stop_at_their_deadline(self):
        now, asked = [0.0], []
        three = HB.replace("</rdf:RDF>", "".join(
            f'<item><title>ERP {h}</title><link>https://{h}.example/1</link><dc:date>2026-12-30T01:00:00Z</dc:date></item>'
            for h in ("c", "d")) + "</rdf:RDF>")

        def f(url):
            if not url.endswith("/robots.txt"):
                return 200, three
            if "hatena" not in url:
                asked.append(url)
                now[0] += 100
            return 200, ""
        c = config()
        c["queries"] = [q for q in c["queries"] if q["kind"] == "hatena"]
        r = collect.run(c, f, D, 7, set(), pause=False, robots_deadline=150, clock=lambda: now[0])
        self.assertEqual((len(asked), len(r["items"]), r["dropped"].get("時間切れ")), (2, 2, 1))


class Verify(unittest.TestCase):
    """生成した MD の A7〜A10 を、候補の JSON と照らす（無い数字・無い URL・二重の掲載）。"""

    CAND = {"items": [{"url": "https://a.example/1", "title": "テスト 3 選", "lead": "工数は 1,200 時間だった。"},
                      {"url": "https://a.example/2", "title": "UI の話", "lead": "本文"}]}

    def md(self, a7, a10="該当する記事はありませんでした", a1="| 1 | [x](https://z.example/) | s | 99件。 |"):
        head = "| # | 記事 | ソース | 要約 |\n|---|------|--------|------|\n"
        return (f"## A. 技術スタック\n\n### A1. AI\n\n{head}{a1}\n\n### A7. プロジェクト管理・テスト・移行\n\n{head}{a7}\n\n"
                f"### A10. UI/UX\n\n{a10}\n\n## B. 小売ドメイン\n\n### B1. 新店\n\n{head}| 1 | [y](https://y.example/) | s | 500店。 |\n")

    def test_rows_supported_by_the_candidate_pass(self):
        row = "| 1 | [【テスト】テスト 3 選](https://a.example/1) | Zenn | 工数 1200 時間の例を３つ挙げる。 |"
        self.assertEqual(collect.verify_md(self.md(row), self.CAND), [])

    def test_number_not_in_the_lead_is_reported(self):
        row = "| 1 | [テスト](https://a.example/1) | Zenn | 工数を 40 % 減らした。 |"
        got = collect.verify_md(self.md(row), self.CAND)
        self.assertEqual(len(got), 1)
        self.assertIn("40", got[0])

    def test_one_thing_is_not_a_number_claim(self):
        row = "| 1 | [テスト](https://a.example/2) | Zenn | 1つの画面の話で、１つずつ見る。 |"
        self.assertEqual(collect.verify_md(self.md(row), self.CAND), [])

    def test_url_not_among_candidates_is_reported(self):
        row = "| 1 | [テスト](https://a.example/made-up) | Zenn | 話。 |"
        self.assertEqual(len(collect.verify_md(self.md(row), self.CAND)), 1)

    def test_same_article_in_another_section_is_reported(self):
        row = "| 1 | [テスト](https://a.example/2) | Zenn | 話。 |"
        a1 = "| 1 | [x](https://a.example/2?utm_source=x) | s | 話。 |"
        self.assertEqual(len(collect.verify_md(self.md(row, a1=a1), self.CAND)), 1)

    def test_empty_sections_pass_with_no_candidates(self):
        self.assertEqual(collect.verify_md(self.md("該当する記事はありませんでした"), {"items": []}), [])


class Args(unittest.TestCase):
    def test_wrong_arguments_stop_before_any_fetch(self):
        from unittest import mock
        with tempfile.TemporaryDirectory() as t, mock.patch.object(collect, "run", side_effect=AssertionError("取りに行った")), \
                mock.patch("sys.stderr"):
            k = Path(t) / "k.tsv"
            k.write_text(TSV, encoding="utf-8")
            with self.assertRaises(SystemExit):
                collect.main(["--keywords", str(k), "--digest-dir", t, "--out", t + "/o.json", "--lead", "10"])


if __name__ == "__main__":
    unittest.main()
