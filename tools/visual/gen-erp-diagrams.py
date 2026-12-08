#!/usr/bin/env python3
"""ERP ドキュメント群の図を生成し、各 MD のマーカー間へ差し込む。

手で SVG を複製しないための生成器。立ち位置図は 4 文書に載せ、
**開いているページだけを現在地として強調する**ため、同じ図の変種が複数要る。
複製すると必ずどれかが古くなるので、ここで一元生成する。

使い方: python3 tools/visual/gen-erp-diagrams.py
マーカー: <!-- diagram:{id} --> ... <!-- /diagram:{id} -->
"""
import re
from pathlib import Path

ERP = Path("docs/erp")

# ── 配色はすべて CSS 変数。固定色は強調（締切の赤・未決の橙）だけ ──
T, M, B, BD = "var(--text)", "var(--muted)", "var(--border)", "var(--border2)"
BG2, BG3, BG4 = "var(--bg2)", "var(--bg3)", "var(--bg4)"
AC, AC2 = "var(--accent)", "var(--accent2)"
OK, NG, WARN = "var(--ok)", "var(--ng)", "var(--warn)"


def docpath(x, y, w, h):
    """書類の形（下辺が波打つ長方形）。パワポの資料アイコンに寄せた。"""
    r = 8
    return (f"M{x+r},{y} H{x+w-r} A{r},{r} 0 0 1 {x+w},{y+r} V{y+h-13} "
            f"C{x+w*0.72:.1f},{y+h+5} {x+w*0.28:.1f},{y+h-27} {x},{y+h-13} "
            f"V{y+r} A{r},{r} 0 0 1 {x+r},{y} Z")


def docbox(x, y, w, h, title, lines, *, current=False, accent=AC, tone=BG2):
    """書類の箱。current=True で現在地として強調する。"""
    stroke, sw = (accent, 3) if current else (BD, 1.4)
    fill = f"color-mix(in srgb,{accent} 12%,{tone})" if current else tone
    o = [f'<path d="{docpath(x,y,w,h)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>']
    o.append(f'<path d="M{x+1},{y+26} H{x+w-1}" stroke="{accent if current else BD}" '
             f'stroke-width="{2 if current else 1}" opacity="{1 if current else .55}"/>')
    o.append(f'<text x="{x+w/2}" y="{y+18}" text-anchor="middle" font-size="12.5" '
             f'font-weight="700" fill="{T}">{title}</text>')
    # 本文の開始位置は箱の高さから決める。固定値 46 だと高さ 48 の箱で
    # 波打つ下辺の外に文字が出る（実測 2026-12-08: 成果物一覧・図の棚卸しで発生）。
    ty = y + (42 if h < 70 else 46)
    for i, (txt, sz, col, wt) in enumerate(lines):
        o.append(f'<text x="{x+w/2}" y="{ty}" text-anchor="middle" font-size="{sz}" '
                 f'font-weight="{wt}" fill="{col}">{txt}</text>')
        ty += sz + 6
    if current:
        o.append(f'<rect x="{x+w-60}" y="{y-11}" width="60" height="21" rx="10.5" fill="{accent}"/>')
        o.append(f'<text x="{x+w-30}" y="{y+4}" text-anchor="middle" font-size="11" '
                 f'font-weight="700" fill="#fff">現在地</text>')
    return "\n  ".join(o)


def stackbox(x, y, w, h, title, lines, *, current=False, accent=AC, tone=BG2):
    """重ねた書類。**1 冊ではなく文書群であること**を形で示す。"""
    o = []
    for d in (10, 5):
        o.append(f'<path d="{docpath(x+d, y-d, w, h)}" fill="{tone}" stroke="{BD}" '
                 f'stroke-width="1.2" opacity=".55"/>')
    o.append(docbox(x, y, w, h, title, lines, current=current, accent=accent, tone=tone))
    return "\n  ".join(o)


