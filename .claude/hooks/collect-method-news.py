#!/usr/bin/env python3
"""毎朝のダイジェストに足す「方法・業務システム・UI/UX」の日本語記事の候補を集める（標準の部品だけ）。

使い方:
  python3 collect-method-news.py --keywords <表> --digest-dir <ダイジェストの MD の場所> \
      --date 2027-01-01 --days 7 --out candidates.json [--table candidates.md] [--top 6 --lead 500] [--budget 480]
  python3 collect-method-news.py --verify-md <生成した MD> --candidates candidates.json

終了コード: 集める側は 0 = 候補あり / 2 = 候補 0 件（成功にしない）。落ちた源は JSON の failed に理由つきで残す。
照らす側は 0 = 食い違いなし / 1 = あり。
毎朝の実行は collect-method-news.sh を通す（何が起きてもダイジェスト全体を止めないのは、そちらの役目）。
"""
import argparse
import datetime
import gzip
import html
import io
import json
import re
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import parse_qsl, quote, urlencode, urlsplit, urlunsplit

UA = "Mozilla/5.0 (compatible; digest-collector/0.1)"
JST = datetime.timezone(datetime.timedelta(hours=9))
AI_NAMES = ("claudebot", "claude-user", "claude-web", "claude-searchbot", "anthropic-ai")
GAP = {"b.hatena.ne.jp": 6.0, "zenn.dev": 3.5, "qiita.com": 3.5}  # 同じ相手への間隔（秒）
DEFAULT_GAP = 3.0
MAX_BYTES = 6_000_000  # 受け取る量の上限（gzip は展開した後にも掛ける）
PAGE_CHARS = 1_500_000  # 本文の頭を探す範囲


# ---- 表（探す語・除く語・源） -------------------------------------------------
def load_config(path):
    c = {"fields": {}, "queries": [], "words": {}, "ng": [], "deny": []}
    for ln in Path(path).read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        kind, field, value, note = (ln.split("\t") + ["", "", ""])[:4]
        if kind == "field":
            section, _, days = note.partition(":")  # "A9:30" はこの分野だけ窓を 30 日にする
            c["fields"][field] = {"name": value, "section": section, "days": int(days) if days else None}
        elif kind in ("hatena", "zenn", "qiita", "feed", "updates"):
            c["queries"].append({"kind": kind, "field": field, "value": value, "note": note})
        elif kind == "word":
            pat = value
            if re.fullmatch(r"[A-Za-z0-9 /\-]+", value):
                pat = rf"(?<![A-Za-z]){value}(?![A-Za-z])"
            c["words"].setdefault(field, []).append(re.compile(pat, re.I))
        elif kind == "ng":
            c["ng"].append(re.compile(value, re.I))
        elif kind == "deny":
            c["deny"].append(value.lower())
        else:
            raise ValueError(f"表の種類が不明です: {kind}")
    return c


def classify(title, hint, config, trust=False):
    """題の語で分野を決める。探した分野の語が当たれば優先し、どれにも当たらなければ捨てる（trust は探した分野のまま）。"""
    def hit(f):
        return any(p.search(title) for p in config["words"].get(f, []))
    if hint and hit(hint):
        return hint
    for f in config["fields"]:
        if hit(f):
            return f
    return hint if trust and hint else None


# ---- 無害化 -------------------------------------------------------------------
# 題と本文は外の人が書いた文で、MD の表と公開の頁（HTML を逃がさない）にそのまま入る
_MARKUP = str.maketrans({"<": "＜", ">": "＞", "[": "【", "]": "】", "|": "｜", "`": "'"})


def clean_text(s):
    return re.sub(r"\s+", " ", re.sub(r"[\x00-\x1f\x7f]", " ", s)).translate(_MARKUP).strip()


def clean_url(u):
    """リンクの書き方と HTML の属性から抜け出せる文字を、URL の符号にする。"""
    return re.sub(r"[\s\x00-\x1f\"'<>()\[\]|`\\]", lambda m: quote(m[0], safe=""), u.strip())


# ---- 読み取り -----------------------------------------------------------------
def _jst_date(s):
    s = (s or "").strip()
    if not s:
        return ""
    try:
        d = datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        try:
            d = parsedate_to_datetime(s)
        except (ValueError, TypeError):
            return ""
    if d.tzinfo is None:
        return d.date().isoformat()
    return d.astimezone(JST).date().isoformat()


