#!/usr/bin/env bash
# review-erp-docs.sh — ERP ドキュメントの L0 機械レビュー
#
#   対象: docs/erp/*.md
#   呼び出し元: /company-erp Phase 3
#
# 検査項目のうち A / B / E / I / J / K / M / N / O は致命（1 つでも落ちれば exit 1）。
#
# A（確認事項一覧に文書ごとの節があるか）が致命なのは、本組織の最大の弱点が
# 「確認していないことを書かない」ことだから。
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

# --- A) 確認事項一覧（致命）---
# 2026-12-17 オーナー指示: 確認していないことは文書の本体に置かず、確認事項一覧（PM-07）に
# 文書ごとの節を立てて書く。本体には成果物として書くべき内容だけを置く。
#   A1 文書 ID を持つ全文書に、確認事項一覧の「## {文書 ID} 」節があり、番号つきの項目が 1 件以上ある
#   A2 本体に「確認していないこと / 未検証事項 / 未確認事項」の章を作っていない（逆戻りを止める）
#   A3 冒頭メタ表に確認事項一覧へリンクする「履歴・確認事項」行がある（PM-06・PM-07 を除く）
#   文書 ID の無い .md も致命（突き合わせから漏れるため）
VLIST = d / "verification-items.md"
UNVERIFIED = re.compile(r'^#{1,4} .*(確認していないこと|未検証事項|未確認事項)', re.M)
DOCID = re.compile(r'^\| 文書 ID \| \*\*([A-Z]{2}-\d{2})\*\* \|$', re.M)
vtext = VLIST.read_text(encoding="utf-8") if VLIST.exists() else ""
if not vtext:
    fatal.append("A 確認事項一覧がない: verification-items.md")
vsec = {}
for m in re.finditer(r'^## ([A-Z]{2}-\d{2}) [^\n]*\n(.*?)(?=^## |\Z)', vtext, re.M | re.S):
    vsec[m.group(1)] = len(re.findall(r'^\d+\. ', m.group(2), re.M))
for p in mds:
    t = p.read_text(encoding="utf-8")
    m = DOCID.search(t)
    if not m:
        fatal.append(f"A 文書 ID がない（確認事項一覧と突き合わせられない）: {p.relative_to(d)}")
        continue
    did = m.group(1)
    if vsec.get(did, 0) == 0:
        fatal.append(f"A 確認事項一覧に {did} の節（番号つきの項目）がない: {p.relative_to(d)}")
    if p != VLIST and UNVERIFIED.search(t):
        fatal.append(f"A 本体に確認していないことの章がある（確認事項一覧へ移す）: {p.relative_to(d)}")
    if did not in ("PM-06", "PM-07"):
        row = re.search(r'^\| 履歴・確認事項 \|([^\n]*)$', t, re.M)
        if not row or "verification-items.md" not in row.group(1):
            fatal.append(f"A メタ表に確認事項一覧へリンクする「履歴・確認事項」行がない: {p.relative_to(d)}")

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

# --- C) 管理の表（警告）--- 頁の頭か、末尾の「この文書の管理」に置く
for p in mds:
    t = p.read_text(encoding="utf-8")
    head = "\n".join(t.splitlines()[:15])
    tail = t.rsplit("\n## この文書の管理", 1)
    if not any("| 作成日 " in x or "| 項目 " in x for x in (head, tail[1] if len(tail) == 2 else "")):
        warn.append(f"C 管理の表がない: {p.relative_to(d)}")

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

# --- J) 台帳の索引（致命）---
# 未決事項台帳 §2・§5.2 と、改版履歴・確認事項一覧の頭の索引は、tools/erp/build-ledger-index.py が本文から書き出す。
# 文書に未決の ID を足したり消したりしたら、書き出し直していないと止める。
idx = Path("tools/erp/build-ledger-index.py")
if idx.exists() and (d / "open-questions.md").exists():
    r = subprocess.run([sys.executable, str(idx), "--check"], capture_output=True, text=True)
    if r.returncode != 0:
        fatal.append(f"J {(r.stdout.strip() or r.stderr.strip())}")

# --- K) 文体と参照の書き方（致命）---
# 2026-12-17 オーナー指示: 成果物はである調・体言止めで書く。文書や図は番号・ID・略称で
# 指さず、名称を省略せずに書く（「05 §1.0」「アーキ 05」「AR-05 の」は何を指すか分からない）。
# 検査の中身は tools/erp/check-style.py（ですます / 番号・ID・略称だけの参照）。
sty = Path("tools/erp/check-style.py")
if sty.exists():
    r = subprocess.run([sys.executable, str(sty)] + [str(p) for p in mds], capture_output=True, text=True)
    if r.returncode != 0:
        for ln in r.stdout.strip().splitlines()[:-1][:20]:
            fatal.append(f"K 文体・参照: {ln}")
        fatal.append(f"K {r.stdout.strip().splitlines()[-1]}（python3 {sty} で確認する）")