def arrow(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{M}" stroke-width="1.5" marker-end="url(#ah)"/>'


def line(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{M}" stroke-width="1.5"/>'


# ════════════════════════════════════════════════════════════
# O-01 立ち位置図
# ════════════════════════════════════════════════════════════
COLS = [(118, 236), (396, 236), (674, 236)]          # (x, width)
COL_LABEL = ["どう進めるか", "どう作るか", "何を出すか"]
ROWS = [("入力", 92), ("計画", 176), ("基準", 272), ("状態", 426), ("成果", 540)]


def positioning(current: str) -> str:
    cx = [x + w / 2 for x, w in COLS]
    g = []

    # ── 軸 ──
    g.append(f'<rect x="96" y="30" width="836" height="38" rx="8" fill="{BG4}" stroke="{BD}"/>')
    g.append(f'<text x="52" y="54" text-anchor="middle" font-size="11.5" font-weight="700" '
             f'fill="{AC2}" letter-spacing="2">問い</text>')
    for i, lab in enumerate(COL_LABEL):
        g.append(f'<text x="{cx[i]}" y="{55}" text-anchor="middle" font-size="14" '
                 f'font-weight="700" fill="{T}">{lab}</text>')
        if i:
            g.append(f'<line x1="{COLS[i][0]-21}" y1="36" x2="{COLS[i][0]-21}" y2="62" stroke="{BD}"/>')
    # 列の縦ガイド
    for i in range(1, 3):
        g.append(f'<line x1="{COLS[i][0]-21}" y1="74" x2="{COLS[i][0]-21}" y2="652" '
                 f'stroke="{BD}" stroke-dasharray="2 6" opacity=".7"/>')

    g.append(f'<rect x="12" y="76" width="68" height="576" rx="8" fill="{BG4}" stroke="{BD}"/>')
    g.append(f'<text x="46" y="{96}" text-anchor="middle" font-size="11.5" font-weight="700" '
             f'fill="{AC2}" letter-spacing="2">段階</text>')
    for lab, y in ROWS:
        g.append(f'<text x="46" y="{y+34}" text-anchor="middle" font-size="13" '
                 f'font-weight="700" fill="{T}">{lab}</text>')

    # ── 入力 ──
    g.append(docbox(cx[1] - 150, 80, 300, 64, "GrowthNow ブループリント",
                    [("画像 PDF・テキスト層なし / 目視で書き起こし", 10.5, M, 400)], tone=BG3))
    g.append(arrow(cx[1], 146, cx[1], 172))

    # ── 計画 ──
    g.append(docbox(cx[1] - 150, 176, 300, 64, "プログラム計画",
                    [("読解・外部 IF・論点・スケジュール", 11, M, 400)]))
    g.append(line(cx[1], 242, cx[1], 256))
    g.append(line(cx[0], 256, cx[2], 256))
    for i in range(3):
        g.append(arrow(cx[i], 256, cx[i], 274))

    # ── 基準 ──
    g.append(docbox(COLS[0][0], 278, COLS[0][1], 114, "PJ 運営ガイド",
                    [("どう進めるか", 15, AC, 700), ("体制・ゲート・完了判定", 10.5, M, 400)],
                    current=(current == "pj-operation-guide")))
    g.append(docbox(COLS[1][0], 278, COLS[1][1], 114, "インプリメント設計",
                    [("どう作るか", 15, AC, 700), ("仕組み 28 項目・標準化", 10.5, M, 400)],
                    current=(current == "system-implementation-design")))
    g.append(docbox(COLS[2][0], 278, COLS[2][1], 54, "成果物一覧",
                    [("文書 33 件 / 1 月必須 18", 10.5, M, 400)],
                    current=(current == "requirements-deliverables")))
    g.append(docbox(COLS[2][0], 338, COLS[2][1], 54, "図の棚卸し",
                    [("図 27 件 / 1 月必須 18", 10.5, M, 400)],
                    current=(current == "diagram-inventory")))

    for i in range(3):
        g.append(line(cx[i], 394, cx[i], 408))
    g.append(line(cx[0], 408, cx[2], 408))
    g.append(arrow(cx[1], 408, cx[1], 430))

    # ── 状態 ──
    g.append(docbox(cx[1] - 180, 434, 360, 72, "未決事項台帳",
                    [("何が決まっていないか — 未決 28 / 決定 6", 11, M, 400)],
                    current=(current == "open-questions"), accent=WARN, tone=BG3))
    g.append(f'<text x="{cx[1]}" y="{524}" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'台帳に載っていない未決は「決まった」ものとして扱われる</text>')
    g.append(line(cx[1], 532, cx[1], 546))
    g.append(line(263, 546, 629, 546))
    g.append(arrow(263, 546, 263, 564))
    g.append(arrow(629, 546, 629, 564))

    # ── 成果 ──
    # 要件定義書・概要設計書は **どちらも 1 冊ではない**。章ごとに版を切る文書群で、
    # かつ 要件定義 → 概要設計 の順序関係がある。重ね書類で「複数」を、
    # 横矢印で「順序」を表す。
    g.append(stackbox(118, 568, 290, 84, "要件定義書（文書群）",
                      [("業務要件 / 機能要件 / 非機能要件 / 外部 IF", 10.5, M, 400),
                       ("合意・投資判断・開発指示", 10, M, 400)], accent=AC2))
    g.append(f'<line x1="416" y1="608" x2="476" y2="608" stroke="{AC2}" stroke-width="2.4" '
             f'marker-end="url(#ah)"/>')
    g.append(f'<text x="446" y="598" text-anchor="middle" font-size="10.5" font-weight="700" '
             f'fill="{AC2}">の内容を受けて</text>')
    g.append(stackbox(484, 568, 290, 84, "概要設計書（文書群）",
                      [("アーキ方針 / データモデル / テナント / 移行", 10.5, M, 400),
                       ("方式を決める", 10, M, 400)], accent=AC2))
    g.append(f'<rect x="800" y="568" width="126" height="60" rx="10" fill="none" '
             f'stroke="#ef4444" stroke-dasharray="4 3" stroke-width="1.6"/>')
    g.append(f'<text x="863" y="594" text-anchor="middle" font-size="12.5" font-weight="700" '
             f'fill="#ef4444">2027-01-31</text>')
    g.append(f'<text x="863" y="613" text-anchor="middle" font-size="10.5" fill="{M}">両方の締切</text>')
    g.append(f'<text x="446" y="672" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'どちらも 1 冊ではない。章ごとに版を切り、要件が固まった章から設計へ送る</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。'
            f'縦軸は段階（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。'
            f'現在開いているページを現在地として強調している。" '
            f'style="width:100%;height:auto;max-width:944px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker></defs>\n'
            f'  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# E-04 前提とする構成
# ════════════════════════════════════════════════════════════
def stack() -> str:
    g = []

    def band(x, y, w, h, label, sub, col):
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="2"/>')
        g.append(f'<text x="{x+18}" y="{y+26}" font-size="14.5" font-weight="700" fill="{T}">{label}</text>')
        g.append(f'<text x="{x+18}" y="{y+46}" font-size="11" fill="{M}">{sub}</text>')

    def chip(x, y, w, label, sub):
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="52" rx="9" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="{x+w/2}" y="{y+22}" text-anchor="middle" font-size="12" '
                 f'font-weight="700" fill="{T}">{label}</text>')
        g.append(f'<text x="{x+w/2}" y="{y+40}" text-anchor="middle" font-size="10" fill="{M}">{sub}</text>')

    band(40, 20, 800, 58, "人", "決める・確かめる（範囲 / 優先順位 / 受入判定）", AC2)
    g.append(arrow(440, 78, 440, 104))

    g.append(f'<rect x="40" y="108" width="800" height="160" rx="14" fill="{BG3}" '
             f'stroke="{AC}" stroke-width="2"/>')
    g.append(f'<text x="58" y="134" font-size="14.5" font-weight="700" fill="{T}">Claude Code</text>')
    g.append(f'<text x="58" y="153" font-size="11" fill="{M}">作る（調査・設計案・実装・文書・図）</text>')
    for i, (lab, sub) in enumerate([("Skill", "工程の手順"), ("Subagent", "役割"),
                                    ("Rules / CLAUDE.md", "制約"), ("Memory", "持ち越す事実"),
                                    ("MCP", "外部接続")]):
        chip(60 + i * 156, 176, 144, lab, sub)
    g.append(arrow(440, 268, 440, 294))

    band(40, 298, 800, 58, "GitHub", "回す（gh コマンドで操作 — Issue / PR / Actions）", OK)
    g.append(arrow(440, 356, 440, 382))

    g.append(f'<rect x="200" y="386" width="220" height="58" rx="12" fill="{BG2}" stroke="{BD}" stroke-width="1.6"/>')
    g.append(f'<text x="310" y="412" text-anchor="middle" font-size="14" font-weight="700" fill="{T}">AWS</text>')
    g.append(f'<text x="310" y="431" text-anchor="middle" font-size="10.5" fill="{M}">基幹データ・長時間処理</text>')
    g.append(f'<text x="440" y="419" text-anchor="middle" font-size="12" font-weight="700" fill="{M}">または</text>')
    g.append(f'<rect x="460" y="386" width="220" height="58" rx="12" fill="{BG2}" stroke="{BD}" stroke-width="1.6"/>')
    g.append(f'<text x="570" y="412" text-anchor="middle" font-size="14" font-weight="700" fill="{T}">Vercel</text>')
    g.append(f'<text x="570" y="431" text-anchor="middle" font-size="10.5" fill="{M}">画面・素早い提供</text>')
    g.append(f'<text x="440" y="466" text-anchor="middle" font-size="10.5" fill="{WARN}">'
             f'選択基準は未決（Q-20）。Vercel を扱う標準は現状 0 件</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 880 484" role="img" aria-label="前提とする構成。'
            f'人が決め、Claude Code が Skill・Subagent・Rules・Memory・MCP を使って作り、'
            f'GitHub で回し、AWS または Vercel に載せる。" '
            f'style="width:100%;height:auto;max-width:880px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="ah2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker></defs>\n'
            f'  {body}\n</svg>'.replace('url(#ah)', 'url(#ah2)'))


# ════════════════════════════════════════════════════════════
# O-05 標準化の単位（.claude/ 配下で標準化すべきファイル）
# ════════════════════════════════════════════════════════════
# 公式の拡張ポイント（code.claude.com/docs/en の目次で実在を確認: skills / sub-agents /
# hooks / mcp / memory / settings / permissions / plugins / agent-teams / keybindings /
# statusline / output-styles）に、本リポジトリの現状を当てたもの。
#
# commands/ は入れない。**スラッシュコマンドは Skills に統合済み**で、
# /docs/en/slash-commands は /docs/en/skills へリダイレクトする（実測 2026-12-08）。
# ページのメタにも "Includes custom commands and bundled skills" とある。
#
# rules/ だけは公式の概念ではなく、CLAUDE.md を分割する自組織の慣行。
UNITS = [
    ("CLAUDE.md",      "プロジェクト指示書",        "ok",   "201 行"),
    ("settings.json",  "許す操作 / 許さない操作",   "warn", "方針未定"),
    (".mcp.json",      "外部接続（版を固定）",      "ok",   "あり"),
    ("rules/ ※非公式", "CLAUDE.md の分割",          "ok",   "9 本"),
    ("skills/",        "工程の手順＋スラッシュ",    "ok",   "19 種"),
    ("agents/",        "役割（Subagent）",          "warn", "命名未統一"),
    ("hooks/",         "自動実行",                  "ok",   "26 本"),
    ("plugins/",       "配布の単位",                "warn", "版管理なし"),
    ("memory",         "持ち越す事実",              "warn", "基準未定"),
    ("agent-teams",    "並列編成の定義",            "ng",   "無し"),
    ("keybindings",    "操作の割り当て",            "ng",   "無し"),
    ("statusline 他",  "表示・出力スタイル",        "ng",   "無し"),
]
TONE = {"ok": (OK, "あり"), "warn": (WARN, "一部"), "ng": (NG, "無し")}


def standard_units() -> str:
    g = []
    g.append(f'<text x="24" y="26" font-size="13" font-weight="700" fill="{T}">'
             f'.claude/ で標準化する単位</text>')
    cols, cw, ch, gx, gy = 3, 272, 86, 20, 16
    for i, (name, role, tone, state) in enumerate(UNITS):
        c, r = i % cols, i // cols
        x, y = 24 + c * (cw + gx), 42 + r * (ch + gy)
        col, lab = TONE[tone]
        g.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="11" fill="{BG3}" '
                 f'stroke="{col}" stroke-width="1.8"/>')
        g.append(f'<rect x="{x}" y="{y}" width="5" height="{ch}" rx="2.5" fill="{col}"/>')
        g.append(f'<text x="{x+18}" y="{y+26}" font-size="13.5" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{x+18}" y="{y+47}" font-size="11" fill="{M}">{role}</text>')
        # 全角は 1 文字 ≒ 11.5px。半角基準で幅を取ると CJK ではみ出す（実測 2026-12-08）
        pw = sum(11.5 if ord(c) > 0x2E80 else 6.5 for c in state) + 22
        g.append(f'<rect x="{x+16}" y="{y+56}" width="{pw:.0f}" height="20" rx="10" '
                 f'fill="none" stroke="{col}" stroke-width="1.2"/>')
        g.append(f'<text x="{x+16+pw/2:.0f}" y="{y+70}" text-anchor="middle" font-size="10.5" '
                 f'font-weight="700" fill="{col}">{state}</text>')
    ly = 42 + 4 * (ch + gy) + 6
    for i, (tone, txt) in enumerate([("ok", "標準あり"), ("warn", "一部・基準未定"), ("ng", "無し（作る）")]):
        col, _ = TONE[tone]
        x = 24 + i * 200
        g.append(f'<rect x="{x}" y="{ly}" width="14" height="14" rx="4" fill="{col}"/>')
        g.append(f'<text x="{x+22}" y="{ly+12}" font-size="11.5" fill="{M}">{txt}</text>')
    g.append(f'<text x="24" y="{ly+40}" font-size="11" fill="{M}">'
             f'※ commands/（カスタムスラッシュコマンド）は入れない — Skills に統合済み。'
             f'公式ドキュメントの /slash-commands は /skills へリダイレクトする</text>')
    h = ly + 58
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 900 {h}" role="img" aria-label="Claude Code で標準化すべきファイルの一覧。'
            f'.claude 配下の 12 分類について、標準あり・一部・無しを色で示している。" '
            f'style="width:100%;height:auto;max-width:900px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# O-07 開発の全体図（誰が・いつ・どこで・何を使って）
#   縦 = 場所と担い手 / 横 = 工程（時間）/ セル = 使うツール
#   docs/diagrams/ の AWS 構成図に合わせ、凡例とレイヤー（レーン）で構成する。
# ════════════════════════════════════════════════════════════
PHASES = ["決める", "作る", "検証する", "公開する", "動かす"]
LANES = [
    ("オーナー（人）",   "手元の端末",            "AC2"),
    ("Claude Code（AI）", "手元の端末で実行",      "AC"),
    ("GitHub",           "クラウド / gh で操作",  "OK"),
    ("実行環境",         "AWS または Vercel",     "INFO"),
]
# (レーン, 工程, 見出し, ツール)
CELLS = [
    (0, 0, "範囲・優先順位を決める",  "対話 / 未決事項台帳"),
    (0, 2, "受入判定・目視確認",      "スクリーンショットを見る"),
    (0, 3, "マージを承認",            "PR レビュー"),
    (1, 0, "論点を構造化",            "Skill（論点）"),
    (1, 1, "調査・設計・実装・文書・図", "Skill / Subagent / Memory"),
    (1, 2, "L0 → L1 → L2 を通す",     "検査スクリプト / Playwright"),
    (1, 3, "ブランチ・PR を作る",     "gh コマンド"),
    (2, 2, "CI で再検証",             "Actions"),
    (2, 3, "マージして配信",           "Actions / Pages"),
    (2, 4, "課題と進捗を残す",        "Issue / Projects"),
    (3, 3, "デプロイ",                "IaC（未標準）"),
    (3, 4, "稼働・監視",              "未標準"),
]
COLOR = {"AC": AC, "AC2": AC2, "OK": OK, "INFO": "var(--info)"}


def dev_overview() -> str:
    LX, LW, CW, GAP = 16, 150, 160, 14
    x0 = LX + LW + 16
    def colx(i): return x0 + i * (CW + GAP)
    HY, LH, LGAP = 34, 94, 12
    def lany(i): return HY + 44 + i * (LH + LGAP)
    W = colx(4) + CW + 16
    H = lany(3) + LH + 80
    g = []

    # 工程（横軸）
    g.append(f'<rect x="{x0}" y="{HY}" width="{colx(4)+CW-x0}" height="34" rx="8" fill="{BG4}" stroke="{BD}"/>')
    g.append(f'<text x="{LX+LW/2}" y="{HY+22}" text-anchor="middle" font-size="11.5" '
             f'font-weight="700" fill="{AC2}" letter-spacing="1">誰が / どこで ↓</text>')
    g.append(f'<text x="{colx(0)}" y="{HY-8}" font-size="11.5" font-weight="700" '
             f'fill="{AC2}" letter-spacing="1">いつ →</text>')
    for i, ph in enumerate(PHASES):
        g.append(f'<text x="{colx(i)+CW/2}" y="{HY+22}" text-anchor="middle" font-size="13.5" '
                 f'font-weight="700" fill="{T}">{ph}</text>')
        if i:
            g.append(f'<line x1="{colx(i)-GAP/2}" y1="{HY+4}" x2="{colx(i)-GAP/2}" y2="{HY+30}" stroke="{BD}"/>')

    # レーン（縦軸）
    for i, (name, place, ck) in enumerate(LANES):
        y, col = lany(i), COLOR[ck]
        g.append(f'<rect x="{LX}" y="{y}" width="{colx(4)+CW-LX}" height="{LH}" rx="10" '
                 f'fill="{BG3}" stroke="{BD}" opacity=".55"/>')
        g.append(f'<rect x="{LX}" y="{y}" width="{LW}" height="{LH}" rx="10" fill="{BG4}" stroke="{col}" stroke-width="2"/>')
        g.append(f'<rect x="{LX}" y="{y}" width="6" height="{LH}" rx="3" fill="{col}"/>')
        g.append(f'<text x="{LX+18}" y="{y+36}" font-size="13.5" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{LX+18}" y="{y+58}" font-size="10.5" fill="{M}">{place}</text>')
        # 「どこで」は各レーンに繰り返さない。縦軸ヘッダに 1 つだけ置く

    # セル
    for li, pi, head, tool in CELLS:
        x, y, col = colx(pi), lany(li) + 14, COLOR[LANES[li][2]]
        g.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{LH-28}" rx="9" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="1.6"/>')
        # 1 行に収まるなら折らない。収まらないときだけ「・」の境目で**半分に近い位置**で割る。
        # 閾値を越えた時点で切る方式だと、末尾 1 語だけが 2 行目に落ちて不格好になる
        # （実測 2026-12-08:「調査・設計・実装・文書」/「図」）。
        if len(head) <= 12 or "・" not in head:
            rows = [head]
        else:
            parts = head.split("・")
            best, bestgap = 1, 99
            for k in range(1, len(parts)):
                a = len("・".join(parts[:k])); b = len("・".join(parts[k:]))
                if max(a, b) <= 12 and abs(a - b) < bestgap:
                    best, bestgap = k, abs(a - b)
            rows = ["・".join(parts[:best]), "・".join(parts[best:])]
        ty = y + 22 if len(rows) > 1 else y + 27
        for r in rows[:2]:
            g.append(f'<text x="{x+CW/2}" y="{ty}" text-anchor="middle" font-size="11.5" '
                     f'font-weight="700" fill="{T}">{r}</text>')
            ty += 16
        g.append(f'<rect x="{x+10}" y="{y+LH-28-28}" width="{CW-20}" height="20" rx="10" '
                 f'fill="color-mix(in srgb,{col} 14%,transparent)" stroke="{col}" stroke-width="1"/>')
        # CJK を 1 文字 ≒ 10px として実幅を見積もり、チップに収まるまで字を縮める。
        # 固定サイズだと長いツール名が枠外へ出る（実測 2026-12-08: Skill / Subagent / Memory / MCP）
        fs = 9.5
        while fs > 7.0 and sum(10 if ord(c) > 0x2E80 else 5.4 for c in tool) * (fs / 9.5) > CW - 28:
            fs -= 0.5
        g.append(f'<text x="{x+CW/2}" y="{y+LH-28-14}" text-anchor="middle" font-size="{fs}" '
                 f'font-weight="700" fill="{col}">{tool}</text>')

    g.append(f'<text x="{x0}" y="{lany(3)+LH+26}" font-size="10.5" fill="{M}">'
             f'決めるのは人、作るのは AI、回すのは仕組み。検証だけは人と AI の両方が入る</text>')

    # 凡例
    ly = lany(3) + LH + 44
    for i, (ck, txt) in enumerate([("AC2", "人が担う"), ("AC", "AI が担う"),
                                   ("OK", "仕組みが自動で担う"), ("INFO", "標準が未整備")]):
        x = x0 + i * 200
        g.append(f'<rect x="{x}" y="{ly}" width="14" height="14" rx="4" fill="{COLOR[ck]}"/>')
        g.append(f'<text x="{x+22}" y="{ly+12}" font-size="11.5" fill="{M}">{txt}</text>')
    g.append(f'<text x="{LX}" y="{ly+12}" font-size="11.5" font-weight="700" fill="{T}">凡例</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="開発の全体図。'
            f'縦軸は担い手と場所（オーナー・Claude Code・GitHub・実行環境）、'
            f'横軸は工程（決める・作る・検証する・公開する・動かす）、'
            f'各セルに使うツールを示している。" '
            f'style="width:100%;height:auto;max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker></defs>\n'
            f'  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# 差し込み
# ════════════════════════════════════════════════════════════
def inject(path: Path, did: str, svg: str) -> bool:
    s = path.read_text(encoding="utf-8")
    open_m, close_m = f"<!-- diagram:{did} -->", f"<!-- /diagram:{did} -->"
    block = f"{open_m}\n\n{svg}\n\n{close_m}"
    if open_m in s and close_m in s:
        new = re.sub(re.escape(open_m) + r".*?" + re.escape(close_m), lambda _: block, s, flags=re.S)
    else:
        return False
    if new == s:
        return False
    path.write_text(new, encoding="utf-8")
    return True


if __name__ == "__main__":
    targets = {
        "pj-operation-guide": [("o-01", positioning("pj-operation-guide")),
                               ("o-07", dev_overview())],
        "system-implementation-design": [
            ("o-01", positioning("system-implementation-design")),
            ("e-04", stack()),
            ("o-05", standard_units()),
        ],
        "requirements-deliverables": [("o-01", positioning("requirements-deliverables"))],
        "open-questions": [("o-01", positioning("open-questions"))],
        "diagram-inventory": [("o-01", positioning("diagram-inventory"))],
    }
    n = 0
    for slug, items in targets.items():
        p = ERP / f"{slug}.md"
        if not p.exists():
            print(f"  skip (無し): {p}"); continue
        for did, svg in items:
            if inject(p, did, svg):
                print(f"  更新: {slug}.md ← {did}"); n += 1
            else:
                print(f"  マーカー無し or 変更なし: {slug}.md ← {did}")
    print(f"差し込み {n} 件")
