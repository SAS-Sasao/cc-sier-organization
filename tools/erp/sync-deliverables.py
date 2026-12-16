#!/usr/bin/env python3
"""成果物一覧（PM-03）を正本に、集計と各文書の「成果物」タグを書き出す。

  正本: docs/erp/requirements-deliverables.md の
        <!-- deliverables:pre|rd|bd --> で囲んだ表の「材料・受け持つ文書」列
  出力: 1) 同ファイル §3 の集計（<!-- deliverables:summary --> の中）
        2) docs/erp/**/*.md のメタ表「成果物」行（文書 ID から逆引き）

2026-12-16: 文書側タグと一覧の材料列を手で両方そろえたところ、双方向に
14 か所食い違った（L2 指摘）。片方を正本にして機械で書き出す。
検査は .claude/hooks/review-erp-docs.sh の I。

使い方: python3 tools/erp/sync-deliverables.py [--check]
  --check  書き換えずに、食い違いがあれば一覧を出して exit 1
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ERP = Path("docs/erp")
SRC = ERP / "requirements-deliverables.md"
DOC_ID = re.compile(r"\b(?:PM|AR|AI|LB)-\d{2}\b")


def rows(text, mark):
    m = re.search(rf"<!-- deliverables:{mark} -->(.*?)<!-- /deliverables:{mark} -->", text, re.S)
    out = []
    for ln in (m.group(1).splitlines() if m else []):
        c = [x.strip() for x in ln.strip().strip("|").split("|")]
        if len(c) >= 7 and re.match(r"^[A-G]-\d+$", c[0]):
            out.append({"id": c[0], "docs": c[5], "state": c[6]})
    return out


def did_sort(i):
    return (i[0], int(i.split("-")[1]))


def expected_tags(text):
    inv = defaultdict(set)
    for mark in ("pre", "rd", "bd"):
        for r in rows(text, mark):
            for d in DOC_ID.findall(re.sub(r"\[[^\]]*\]\([^)]*\)", "", r["docs"])):
                inv[d].add(r["id"])
    return {d: "・".join(sorted(v, key=did_sort)) for d, v in inv.items()}


def summary(text):
    pre, rd, bd = rows(text, "pre"), rows(text, "rd"), rows(text, "bd")
    def line(name, L):
        c = Counter(x["state"] for x in L)
        return f"| {name} | {len(L)} | {c['✅']} | {c['🟡']} | {c['⚪']} |"
    allr = pre + rd + bd
    g = Counter(x["id"][0] for x in allr)
    return "\n".join([
        "| 段階 | 件数 | ✅ 済 | 🟡 叩き台・材料あり | ⚪ 未着手 |",
        "|---|---|---|---|---|",
        line("§1 要件定義まで（事前整理）", pre), line("§2.1 要件定義から", rd),
        line("§2.2 概要設計（案）", bd), line("**合計**", allr), "",
        "群ごとの件数: " + " / ".join(f"{k} {g[k]}" for k in "ABCDEFG") + f"（計 {len(allr)}）",
    ])


def main():
    check = "--check" in sys.argv
    text = SRC.read_text(encoding="utf-8")
    exp = expected_tags(text)
    diffs = []
    new_sum = summary(text)
    m = re.search(r"(<!-- deliverables:summary -->\n)(.*?)(\n<!-- /deliverables:summary -->)", text, re.S)
    if not m:
        print("集計のマーカーがない: " + str(SRC)); sys.exit(1)
    if m.group(2) != new_sum:
        diffs.append("集計が表と合っていない: requirements-deliverables.md §3")
        text = text[:m.start(2)] + new_sum + text[m.end(2):]
    files = {SRC: text}   # 一覧自身は集計を直した版から始める
    for p in sorted(ERP.rglob("*.md")):
        t = files.get(p) or p.read_text(encoding="utf-8")
        mid = re.search(r"^\| 文書 ID \| \*\*([A-Z]{2}-\d{2})\*\* \|$", t, re.M)
        tag = re.search(r"^\| 成果物 \| (.*) \|$", t, re.M)
        if not mid or not tag:
            continue
        want = exp.get(mid.group(1))
        cur = tag.group(1)
        if want is None:
            if not cur.startswith("—"):
                diffs.append(f"{mid.group(1)}: タグ「{cur}」が一覧の材料列に無い → —")
                t = t[:tag.start(1)] + "—" + t[tag.end(1):]
        elif cur != want:
            diffs.append(f"{mid.group(1)}: タグ「{cur}」→ 一覧から「{want}」")
            t = t[:tag.start(1)] + want + t[tag.end(1):]
        files[p] = t
    if check:
        for d in diffs:
            print(d)
        sys.exit(1 if diffs else 0)
    for p, t in files.items():
        if t != p.read_text(encoding="utf-8"):
            p.write_text(t, encoding="utf-8")
    for d in diffs:
        print("  " + d)
    print(f"sync-deliverables: {len(diffs)} 件を書き出した")


if __name__ == "__main__":
    main()