def _local(tag):
    return tag.rsplit("}", 1)[-1]


def parse_feed(text):
    """RSS 1.0 / 2.0 / Atom を読む。フィードでなければ ValueError。"""
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)  # 本文に混じる制御文字は XML で不正
    # 逃がしていない & が混じる配信がある（XML として不正）
    text = re.sub(r"&(?!(#\d+|#x[0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);)", "&amp;", text)
    try:
        root = ET.fromstring(text.lstrip("\ufeff \r\n\t").encode("utf-8"))
    except ET.ParseError as e:
        raise ValueError(f"XML として読めません: {e}") from None
    if _local(root.tag) not in ("rss", "RDF", "feed"):
        raise ValueError(f"フィードではありません: <{_local(root.tag)}>")
    out = []
    for node in root.iter():
        if _local(node.tag) not in ("item", "entry"):
            continue
        f = {}
        for ch in node:
            k = _local(ch.tag)
            if k == "link" and ch.get("href"):
                if ch.get("rel", "alternate") == "alternate":
                    f["link"] = ch.get("href")
            else:
                f.setdefault(k, (ch.text or "").strip())
        if not f.get("title") or not f.get("link"):
            continue
        n = f.get("bookmarkcount")
        out.append({"title": html.unescape(f["title"]), "url": f["link"],
                    "date": _jst_date(f.get("date") or f.get("published") or f.get("pubDate") or f.get("updated")),
                    "reactions": int(n) if n and n.isdigit() else None})
    return out


def parse_zenn(text):
    data = json.loads(text)
    if "articles" not in data:
        raise ValueError("Zenn の応答に articles がありません")
    return [{"title": a["title"], "url": "https://zenn.dev" + a["path"],
             "date": _jst_date(a.get("published_at")), "reactions": a.get("liked_count")}
            for a in data["articles"]]


def parse_updates(text, base, label):
    """日付の見出しが並ぶ「お知らせ」の頁を、日付ごとに 1 件にする（RSS が無い頁用）。"""
    start = text.find("<main")
    end = text.find("</main>", start) if start >= 0 else -1
    body = text[start:end] if end >= 0 else text
    parts = re.split(r"(20\d\d)年(\d{1,2})月(\d{1,2})日", body)
    if len(parts) < 5:
        raise ValueError("日付の見出しが見つかりません")
    out = []
    for i in range(1, len(parts) - 3, 4):
        y, mo, d, rest = parts[i], int(parts[i + 1]), int(parts[i + 2]), parts[i + 3]
        s = _plain(rest)
        out.append({"title": f"{label}（{mo}月{d}日）: {s[:60]}",
                    "url": f"{base}#{y}{mo:02d}{d:02d}",
                    "date": f"{y}-{mo:02d}-{d:02d}", "reactions": None})
    return out


# ---- 絞り込み -----------------------------------------------------------------
def norm_url(u):
    p = urlsplit(u.strip())
    q = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
         if not re.match(r"^(utm_|ref$|ref_src$|fbclid$|gclid$)", k)]
    frag = p.fragment if re.fullmatch(r"\d{8}", p.fragment) else ""
    path = p.path.rstrip("/")
    if p.netloc.lower() == "zenn.dev":  # 利用者名と会社名の 2 つの道が同じ記事を指すので、記事の符号で揃える
        path = re.sub(r"^/[^/]+/articles/", "/articles/", path)
    return urlunsplit(("https", p.netloc.lower(), path, urlencode(q), frag))


def past_urls(digest_dir, date, days=30):
    seen = set()
    for f in Path(digest_dir).glob("*.md"):
        try:
            d = datetime.date.fromisoformat(f.stem)
        except ValueError:
            continue
        if 0 <= (date - d).days <= days:
            for u in re.findall(r"\]\((https?://[^)\s]+)\)", f.read_text(encoding="utf-8", errors="replace")):
                seen.add(norm_url(u))
    return seen


