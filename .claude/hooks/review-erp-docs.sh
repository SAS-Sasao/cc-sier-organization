#!/usr/bin/env bash
# review-erp-docs.sh — ERP ドキュメントの L0 機械レビュー
#
#   対象: docs/erp/*.md
#   呼び出し元: /company-erp Phase 3
#
# 検査項目のうち A / B / E / I は致命（1 つでも落ちれば exit 1）。
#
# A が致命なのは、本組織の最大の弱点が「確認していないことを書かない」ことだから。
# 実測（2026-08-16）: status: completed のタスク記録 237 件中、未検証事項を
# 書いていたのは 18 件（7.6%）。92.4% が無検証のまま完了扱いになっていた。
# 章の有無は機械で見られるので、ここで止める。
set -uo pipefail

ERP_DIR="${1:-docs/erp}"
[[ -d "$ERP_DIR" ]] || { echo "L0 FAIL: ディレクトリがない: ${ERP_DIR}" >&2; exit 1; }

python3 - "$ERP_DIR" <<'PY'
import sys, re
from pathlib import Path

d = Path(sys.argv[1])
# サブディレクトリ（シリーズ）も対象にする。docs/erp/basics/ 等。
mds = sorted(p for p in d.rglob("*.md"))
fatal, warn = [], []

if not mds:
    print("L0 FAIL: .md が 1 件もない"); sys.exit(1)

# --- A) 未検証事項の章（致命）---
UNVERIFIED = re.compile(r'^#{1,3} .*(確認していないこと|未検証事項|未確認事項)', re.M)
for p in mds:
    if not UNVERIFIED.search(p.read_text(encoding="utf-8")):
        fatal.append(f"A 未検証事項の章がない: {p.relative_to(d)}")

def strip_code(t):
    """コードブロックとインラインコードを除く。**例示として書いたリンクや SVG を
    本物として扱わないため。** 実測 2026-12-08: 書き方の説明表に書いた
    `[表示文字](URL)` をリンク切れと誤検知した。"""
    t = re.sub(r'(?s)```.*?```', '', t)
    return re.sub(r'`[^`\n]*`', '', t)


# --- B) 相対リンク切れ（致命）---
LINK = re.compile(r'\]\((?!https?://|#)([^)]+)\)')
for p in mds:
    for raw in LINK.findall(strip_code(p.read_text(encoding="utf-8"))):
        tgt = raw.split('#')[0].strip()
        if not tgt:
            continue
        if not (p.parent / tgt).resolve().exists():
            fatal.append(f"B リンク切れ: {p.relative_to(d)} → {tgt}")

# --- C) 冒頭メタ表（警告）---
for p in mds:
    head = "\n".join(p.read_text(encoding="utf-8").splitlines()[:15])
    if "| 作成日 " not in head and "| 項目 " not in head:
        warn.append(f"C 冒頭メタ表がない: {p.relative_to(d)}")

# --- D) 未決事項台帳の空欄（警告）---
oq = d / "open-questions.md"
if oq.exists():
    lines = oq.read_text(encoding="utf-8").splitlines()
    cols = None
    for ln in lines:
        if not ln.lstrip().startswith("|"):
            cols = None; continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if "問い" in cells and "決める人" in cells:
            cols = {k: i for i, k in enumerate(cells)}; continue
        if cols is None or set(cells) <= {""} or all(set(c) <= {"-", ":"} for c in cells):
            continue
        qid = cells[0] if cells else "?"
        if not qid.startswith("Q-"):
            continue
        for key in ("決める人", "期限"):
            i = cols.get(key)
            if i is not None and i < len(cells) and cells[i] in ("", "—", "-", "TBD", "未定"):
                warn.append(f"D {qid} の「{key}」が空: open-questions.md")

# --- E) トップページのカード（致命）---
idx = Path("docs/index.html")
if idx.exists():
    n = len(re.findall(r'href="\./erp/index\.html"[^>]*class="card"', idx.read_text(encoding="utf-8")))
    if n != 1:
        fatal.append(f"E docs/index.html の ERP カードが {n} 件（1 件であること）")
else:
    warn.append("E docs/index.html がない（カード検査をスキップ）")

# --- F) 状態記号（警告）---
if oq.exists():
    body = oq.read_text(encoding="utf-8")
    used = set(re.findall(r'[🔴🟡⚪✅🟢🔵]', body))
    bad = used - {"🔴", "🟡", "⚪", "✅"}
    if bad:
        warn.append(f"F 未定義の状態記号: {' '.join(sorted(bad))}")

# --- G) SVG の体裁（警告）---
SVG_TAG = re.compile(r'^<svg\b[^>]*>', re.M)   # 行頭のみ = 生成器が図として扱う条件と一致

for p_ in mds:
    for tag in SVG_TAG.findall(strip_code(p_.read_text(encoding="utf-8"))):
        if "aria-label" not in tag:
            warn.append(f"G SVG に aria-label がない: {p_.name}")
        if "max-width" not in tag:
            warn.append(f"G SVG に max-width がない: {p_.name}")
        if "viewBox" not in tag:
            warn.append(f"G SVG に viewBox がない: {p_.name}")

# --- H) リンクの書き方（警告）---
# ① 全角括弧のリンク記法はリンクにならない（実測 2026-12-08: 23 箇所で死んでいた）
# ② コードスパン内／裸の URL はクリックできない
for p_ in mds:
    body = strip_code(p_.read_text(encoding="utf-8"))
    for _ in re.findall(r'】\(', body):
        warn.append(f"H 全角括弧のリンク記法（リンクにならない）: {p_.relative_to(d)}")
        break
    for _ in re.findall(r'`https?://', body):
        warn.append(f"H コードスパン内の URL（クリックできない）: {p_.relative_to(d)}")
        break
    # リンク全体（[text](url)）を先に落とす。]( だけ消すと、リンク文が URL の場合に誤検知する
    stripped = re.sub(r'\[[^\]]*\]\([^)]*\)', '', re.sub(r'`[^`\n]*`', '', body))
    if re.search(r'(?<![\w/])https?://', stripped):
        warn.append(f"H リンクになっていない裸の URL: {p_.relative_to(d)}")

# --- I) 成果物タグと成果物一覧の突き合わせ（致命）---
# 成果物一覧（PM-03）の「材料・受け持つ文書」列が正本。各文書の「成果物」タグと
# §3 の集計は tools/erp/sync-deliverables.py が書き出す。手で直すと双方向に
# 食い違う（2026-12-16 の L2 で 14 か所）ため、ずれていたら止める。
import subprocess
sync = Path("tools/erp/sync-deliverables.py")
if sync.exists() and (d / "requirements-deliverables.md").exists():
    r = subprocess.run([sys.executable, str(sync), "--check"], capture_output=True, text=True)
    if r.returncode != 0:
        for ln in (r.stdout.strip().splitlines() or [r.stderr.strip()]):
            fatal.append(f"I 成果物タグの食い違い: {ln}（python3 {sync} で書き出す）")

# --- 出力 ---
print(f"L0 ERP ドキュメントレビュー — 対象 {len(mds)} 件")
for w in warn:  print(f"  WARN  {w}")
for f in fatal: print(f"  FATAL {f}")
print(f"  致命 {len(fatal)} 件 / 警告 {len(warn)} 件")
if fatal:
    print("L0 FAIL"); sys.exit(1)
print("L0 PASS"); sys.exit(0)
PY
