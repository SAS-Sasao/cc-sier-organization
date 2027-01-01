#!/usr/bin/env bash
# 方法・業務システム・UI/UX の記事の候補を集める（毎朝のダイジェストの A7〜A10 の材料）。
# 使い方: bash .claude/hooks/collect-method-news.sh <出力の JSON> [日付 YYYY-MM-DD]
# 台本が落ちる・0 件・壊れた JSON・時間切れのどれでも、終了コード 0 で items が配列の JSON を残し、
# 警告を出す。毎朝のダイジェスト全体は止めない。
set -u
out="$1"
date="${2:-$(TZ=Asia/Tokyo date +%Y-%m-%d)}"
org="${ORG_SLUG:-domain-tech-collection}"
collector="${METHOD_COLLECTOR:-$(dirname "$0")/collect-method-news.py}"
limit="${METHOD_TIMEOUT:-600}"

: > "$out"  # 前の回の残りを今回の結果にしない
rc=0
timeout -k 10 "$limit" python3 -B "$collector" \
  --keywords ".companies/${org}/masters/digest-method-keywords.tsv" \
  --digest-dir ".companies/${org}/docs/daily-digest" \
  --date "$date" --days 7 --top 5 --lead 900 --budget $((limit * 8 / 10)) \
  --out "$out" || rc=$?

count=$(python3 -c 'import json, sys
items = json.load(open(sys.argv[1], encoding="utf-8"))["items"]
assert isinstance(items, list) and all(i["url"] and i["title"] and "lead" in i for i in items)
print(len(items))' "$out" 2>/dev/null) || count=""

if [ -z "$count" ]; then
  case "$rc" in
    124 | 137) reason="時間切れ（${limit} 秒）" ;;
    0 | 2) reason="出力が壊れている" ;;
    *) reason="台本が落ちた（終了コード ${rc}）" ;;
  esac
  printf '{"items": [], "failed": [{"source": "候補収集", "query": "", "reason": "%s"}]}\n' "$reason" > "$out"
  echo "::warning::方法の記事の候補収集が失敗しました: ${reason}。A7〜A10 は「該当する記事はありませんでした」で出します"
elif [ "$count" = 0 ]; then
  echo "::warning::方法の記事の候補が 0 件です。A7〜A10 は「該当する記事はありませんでした」で出します"
elif [ "$rc" != 0 ]; then
  echo "::warning::方法の記事の候補収集が終了コード ${rc} で終わりました（候補 ${count} 件は使います）"
fi
exit 0