def filter_items(items, config, date, days, seen):
    kept, dropped, urls, titles = [], {}, set(), set()

    def drop(why):
        dropped[why] = dropped.get(why, 0) + 1

    for it in items:
        try:
            age = (date - datetime.date.fromisoformat(it["date"])).days
        except ValueError:
            age = -1
        host = urlsplit(it["url"]).netloc.lower()
        u, t = norm_url(it["url"]), re.sub(r"\s+", "", it["title"]).lower()
        window = config["fields"].get(it["field"], {}).get("days") or days
        if not 0 <= age < window:
            drop("期間外")
        elif any(p.search(it["title"]) for p in config["ng"]):
            drop("除く語")
        elif not it["url"].startswith("https://") or any(host == h or host.endswith("." + h) for h in config["deny"]):
            drop("除くサイト")
        elif u in seen:
            drop("掲載済み")
        elif u in urls or t in titles:
            drop("重複")
        else:
            urls.add(u)
            titles.add(t)
            kept.append(it)
    return kept, dropped


# ---- robots -------------------------------------------------------------------
def _groups(t):
    gs, names, last_rule = {}, [], False
    for ln in t.splitlines():
        ln = ln.split("#")[0].strip()
        if ":" not in ln:
            continue
        k, v = [x.strip() for x in ln.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            if last_rule:
                names, last_rule = [], False
            names.append(v.lower())
            gs.setdefault(v.lower(), [])
        else:
            last_rule = True
            if k in ("allow", "disallow") and v:
                for n in names:
                    gs[n].append((k, v))
    return gs


def _allowed(rules, path):
    best = (-1, "allow")
    for k, v in rules:
        rx = "".join(".*" if c == "*" else ("$" if c == "$" else re.escape(c)) for c in v)
        if re.match(rx, path) and (len(v) > best[0] or (len(v) == best[0] and k == "allow")):
            best = (len(v), k)
    return best[1] == "allow"


def robots_ok(text, path):
    """`*` と AI 系の名の両方に許され、ai-input=no を掲げていないときだけ True。"""
    if re.search(r"(?im)^content-signal:.*ai-input\s*=\s*no", text):
        return False
    gs = _groups(text)
    return all(_allowed(gs[n], path) for n in ("*",) + AI_NAMES if n in gs)


# ---- 取得 ---------------------------------------------------------------------
def decode(b, content_type):
    """宣言された文字の符号で読む（Shift_JIS・EUC-JP の頁がある）。"""
    head = b[:2000].decode("ascii", "replace")
    m = re.search(r"charset=[\"']?([\w-]+)", content_type or "", re.I) or \
        re.search(r"(?:charset|encoding)=[\"']?([\w-]+)", head, re.I)
    name = (m.group(1) if m else "utf-8").lower()
    name = {"shift_jis": "cp932", "shift-jis": "cp932", "sjis": "cp932", "x-sjis": "cp932"}.get(name, name)
    try:
        return b.decode(name, "replace")
    except LookupError:
        return b.decode("utf-8", "replace")


# 頁は外の人が作る。閉じないタグが続く頁でも、読んだ量に比例する時間で終わる書き方にする
_SKIPPED = re.compile(r"<(script|style|nav|header|footer|aside|svg|noscript)[ >]")


def _plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^<>]+>", " ", s))).strip()


def _between(page, tag):
    """最初の開きタグから最後の閉じタグまで。そろっていなければ空。"""
    m = re.search(rf"<{tag}[ >]", page)
    end = page.rfind(f"</{tag}>")
    return page[m.start():end + len(tag) + 3] if m and end >= m.end() else ""


def _drop_blocks(page):
    """本文でないブロックを除く。閉じていない開きタグの中身は残す。"""
    out, pos, unclosed = [], 0, set()
    for m in _SKIPPED.finditer(page):
        if m.start() < pos or m[1] in unclosed:
            continue
        end = page.find(f"</{m[1]}>", m.end())
        if end < 0:
            unclosed.add(m[1])  # この先にも閉じは無いので、同じ名では二度と探さない
            continue
        out.append(page[pos:m.start()])
        pos = end + len(m[1]) + 3
    out.append(page[pos:])
    return " ".join(out)


def lead_text(page, chars):
    """頁の本文の頭を平文で返す。"""
    page = page[:PAGE_CHARS]
    for tag in ("article", "main", "body"):
        part = _between(page, tag)
        if part and (tag == "article" or len(part) > 400):
            page = part
            break
    return _plain(_drop_blocks(page))[:chars]


