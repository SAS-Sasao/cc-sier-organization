#!/usr/bin/env python3
"""claude-code-action の実行の記録から、数だけを取り出して出す（中身は出さない。公開の記録に残るため）。

使い方: python3 ai-run-summary.py <execution_file> [WebFetch の域を数えてよい表（digest-sources.tsv）]
GITHUB_STEP_SUMMARY があれば、そこにも書く。読めなくても 0 で終わる。
"""
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit


def name(n):
    return n if re.fullmatch(r"[A-Za-z_]{1,40}", str(n)) else "ほか"


def table(title, counts):
    rows = "".join(f"| {k} | {v} |\n" for k, v in counts.most_common())
    return f"\n| {title} | 回数 |\n|---|---|\n{rows}" if rows else f"\n{title}: 0 回\n"


def main():
    hosts = set()
    if len(sys.argv) > 2:
        for ln in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
            if ln and not ln.startswith("#"):
                hosts |= set(ln.split("\t")[3].split(","))
    try:
        log = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, ValueError, IndexError) as e:
        print(f"::warning::実行の記録が読めない（{type(e).__name__}）")
        return 0
    used, web, end = Counter(), Counter(), {}
    for m in log:
        if m.get("type") == "result":
            end = m
        content = (m.get("message") or {}).get("content")
        for b in content if isinstance(content, list) else []:
            if b.get("type") == "tool_use":
                used[name(b.get("name"))] += 1
                if b.get("name") == "WebFetch":
                    host = urlsplit(str((b.get("input") or {}).get("url", ""))).netloc
                    web[host if host in hosts else "ほか"] += 1
    denied = Counter(name(d.get("tool_name")) for d in end.get("permission_denials") or [])
    cost, secs = end.get("total_cost_usd") or 0, (end.get("duration_ms") or 0) / 1000
    text = f"## AI の段\n\n{end.get('num_turns', '?')} ターン、{secs:.0f} 秒、{cost:.2f} ドル分\n"
    text += table("使った道具", used) + table("断られた道具", denied) + (table("WebFetch の相手", web) if hosts else "")
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
