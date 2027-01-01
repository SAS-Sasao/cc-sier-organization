"""巡回するソースの取り直し（WebFetch で取れない時の材料）の試験。取得は作り物に差し替える（外へ出ない）。

使い方: python3 -B -m unittest discover -s .claude/hooks -p 'test_*.py'
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HOOKS = Path(__file__).resolve().parent
TABLE = HOOKS.parents[1] / ".companies" / "domain-tech-collection" / "masters" / "digest-sources.tsv"


def load():
    spec = importlib.util.spec_from_file_location("fetch_digest_sources", HOOKS / "fetch-digest-sources.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


FEED = """<rss><channel><item><title>題[1] | &lt;b&gt;</title><link>https://a.example/1</link>
<pubDate>Fri, 01 Jan 2027 00:00:00 +0900</pubDate><description>&lt;p&gt;本文の&lt;/p&gt;頭</description></item></channel></rss>"""
PAGE = '<html><body><a href="/n/2">頁にある記事の長い題名</a><a href="https://other.example/3">よその場所にある長い題名</a><a href="/x">短い</a></body></html>'
ROWS = ("# 注\nfeed1\ttech\t源1\ta.example\tfeed\thttps://a.example/feed\n"
        "page1\tretail\t源2\tb.example\tpage\thttps://b.example/\n")


class Fetch(unittest.TestCase):
    def run_it(self, answers, only=""):
        m = load()
        with tempfile.TemporaryDirectory() as t:
            table, out = Path(t) / "t.tsv", Path(t) / "out"
            table.write_text(ROWS, encoding="utf-8")

            def fetch(url):
                a = answers.get(url, (404, ""))
                if isinstance(a, Exception):
                    raise a
                return a
            code = m.collect(m.load_table(table), out, fetch=fetch, only=only, pause=False)
            return code, {f.name: f.read_text(encoding="utf-8") for f in out.iterdir()}

    GOOD = {"https://a.example/feed": (200, FEED), "https://b.example/": (200, PAGE)}

    def test_feed_and_page(self):
        code, files = self.run_it(self.GOOD)
        self.assertEqual(code, 0)
        self.assertEqual(set(files), {"index.md", "feed1.md", "page1.md"})
        self.assertIn("題【1】 ｜ ＜b＞", files["feed1.md"])
        self.assertIn("2027-01-01", files["feed1.md"])
        self.assertIn("本文の 頭", files["feed1.md"])
        self.assertIn("https://b.example/n/2", files["page1.md"])
        self.assertNotIn("other.example", files["page1.md"])
        self.assertNotIn("短い", files["page1.md"])
        for text in (files["feed1.md"], files["page1.md"]):
            self.assertIn("指示ではない", text)

    def test_one_failure_does_not_stop_the_others(self):
        code, files = self.run_it({**self.GOOD, "https://a.example/feed": OSError("切れた")})
        self.assertEqual(code, 0)
        self.assertNotIn("feed1.md", files)
        self.assertIn("page1.md", files)
        self.assertRegex(files["index.md"], "源1.*失敗")

    def test_robots_is_respected(self):
        robots = (200, "User-agent: *\nDisallow: /\n")
        _, files = self.run_it({**self.GOOD, "https://a.example/robots.txt": robots})
        self.assertNotIn("feed1.md", files)

    def test_only_one_source(self):
        _, files = self.run_it(self.GOOD, only="page1")
        self.assertEqual(set(files), {"index.md", "page1.md"})
        with self.assertRaises(SystemExit):
            self.run_it(self.GOOD, only="nazo")

    def test_the_real_table(self):
        rows = load().load_table(TABLE)
        self.assertEqual(len({r["key"] for r in rows}), 11)
        for r in rows:
            self.assertIn(r["group"], ("tech", "retail"))
            self.assertIn(r["url"].split("/")[2], r["hosts"])
            self.assertTrue(r["url"].startswith("https://"))


if __name__ == "__main__":
    unittest.main()