# --- M) 文書をまたいだ整合（致命）---
# 2026-12-18 オーナー指示: 1 つの文書を更新したら、横断的に記載の矛盾が出ていないかを確かめる仕組みが欲しい。
# 機械で決められるずれ（節の番号の参照・確認事項の番号・ID の実在・L-NN の状態記号・件数と決まった事実）は
# tools/erp/check-consistency.py が止める。引用の照合（Q）と台帳の節の主張（T）は警告だが、origin/main との
# 分岐点の時点に無く、今回の変更が関わるもの（警告の行を変えた、参照先の節を変えた）は致命に上がる。
# 誤検知は tools/erp/facts.yaml の ignore に理由つきで書くと、致命に上がらなくなる。
# 「どこを見直すか」の一覧は tools/erp/impact.py が出し、L2 に渡す（Skill の §6.3）。
con = Path("tools/erp/check-consistency.py")
if con.exists():
    r = subprocess.run([sys.executable, str(con)], capture_output=True, text=True)
    lines = r.stdout.strip().splitlines()
    mwarn = []
    for ln in lines[:-1]:
        s = ln.strip()
        if s.startswith("✗"):
            fatal.append(f"M 横断の整合: {s[2:]}")
        elif s.startswith("⚠"):
            mwarn.append(s[2:])
    if mwarn:
        warn.append(f"M 横断の整合の警告 {len(mwarn)} 件（引用の照合・台帳の節の主張。python3 {con} で一覧。L2 の手がかりにする）")
    for ln in r.stderr.strip().splitlines():
        if ln.strip().startswith("（"):
            warn.append(f"M {ln.strip()}")
    if r.returncode != 0 and not any(x.startswith("M ") for x in fatal):
        fatal.append(f"M {r.stderr.strip() or (lines[-1] if lines else '実行に失敗')}")

# --- N) 図の部品の試験（致命）---
# 図の検査（製品の名前があるのにアイコンが無い、など）が、落ちる例で本当に止まるか。
# 2 つの頁に載る図 A-36 の写しが、作図の元とずれていないかも見る（test_now.py）。
# 本文に今の状態を書くと止まる検査の言葉は、test_check_style.py が確かめる。
for fig in (Path("tools/visual/test_erp_parts.py"), Path("tools/visual/test_now.py"), Path("tools/erp/test_check_style.py"), Path("tools/erp/test_facts_forbidden.py")):
    if not fig.exists():
        continue
    r = subprocess.run([sys.executable, "-B", str(fig)], capture_output=True, text=True)
    if r.returncode != 0:
        fatal.append(f"N 図の部品と検査の試験: {r.stderr.strip().splitlines()[-1] if r.stderr.strip() else '実行に失敗'}（python3 {fig} で確認する）")

# --- O) 文書の立ち位置の場所（致命）---
# 並びは「題 → 文書の立ち位置 → 目的・背景・伝えること → 全体の見取り図 → 本文 → この文書の管理」。
# 立ち位置の見出しか図（diagram:o-01）が、無いか、ほかの最初の章（## ）か **目的** より後ろにあれば止める。
# 管理の表が頭にある頁は、表の直後でよい。
MAPHEAD = re.compile(r'^#{2,4} .*文書の立ち位置\s*$')
for p in mds:
    fig = head = first = None
    code = False
    for i, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if ln.startswith("```"):
            code = not code
        if code:
            continue
        if MAPHEAD.match(ln):
            head = head or i
        elif ln.strip() == "<!-- diagram:o-01 -->":
            fig = fig or i
        elif first is None and (ln.startswith("## ") or ln.startswith("**目的**")):
            first = (i, ln[:30])
    lost = [n for n, x in (("見出し「文書の立ち位置」", head), ("図（diagram:o-01）", fig)) if not x]
    if lost:
        fatal.append(f"O 文書の立ち位置の{'と'.join(lost)}が無い: {p.relative_to(d)}")
    pos = max(fig or 0, head or 0)
    if pos and first and pos > first[0]:
        fatal.append(f"O 文書の立ち位置が先頭に無い（{pos} 行目。{first[0]} 行目の「{first[1]}」より前に置く）: {p.relative_to(d)}")

# --- 出力 ---
print(f"L0 ERP ドキュメントレビュー — 対象 {len(mds)} 件")
for w in warn:  print(f"  WARN  {w}")
for f in fatal: print(f"  FATAL {f}")
print(f"  致命 {len(fatal)} 件 / 警告 {len(warn)} 件")
if fatal:
    print("L0 FAIL"); sys.exit(1)
print("L0 PASS"); sys.exit(0)
PY
