#!/usr/bin/env bash
# capture-visual.sh — 生成 HTML の目視確認（スクリーンショット + 崩れの機械検査）
#
#   使い方: bash .claude/hooks/capture-visual.sh [htmlDir] [outDir]
#   既定:   htmlDir=docs/erp  outDir=.visual-check
#
#   出力: {outDir}/{slug}__{desktop-light|desktop-dark|mobile-light}.png
#         {outDir}/report.json
#
# なぜ要るか: HTML の文字列検査では「図が潰れている」「表が画面外へ出ている」
# 「ダークモードで文字が読めない」が分からない。実際 2026-12-07 に、生成器が
# SVG をエスケープして図が文字列として出る不具合があった。
#
# 呼び出し元: /company-erp Phase 6.5
set -euo pipefail

HTML_DIR="${1:-docs/erp}"
OUT_DIR="${2:-.visual-check}"
TOOL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../tools/visual" && pwd)"

[[ -d "$HTML_DIR" ]] || { echo "視覚確認 FAIL: ディレクトリが無い: ${HTML_DIR}" >&2; exit 1; }

# --- 日本語フォントの確認（これが無いと検証にならない）---
# 実測 2026-12-07: フォント 0 件の状態で撮影したところ、日本語が全て豆腐（□）になり
# レイアウトが一切判定できなかった。ラテン文字だけ出るので「撮れている」と誤認しやすい。
JA_FONTS=$(fc-list :lang=ja 2>/dev/null | wc -l)
if [[ "$JA_FONTS" -eq 0 ]]; then
  cat >&2 <<'MSG'
視覚確認 FAIL: 日本語フォントが 1 件も無い。
  このまま撮影すると日本語が豆腐（□）になり、レイアウトを判定できない。

  対処 A（WSL / sudo 不要）— Windows 側のフォントを参照する:
    mkdir -p ~/.config/fontconfig && cat > ~/.config/fontconfig/fonts.conf <<'EOF'
    <?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd">
    <fontconfig>
      <dir>/mnt/c/Windows/Fonts</dir>
      <alias><family>sans-serif</family>
        <prefer><family>Meiryo</family><family>Yu Gothic</family></prefer></alias>
    </fontconfig>
    EOF
    fc-cache -f

  対処 B（Linux / sudo 必要）:
    sudo apt-get install -y fonts-noto-cjk
MSG
  exit 1
fi
echo "日本語フォント: ${JA_FONTS} 件"

if [[ ! -d "${TOOL_DIR}/node_modules/playwright" ]]; then
  echo "playwright を導入します（ブラウザはキャッシュを使うため再ダウンロードしません）..."
  ( cd "$TOOL_DIR" && npm install --silent --no-audit --no-fund )
fi

# 検査そのものが、入らない図・読めない図で止まるかを、落ちる例で先に確かめる（1 分ほど）
echo "撮影の検査の試験..."
python3 -B "${TOOL_DIR}/test_capture.py" || { echo "視覚確認 FAIL: 撮影の検査の試験が落ちた（python3 ${TOOL_DIR}/test_capture.py で確認する）" >&2; exit 1; }

node "${TOOL_DIR}/capture.mjs" "$HTML_DIR" "$OUT_DIR"