def add_leads(items, fetch, limit, chars=600, pause=True, deadline=None, clock=time.monotonic):
    """分野ごとに上から本文の頭を取り、読めたものを limit 件まで残す（読めない記事は AI に渡さない）。"""
    got, unread, n, last = [], [], {}, {}
    for it in items:
        if deadline is not None and clock() >= deadline:
            break
        if n.get(it["field"], 0) >= limit:
            continue
        m = re.match(r"https://zenn\.dev/[^/]+/articles/([^/?#]+)", it["url"])
        url = f"https://zenn.dev/api/articles/{m[1]}" if m else it["url"]
        host = urlsplit(url).netloc
        if pause:
            time.sleep(max(0, GAP.get(host, DEFAULT_GAP) - (time.monotonic() - last.get(host, 0))))
        try:
            status, page = fetch(url)
            if status != 200:
                raise ValueError(f"HTTP {status}")
            if m:
                page = "<article>" + json.loads(page)["article"]["body_html"] + "</article>"
            text = clean_text(lead_text(page, chars))
            if not text:
                raise ValueError("本文がありません")
        except Exception as e:
            unread.append({"url": it["url"], "reason": f"{type(e).__name__}: {e}"[:120]})
        else:
            got.append(dict(it, lead=text))
            n[it["field"]] = n.get(it["field"], 0) + 1
        last[host] = time.monotonic()
    return got, unread


def http_fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            b = r.read(MAX_BYTES)
            status, content_type = r.status, r.headers.get("Content-Type", "")
    except urllib.error.HTTPError as e:
        return e.code, ""
    if b[:2] == b"\x1f\x8b":
        b = gzip.GzipFile(fileobj=io.BytesIO(b)).read(MAX_BYTES)
    return status, decode(b, content_type)


def source_name(q):
    return {"hatena": "はてなブックマーク", "zenn": "Zenn", "qiita": "Qiita"}.get(q["kind"], q["note"])


def source_url(q, date, days):
    k, v = q["kind"], q["value"]
    if k == "hatena":
        begin = date - datetime.timedelta(days=days - 1)
        return (f"https://b.hatena.ne.jp/search/title?q={quote(v)}&mode=rss&sort=recent&users=1"
                f"&date_begin={begin}&date_end={date}")
    if k == "zenn":
        return f"https://zenn.dev/api/articles?topicname={quote(v)}&order=latest&count=100"
    if k == "qiita":
        return f"https://qiita.com/tags/{quote(v)}/feed"
    return v


class Robots:
    def __init__(self, fetch):
        self.fetch, self.cache, self.lock = fetch, {}, threading.Lock()

    def ok(self, url, deadline=None, clock=time.monotonic):
        """締切を過ぎて、まだ読んでいない robots は読みに行かず None を返す。"""
        p = urlsplit(url)
        with self.lock:
            text = self.cache.get(p.netloc)
        if text is None:
            if deadline is not None and clock() >= deadline:
                return None
            try:
                status, body = self.fetch(f"https://{p.netloc}/robots.txt")
            except Exception:
                status, body = 0, ""
            # RFC 9309: 4xx は制限なし、5xx と接続不能は全部拒否として扱う
            text = body if status == 200 else ("" if 400 <= status < 500 else "User-agent: *\nDisallow: /\n")
            with self.lock:
                self.cache[p.netloc] = text
        return robots_ok(text, (p.path or "/") + (("?" + p.query) if p.query else ""))


