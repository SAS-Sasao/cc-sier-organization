#!/usr/bin/env python3
"""ERP 文書の文体と参照の書き方を検査する。

  K  ですます調が残っていないか（である調・体言止めに揃える）
  L  文書を番号や ID だけで指していないか（「05 §1.0」「アーキ 05」「[05](...)」「AR-05 §」）
  S  今の状態（いまは・作成中・未実装・未決の期限の日付など）を本文に書いていないか。
     書く先は未決事項台帳・事前整理の計画・確認事項一覧。それらの頁と「この文書の管理」の節は見ない

除外: 図のブロック（<!-- diagram:x --> 〜 <!-- /diagram:x -->）、行頭が < の行（SVG 等）、
コードフェンス、インラインコード、「」で囲んだ引用、リンクの URL、確認事項一覧・改版履歴の「## {文書 ID} 」の目印、
メタ表の「文書 ID」「元の文書」の行、外部の原文の引用（直前の行に <!-- 引用 --> を置いた > の行）。

使い方:
  python3 tools/erp/check-style.py [file.md ...]   # 省略時は docs/erp/**/*.md
  終了コード: 指摘があれば 1
"""
import re
import sys
from pathlib import Path

POLITE = re.compile(r"(です|ます|ました|ません|でしょう|ください|ましょう)")
REF_PATTERNS = [
    (re.compile(r"\[(\d\d|[A-Z]{2}-\d\d)\]"), "リンクの表示が番号・ID だけ"),
    (re.compile(r"(アーキ|インプリメント|インプリ|入門|サブ) ?(0\d|[1-6]\d)(?![\d.\-])"), "「アーキ 05」等の略称"),
    (re.compile(r"(?<![\w\-])(AR|AI|LB|PM)-\d\d(?![\-\d])"), "文書 ID だけで指している"),
    (re.compile(r"(?<![\d.\-/:A-Za-z§])(0[0-7]|3[0-3]|6[01]) ?(§|の §)"), "「05 §」等の番号だけの参照"),
]

# 今の状態。「まだ決めていない」（未決）と、業務の言葉（稼働中の設備・未着手・支払期限 4/30 など）は止めない
_END = r"(?= *(?:$|[|。（）]|で(?:ある|、)|だ[。|]))"
STATE = re.compile(
    r"いまは|(?<![昨古])今は|現時点で|未実装|未整備|未マージ|ベータ版|ほぼ完成|PoC ?レベル"
    rf"|(?:作って|動かして)いない{_END}|まだ(?:無い|書いていない){_END}|(?:作成中|未着手|稼働中|使用中){_END}"
    r"|\d{4}-\d\d-\d\d ?(?:の|に)?実測|実測（\d{4}|\d{4}-\d\d-\d\d 時点で|\d{1,2}/\d{1,2} 以降に|現在 ?\d")
# 期限の日付は、未決の番号（Q-・N）と同じ段落か同じ欄にあるときだけ見る
DEADLINE = re.compile(r"(?:期限(?:は|:|：)?|ともに) ?\d{1,2}/\d{1,2}|\d{1,2}/\d{1,2} ?まで|。\d{1,2}/\d{1,2}）")
OPEN_ID = re.compile(r"(?<![A-Za-z])(?:Q-|N)\d")
STATE_PAGES = {"open-questions.md", "verification-items.md", "revision-history.md", "pre-project-plan.md",
               "requirements-deliverables.md", "diagram-inventory.md"}


def body_lines(text):
    in_fence = False
    in_diagram = False
    in_quote = False
    for i, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s == "<!-- 引用 -->":
            in_quote = True
            continue
        if in_quote:
            if s.startswith(">"):
                continue
            in_quote = False
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if re.match(r"<!-- diagram:", s):
            in_diagram = True
            continue
        if re.match(r"<!-- /diagram:", s):
            in_diagram = False
            continue
        if in_fence or in_diagram or s.startswith("<"):
            continue
        yield i, line


def clean(line):
    line = re.sub(r"`[^`]*`", "", line)
    line = re.sub(r"\]\([^)]*\)", "]", line)
    line = re.sub(r"「[^「」]*」", "「」", line)
    line = re.sub(r"『[^『』]*』", "『』", line)
    return line


def check(path):
    out = []
    text = path.read_text(encoding="utf-8")
    managed = path.name in STATE_PAGES
    for i, raw in body_lines(text):
        managed = managed or raw.startswith("## この文書の管理")
        if "| 文書 ID |" in raw or raw.startswith("| 元の文書 |"):
            continue
        ln = clean(raw)
        for m in POLITE.finditer(ln):
            out.append((i, "K", f"ですます「{m.group(0)}」", raw.strip()[:80]))
        if not managed:
            hits = list(STATE.finditer(ln)) + [m for c in ln.split("|") if OPEN_ID.search(c) for m in DEADLINE.finditer(c)]
            for m in hits:
                out.append((i, "S", f"今の状態「{m.group(0)}」（台帳へ移す）", raw.strip()[:80]))
        # 見出しも検査する。ただし確認事項一覧・改版履歴の「## {文書 ID} 」（L0 の A が使う節の目印）は除く
        tgt = re.sub(r"^## [A-Z]{2}-\d\d ", "## ", raw)
        for pat, msg in REF_PATTERNS:
            for m in pat.finditer(re.sub(r"\]\([^)]*\)", "]", re.sub(r"`[^`]*`", "", tgt))):
                out.append((i, "L", f"{msg}「{m.group(0)}」", raw.strip()[:80]))
    return out


def main():
    args = sys.argv[1:]
    files = [Path(a) for a in args] if args else sorted(Path("docs/erp").rglob("*.md"))
    total = 0
    for f in files:
        for i, kind, msg, ctx in check(f):
            total += 1
            print(f"{kind} {f}:{i} {msg} … {ctx}")
    print(f"check-style: 指摘 {total} 件")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
