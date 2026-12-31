#!/usr/bin/env python3
"""台帳の索引を書き出す。

  未決事項台帳（PM-04）§5.2  どの文書のどの節に、どの未決が出てくるか     <!-- ledger:index -->
  未決事項台帳（PM-04）§2    決定の番号と題だけの一覧                     <!-- decided:index -->
  改版履歴（PM-06）の頭      文書の名前・最後の日付・件数                 <!-- history:index -->
  確認事項一覧（PM-07）の頭  文書の名前・件数                             <!-- items:index -->

  §5.2 の未決の集合: 台帳 §1 の表で状態が ✅ でない Q-NN と、§4 の表で状態が「決定」でない N-NN
  §5.2 の走査対象:   docs/erp/**/*.md のうち文書 ID を持つもの（台帳・改版履歴・確認事項一覧を除く）
                     図（<!-- diagram:x --> 〜 <!-- /diagram:x -->）とメタ表は読まない
  改版履歴と確認事項一覧には、索引から飛ぶ目印も「## 文書 ID 題」の下に置く

使い方: python3 tools/erp/build-ledger-index.py [--check]
  --check  書き換えずに、索引が古ければ exit 1
"""
import re
import sys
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
        raise SystemExit(f"索引の印 {mark} が {n} 個ある（1 個だけ置く）")
    return new


def sections(text):
    """[(文書 ID, 題, 節の中身)]。節は次の「## 」まで。"""
    return [(m.group(1), m.group(2), re.split(r"^## ", text[m.end():], maxsplit=1, flags=re.M)[0]) for m in HEAD_RE.finditer(text)]


def link(doc_id, title):
    return f"[{doc_name(doc_id, title)}](#{doc_id.lower()})"


def history_index(text):
    rows = ["| 文書 | 最後の変更 | 件数 |", "|---|---|---|"]
    for i, title, body in sections(text):
        dates = re.findall(r"^\| (—|\d{4}-\d{2}-\d{2}) \|", body, re.M)
        rows.append(f"| {link(i, title)} | {max((d for d in dates if d != '—'), default='—')} | {len(dates)} |")
    return "\n".join(rows)


def items_index(text):
    rows = ["| 文書 | 件数（確かめた物を含む） |", "|---|---|"]
    for i, title, body in sections(text):
        rows.append(f"| {link(i, title)} | {len(re.findall(r'^[0-9]+[.] ', body, re.M)) or '無し'} |")
    return "\n".join(rows)


def decided_index(text):
    sec = text[text.index("## 2. 決定済み"):]
    found = re.findall(r"^\| (D-\d{2}) \| ([^|]+) \|", re.split(r"^## ", sec[3:], maxsplit=1, flags=re.M)[0], re.M)
    short = lambda t: re.sub(r"（[^（）]*(?:（[^（）]*）[^（）]*)*）", "", re.sub(r"\]\([^)]*\)", "]", t)).replace("**", "").strip()
    return "\n".join(f"- {i}: {short(t)}" for i, t in sorted(found))


def anchors(text):
    """「## 文書 ID 題」の下に、索引から飛ぶ目印を置く（あれば置き直す）。"""
    text = re.sub(r'<!-- 節の目印 --><a id="[a-z]{2}-\d{2}"[^>]*></a>\n\n', "", text)
    return HEAD_RE.sub(lambda m: f'{m.group(0)}\n\n<!-- 節の目印 --><a id="{m.group(1).lower()}" style="scroll-margin-top:110px"></a>', text)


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
    return out


def main():
    stale = {p: new for p, (old, new) in build().items() if old != new}
    if "--check" in sys.argv:
        if stale:
            print("台帳の索引が古い（" + "・".join(p.name for p in stale) + "）: python3 tools/erp/build-ledger-index.py で書き出す")
            sys.exit(1)
        sys.exit(0)
    for p, new in stale.items():
        p.write_text(new, encoding="utf-8")
    print("build-ledger-index: " + ("更新した" if stale else "変更なし"))


if __name__ == "__main__":
    main()
