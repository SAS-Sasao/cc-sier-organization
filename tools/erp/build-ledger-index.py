#!/usr/bin/env python3
"""台帳の索引を書き出す。

  未決事項台帳（PM-04）§5.2  どの文書のどの節に、どの未決が出てくるか     <!-- ledger:index -->
  未決事項台帳（PM-04）§2    決定の番号と題だけの一覧                     <!-- decided:index -->
  改版履歴（PM-06）の頭      文書の名前・最後の日付・件数                 <!-- history:index -->
  確認事項一覧（PM-07）の頭  文書の名前・件数                             <!-- items:index -->

  §5.2 の未決の集合: 台帳 §1 の表で状態が ✅ でない Q-NN と、§4 の表で状態が「決定」でない N-NN
  §5.2 の走査対象:   docs/erp/**/*.md のうち文書 ID を持つもの（台帳・改版履歴・確認事項一覧を除く）
                     図（<!-- diagram:x --> 〜 <!-- /diagram:x -->）とメタ表は読まない
  改版履歴と確認事項一覧には、索引から飛ぶ目印も「## 文書 ID 題」の直前に置く
  頁の「更新日」の行は、改版履歴のその頁の最後の日にそろえる（行の無い頁はそのまま）

使い方: python3 tools/erp/build-ledger-index.py [--check]
  --check  書き換えずに、索引が古ければ exit 1
"""
import re
import sys
from datetime import date, timedelta
from pathlib import Path

ERP = Path("docs/erp")
LEDGER = ERP / "open-questions.md"
HISTORY = ERP / "revision-history.md"
ITEMS = ERP / "verification-items.md"
HEAD_RE = re.compile(r"^## ([A-Z]{2}-\d{2}) (.+)$", re.M)
SKIP = {"PM-04", "PM-06", "PM-07"}
ID_RE = re.compile(r"\b(Q-\d{2}|N\d{1,2})\b")


def open_ids(text):
    ids = set()
    sec1 = text[text.index("## 1. 未決事項"):text.index("## 2. 決定済み")]
    for ln in sec1.splitlines():
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if len(c) >= 6 and re.fullmatch(r"Q-\d{2}", c[0]) and "✅" not in c[-1]:
            ids.add(c[0])
    sec4 = text[text.index("## 4. 起票前の候補"):text.index("## 5. 文書別の未決")]
    for ln in sec4.splitlines():
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if len(c) >= 5 and re.fullmatch(r"N\d{1,2}", c[0]) and "決定" not in c[-1]:
            ids.add(c[0])
    return ids


def sort_key(i):
    return (0 if i.startswith("Q") else 1, int(re.sub(r"\D", "", i)))


def doc_index(text, ids):
    text = re.sub(r"<!-- diagram:([\w-]+) -->.*?<!-- /diagram:\1 -->", "", text, flags=re.S)
    found = {}
    sec = "冒頭"
    in_meta = True
    for ln in text.splitlines():
        h = re.match(r"^#{2,4} (\d+(?:\.\d+)*)[.\s]", ln)
        if h:
            sec, in_meta = "§" + h.group(1), False
            continue
        if ln.startswith("## "):
            sec, in_meta = ln[3:].strip()[:12], False
            continue
        if in_meta and ln.startswith("|"):
            continue
        for i in ID_RE.findall(ln):
            if i in ids:
                found.setdefault(i, [])
                if sec not in found[i]:
                    found[i].append(sec)
    return found


def doc_name(doc_id, h1):
    """H1 から本文で使う正式名称を作る（例: 「04 — データモデル（…）」→「データモデル」）。"""
    t = re.sub(r"^\d\d(?: —)? ", "", h1)
    t = re.sub(r"^インプリメント設計 \d\d ", "", t)
    t = t.split(" — ")[-1] if t.startswith("ERP 入門 — ") else t.split(" — ")[0]
    t = re.sub(r"（[^（）]*）$", "", t).strip()
    if doc_id.startswith("LB"):
        return f"ERP 入門「{t}」"
    if doc_id.startswith("AI") and doc_id != "AI-00":
        return f"インプリメント設計「{t}」"
    return t