def run(config, fetch, date, days, seen, pause=True, deadline=None, clock=time.monotonic, robots_deadline=None):
    robots, results, failed = Robots(fetch), {}, []
    widest = max([days] + [f["days"] or 0 for f in config["fields"].values()])
    by_host = {}
    for n, q in enumerate(config["queries"]):
        own = config["fields"].get(q["field"], {}).get("days")
        url = source_url(q, date, own or (days if q["field"] != "*" else widest))
        by_host.setdefault(urlsplit(url).netloc, []).append((n, q, url))

    def work(host, jobs):
        gap = GAP.get(host, DEFAULT_GAP) if pause else 0
        for n, q, url in jobs:
            try:
                if deadline is not None and clock() >= deadline:
                    raise TimeoutError("時間切れ")
                if not robots.ok(url):
                    raise ValueError("robots が許していません")
                time.sleep(gap)
                status, text = fetch(url)
                if status != 200:
                    raise ValueError(f"HTTP {status}")
                if q["kind"] == "zenn":
                    got = parse_zenn(text)
                elif q["kind"] == "updates":
                    got = parse_updates(text, url, q["note"])
                else:
                    got = parse_feed(text)
                results[n] = got
            except Exception as e:  # 1 つの源の失敗で全体を止めない
                reason = "時間切れ" if str(e) == "時間切れ" else f"{type(e).__name__}: {e}"[:160]
                failed.append({"source": source_name(q), "query": q["value"], "reason": reason})

    threads = [threading.Thread(target=work, args=kv) for kv in by_host.items()]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    items, off, raw = [], 0, {}
    for n, q in enumerate(config["queries"]):
        got = results.get(n)
        if got is None:
            continue
        raw[f"{q['kind']}:{q['value']}"] = [len(got), min((g["date"] for g in got if g["date"]), default="")]
        hint = q["field"] if q["field"] != "*" else None
        trust = q["note"] == "trust" or q["kind"] == "updates"
        for g in got:
            field = classify(g["title"], hint, config, trust)
            if field is None:
                off += 1
                continue
            src = source_name(q) if q["kind"] != "hatena" else "はてブ"
            items.append({"field": field, "title": clean_text(g["title"]), "url": clean_url(g["url"]), "source": src,
                          "date": g["date"], "reactions": g["reactions"]})
    # 同じ記事が複数の源にあるときは、反応の数があるものを残す
    items.sort(key=lambda i: (i["reactions"] is None, -(i["reactions"] or 0)))
    kept, dropped = filter_items(items, config, date, days, seen)
    passed, refused = [], {}
    for i in kept:
        ok = robots.ok(i["url"], robots_deadline, clock)
        if ok:
            passed.append(i)
        elif ok is None:  # 確かめられない記事は使わない
            dropped["時間切れ"] = dropped.get("時間切れ", 0) + 1
        else:
            h = urlsplit(i["url"]).netloc
            refused[h] = refused.get(h, 0) + 1
            dropped["robots"] = dropped.get("robots", 0) + 1
    if off:
        dropped["分野外"] = off
    passed.sort(key=lambda i: (list(config["fields"]).index(i["field"]), -(i["reactions"] or 0), i["date"]))
    counts = {f: sum(1 for i in passed if i["field"] == f) for f in config["fields"]}
    return {"date": date.isoformat(), "days": days, "items": passed, "counts": counts,
            "dropped": dropped, "robots_hosts": refused, "failed": failed, "raw": raw}


def exit_code(result):
    return 0 if result["items"] else 2


def table(result, config, top=0):
    lines = [f"# 候補 {result['date']}（直近 {result['days']} 日）", ""]
    for f, meta in config["fields"].items():
        rows = [i for i in result["items"] if i["field"] == f]
        lines += [f"## {meta['name']}（{len(rows)} 件）", "", "| # | 記事 | 源 | 日付 | 反応 |", "|---|---|---|---|---|"]
        for n, i in enumerate(rows[:top] if top else rows, 1):
            t = i["title"].replace("|", "｜").replace("[", "【").replace("]", "】")
            r = "" if i["reactions"] is None else i["reactions"]
            lines.append(f"| {n} | [{t}]({i['url']}) | {i['source']} | {i['date']} | {r} |")
        lines.append("")
    lines += ["## 落ちた源", ""]
    lines += [f"- {f['source']}（{f['query']}）: {f['reason']}" for f in result["failed"]] or ["- なし"]
    return "\n".join(lines) + "\n"


# ---- 生成した MD の照らし合わせ ------------------------------------------------
def _numbers(s):
    s = re.sub(r"(?<=\d),(?=\d{3})", "", unicodedata.normalize("NFKC", s))
    s = re.sub(r"(?<![\d.])1(?=つ)", "", s)  # 「1つの〜」は言い回しで、数の主張ではない
    return set(re.findall(r"\d+(?:\.\d+)?", s))