def fill(text, mark, body):
    """<!-- mark --> 〜 <!-- /mark --> の間を body に替える。"""
    new, n = re.subn(rf"(<!-- {mark} -->\n).*?(<!-- /{mark} -->)", lambda m: m.group(1) + body + "\n" + m.group(2), text, flags=re.S)
    if n != 1:
        stop(f"索引の印 {mark} が {n} 個ある（1 個だけ置く）")
    return new


def stop(why):
    raise SystemExit("台帳の索引を書けない: " + why)


def sections(text):
    """[(文書 ID, 題, 節の中身)]。節は次の「## 」まで。"""
    out = [(m.group(1), m.group(2), re.split(r"^## ", text[m.end():], maxsplit=1, flags=re.M)[0]) for m in HEAD_RE.finditer(text)]
    near = re.findall(r"^##\s*[A-Z]{2}-\d+.*$", text, re.M)
    if len(near) != len(out):
        stop("見出しは「## AR-00 題」の形で書く: " + " / ".join(h for h in near if not HEAD_RE.fullmatch(h)))
    return out


def link(doc_id, title):
    return f"[{doc_name(doc_id, title)}](#{doc_id.lower()})"


def updated(page, last):
    """頁の「更新日」の行を、改版履歴の最後の日にする。行の無い頁はそのまま。"""
    at = max(page.find("\n## この文書の管理"), 0)      # 本文の例の表は見ない
    m = re.search(r"^\|[ *]*更新日[ *]*\|.*$", page[at:], re.M)
    if not m or last == "—":
        return page
    day = re.fullmatch(r"\| 更新日 \| (\d{4}-\d{2}-\d{2}) \|", m.group(0))
    if not day:
        stop("更新日の行は「| 更新日 | 2026-12-01 |」の形で書く: " + m.group(0))
    if day.group(1) > last:
        stop(f"{page.splitlines()[0]} の更新日 {day.group(1)} が、改版履歴の最後の日 {last} より新しい。改版履歴に行を足す")
    return page[:at + m.start()] + f"| 更新日 | {last} |" + page[at + m.end():]


def history_index(text):
    rows = ["| 文書 | 最後の変更 | 件数 |", "|---|---|---|"]
    for i, title, body in sections(text):
        first = [ln.strip("|").split("|")[0].strip() for ln in body.splitlines() if ln.startswith("|")]
        dates = [d for d in first if d != "日付" and not re.fullmatch(r":?-+:?", d)]
        bad = [d for d in dates if not re.match(r"—$|\d{4}-\d{2}-\d{2}(?!\d)", d)]      # 「2026-12-16 夕」は読める
        if bad:
            stop(f"改版履歴の {i} の日付が読めない: " + "・".join(bad))
        limit = str(date.today() + timedelta(days=1))      # CI の時計は日本より遅れるので、1 日の余りを置く
        if any(d[:10] > limit for d in dates if d != "—"):
            stop(f"改版履歴の {i} に、先の日付がある")
        rows.append(f"| {link(i, title)} | {max((d[:10] for d in dates if d != '—'), default='—')} | {len(dates)} |")
    return "\n".join(rows)


def items_index(text):
    rows = ["| 文書 | 件数（確かめた物を含む） |", "|---|---|"]
    secs = sections(text)
    links = {re.sub(r"^.*「(.+)」$", r"\1", doc_name(i, t)): link(i, t) for i, t, _ in secs}
    for i, title, body in secs:
        n = str(len(re.findall(r"^[0-9]+[.] ", body, re.M)) or "無し")
        m = re.search(r"中身の確認事項は、上の「([^」]+)」の節(?:の ([0-9・〜]+) )?にある", body)      # 分けた頁
        if m:
            if m.group(1) not in links:
                stop(f"確認事項一覧の {i} が指す「{m.group(1)}」の節が無い")
            nums = [list(map(int, x.split("〜"))) for x in (m.group(2) or "").split("・") if x]
            there = sum(x[-1] - x[0] + 1 for x in nums)
            n += f"（ほかに {re.sub(r'インプリメント設計「(.+)」]', r'\1]', links[m.group(1)])} の節" + (f"に {there}）" if there else "）")
        rows.append(f"| {link(i, title)} | {n} |")
    return "\n".join(rows)