def verify_md(text, candidates):
    """A7〜A10 の表の行を候補と照らし、食い違いを文の並びで返す。

    見るのは、候補に無い URL・題と本文の頭に無い数字・ほかの節との二重掲載。言い切りの強さは L2 の採点で見る。
    """
    cand = {norm_url(i["url"]): i for i in candidates.get("items", [])}
    mine, others, theme, section = [], set(), "", ""
    for ln in text.splitlines():
        if ln.startswith("## "):
            section, theme = ln, ""
        elif ln.startswith("### "):
            theme = ln[4:]
        m = re.match(r"^\|\s*\d+\s*\|\s*\[(.+)\]\((https?://[^)\s]+)\)\s*\|[^|]*\|\s*(.*?)\s*\|\s*$", ln)
        if not m:
            continue
        if section.startswith("## A") and re.match(r"A(7|8|9|10)\.", theme):
            mine.append((m[2], m[3]))
        else:
            others.add(norm_url(m[2]))
    problems = []
    for url, summary in mine:
        key = norm_url(url)
        if key not in cand:
            problems.append(f"候補に無い URL: {url}")
            continue
        extra = _numbers(summary) - _numbers(cand[key]["title"] + " " + cand[key].get("lead", ""))
        if extra:
            problems.append(f"題と本文の頭に無い数字 {'・'.join(sorted(extra))}: {url}")
        if key in others:
            problems.append(f"ほかの節にも同じ記事がある: {url}")
        others.add(key)
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--keywords")
    ap.add_argument("--digest-dir")
    ap.add_argument("--date", default=datetime.datetime.now(JST).date().isoformat())
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--out")
    ap.add_argument("--table")
    ap.add_argument("--top", type=int, default=0, help="分野ごとの上限（0 は全部）")
    ap.add_argument("--lead", type=int, default=0, help="本文の頭を付ける字数（0 は付けない。--top が要る）")
    ap.add_argument("--budget", type=int, default=0, help="この秒数を過ぎたら取りに行くのをやめて、取れた分を出す")
    ap.add_argument("--verify-md", help="生成した MD の A7〜A10 を --candidates と照らす")
    ap.add_argument("--candidates")
    a = ap.parse_args(argv)
    if a.verify_md:
        if not a.candidates:
            ap.error("--verify-md には --candidates が要ります")
        problems = verify_md(Path(a.verify_md).read_text(encoding="utf-8"),
                             json.loads(Path(a.candidates).read_text(encoding="utf-8")))
        for p in problems:
            print(p)
        return 1 if problems else 0
    if not (a.keywords and a.digest_dir and a.out):
        ap.error("--keywords・--digest-dir・--out が要ります")
    if a.lead and not a.top:
        ap.error("--lead には --top が要ります")
    config, date = load_config(a.keywords), datetime.date.fromisoformat(a.date)
    if not Path(a.digest_dir).is_dir():
        ap.error(f"ダイジェストの場所がありません: {a.digest_dir}")
    now = time.monotonic()
    end = now + a.budget if a.budget else None
    # 源を読むのに 7 割、記事の先の robots に 85% まで使い、残りを本文の頭に充てる
    result = run(config, http_fetch, date, a.days, past_urls(a.digest_dir, date),
                 deadline=now + a.budget * 0.7 if a.budget else None,
                 robots_deadline=now + a.budget * 0.85 if a.budget else None)
    unread = []
    if a.top and a.lead:
        result["items"], unread = add_leads(result["items"], http_fetch, a.top, a.lead, deadline=end)
    elif a.top:
        n = {}
        result["items"] = [i for i in result["items"] if n.setdefault(i["field"], []).append(1) or len(n[i["field"]]) <= a.top]
    if a.table:
        Path(a.table).write_text(table(result, config), encoding="utf-8")
    # AI に渡すのは使う欄だけにする
    out = {k: result[k] for k in ("date", "days", "items", "counts", "failed")}
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("件数:", " ".join(f"{config['fields'][f]['name']}={c}" for f, c in result["counts"].items()))
    print("外した数:", result["dropped"])
    print("本文が読めず外した数:", len(unread))
    for f in result["failed"]:
        print(f"落ちた源: {f['source']}（{f['query']}）{f['reason']}", file=sys.stderr)
    if exit_code(result):
        print("候補が 0 件です", file=sys.stderr)
    return exit_code(result)


if __name__ == "__main__":
    sys.exit(main())