def decided_index(text):
    m = re.search(r"^## 2[.] 決定済み$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        stop("未決事項台帳に「## 2. 決定済み」の節が無い")
    lines = [ln for ln in m.group(1).splitlines() if re.match(r"\|[\s*]*D-\d", ln)]
    found = [re.match(r"\| (D-\d{2}) \| ([^|]+) \|", ln) for ln in lines]
    if not found or None in found:
        stop("決定の行は「| D-01 | 問い |」の形で書く: " + " / ".join(ln[:30] for ln, f in zip(lines, found) if not f))
    short = lambda t: re.sub(r"（[^（）]*(?:（[^（）]*）[^（）]*)*）", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)).replace("**", "").strip()
    return "\n".join(f"- {i}: {short(t)}" for i, t in sorted(f.groups() for f in found))


def anchors(text):
    """「## 文書 ID 題」の直前に、索引から飛ぶ目印を置く（あれば置き直す）。"""
    text = re.sub(r'<!-- 節の目印 --><a id="[a-z]{2}-\d{2}"[^>]*></a>\n\n', "", text)
    return HEAD_RE.sub(lambda m: f'<!-- 節の目印 --><a id="{m.group(1).lower()}" style="scroll-margin-top:56px"></a>\n\n{m.group(0)}', text)


def with_dates(out):
    """書き出す物に、更新日の古い頁を足す。頁と改版履歴の節が 1 対 1 でなければ止める。"""
    history = HISTORY.read_text(encoding="utf-8")
    last = dict(re.findall(r"^\| \[[^\]]+\]\(#([a-z]{2}-\d{2})\) \| (\S+) \|", history_index(history), re.M))
    pages = {}
    for p in sorted(ERP.rglob("*.md")):
        m = re.search(r"^\| 文書 ID \| \*\*([A-Z]{2}-\d{2})\*\* \|$", p.read_text(encoding="utf-8"), re.M)
        if m:
            pages[m.group(1)] = p
    for i, _, body in sections(history):
        m = re.search(r"^文書: \[.*\]\(([^)]+[.]md)\)", body, re.M)
        p = pages.pop(i, None)
        if not m or p != ERP / m.group(1):
            stop(f"改版履歴の {i} の「文書:」の行が、文書 ID {i} の頁を指していない")
        old, new = out.get(p) or (p.read_text(encoding="utf-8"),) * 2
        new = updated(new, last[i.lower()])
        if p in out or old != new:
            out[p] = (old, new)
    if pages:
        stop("改版履歴に節の無い頁がある: " + "・".join(sorted(pages)))
    return out


def build():
    ledger = LEDGER.read_text(encoding="utf-8")
    ids = open_ids(ledger)
    rows = []
    for p in sorted(ERP.rglob("*.md")):
        t = p.read_text(encoding="utf-8")
        m = re.search(r"^\| 文書 ID \| \*\*([A-Z]{2}-\d{2})\*\* \|$", t, re.M)
        if not m or m.group(1) in SKIP:
            continue
        h1 = re.search(r"^# (.+)$", t, re.M).group(1)
        f = doc_index(t, ids)
        if not f:
            continue
        cell = "、".join(f"{i}（{'・'.join(f[i])}）" for i in sorted(f, key=sort_key))
        rows.append((m.group(1), f"| [{doc_name(m.group(1), h1)}]({p.relative_to(ERP)}) | {cell} |"))
    order = {"PM": 0, "AR": 1, "AI": 2, "LB": 3}
    rows.sort(key=lambda r: (order[r[0][:2]], int(r[0][3:])))
    body = "| 文書 | 出てくる未決（節） |\n|---|---|\n" + "\n".join(r[1] for r in rows)
    out = {LEDGER: (ledger, fill(fill(ledger, "ledger:index", body), "decided:index", decided_index(ledger)))}
    for p, mark, index in ((HISTORY, "history:index", history_index), (ITEMS, "items:index", items_index)):
        t = p.read_text(encoding="utf-8")
        out[p] = (t, fill(anchors(t), mark, index(t)))
    return with_dates(out)


def main():
    stale = {p: new for p, (old, new) in build().items() if old != new}
    if "--check" in sys.argv:
        if stale:
            print("台帳の索引か頁の更新日が古い（" + "・".join(p.name for p in stale) + "）: python3 tools/erp/build-ledger-index.py で書き出す")
            sys.exit(1)
        sys.exit(0)
    for p, new in stale.items():
        p.write_text(new, encoding="utf-8")
    print("build-ledger-index: " + ("更新した" if stale else "変更なし"))


if __name__ == "__main__":
    main()
