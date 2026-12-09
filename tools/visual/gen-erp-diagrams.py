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


# ════════════════════════════════════════════════════════════
# 共通部品: 影・グラデーション・アイコン
#   外部アセットを読まない方針なので、アイコンはすべてパスで描く。
#   色は引数で渡し、CSS 変数をそのまま入れられるようにする。
# ════════════════════════════════════════════════════════════
def defs(uid: str) -> str:
    return "\n  ".join([
        "<defs>",
        f'<marker id="ar{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>',
        f'<marker id="arA{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{AC2}"/></marker>',
        f'<marker id="arW{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{WARN}"/></marker>',
        f'<marker id="arN{uid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
        f'markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{NG}"/></marker>',
        f'<filter id="sh{uid}" x="-25%" y="-25%" width="150%" height="160%">'
        f'<feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>',
        f'<filter id="shl{uid}" x="-25%" y="-25%" width="150%" height="160%">'
        f'<feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>',
        f'<linearGradient id="gA{uid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{BG4}"/><stop offset="1" stop-color="{BG3}"/></linearGradient>',
        "</defs>",
    ])


CLOUD_D = "M20,52 a16,16 0 0,1 2,-31 a22,22 0 0,1 41,-6 a17,17 0 0,1 20,17 a15,15 0 0,1 -3,20 Z"


def cloud(x, y, w, h, stroke, fill, uid="", dash=None):
    """雲の形。クラウド側であることを形で示す（箱だと手元と区別がつかない）。"""
    sx, sy = w / 66.0, h / 48.0
    d = f' stroke-dasharray="{dash}"' if dash else ""
    f = f' filter="url(#shl{uid})"' if uid else ""
    return (f'<path d="{CLOUD_D}" transform="translate({x-18*sx:.1f},{y-4*sy:.1f}) '
            f'scale({sx:.4f},{sy:.4f})" fill="{fill}" stroke="{stroke}" stroke-width="2" '
            f'vector-effect="non-scaling-stroke"{d}{f}/>')


def ic_person(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.22:.2f}" stroke-linecap="round">'
            f'<circle cx="{cx}" cy="{cy-r*0.42}" r="{r*0.34}"/>'
            f'<path d="M{cx-r*0.62},{cy+r*0.72} a{r*0.62},{r*0.58} 0 0 1 {r*1.24},0"/></g>')


def ic_laptop(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.19:.2f}" stroke-linejoin="round">'
            f'<rect x="{cx-r*0.66}" y="{cy-r*0.66}" width="{r*1.32}" height="{r*0.92}" rx="{r*0.14}"/>'
            f'<path d="M{cx-r*0.92},{cy+r*0.52} H{cx+r*0.92} l{-r*0.16},{r*0.26} H{cx-r*0.76} Z"/></g>')


def ic_git(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.19:.2f}" stroke-linecap="round">'
            f'<circle cx="{cx-r*0.5}" cy="{cy-r*0.55}" r="{r*0.23}"/>'
            f'<circle cx="{cx-r*0.5}" cy="{cy+r*0.62}" r="{r*0.23}"/>'
            f'<circle cx="{cx+r*0.58}" cy="{cy-r*0.55}" r="{r*0.23}"/>'
            f'<path d="M{cx-r*0.5},{cy-r*0.32} V{cy+r*0.39}"/>'
            f'<path d="M{cx+r*0.58},{cy-r*0.32} v{r*0.32} a{r*0.45},{r*0.45} 0 0 1 -{r*0.45},{r*0.45} '
            f'h-{r*0.18}"/></g>')


def ic_server(cx, cy, r, col):
    o = [f'<g fill="none" stroke="{col}" stroke-width="{r*0.17:.2f}">']
    for dy in (-r*0.62, -r*0.02, r*0.58):
        o.append(f'<rect x="{cx-r*0.78}" y="{cy+dy-r*0.2}" width="{r*1.56}" height="{r*0.42}" rx="{r*0.11}"/>')
        o.append(f'<circle cx="{cx-r*0.52}" cy="{cy+dy+r*0.01}" r="{r*0.07}" fill="{col}" stroke="none"/>')
    return "".join(o) + "</g>"


def ic_chip(cx, cy, r, col):
    o = [f'<g fill="none" stroke="{col}" stroke-width="{r*0.18:.2f}" stroke-linecap="round">',
         f'<rect x="{cx-r*0.58}" y="{cy-r*0.58}" width="{r*1.16}" height="{r*1.16}" rx="{r*0.18}"/>',
         f'<rect x="{cx-r*0.24}" y="{cy-r*0.24}" width="{r*0.48}" height="{r*0.48}" rx="{r*0.08}"/>']
    for d in (-r*0.3, 0, r*0.3):
        o.append(f'<path d="M{cx+d},{cy-r*0.58} V{cy-r*0.84}"/><path d="M{cx+d},{cy+r*0.58} V{cy+r*0.84}"/>')
        o.append(f'<path d="M{cx-r*0.58},{cy+d} H{cx-r*0.84}"/><path d="M{cx+r*0.58},{cy+d} H{cx+r*0.84}"/>')
    return "".join(o) + "</g>"


def ic_doc(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.18:.2f}" stroke-linejoin="round">'
            f'<path d="M{cx-r*0.52},{cy-r*0.8} h{r*0.68} l{r*0.36},{r*0.36} v{r*1.24} h-{r*1.04} Z"/>'
            f'<path d="M{cx-r*0.28},{cy+r*0.04} h{r*0.56}"/>'
            f'<path d="M{cx-r*0.28},{cy+r*0.36} h{r*0.56}"/></g>')


def ic_brain(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.18:.2f}" stroke-linecap="round">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.62}"/>'
            f'<path d="M{cx-r*0.62},{cy} h{r*1.24}"/><path d="M{cx},{cy-r*0.62} v{r*1.24}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.18}" fill="{col}" stroke="none"/></g>')


def ic_plug(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.18:.2f}" stroke-linecap="round">'
            f'<path d="M{cx-r*0.5},{cy-r*0.7} v{r*0.5} a{r*0.5},{r*0.5} 0 0 0 {r*1.0},0 v-{r*0.5}"/>'
            f'<path d="M{cx-r*0.22},{cy-r*0.84} v{r*0.3}"/><path d="M{cx+r*0.22},{cy-r*0.84} v{r*0.3}"/>'
            f'<path d="M{cx},{cy+r*0.3} v{r*0.5}"/></g>')


def ic_shield(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.18:.2f}" stroke-linejoin="round">'
            f'<path d="M{cx},{cy-r*0.8} l{r*0.62},{r*0.26} v{r*0.5} '
            f'a{r*0.9},{r*0.9} 0 0 1 -{r*0.62},{r*0.84} '
            f'a{r*0.9},{r*0.9} 0 0 1 -{r*0.62},-{r*0.84} v-{r*0.5} Z"/></g>')


def ic_db(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.18:.2f}">'
            f'<ellipse cx="{cx}" cy="{cy-r*0.5}" rx="{r*0.66}" ry="{r*0.26}"/>'
            f'<path d="M{cx-r*0.66},{cy-r*0.5} v{r*1.0} a{r*0.66},{r*0.26} 0 0 0 {r*1.32},0 v-{r*1.0}"/>'
            f'<path d="M{cx-r*0.66},{cy} a{r*0.66},{r*0.26} 0 0 0 {r*1.32},0"/></g>')


def iconbadge(cx, cy, r, col, fn):
    """円の台座にアイコンを乗せる。パワポの SmartArt に寄せた見せ方。"""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="color-mix(in srgb,{col} 16%,transparent)" '
            f'stroke="{col}" stroke-width="1.6"/>' + fn(cx, cy, r * 0.62, col))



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
    o = [f'<path d="{docpath(x,y,w,h)}" fill="{fill}" stroke="{stroke}" '
         f'stroke-width="{sw}" filter="url(#shD)"/>']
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
                    [("文書 34 件 / 1 月必須 20", 10.5, M, 400)],
                    current=(current == "requirements-deliverables")))
    g.append(docbox(COLS[2][0], 338, COLS[2][1], 54, "図の棚卸し",
                    [("図 31 件 / 1 月必須 22", 10.5, M, 400)],
                    current=(current == "diagram-inventory")))

    for i in range(3):
        g.append(line(cx[i], 394, cx[i], 408))
    g.append(line(cx[0], 408, cx[2], 408))
    g.append(arrow(cx[1], 408, cx[1], 430))

    # ── 状態 ──
    g.append(docbox(cx[1] - 180, 434, 360, 72, "未決事項台帳",
                    [("何が決まっていないか — 未決 35 / 決定 7", 11, M, 400)],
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
            f'style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>'
            f'<filter id="shD" x="-25%" y="-25%" width="150%" height="160%">'
            f'<feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>\n'
            f'  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# E-04 前提とする構成（人 / システム / クラウド）
#   箱を縦に並べるだけだと「どこで動くか」が伝わらないので、
#   手元は角丸パネル、クラウドは雲の形で描き分ける。
# ════════════════════════════════════════════════════════════
def stack() -> str:
    U = "S"
    W = 900
    g = [defs(U)]

    def card(x, y, w, h, title, sub, col, icon, *, big=False):
        o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="13" fill="{BG2}" '
             f'stroke="{col}" stroke-width="2" filter="url(#sh{U})"/>',
             iconbadge(x + 34, y + h / 2 if not big else y + 38, 19, col, icon)]
        tx = x + 64
        o.append(f'<text x="{tx}" y="{(y+h/2-4) if not big else (y+33)}" font-size="14.5" '
                 f'font-weight="700" fill="{T}">{title}</text>')
        o.append(f'<text x="{tx}" y="{(y+h/2+16) if not big else (y+53)}" font-size="11" '
                 f'fill="{M}">{sub}</text>')
        return "\n  ".join(o)

    # ── ゾーン 1: 手元 ──
    g.append(f'<rect x="20" y="26" width="{W-40}" height="196" rx="18" fill="url(#gA{U})" '
             f'stroke="{BD}" stroke-width="1.6" stroke-dasharray="7 5"/>')
    g.append(iconbadge(52, 52, 16, AC2, ic_laptop))
    g.append(f'<text x="76" y="51" font-size="12.5" font-weight="700" fill="{T}">手元（ローカル端末）</text>')
    g.append(f'<text x="76" y="67" font-size="10.5" fill="{M}">オーナーの PC。ここで対話し、ここで AI が動く</text>')

    g.append(card(44, 90, 230, 112, "オーナー", "人 — 決める・確かめる", AC2, ic_person, big=True))
    g.append(f'<text x="68" y="174" font-size="10.5" fill="{M}">範囲 / 優先順位 / 受入判定</text>')
    g.append(f'<line x1="282" y1="146" x2="316" y2="146" stroke="{AC}" stroke-width="2.2" '
             f'marker-end="url(#arA{U})"/>')
    g.append(f'<text x="299" y="136" text-anchor="middle" font-size="9.5" fill="{M}">依頼</text>')

    g.append(card(324, 90, 532, 112, "Claude Code", "AI — 作る（調査・設計・実装・文書・図）",
                  AC, ic_brain, big=True))
    for i, (lab, fn) in enumerate([("Skill", ic_doc), ("Subagent", ic_person),
                                   ("Rules", ic_shield), ("Memory", ic_db), ("MCP", ic_plug)]):
        cx = 348 + i * 102
        g.append(f'<rect x="{cx}" y="{144}" width="94" height="44" rx="9" fill="{BG3}" stroke="{BD}"/>')
        g.append(fn(cx + 17, 166, 11, AC))
        g.append(f'<text x="{cx+56}" y="{170}" text-anchor="middle" font-size="10.5" '
                 f'font-weight="700" fill="{T}">{lab}</text>')

    g.append(f'<line x1="450" y1="222" x2="450" y2="254" stroke="{M}" stroke-width="1.8" '
             f'marker-end="url(#ar{U})"/>')
    g.append(f'<text x="462" y="244" font-size="10.5" fill="{M}">gh コマンドで送る</text>')

    # ── ゾーン 2: クラウド（ソース管理）──
    g.append(cloud(150, 258, 600, 150, OK, f"color-mix(in srgb,{OK} 8%,{BG2})", U))
    g.append(iconbadge(300, 318, 21, OK, ic_git))
    g.append(f'<text x="334" y="312" font-size="15" font-weight="700" fill="{T}">GitHub</text>')
    g.append(f'<text x="334" y="331" font-size="10.5" fill="{M}">クラウド / ソース管理・自動実行</text>')
    for i, lab in enumerate(["Issue", "PR", "Actions"]):
        cx = 480 + i * 74
        g.append(f'<rect x="{cx}" y="{300}" width="66" height="26" rx="13" '
                 f'fill="color-mix(in srgb,{OK} 14%,transparent)" stroke="{OK}"/>')
        g.append(f'<text x="{cx+33}" y="{317}" text-anchor="middle" font-size="10.5" '
                 f'font-weight="700" fill="{OK}">{lab}</text>')
    g.append(f'<text x="480" y="350" font-size="10" fill="{M}">画面操作に依存しない。AI も同じ経路で触れる</text>')

    g.append(f'<line x1="450" y1="404" x2="450" y2="436" stroke="{M}" stroke-width="1.8" '
             f'marker-end="url(#ar{U})"/>')
    g.append(f'<text x="462" y="426" font-size="10.5" fill="{M}">デプロイ</text>')

    # ── ゾーン 3: クラウド（実行環境）──
    INFO = "var(--info)"
    g.append(cloud(150, 440, 600, 150, INFO, f"color-mix(in srgb,{INFO} 8%,{BG2})", U))
    g.append(f'<text x="450" y="478" text-anchor="middle" font-size="12.5" font-weight="700" '
             f'fill="{T}">実行環境（クラウド）</text>')
    # 箱は 180px 取り、中央の「または」とは 50px 空ける（以前は本文と重なっていた）
    for bx, name, note, icn in ((224, "AWS", "基幹データ・長時間処理", ic_server),
                                (496, "Vercel", "画面・素早い提供", ic_plug)):
        g.append(f'<rect x="{bx}" y="492" width="180" height="62" rx="12" fill="{BG2}" '
                 f'stroke="{BD}" stroke-width="1.6" filter="url(#sh{U})"/>')
        g.append(iconbadge(bx + 32, 523, 17, INFO, icn))
        g.append(f'<text x="{bx+58}" y="517" font-size="13.5" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{bx+58}" y="535" font-size="9.5" fill="{M}">{note}</text>')
    g.append(f'<text x="450" y="528" text-anchor="middle" font-size="11.5" font-weight="700" '
             f'fill="{M}">または</text>')
    g.append(f'<text x="450" y="574" text-anchor="middle" font-size="10.5" fill="{WARN}">'
             f'選択基準は未決（Q-20）。Vercel を扱う標準は現状 0 件</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} 610" role="img" aria-label="前提とする構成。'
            f'手元のローカル端末でオーナーが決め Claude Code が作り、'
            f'クラウドの GitHub で回し、AWS または Vercel の実行環境に載せる。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# O-04 顧客からの改修受付（decision-cockpit の card-review）
#   要点は「画面がその場で AI を動かさない」こと。
#   経路を 5 段に割り、安全のための作りを下段にまとめる。
# ════════════════════════════════════════════════════════════
STEPS = [
    ("画面のカード", "利用者が押す", "AC2", "ic_person"),
    ("受理", "サーバ側で引き当て", "WARN", "ic_shield"),
    ("CI を起動", "workflow_dispatch", "OK", "ic_git"),
    ("AI が実行", "CI の中で動く", "AC", "ic_chip"),
    ("結果を記録", "画面が取りに来る", "INFO", "ic_db"),
]
GUARDS = [
    ("認可", "管理者だけ"), ("入力検証", "文字数の上限"),
    ("同時 1 件", "重ねて走らせない"), ("日次上限", "回数を制限"),
    ("滞留回収", "時間切れは異常にする"), ("状態遷移", "現在値を条件に含める"),
    ("秘密衛生", "鍵と外部エラーを出さない"), ("指示の混入対策", "本文はデータとして扱う"),
]


def card_review() -> str:
    U = "R"
    ICONS = {"ic_person": ic_person, "ic_shield": ic_shield, "ic_git": ic_git,
             "ic_chip": ic_chip, "ic_db": ic_db}
    COL = {"AC": AC, "AC2": AC2, "OK": OK, "WARN": WARN, "INFO": "var(--info)"}
    CW, GAP, X0, Y0, CH = 158, 30, 24, 46, 108
    W = X0 * 2 + 5 * CW + 4 * GAP
    g = [defs(U)]

    g.append(f'<text x="{X0}" y="26" font-size="12.5" font-weight="700" fill="{T}">'
             f'画面がその場で AI を動かさない。変更は CI の中で起き、記録が残り、止められる</text>')

    for i, (title, sub, ck, icn) in enumerate(STEPS):
        x, col = X0 + i * (CW + GAP), COL[ck]
        g.append(f'<rect x="{x}" y="{Y0}" width="{CW}" height="{CH}" rx="13" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="2" filter="url(#sh{U})"/>')
        g.append(iconbadge(x + CW / 2, Y0 + 33, 19, col, ICONS[icn]))
        g.append(f'<text x="{x+CW/2}" y="{Y0+74}" text-anchor="middle" font-size="13" '
                 f'font-weight="700" fill="{T}">{title}</text>')
        g.append(f'<text x="{x+CW/2}" y="{Y0+93}" text-anchor="middle" font-size="10" fill="{M}">{sub}</text>')
        g.append(f'<circle cx="{x+16}" cy="{Y0+16}" r="11" fill="{col}"/>')
        g.append(f'<text x="{x+16}" y="{Y0+20}" text-anchor="middle" font-size="11" '
                 f'font-weight="700" fill="#fff">{i+1}</text>')
        if i < 4:
            ax = x + CW + 3
            g.append(f'<line x1="{ax}" y1="{Y0+CH/2}" x2="{ax+GAP-8}" y2="{Y0+CH/2}" '
                     f'stroke="{M}" stroke-width="2" marker-end="url(#ar{U})"/>')
    labels = ["識別子のみ", "受理シーケンス", "起動", "結果を書き戻す"]
    for i, lab in enumerate(labels):
        g.append(f'<text x="{X0+(i+1)*(CW+GAP)-GAP/2}" y="{Y0+CH/2-10}" text-anchor="middle" '
                 f'font-size="9" fill="{M}">{lab}</text>')

    # 戻りの線（画面がポーリングする）
    by = Y0 + CH + 26
    g.append(f'<path d="M{X0+4*(CW+GAP)+CW/2},{Y0+CH} V{by} H{X0+CW/2} V{Y0+CH+2}" fill="none" '
             f'stroke="{M}" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#ar{U})"/>')
    g.append(f'<text x="{(X0+CW/2+X0+4*(CW+GAP)+CW/2)/2}" y="{by-6}" text-anchor="middle" '
             f'font-size="9.5" fill="{M}">画面がポーリングして表示（AI の完了を待たない）</text>')

    # 安全のための作り
    gy = by + 26
    g.append(f'<rect x="{X0}" y="{gy}" width="{W-X0*2}" height="124" rx="13" fill="{BG3}" '
             f'stroke="{BD}" stroke-dasharray="6 5"/>')
    g.append(iconbadge(X0 + 28, gy + 26, 15, WARN, ic_shield))
    g.append(f'<text x="{X0+50}" y="{gy+31}" font-size="12.5" font-weight="700" fill="{T}">'
             f'実装されている安全のための作り（8 項目）</text>')
    for i, (name, note) in enumerate(GUARDS):
        c, r = i % 4, i // 4
        x, y = X0 + 18 + c * 222, gy + 48 + r * 36
        g.append(f'<rect x="{x}" y="{y}" width="208" height="30" rx="8" fill="{BG2}" stroke="{BD}"/>')
        g.append(f'<circle cx="{x+15}" cy="{y+15}" r="4.5" fill="{WARN}"/>')
        g.append(f'<text x="{x+28}" y="{y+13}" font-size="10.5" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{x+28}" y="{y+25}" font-size="9.5" fill="{M}">{note}</text>')

    H = gy + 124 + 34
    g.append(f'<text x="{X0}" y="{H-12}" font-size="10" fill="{WARN}">'
             f'※ コードを読んだだけで動作確認はしていない。管理者限定・同時 1 件が前提で、'
             f'マルチテナントでは条件が変わる</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="顧客からの改修受付の仕組み。'
            f'画面のカードから受理、CI の起動、AI の実行、結果の記録まで 5 段で進み、'
            f'認可や同時実行制限など 8 項目の安全策が入っている。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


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
            f'style="width:100%;height:auto;min-width:738px;max-width:900px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# O-07 開発のループ（誰が・いつ・どこで・何を使って）
#
#   直線で描くと「動かす」で終わる絵になるが、実際はそうではない。
#   レビューの指摘と記録（未決台帳 / task-log）が次の周回の入力になる。
#   さらに **ループは入れ子**で、作る↔検証は 1 周の中で何度も回る（CI/CD・L0/L1/L2）。
#   外側＝案件の周回、内側＝やり直しの周回、として 1 枚で描く。
# ════════════════════════════════════════════════════════════
import math

STEPS6 = [
    ("決める",       "人 / 手元",        "未決事項台帳・論点",      "AC2",  "ic_person"),
    ("作る",         "AI / 手元",        "Skill / Subagent / Memory", "AC", "ic_brain"),
    ("検証する",     "AI＋仕組み / CI",  "L0 → L1 → L2 / Playwright", "AC", "ic_shield"),
    ("レビューする", "人 / GitHub",      "PR レビュー・受入判定",   "AC2",  "ic_person"),
    ("公開する",     "仕組み / GitHub",  "Actions / Pages",         "OK",   "ic_git"),
    ("動かす・学ぶ", "クラウド / 記録",  "稼働・task-log・Case Bank", "INFO", "ic_server"),
]
GAP_LABEL = ["依頼", "成果物", "合格したら", "承認", "配信", "次の開発へ"]


def dev_overview() -> str:
    U = "L"
    ICONS = {"ic_person": ic_person, "ic_brain": ic_brain, "ic_shield": ic_shield,
             "ic_git": ic_git, "ic_server": ic_server, "ic_db": ic_db}
    COL = {"AC": AC, "AC2": AC2, "OK": OK, "INFO": "var(--info)"}
    W, H = 900, 806
    CX, CY, R = 450, 386, 272
    CW, CH = 212, 108
    g = [defs(U)]

    def pos(deg):
        a = math.radians(deg)
        return CX + R * math.cos(a), CY + R * math.sin(a)

    angles = [-90, -30, 30, 90, 150, 210]

    # 角度方向の半分の広がり（カードが占める角度）
    def half_ext(deg):
        a = math.radians(deg)
        perp = (CW / 2) * abs(math.sin(a)) + (CH / 2) * abs(math.cos(a))
        return math.degrees(math.atan2(perp, R)) + 2.5

    # ── 外側の矢印（隙間に弧を描く）──
    for i in range(6):
        a1 = angles[i] + half_ext(angles[i])
        a2 = angles[(i + 1) % 6] + (360 if i == 5 else 0) - half_ext(angles[(i + 1) % 6])
        x1, y1 = CX + R * math.cos(math.radians(a1)), CY + R * math.sin(math.radians(a1))
        x2, y2 = CX + R * math.cos(math.radians(a2)), CY + R * math.sin(math.radians(a2))
        last = (i == 5)
        col = AC2 if last else M
        dash = ' stroke-dasharray="7 5"' if last else ""
        g.append(f'<path d="M{x1:.1f},{y1:.1f} A{R},{R} 0 0,1 {x2:.1f},{y2:.1f}" fill="none" '
                 f'stroke="{col}" stroke-width="{2.6 if last else 2}"{dash} '
                 f'marker-end="url(#{"arA" if last else "ar"}{U})"/>')
        mid = math.radians((a1 + a2) / 2)
        lx, ly = CX + (R + 52) * math.cos(mid), CY + (R + 52) * math.sin(mid)
        g.append(f'<text x="{lx:.0f}" y="{ly:.0f}" text-anchor="middle" font-size="{11 if last else 10}" '
                 f'font-weight="{700 if last else 400}" fill="{col if last else M}">{GAP_LABEL[i]}</text>')

    # ── 内側のループ（作る ↔ 検証 のやり直し）──
    # 弧で描くと「どのカード間を戻るのか」が読めず宙に浮く（実測 2026-12-08）。
    # カード 2 と 3 の間の隙間に、外向きの「成果物」とは逆向きの矢印として置く。
    bx = CX + 170
    y_top = CY - R * math.sin(math.radians(30)) + CH / 2 + 8      # カード 2 の下端の少し下
    y_bot = CY + R * math.sin(math.radians(30)) - CH / 2 - 8      # カード 3 の上端の少し上
    g.append(f'<path d="M{bx},{y_bot:.0f} C{bx-22},{(y_bot+y_top)/2:.0f} {bx-22},'
             f'{(y_bot+y_top)/2:.0f} {bx},{y_top:.0f}" fill="none" stroke="{WARN}" '
             f'stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arW{U})"/>')
    g.append(f'<text x="{bx+14}" y="{CY-4}" font-size="10" font-weight="700" fill="{WARN}">'
             f'不合格なら直す</text>')
    g.append(f'<text x="{bx+14}" y="{CY+11}" font-size="9" fill="{M}">何度でも回る</text>')

    # ── 中心（周回をまたいで残るもの）──
    g.append(f'<circle cx="{CX}" cy="{CY}" r="102" fill="{BG3}" stroke="{BD}" stroke-width="2" '
             f'filter="url(#shl{U})"/>')
    g.append(iconbadge(CX, CY - 44, 19, AC2, ic_db))
    g.append(f'<text x="{CX}" y="{CY-2}" text-anchor="middle" font-size="13" font-weight="700" '
             f'fill="{T}">記録</text>')
    for k, line in enumerate(["未決事項台帳", "task-log / Case Bank"]):
        g.append(f'<text x="{CX}" y="{CY+18+k*16}" text-anchor="middle" font-size="9.5" '
                 f'fill="{M}">{line}</text>')
    g.append(f'<text x="{CX}" y="{CY+58}" text-anchor="middle" font-size="9" fill="{AC2}">'
             f'周回ごとに更新され</text>')
    g.append(f'<text x="{CX}" y="{CY+72}" text-anchor="middle" font-size="9" fill="{AC2}">'
             f'次の入力になる</text>')

    # ── カード ──
    for i, (title, where, tool, ck, icn) in enumerate(STEPS6):
        cx_, cy_ = pos(angles[i])
        x, y, col = cx_ - CW / 2, cy_ - CH / 2, COL[ck]
        g.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{CW}" height="{CH}" rx="13" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="2.2" filter="url(#sh{U})"/>')
        g.append(f'<circle cx="{x+17:.0f}" cy="{y+17:.0f}" r="12" fill="{col}"/>')
        g.append(f'<text x="{x+17:.0f}" y="{y+21:.0f}" text-anchor="middle" font-size="11.5" '
                 f'font-weight="700" fill="#fff">{i+1}</text>')
        g.append(iconbadge(x + 38, y + 60, 18, col, ICONS[icn]))
        g.append(f'<text x="{x+66:.0f}" y="{y+48:.0f}" font-size="14" font-weight="700" fill="{T}">{title}</text>')
        g.append(f'<text x="{x+66:.0f}" y="{y+66:.0f}" font-size="9.5" fill="{M}">{where}</text>')
        fs = 9.5
        while fs > 7.2 and sum(10 if ord(c) > 0x2E80 else 5.4 for c in tool) * (fs / 9.5) > CW - 92:
            fs -= 0.5
        g.append(f'<rect x="{x+64:.0f}" y="{y+76:.0f}" width="{CW-78}" height="21" rx="10.5" '
                 f'fill="color-mix(in srgb,{col} 13%,transparent)" stroke="{col}" stroke-width="1"/>')
        g.append(f'<text x="{x+64+(CW-78)/2:.0f}" y="{y+91:.0f}" text-anchor="middle" '
                 f'font-size="{fs}" font-weight="700" fill="{col}">{tool}</text>')

    # ── 凡例 ──
    ly = H - 44
    g.append(f'<text x="24" y="{ly+12}" font-size="11.5" font-weight="700" fill="{T}">凡例</text>')
    for i, (ck, txt) in enumerate([("AC2", "人が担う"), ("AC", "AI が担う"),
                                   ("OK", "仕組みが自動で担う"), ("INFO", "実行環境・記録")]):
        x = 80 + i * 184
        g.append(f'<rect x="{x}" y="{ly}" width="14" height="14" rx="4" fill="{COL[ck]}"/>')
        g.append(f'<text x="{x+22}" y="{ly+12}" font-size="11" fill="{M}">{txt}</text>')
    g.append(f'<text x="24" y="{ly+32}" font-size="10" fill="{M}">'
             f'外側＝案件の周回（レビューの指摘と記録が次の入力になる）／'
             f'内側＝やり直しの周回（CI/CD・L0/L1/L2。1 周の中で何度も回る）</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="開発のループ図。'
            f'決める・作る・検証する・レビューする・公開する・動かすの 6 段が円環に並び、'
            f'最後から最初へ戻って次の開発につながる。内側には作ると検証を往復する'
            f'やり直しのループがあり、中心には周回をまたいで残る記録が置かれている。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# R-01 文書への束ね方（成果物 34 件 → 6 文書群）
#   どの成果物がどの冊子に入るかを 1 枚にする。表だと
#   「F 群が 3 つに割れている」ことが読み取れない。
# ════════════════════════════════════════════════════════════
GROUPS = [
    ("A 企画・投資判断", "A-1 〜 A-7", 7, 6, "AC2"),
    ("B 業務要件",       "B-1 〜 B-6", 6, 3, "AC"),
    ("C 機能要件",       "C-1 〜 C-7", 7, 5, "AC"),
    ("D 非機能要件",     "D-1 〜 D-6", 6, 1, "AC"),
    ("E 方式・前提",     "E-1 〜 E-4", 4, 4, "OK"),
    ("F 管理",           "F-1 〜 F-4", 4, 1, "WARN"),
]
BUNDLES = [
    ("① 企画・投資判断資料", "合意 / 投資判断", "PowerPoint", "AC2"),
    ("② 要件定義書（複数）", "合意 / 開発",     "MD → Word",  "AC"),
    ("③ 概要設計書（複数）", "開発",            "MD → Word",  "AC"),
    ("④ 方式・標準",         "開発",            "HTML",       "OK"),
    ("⑤ 未決事項台帳",       "全員",            "HTML",       "WARN"),
    ("⑥ PJ 運営ガイド",      "合意",            "HTML",       "WARN"),
]
# (群index, 束index, 本数ラベル)
LINKS = [(0, 0, "7"), (1, 1, "6"), (2, 1, "7"), (3, 1, "6"),
         (5, 1, "F-2"), (4, 3, "4"), (5, 4, "F-1"), (5, 5, "F-3 / F-4")]


def deliverable_map() -> str:
    U = "M1"
    COL = {"AC": AC, "AC2": AC2, "OK": OK, "WARN": WARN}
    LX, LW, RX, RW = 24, 212, 560, 330
    TOP, RH, GAP = 58, 58, 20
    def ly(i): return TOP + i * (RH + GAP)
    W, H = 1000, ly(5) + RH + 86   # 右端に ②→③ の折り返し矢印とラベルを置くため余白を取る
    g = [defs(U)]

    g.append(f'<text x="{LX}" y="34" font-size="12" font-weight="700" fill="{AC2}" '
             f'letter-spacing="1">成果物 34 件</text>')
    g.append(f'<text x="{RX}" y="34" font-size="12" font-weight="700" fill="{AC2}" '
             f'letter-spacing="1">束ねた文書 6 群</text>')

    # 接続（先に描いて箱の下へ）
    for gi, bi, lab in LINKS:
        x1, y1 = LX + LW, ly(gi) + RH / 2
        x2, y2 = RX, ly(bi) + RH / 2
        mx = (x1 + x2) / 2
        g.append(f'<path d="M{x1},{y1:.0f} C{mx},{y1:.0f} {mx},{y2:.0f} {x2},{y2:.0f}" '
                 f'fill="none" stroke="{M}" stroke-width="1.6" opacity=".75" '
                 f'marker-end="url(#ar{U})"/>')
        g.append(f'<text x="{mx:.0f}" y="{(y1+y2)/2 - 4:.0f}" text-anchor="middle" '
                 f'font-size="9" fill="{M}">{lab}</text>')

    for i, (name, ids, n, must, ck) in enumerate(GROUPS):
        y, col = ly(i), COL[ck]
        g.append(f'<rect x="{LX}" y="{y}" width="{LW}" height="{RH}" rx="11" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="1.8" filter="url(#sh{U})"/>')
        g.append(f'<rect x="{LX}" y="{y}" width="5" height="{RH}" rx="2.5" fill="{col}"/>')
        g.append(f'<text x="{LX+16}" y="{y+24}" font-size="12.5" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{LX+16}" y="{y+43}" font-size="9.5" fill="{M}">{ids}　全 {n} 件</text>')
        g.append(f'<rect x="{LX+LW-58}" y="{y+16}" width="46" height="20" rx="10" '
                 f'fill="color-mix(in srgb,{AC} 14%,transparent)" stroke="{AC}"/>')
        g.append(f'<text x="{LX+LW-35}" y="{y+30}" text-anchor="middle" font-size="10" '
                 f'font-weight="700" fill="{AC}">◎ {must}</text>')

    for i, (name, reader, fmt, ck) in enumerate(BUNDLES):
        y, col = ly(i), COL[ck]
        g.append(f'<rect x="{RX}" y="{y}" width="{RW}" height="{RH}" rx="11" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="1.8" filter="url(#sh{U})"/>')
        g.append(f'<text x="{RX+16}" y="{y+24}" font-size="12.5" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{RX+16}" y="{y+43}" font-size="9.5" fill="{M}">読み手: {reader}</text>')
        pw = sum(10 if ord(c) > 0x2E80 else 5.6 for c in fmt) + 20
        g.append(f'<rect x="{RX+RW-pw-14:.0f}" y="{y+18}" width="{pw:.0f}" height="20" rx="10" '
                 f'fill="color-mix(in srgb,{col} 14%,transparent)" stroke="{col}"/>')
        g.append(f'<text x="{RX+RW-pw/2-14:.0f}" y="{y+32}" text-anchor="middle" font-size="9.5" '
                 f'font-weight="700" fill="{col}">{fmt}</text>')

    # ② → ③ の順序
    ax = RX + RW + 14
    g.append(f'<path d="M{ax},{ly(1)+RH/2:.0f} C{ax+26},{ly(1)+RH/2:.0f} {ax+26},'
             f'{ly(2)+RH/2:.0f} {ax},{ly(2)+RH/2:.0f}" fill="none" stroke="{AC}" '
             f'stroke-width="2.4" marker-end="url(#arA{U})"/>')
    g.append(f'<text x="{ax+32}" y="{(ly(1)+ly(2))/2+RH/2:.0f}" font-size="9.5" '
             f'font-weight="700" fill="{AC}">内容を</text>')
    g.append(f'<text x="{ax+32}" y="{(ly(1)+ly(2))/2+RH/2+13:.0f}" font-size="9.5" '
             f'font-weight="700" fill="{AC}">受けて</text>')

    ny = H - 56
    g.append(f'<text x="{LX}" y="{ny}" font-size="10.5" fill="{M}">'
             f'③ 概要設計書は成果物一覧に項目を持たない。② の内容を受けて新しく書く章の集まり。</text>')
    g.append(f'<text x="{LX}" y="{ny+18}" font-size="10.5" fill="{WARN}">'
             f'F 群だけが 3 つの文書に割れる（F-1 台帳 / F-2 要件定義書 / F-3・F-4 運営ガイド）。'
             f'表では読み取りにくい箇所。</text>')
    g.append(f'<text x="{LX}" y="{ny+36}" font-size="10" fill="{M}">'
             f'◎ は 1 月必須の件数。合計 20 件。</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="成果物 34 件を 6 つの文書群へ'
            f'束ねる対応図。A 群は企画資料、B・C・D 群と F-2 は要件定義書、E 群は方式・標準、'
            f'F-1 は未決事項台帳、F-3 と F-4 は PJ 運営ガイドへ入り、'
            f'要件定義書の内容を受けて概要設計書を書く。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# R-02 成果物の紐づき（何が決まらないと何が書けないか）
#   束ね方とは別の情報。依存の向きを示す。
# ════════════════════════════════════════════════════════════
DEP_COLS = ["前提", "業務の整理", "要件の核", "制約・方式", "設計へ"]
DEP_NODES = {
    "B-1": (0, 0, "B-1 スコープ定義", "対象と対象外", "AC2"),
    "B-4": (0, 1, "B-4 法令要件一覧", "後から足せない", "WARN"),
    "A-4": (0, 2, "A-4 価格・収益の根拠", "優先順位の根拠", "AC2"),
    "B-2": (1, 0, "B-2 業務一覧", "", "AC"),
    "B-3": (1, 1, "B-3 To-Be 業務フロー", "", "AC"),
    "C-1": (2, 0, "C-1 機能一覧", "", "AC"),
    "C-4": (2, 1, "C-4 概念データモデル", "ここが要", "AC"),
    "C-5": (2, 2, "C-5 外部 IF 一覧", "作成済み", "OK"),
    "C-3": (3, 0, "C-3 権限・ロール", "", "AC"),
    "C-6": (3, 1, "C-6 アプリ改修機構", "C-4 と衝突", "NG"),
    "C-7": (3, 2, "C-7 組み込み分析", "", "AC"),
    "D-2": (3, 3, "D-2 マルチテナント要件", "", "AC"),
    "E-1": (4, 1, "E-1 アーキテクチャ方針", "", "OK"),
    "OUT": (4, 2, "概要設計書（文書群）", "ここから先", "AC2"),
}
DEP_EDGES = [
    ("B-1", "B-2", ""), ("B-1", "C-1", ""), ("A-4", "C-1", "優先順位"),
    ("B-4", "C-4", ""), ("B-4", "C-5", ""), ("B-2", "B-3", ""), ("B-3", "C-1", ""),
    ("C-1", "C-3", ""), ("C-1", "C-6", ""), ("C-4", "C-7", ""), ("C-4", "D-2", ""),
    ("C-5", "E-1", ""), ("D-2", "E-1", ""), ("E-1", "OUT", ""),
]


def deliverable_deps() -> str:
    U = "M2"
    COL = {"AC": AC, "AC2": AC2, "OK": OK, "WARN": WARN, "NG": NG}
    NW, NH, CGAP, RGAP, X0, Y0 = 186, 56, 34, 20, 24, 62
    def nx(c): return X0 + c * (NW + CGAP)
    def ny(r): return Y0 + r * (NH + RGAP)
    W, H = nx(4) + NW + 24, ny(3) + NH + 118
    g = [defs(U)]

    for i, lab in enumerate(DEP_COLS):
        g.append(f'<rect x="{nx(i)}" y="24" width="{NW}" height="26" rx="7" fill="{BG4}" stroke="{BD}"/>')
        g.append(f'<text x="{nx(i)+NW/2}" y="42" text-anchor="middle" font-size="11.5" '
                 f'font-weight="700" fill="{T}">{lab}</text>')

    # 辺（箱の下に描く）
    for a, b, lab in DEP_EDGES:
        ca, ra, *_ = DEP_NODES[a]
        cb, rb, *_ = DEP_NODES[b]
        x1, y1 = nx(ca) + NW, ny(ra) + NH / 2
        x2, y2 = nx(cb), ny(rb) + NH / 2
        mx = (x1 + x2) / 2
        g.append(f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" '
                 f'stroke="{M}" stroke-width="1.5" opacity=".8" marker-end="url(#ar{U})"/>')
        if lab:
            g.append(f'<text x="{mx:.0f}" y="{(y1+y2)/2-5:.0f}" text-anchor="middle" '
                     f'font-size="9" fill="{M}">{lab}</text>')

    # C-4 ⟷ C-6 の衝突
    x1, y1 = nx(2) + NW, ny(1) + NH / 2
    x2 = nx(3)
    g.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y1}" stroke="{NG}" stroke-width="2.6" '
             f'stroke-dasharray="6 4" marker-start="url(#arN{U})" marker-end="url(#arN{U})"/>')
    g.append(f'<text x="{(x1+x2)/2:.0f}" y="{y1-9}" text-anchor="middle" font-size="9.5" '
             f'font-weight="700" fill="{NG}">衝突</text>')

    for key, (c, r, name, note, ck) in DEP_NODES.items():
        x, y, col = nx(c), ny(r), COL[ck]
        g.append(f'<rect x="{x}" y="{y}" width="{NW}" height="{NH}" rx="11" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="{2.4 if key in ("C-4","C-6") else 1.8}" '
                 f'filter="url(#sh{U})"/>')
        g.append(f'<text x="{x+NW/2}" y="{y+(24 if note else 33)}" text-anchor="middle" '
                 f'font-size="11.5" font-weight="700" fill="{T}">{name}</text>')
        if note:
            g.append(f'<text x="{x+NW/2}" y="{y+42}" text-anchor="middle" font-size="9.5" '
                     f'fill="{col}">{note}</text>')

    # 未決台帳は全体に効く
    by = ny(3) + NH + 22
    g.append(f'<rect x="{X0}" y="{by}" width="{W-X0*2}" height="40" rx="11" fill="{BG3}" '
             f'stroke="{WARN}" stroke-width="1.8" stroke-dasharray="7 5"/>')
    g.append(iconbadge(X0 + 28, by + 20, 14, WARN, ic_db))
    g.append(f'<text x="{X0+50}" y="{by+18}" font-size="12" font-weight="700" fill="{T}">'
             f'F-1 未決事項台帳</text>')
    g.append(f'<text x="{X0+50}" y="{by+33}" font-size="9.5" fill="{M}">'
             f'上のすべてに紐づく。Q-01 / Q-02 / Q-03 / Q-04 が決まらないと C-4・C-6・D-2 が書けない</text>')
    # 台帳から各ノードへの点線は引かない。真下にある箱を貫通するため
    # （実測 2026-12-08: C-4 からの線が C-5 の箱を突き抜けた）。対象はバー内の文で示す。

    g.append(f'<text x="{X0}" y="{H-32}" font-size="10.5" fill="{M}">'
             f'矢印は「これが決まらないと次が書けない」向き。主要な依存のみを描いており、全 34 件は載せていない。</text>')
    g.append(f'<text x="{X0}" y="{H-14}" font-size="10.5" fill="{NG}">'
             f'C-4 と C-6 は双方向。片方だけ先に決めると、もう片方で破綻する（Q-01 と Q-02 は対で決める）。</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="成果物どうしの依存図。'
            f'スコープ定義と法令要件を前提に、業務の整理を経て機能一覧・概念データモデル・外部 IF 一覧へ進み、'
            f'制約と方式を経てアーキテクチャ方針から概要設計書へつながる。'
            f'概念データモデルとアプリ改修機構は双方向に衝突する。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# B-01 ERP が解くこと（1 回入力 → 各部門が同じデータを見る）
# ════════════════════════════════════════════════════════════
def erp_solves() -> str:
    U = "B1"
    W, H = 880, 330
    g = [defs(U)]
    COLS = [("営業", "受注残として見える", AC2, ic_person),
            ("在庫", "引当がかかる", OK, ic_db),
            ("会計", "売掛金が立つ", AC, ic_doc),
            ("経営", "売上見込みに反映", "var(--info)", ic_chip)]

    g.append(f'<rect x="300" y="22" width="280" height="68" rx="13" fill="{BG2}" '
             f'stroke="{AC}" stroke-width="2.4" filter="url(#sh{U})"/>')
    g.append(iconbadge(336, 56, 19, AC, ic_person))
    g.append(f'<text x="366" y="50" font-size="15" font-weight="700" fill="{T}">受注を 1 回だけ入力</text>')
    g.append(f'<text x="366" y="70" font-size="10.5" fill="{M}">入力する人も、入力する場所も 1 つ</text>')

    g.append(f'<line x1="440" y1="90" x2="440" y2="118" stroke="{M}" stroke-width="1.8"/>')
    g.append(f'<line x1="118" y1="118" x2="762" y2="118" stroke="{M}" stroke-width="1.8"/>')
    for i, (name, eff, col, icn) in enumerate(COLS):
        cx = 118 + i * 214.67
        g.append(f'<line x1="{cx:.0f}" y1="118" x2="{cx:.0f}" y2="144" stroke="{M}" '
                 f'stroke-width="1.8" marker-end="url(#ar{U})"/>')
        x = cx - 96
        g.append(f'<rect x="{x:.0f}" y="148" width="192" height="92" rx="12" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="1.8" filter="url(#sh{U})"/>')
        g.append(iconbadge(cx, 180, 17, col, icn))
        g.append(f'<text x="{cx:.0f}" y="216" text-anchor="middle" font-size="13.5" '
                 f'font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{cx:.0f}" y="233" text-anchor="middle" font-size="9.5" fill="{M}">{eff}</text>')

    g.append(f'<rect x="80" y="258" width="720" height="40" rx="11" fill="{BG3}" '
             f'stroke="{BD}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="440" y="275" text-anchor="middle" font-size="11.5" font-weight="700" fill="{T}">'
             f'見え方は部門ごとに違うが、元になっているデータは同じ 1 件</text>')
    g.append(f'<text x="440" y="291" text-anchor="middle" font-size="10" fill="{M}">'
             f'これが無いと、二重入力・数字の不一致・月次の遅れが起きる</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="ERP が解くこと。受注を 1 回だけ入力すると、'
            f'営業・在庫・会計・経営がそれぞれの見方で同じデータを見る。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# B-02 会計への仕訳はどこから来るか
# ════════════════════════════════════════════════════════════
def journal_sources() -> str:
    U = "B2"
    SRC = [("販売管理", "売上計上", "既存アプリ", AC2, ic_doc),
           ("生産管理", "原価計上", "既存アプリ", AC2, ic_chip),
           ("経費管理", "費用計上", "新規", AC, ic_doc),
           ("勤怠 → 給与", "人件費", "新規", AC, ic_person)]
    W, H = 880, 352
    g = [defs(U)]
    g.append(f'<text x="24" y="24" font-size="11.5" font-weight="700" fill="{AC2}">仕訳の出どころ</text>')
    for i, (name, kind, state, col, icn) in enumerate(SRC):
        y = 40 + i * 66
        g.append(f'<rect x="24" y="{y}" width="248" height="54" rx="11" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="1.8" filter="url(#sh{U})"/>')
        g.append(iconbadge(54, y + 27, 16, col, icn))
        g.append(f'<text x="80" y="{y+24}" font-size="13" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="80" y="{y+41}" font-size="9.5" fill="{M}">{kind}</text>')
        bw = 58 if state == "新規" else 72
        g.append(f'<rect x="{272-bw-12}" y="{y+17}" width="{bw}" height="20" rx="10" '
                 f'fill="color-mix(in srgb,{col} 14%,transparent)" stroke="{col}"/>')
        g.append(f'<text x="{272-bw/2-12}" y="{y+31}" text-anchor="middle" font-size="9.5" '
                 f'font-weight="700" fill="{col}">{state}</text>')
        g.append(f'<path d="M280,{y+27} C340,{y+27} 340,190 396,190" fill="none" stroke="{M}" '
                 f'stroke-width="1.6" opacity=".8" marker-end="url(#ar{U})"/>')

    g.append(f'<rect x="404" y="150" width="212" height="80" rx="13" fill="{BG2}" '
             f'stroke="{AC}" stroke-width="2.6" filter="url(#shl{U})"/>')
    g.append(iconbadge(440, 190, 20, AC, ic_db))
    g.append(f'<text x="470" y="184" font-size="15" font-weight="700" fill="{T}">会計（GL）</text>')
    g.append(f'<text x="470" y="203" font-size="10" fill="{M}">総勘定元帳</text>')
    g.append(f'<text x="470" y="219" font-size="10" fill="{M}">追記のみ・締めでロック</text>')

    g.append(f'<line x1="620" y1="190" x2="656" y2="190" stroke="{M}" stroke-width="1.8" '
             f'marker-end="url(#ar{U})"/>')
    for i, (lab, sub) in enumerate([("試算表", "締めた結果"), ("決算書", "年度の確定")]):
        y = 150 + i * 46
        g.append(f'<rect x="664" y="{y}" width="190" height="38" rx="10" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="680" y="{y+17}" font-size="12" font-weight="700" fill="{T}">{lab}</text>')
        g.append(f'<text x="680" y="{y+31}" font-size="9.5" fill="{M}">{sub}</text>')

    g.append(f'<rect x="24" y="306" width="830" height="34" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="40" y="327" font-size="10.5" fill="{T}">'
             f'販売管理・生産管理は既存アプリ。会計へ渡す仕訳の IF は「モジュール間」ではなく'
             f'「既存システム連携」になる（Q-30）</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="会計への仕訳の出どころ。'
            f'販売管理の売上、生産管理の原価、経費管理の費用、勤怠と給与の人件費が会計の総勘定元帳へ集まり、'
            f'試算表と決算書になる。販売と生産は既存アプリのため既存システム連携になる。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# B-03 消費税の計算と仕入税額控除
# ════════════════════════════════════════════════════════════
def tax_credit() -> str:
    U = "B3"
    W, H = 840, 206
    g = [defs(U)]
    def box(x, w, title, sub, col):
        o = [f'<rect x="{x}" y="42" width="{w}" height="72" rx="12" fill="{BG2}" '
             f'stroke="{col}" stroke-width="2" filter="url(#sh{U})"/>',
             f'<text x="{x+w/2}" y="{72}" text-anchor="middle" font-size="13" '
             f'font-weight="700" fill="{T}">{title}</text>',
             f'<text x="{x+w/2}" y="{93}" text-anchor="middle" font-size="10" fill="{M}">{sub}</text>']
        return "\n  ".join(o)
    g.append(f'<text x="24" y="28" font-size="11.5" font-weight="700" fill="{AC2}">納付する消費税額の計算</text>')
    g.append(box(24, 230, "売上時に受け取った消費税", "売った分", AC2))
    g.append(f'<text x="276" y="86" text-anchor="middle" font-size="26" font-weight="700" fill="{M}">−</text>')
    g.append(box(300, 230, "仕入等で支払った消費税", "買った分", OK))
    g.append(f'<text x="552" y="86" text-anchor="middle" font-size="22" font-weight="700" fill="{M}">＝</text>')
    g.append(box(578, 238, "納付する税額", "差し引いた残り", AC))
    g.append(f'<rect x="300" y="126" width="230" height="26" rx="13" '
             f'fill="color-mix(in srgb,{WARN} 16%,transparent)" stroke="{WARN}" stroke-width="1.6"/>')
    g.append(f'<text x="415" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="{WARN}">'
             f'これが「仕入税額控除」</text>')
    g.append(f'<line x1="415" y1="114" x2="415" y2="124" stroke="{WARN}" stroke-width="1.6"/>')
    g.append(f'<rect x="24" y="164" width="792" height="32" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="40" y="184" font-size="10.5" fill="{T}">'
             f'仕入税額控除を受けるには<tspan font-weight="700">インボイスの保存が必要</tspan>。'
             f'インボイスが無い仕入れ・経費は原則として控除できない（国税庁）</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="消費税の計算。'
            f'売上時に受け取った消費税から仕入等で支払った消費税を差し引いた残りが納付する税額で、'
            f'この差し引きが仕入税額控除。控除にはインボイスの保存が必要。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# E-05 ドキュメントの変換（原本は Markdown）
# ════════════════════════════════════════════════════════════
def doc_pipeline() -> str:
    U = "E5"
    W, H = 840, 292   # 3 つ目の箱の下端 220 と注記バーが重なっていた（実測 2026-12-09）
    g = [defs(U)]
    g.append(f'<rect x="24" y="78" width="250" height="84" rx="13" fill="{BG2}" '
             f'stroke="{AC}" stroke-width="2.6" filter="url(#shl{U})"/>')
    g.append(iconbadge(60, 120, 19, AC, ic_doc))
    g.append(f'<text x="90" y="112" font-size="15" font-weight="700" fill="{T}">Markdown</text>')
    g.append(f'<text x="90" y="131" font-size="10.5" fill="{M}">原本。Git で差分管理</text>')
    g.append(f'<text x="90" y="148" font-size="10" fill="{AC}">ここだけを編集する</text>')
    OUT = [("HTML", "読む用・GitHub Pages", OK, "あり"),
           ("Word", "要件定義書・設計書", NG, "無し"),
           ("PowerPoint", "企画・投資判断資料", NG, "無し")]
    for i, (name, use, col, state) in enumerate(OUT):
        y = 24 + i * 72
        g.append(f'<path d="M282,120 C340,120 340,{y+26} 396,{y+26}" fill="none" stroke="{M}" '
                 f'stroke-width="1.6" marker-end="url(#ar{U})"/>')
        g.append(f'<rect x="404" y="{y}" width="300" height="52" rx="11" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="1.8" filter="url(#sh{U})"/>')
        g.append(f'<text x="424" y="{y+23}" font-size="13.5" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="424" y="{y+40}" font-size="10" fill="{M}">{use}</text>')
        g.append(f'<rect x="{704-62}" y="{y+16}" width="54" height="20" rx="10" '
                 f'fill="color-mix(in srgb,{col} 15%,transparent)" stroke="{col}"/>')
        g.append(f'<text x="{704-35}" y="{y+30}" text-anchor="middle" font-size="9.5" '
                 f'font-weight="700" fill="{col}">{state}</text>')
    g.append(f'<rect x="24" y="234" width="792" height="44" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="40" y="254" font-size="10.5" font-weight="700" fill="{T}">'
             f'Office 側を直接編集しないこと。原本が 2 つに割れる</text>')
    g.append(f'<text x="40" y="270" font-size="10" fill="{M}">'
             f'Word / PowerPoint の生成は未実装（Q-10 / Q-11）。社内フォーマットを再現できるかも未検証（Q-12）</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="ドキュメントの変換。'
            f'Markdown を原本として HTML・Word・PowerPoint を生成する。'
            f'HTML は実装済み、Word と PowerPoint は未実装。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# Y-02 価格と業務範囲のポジショニング
#   **出典のある数値だけ**をプロットする。価格を確認していない製品は
#   位置を置かず、下の注記で「未確認のため非表示」と書く。
#   推測で点を置くと、比較の根拠そのものが嘘になる。
# ════════════════════════════════════════════════════════════
# (ラベル, 月額円, 業務範囲 0..1, 色, 補足, ラベル位置)
# ラベル位置は ur/ul/lr/ll（点から見て右上・左上・右下・左下）。
# 自動配置にすると近い点どうしでラベルが重なる（実測 2026-12-08:
# Team Members ¥1,199 と現状クラウド ¥400 が潰れた）。
PLOTS = [
    ("D365 BC\nTeam Members", 1199, 0.14, "var(--info)", "参照・承認・限定更新", "ur"),
    ("D365 BC\nEssentials", 11994, 0.62, AC, "財務・営業・業務管理", "ul"),
    ("D365 BC\nPremium", 16491, 0.86, AC, "＋サービス管理・製造", "ul"),
    ("現状クラウドサービス", 400, 0.04, "var(--muted)", "範囲は未確認", "lr"),
    ("GrowthNow（目標）", 8000, 0.95, AC2, "全業務アプリ＋全データ", "ll"),
]


def positioning_price() -> str:
    U = "Y2"
    W, H = 880, 470
    PL, PR_, PT, PB = 92, 40, 46, 128     # 余白
    pw, ph = W - PL - PR_, H - PT - PB
    YMAX = 18000
    def px(r): return PL + r * pw
    def py(v): return PT + ph - (v / YMAX) * ph
    g = [defs(U)]

    # 目盛り
    for v in (0, 4000, 8000, 12000, 16000):
        y = py(v)
        g.append(f'<line x1="{PL}" y1="{y:.0f}" x2="{PL+pw}" y2="{y:.0f}" stroke="{BD}" '
                 f'stroke-dasharray="3 5" opacity=".7"/>')
        g.append(f'<text x="{PL-10}" y="{y+4:.0f}" text-anchor="end" font-size="10" '
                 f'fill="{M}">{v:,}</text>')
    g.append(f'<line x1="{PL}" y1="{PT}" x2="{PL}" y2="{PT+ph}" stroke="{BD2 if False else BD}" stroke-width="1.6"/>')
    g.append(f'<line x1="{PL}" y1="{PT+ph}" x2="{PL+pw}" y2="{PT+ph}" stroke="{BD}" stroke-width="1.6"/>')
    g.append(f'<text x="{PL-62}" y="{PT-18}" font-size="11" font-weight="700" fill="{AC2}">月額（円 / ユーザー）</text>')
    g.append(f'<text x="{PL}" y="{PT+ph+26}" font-size="11" fill="{M}">狭い</text>')
    g.append(f'<text x="{PL+pw}" y="{PT+ph+26}" text-anchor="end" font-size="11" fill="{M}">全業務</text>')
    g.append(f'<text x="{PL+pw/2}" y="{PT+ph+28}" text-anchor="middle" font-size="11" '
             f'font-weight="700" fill="{AC2}">カバーする業務範囲 →</text>')

    # GrowthNow と Premium の差を帯で示す
    g.append(f'<rect x="{px(0.88):.0f}" y="{py(16491):.0f}" width="{px(0.99)-px(0.88):.0f}" '
             f'height="{py(8000)-py(16491):.0f}" fill="color-mix(in srgb,{AC2} 12%,transparent)" '
             f'stroke="{AC2}" stroke-dasharray="4 4"/>')
    g.append(f'<text x="{px(0.935):.0f}" y="{(py(16491)+py(8000))/2:.0f}" text-anchor="middle" '
             f'font-size="10.5" font-weight="700" fill="{AC2}">約 1/2</text>')

    for label, yen, rng, col, note, pos in PLOTS:
        x, y = px(rng), py(yen)
        g.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{col}" opacity=".9"/>')
        g.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="none" stroke="{col}" opacity=".45"/>')
        lines = label.split("\n")
        right = pos[1] == "r"
        anchor = "start" if right else "end"
        lx = x + 22 if right else x - 22
        n = len(lines) + 1                       # 補足行を含めた行数
        ty = (y - (n - 1) * 15 - 2) if pos[0] == "u" else (y + 16)
        for ln in lines:
            g.append(f'<text x="{lx:.0f}" y="{ty:.0f}" text-anchor="{anchor}" font-size="11.5" '
                     f'font-weight="700" fill="{T}">{ln}</text>')
            ty += 15
        g.append(f'<text x="{lx:.0f}" y="{ty:.0f}" text-anchor="{anchor}" font-size="9.5" '
                 f'fill="{col}">¥{yen:,}／{note}</text>')

    # 出典
    ly = H - 86
    g.append(f'<rect x="24" y="{ly}" width="{W-48}" height="68" rx="11" fill="{BG3}" '
             f'stroke="{BD}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="40" y="{ly+20}" font-size="10.5" fill="{T}">'
             f'<tspan font-weight="700">D365 の 3 点</tspan>: Microsoft 公式（日本）の価格ページ。'
             f'年払い・税別。2026-12-08 取得</text>')
    g.append(f'<text x="40" y="{ly+38}" font-size="10.5" fill="{T}">'
             f'<tspan font-weight="700">現状クラウド / GrowthNow の 2 点</tspan>: ブループリント（画像 PDF の目視読み取り）。'
             f'<tspan fill="{WARN}">数値は Q-15 / D-03 で要確認</tspan></text>')
    g.append(f'<text x="40" y="{ly+56}" font-size="10" fill="{WARN}">'
             f'SAP / Oracle / 国産統合型 / 業務特化クラウド / kintone は'
             f'<tspan font-weight="700">価格を確認していないため非表示</tspan>。推測で点を置かない</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="価格と業務範囲のポジショニング図。'
            f'縦軸が月額単価、横軸がカバーする業務範囲。Microsoft Dynamics 365 Business Central の 3 プランと、'
            f'ブループリント記載の現状クラウドサービスおよび GrowthNow の目標価格をプロットしている。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# Y-04 機能カバー範囲の比較（D365 BC / GEN / GrowthNow）
#   ✅ 公式に記載あり / 🔶 条件つき・別製品 / ？ 未確認 / — 記載なし
#   **確認できていないものを ✅ にしない。** 比較の価値は、
#   「分かっていないところが分かること」にもある。
# ════════════════════════════════════════════════════════════
CMP_ROWS = [
    ("会計・財務",          "o", "q", "o"),
    ("固定資産",            "o", "q", "q"),
    ("販売",                "o", "o", "o"),
    ("購買",                "o", "q", "q"),
    ("在庫",                "o", "o", "q"),
    ("倉庫管理",            "o", "q", "q"),
    ("生産・製造",          "p", "o", "o"),
    ("所要量計画（MRP）",   "o", "o", "q"),
    ("原価・間接費配賦",    "o", "o", "q"),
    ("プロジェクト管理",    "o", "o", "x"),
    ("人事（記録）",        "o", "q", "o"),
    ("勤怠",                "x", "q", "o"),
    ("給与計算",            "x", "q", "o"),
    ("経費精算",            "q", "q", "o"),
    ("CRM・顧客管理",       "o", "q", "x"),
    ("組み込み分析",        "o", "o", "o"),
    ("ノーコード拡張",      "h", "o", "o"),
    ("API 公開",            "o", "o", "q"),
    ("ワークフロー・承認",  "o", "q", "q"),
    ("EDI・電子データ交換", "o", "o", "q"),
    ("専有環境の選択",      "q", "o", "q"),
    ("業種別エディション",  "x", "o", "x"),
]
CMP_COLS = [("D365 BC", "Microsoft Learn"), ("GEN", "公式サイト"), ("GrowthNow", "ブループリント / 想定")]
MARKS = {"o": ("✓", "OK"), "p": ("P", "OK"), "h": ("△", "WARN"),
         "q": ("?", "MUTE"), "x": ("—", "NG")}


def feature_matrix() -> str:
    U = "Y4"
    CM = {"OK": OK, "WARN": WARN, "NG": NG, "MUTE": M}
    LW, CW, RH, X0, Y0 = 212, 136, 25, 24, 92   # Y0 は列ヘッダの分を見て下げる
    W = X0 * 2 + LW + 3 * CW
    H = Y0 + len(CMP_ROWS) * RH + 136
    g = [defs(U)]

    g.append(f'<text x="{X0}" y="26" font-size="12.5" font-weight="700" fill="{T}">'
             f'機能カバー範囲の比較</text>')
    g.append(f'<text x="{X0}" y="44" font-size="10" fill="{M}">'
             f'公式に記載が確認できたものだけ ✓ にしている。? は確認できていないという意味で、無いという意味ではない</text>')

    for i, (name, src) in enumerate(CMP_COLS):
        x = X0 + LW + i * CW
        hl = (i == 2)
        g.append(f'<rect x="{x}" y="{Y0-32}" width="{CW-6}" height="30" rx="7" '
                 f'fill="{"color-mix(in srgb,"+AC2+" 16%,transparent)" if hl else BG4}" '
                 f'stroke="{AC2 if hl else BD}" stroke-width="{1.8 if hl else 1}"/>')
        g.append(f'<text x="{x+(CW-6)/2}" y="{Y0-16}" text-anchor="middle" font-size="12" '
                 f'font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{x+(CW-6)/2}" y="{Y0-4}" text-anchor="middle" font-size="8.5" '
                 f'fill="{M}">{src}</text>')

    for r, (label, *vals) in enumerate(CMP_ROWS):
        y = Y0 + r * RH
        if r % 2 == 0:
            g.append(f'<rect x="{X0}" y="{y}" width="{LW+3*CW-6}" height="{RH}" '
                     f'fill="color-mix(in srgb,{BG3} 60%,transparent)"/>')
        g.append(f'<text x="{X0+8}" y="{y+17}" font-size="11" fill="{T}">{label}</text>')
        for c, v in enumerate(vals):
            mark, tone = MARKS[v]
            col = CM[tone]
            cx = X0 + LW + c * CW + (CW - 6) / 2
            g.append(f'<circle cx="{cx}" cy="{y+12.5}" r="9" '
                     f'fill="color-mix(in srgb,{col} 16%,transparent)" stroke="{col}" stroke-width="1.3"/>')
            g.append(f'<text x="{cx}" y="{y+17}" text-anchor="middle" font-size="10.5" '
                     f'font-weight="700" fill="{col}">{mark}</text>')

    ly = Y0 + len(CMP_ROWS) * RH + 16
    leg = [("✓", OK, "公式に記載あり"), ("P", OK, "上位プランのみ（BC は Premium）"),
           ("△", WARN, "別製品で可（Power Platform）"), ("?", M, "確認できていない"), ("—", NG, "記載なし")]
    # 1 段に並べると幅を超えて右端で切れる（実測 2026-12-08）。3 件ずつ 2 段にする
    x, row = X0, 0
    for i, (mark, col, txt) in enumerate(leg):
        if i == 3:
            x, row = X0, 1
        yy = ly + row * 22
        g.append(f'<circle cx="{x+9}" cy="{yy}" r="9" fill="color-mix(in srgb,{col} 16%,transparent)" '
                 f'stroke="{col}" stroke-width="1.3"/>')
        g.append(f'<text x="{x+9}" y="{yy+4}" text-anchor="middle" font-size="10" '
                 f'font-weight="700" fill="{col}">{mark}</text>')
        g.append(f'<text x="{x+24}" y="{yy+4}" font-size="10" fill="{M}">{txt}</text>')
        x += 42 + sum(10 if ord(ch) > 0x2E80 else 5.6 for ch in txt)
    g.append(f'<rect x="{X0}" y="{ly+44}" width="{W-X0*2}" height="54" rx="10" fill="{BG3}" '
             f'stroke="{AC2}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="{X0+16}" y="{ly+64}" font-size="11" font-weight="700" fill="{T}">'
             f'読み取れること: D365 BC は範囲が最も広い。だが<tspan fill="{AC2}">勤怠と給与計算は持たない</tspan>'
             f'（人事は記録が中心）</text>')
    g.append(f'<text x="{X0+16}" y="{ly+84}" font-size="10.5" fill="{M}">'
             f'GEN も人事まわりは公式サイトで確認できなかった。'
             f'GrowthNow の列は ? が多い — <tspan fill="{WARN}">まだ決めていないということ</tspan></text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="D365 Business Central、GEN、GrowthNow の'
            f'機能カバー範囲の比較表。22 領域について、公式に記載が確認できたもの、上位プランのみのもの、'
            f'確認できていないもの、記載がないものを区別して示している。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# A-01 システムアーキテクチャ全体図（GrowthNow ブループリント）
#   3 ゾーン構成: 業務モジュール / 業務連携・データハブ / 分析基盤
#   未決のものは橙の破線で囲み、決まっているものと見分けられるようにする。
# ════════════════════════════════════════════════════════════
def architecture() -> str:
    U = "A1"
    W, H = 1160, 742
    g = [defs(U)]
    INFO = "var(--info)"

    def zone(x, y, w, h, title, sub, col):
        o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" '
             f'fill="color-mix(in srgb,{col} 7%,{BG3})" stroke="{col}" stroke-width="1.4" opacity=".95"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="14" fill="{col}"/>',
             f'<rect x="{x}" y="{y+20}" width="{w}" height="14" fill="{col}"/>',
             f'<text x="{x+14}" y="{y+23}" font-size="13.5" font-weight="700" fill="#fff">{title}</text>']
        if sub:
            o.append(f'<text x="{x+w-14}" y="{y+22}" text-anchor="end" font-size="10" '
                     f'fill="#fff" opacity=".85">{sub}</text>')
        return "\n  ".join(o)

    def node(x, y, w, h, name, sub, col, icn=None, *, undecided=False, exist=False):
        dash = ' stroke-dasharray="6 4"' if undecided else ''
        o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{BG2}" '
             f'stroke="{WARN if undecided else col}" stroke-width="{1.8 if undecided else 1.6}"'
             f'{dash} filter="url(#sh{U})"/>']
        tx = x + 12
        if icn:
            o.append(iconbadge(x + 22, y + h / 2, 13, col, icn))
            tx = x + 42
        o.append(f'<text x="{tx}" y="{y + (h/2 - 3 if sub else h/2 + 4)}" font-size="11.5" '
                 f'font-weight="700" fill="{T}">{name}</text>')
        if sub:
            o.append(f'<text x="{tx}" y="{y + h/2 + 12}" font-size="9" fill="{M}">{sub}</text>')
        if exist:
            o.append(f'<rect x="{x+w-44}" y="{y+5}" width="39" height="15" rx="7.5" '
                     f'fill="color-mix(in srgb,{AC2} 18%,transparent)" stroke="{AC2}" stroke-width="1"/>')
            o.append(f'<text x="{x+w-24.5}" y="{y+16}" text-anchor="middle" font-size="8.5" '
                     f'font-weight="700" fill="{AC2}">既存</text>')
        return "\n  ".join(o)

    def arr(x1, y1, x2, y2, col=None, label=None, dash=False, bidi=False):
        c = col or M
        d = ' stroke-dasharray="5 4"' if dash else ''
        ms = f' marker-start="url(#arS{U})"' if bidi else ''
        o = [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.8"{d}'
             f'{ms} marker-end="url(#arE{U})"/>']
        if label:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            o.append(f'<text x="{mx}" y="{my - 6}" text-anchor="middle" font-size="8.5" fill="{M}">{label}</text>')
        return "\n  ".join(o)

    def elbow(x1, y1, x2, y2, col=None, label=None):
        c = col or M
        mx = (x1 + x2) / 2
        o = [f'<path d="M{x1},{y1} H{mx} V{y2} H{x2}" fill="none" stroke="{c}" stroke-width="1.8" '
             f'marker-end="url(#arE{U})"/>']
        if label:
            o.append(f'<text x="{mx+6}" y="{(y1+y2)/2}" font-size="8.5" fill="{M}">{label}</text>')
        return "\n  ".join(o)

    g.append(f'<text x="20" y="24" font-size="15" font-weight="700" fill="{T}">'
             f'GrowthNow システムアーキテクチャ全体図</text>')
    g.append(f'<text x="20" y="42" font-size="10" fill="{WARN}">'
             f'橙の破線＝まだ決まっていない要素。実線＝前提が確定しているもの</text>')

    # ── ゾーン ──
    g.append(zone(20, 56, 230, 540, "業務モジュール", "正本はここ", AC2))
    g.append(zone(266, 56, 600, 600, "業務連携・データハブ", "共通マスタの正本", AC))
    g.append(zone(882, 56, 258, 600, "分析基盤", "DWH は未決", OK))

    # ── Z1 業務モジュール ──
    MODS = [("販売管理", "Python / PostgreSQL", True), ("生産管理", "既存アプリ", True),
            ("店舗管理", "Java 系 または Python", False), ("会計", "仕訳の正本", False),
            ("HCM・GW", "人事・労務・評価", False), ("勤怠 / 経費 / 明細", "", False)]
    for i, (nm, sb, ex) in enumerate(MODS):
        g.append(node(34, 104 + i * 58, 202, 46, nm, sb, AC2, None, exist=ex))
    g.append(node(34, 470, 202, 46, "業務ポータル", "利用者の入口", AC2, ic_person))
    g.append(node(34, 530, 202, 52, "顧客改修機構", "ノーコード / AI", AC2, ic_chip, undecided=True))

    # ── Z2 データハブ ──
    g.append(node(282, 104, 150, 92, "アダプタ群", "", AC, ic_plug))
    g.append(f'<text x="324" y="158" font-size="9" fill="{M}">Python / Java</text>')
    g.append(f'<text x="324" y="171" font-size="9" fill="{M}">API・イベント・</text>')
    g.append(f'<text x="324" y="184" font-size="9" fill="{M}">ファイル変換</text>')
    g.append(node(452, 100, 164, 44, "共通マスタ API", "採番・承認・照会", AC, ic_doc))
    g.append(node(452, 156, 164, 44, "イベント配信", "確定した業務イベント", AC, ic_git))
    g.append(node(628, 156, 104, 44, "取込ワーカー", "伝票関連付け", AC))

    # PostgreSQL（円柱）
    px, py, pw, ph = 748, 92, 104, 128
    g.append(f'<path d="M{px},{py+14} a{pw/2},14 0 0 1 {pw},0 v{ph-28} a{pw/2},14 0 0 1 -{pw},0 Z" '
             f'fill="{BG2}" stroke="{AC}" stroke-width="2.2" filter="url(#shl{U})"/>')
    g.append(f'<ellipse cx="{px+pw/2}" cy="{py+14}" rx="{pw/2}" ry="14" fill="{BG3}" stroke="{AC}" stroke-width="2.2"/>')
    g.append(f'<text x="{px+pw/2}" y="{py+46}" text-anchor="middle" font-size="11.5" '
             f'font-weight="700" fill="{T}">PostgreSQL</text>')
    for k, (sc, desc) in enumerate([("mdm", "共通マスタ"), ("integration", "連携履歴"), ("ods", "横断照会")]):
        g.append(f'<text x="{px+pw/2}" y="{py+64+k*18}" text-anchor="middle" font-size="9" fill="{M}">'
                 f'{sc} — {desc}</text>')

    g.append(node(282, 236, 250, 46, "業務 API", "権限確認・署名付き URL", AC, ic_shield))
    g.append(node(560, 236, 172, 46, "オブジェクトストレージ", "画像・動画の原本", AC, ic_server))
    g.append(node(282, 310, 450, 44, "共通トランザクション（受注・出荷・仕訳の対応）",
                  "document_line / document_link で伝票明細どうしを結ぶ", AC, ic_db))

    # 横断（Z2 下部）
    g.append(f'<rect x="282" y="376" width="568" height="86" rx="11" fill="{BG3}" '
             f'stroke="{BD2 if False else BD}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="296" y="396" font-size="11" font-weight="700" fill="{T}">横断（全モジュール共通）</text>')
    for i, (nm, sb) in enumerate([("認証・権限", "SSO / ロール"), ("監査証跡", "誰が何を"),
                                  ("テナント分離", "方式は未決"), ("ジョブ基盤", "締め・夜間")]):
        x = 296 + i * 139
        g.append(f'<rect x="{x}" y="{406}" width="128" height="44" rx="9" fill="{BG2}" stroke="{BD}"/>')
        g.append(f'<text x="{x+64}" y="{425}" text-anchor="middle" font-size="10" '
                 f'font-weight="700" fill="{T}">{nm}</text>')
        g.append(f'<text x="{x+64}" y="{439}" text-anchor="middle" font-size="8.5" fill="{M}">{sb}</text>')

    g.append(f'<rect x="282" y="478" width="568" height="56" rx="11" fill="{BG3}" '
             f'stroke="{WARN}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    g.append(f'<text x="296" y="500" font-size="11" font-weight="700" fill="{T}">'
             f'インフラ: AWS または Vercel（未決 Q-20）</text>')
    g.append(f'<text x="296" y="518" font-size="9.5" fill="{M}">'
             f'基幹データと監査証跡の所在をどちらに置くかで、以降の選択がすべて決まる</text>')

    g.append(f'<rect x="282" y="550" width="568" height="90" rx="11" fill="{BG3}" '
             f'stroke="{AC2}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="296" y="570" font-size="11" font-weight="700" fill="{T}">'
             f'この構成の要点</text>')
    for i, t in enumerate([
        "各モジュールはハブのテーブルを直接更新しない。公開 API とイベント経由でのみ連携する",
        "共通マスタの正本はハブ。業務トランザクションの正本は各モジュール",
        "伝票は明細どうしを結ぶ（分納・合算計上を表現するため、ヘッダに 1 対 1 で持たせない）"]):
        g.append(f'<text x="296" y="{588+i*17}" font-size="9.5" fill="{M}">・{t}</text>')

    # ── Z3 分析基盤 ──
    g.append(node(896, 100, 230, 44, "差分抽出", "業務データを分析側へ", OK, ic_chip))
    g.append(node(896, 158, 230, 44, "分析用ストレージ", "列指向 / パーティション", OK, ic_server))
    g.append(node(896, 216, 230, 52, "DWH・クエリ基盤", "候補は未決（Q-32）", OK, None, undecided=True))
    g.append(node(896, 282, 230, 44, "メタデータカタログ", "テーブル定義", OK, ic_doc))
    g.append(node(896, 340, 230, 52, "組み込み BI", "「BI ツール不要」の実体", OK, ic_brain))
    g.append(node(896, 406, 230, 44, "非構造データ処理", "OCR・文字起こし", OK, ic_doc))
    g.append(f'<rect x="896" y="466" width="230" height="174" rx="11" fill="{BG3}" '
             f'stroke="{OK}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="910" y="486" font-size="10.5" font-weight="700" fill="{T}">分析側で先に決めること</text>')
    for i, t in enumerate(["DWH をどれにするか（Q-32）", "更新はバッチか CDC か",
                           "テナント横断の集計を", "  行うか（契約の論点）",
                           "指標定義を誰が持つか（Q-06）", "画像・動画を分析に", "  含めるか"]):
        g.append(f'<text x="910" y="{506+i*17}" font-size="9" fill="{M}">{t if t.startswith("  ") else "・"+t}</text>')

    # ── 結線 ──
    g.append(arr(236, 150, 280, 150, AC2, bidi=True))   # ラベルは置かない（ゾーン間 16px で必ず重なる）
    g.append(arr(432, 128, 450, 122, AC))
    g.append(arr(432, 172, 450, 178, AC))
    g.append(arr(616, 122, 746, 130, AC, "採番・照会"))
    g.append(arr(616, 178, 626, 178, AC))
    g.append(arr(732, 178, 748, 172, AC))
    g.append(arr(236, 493, 280, 400, AC2))
    g.append(arr(236, 259, 280, 259, AC2, bidi=True))
    g.append(arr(532, 259, 558, 259, OK))
    g.append(f'<path d="M800,220 V300 H736" fill="none" stroke="{AC}" stroke-width="1.8" '
             f'marker-end="url(#arE{U})"/>')
    g.append(arr(852, 130, 894, 122, OK))
    g.append(arr(1011, 144, 1011, 156, OK))
    g.append(arr(1011, 202, 1011, 216, OK))
    g.append(arr(1011, 268, 1011, 282, OK, dash=True))
    g.append(arr(1011, 326, 1011, 340, OK))
    g.append(f'<path d="M732,259 H866 V428 H894" fill="none" stroke="{OK}" stroke-width="1.8" '
             f'stroke-dasharray="5 4" marker-end="url(#arE{U})"/>')
    g.append(arr(896, 428, 880, 428, OK) if False else "")

    # ── 凡例 ──
    g.append(f'<text x="20" y="{H-32}" font-size="10.5" font-weight="700" fill="{T}">凡例</text>')
    for i, (c, t) in enumerate([(AC2, "業務モジュール（正本）"), (AC, "連携・ハブ"),
                                (OK, "分析"), (WARN, "未決（破線）")]):
        x = 64 + i * 196
        g.append(f'<rect x="{x}" y="{H-42}" width="13" height="13" rx="4" fill="{c}"/>')
        g.append(f'<text x="{x+20}" y="{H-32}" font-size="10" fill="{M}">{t}</text>')
    g.append(f'<text x="20" y="{H-12}" font-size="9.5" fill="{M}">'
             f'矢印の色は発信元のゾーン色。既存バッジ＝すでに動いているアプリ（ブラッシュアップ対象）。'
             f'製品名を入れていないのは、インフラ（Q-20）が決まっていないため</text>')

    body = "\n  ".join([x for x in g if x])
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="GrowthNow のシステムアーキテクチャ全体図。'
            f'左に業務モジュール、中央に業務連携・データハブ、右に分析基盤の 3 ゾーン。'
            f'共通マスタの正本はハブ、業務トランザクションの正本は各モジュールに置く。'
            f'DWH とインフラとテナント分離は未決として破線で示している。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="arE{U}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
            f'markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>'
            f'<marker id="arS{U}" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" '
            f'markerHeight="6" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="{M}"/></marker></defs>\n'
            f'  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# R-03 フェーズ × 成果物（束ね方と紐づきを 1 枚に統合）
#   横軸 = フェーズ / 縦軸 = 成果物の系統 / 矢印 = 何が決まらないと何が書けないか
#   R-01（束ね方）と R-02（紐づき）を統合したもの。2 枚に分けると
#   「どのフェーズで作るのか」と「何に依存するのか」が別々になって読めない。
#   成果物名は正式決定前の呼び名。
# ════════════════════════════════════════════════════════════
PH_COLS = ["企画", "業務要件", "システム要件", "概要設計（基本設計）", "詳細設計へ"]
PH_ROWS = [("企画・投資判断", "AC2"), ("業務", "AC"), ("システム", "AC"),
           ("データ", "AC"), ("外部 IF", "AC"), ("方式・標準", "OK"), ("管理", "WARN")]
# key: (row, col, 名称, 補足, 幅セル数)
PH_NODES = {
    "kikaku":  (0, 0, "企画書", "背景・市場・競合・価格・ロードマップ", 1),
    "gyomu":   (1, 1, "業務要件定義書", "業務一覧・業務フロー・法令要件", 1),
    "sys":     (2, 2, "システム要件定義書", "機能一覧・権限・非機能", 1),
    "dmodel":  (3, 2, "概念データモデル", "主要エンティティと関連", 1),
    "dlogic":  (3, 3, "論理データモデル", "共通マスタ・テナント方式", 1),
    "iflist":  (4, 2, "外部 IF 一覧", "内部 8 / 外部 11 / 商流 3", 1),
    "ifdes":   (4, 3, "外部 IF 設計", "項目・電文・エラー処理", 1),
    "arch":    (5, 3, "アーキテクチャ方針", "A-01 の確定版", 1),
    "next":    (5, 4, "詳細設計・実装", "ここから先", 1),
}
PH_EDGES = [("kikaku", "gyomu", ""), ("gyomu", "sys", ""), ("gyomu", "dmodel", "法令要件"),
            ("sys", "dmodel", ""), ("sys", "iflist", ""), ("dmodel", "dlogic", ""),
            ("iflist", "ifdes", ""), ("dlogic", "arch", ""), ("ifdes", "arch", ""),
            ("arch", "next", "")]
# 全フェーズにまたがる帯 (row, 名称, 中身, 色)
PH_BANDS = [
    (5, "標準ドキュメント", "AI 駆動開発標準 ／ GitHub 運用標準 ／ クラウド標準", "OK"),
    (6, "管理ドキュメント", "未決事項台帳 ／ PJ 運営ガイド ／ WBS・体制図", "WARN"),
]


def phase_map() -> str:
    U = "R3"
    COL = {"AC": AC, "AC2": AC2, "OK": OK, "WARN": WARN}
    LW, CW, RH, X0, Y0 = 152, 198, 84, 20, 92
    W = X0 * 2 + LW + 5 * CW
    H = Y0 + len(PH_ROWS) * RH + 96
    g = [defs(U)]

    def cx(c): return X0 + LW + c * CW
    def cy(r): return Y0 + r * RH

    g.append(f'<text x="{X0}" y="26" font-size="14" font-weight="700" fill="{T}">'
             f'フェーズ × 成果物</text>')
    g.append(f'<text x="{X0}" y="44" font-size="10" fill="{M}">'
             f'矢印は「これが決まらないと次が書けない」向き。成果物名は正式決定前の呼び名</text>')

    # 列ヘッダ
    for i, lab in enumerate(PH_COLS):
        last = (i == 4)
        g.append(f'<rect x="{cx(i)+4}" y="{Y0-36}" width="{CW-8}" height="30" rx="8" '
                 f'fill="{"color-mix(in srgb,"+AC2+" 14%,transparent)" if last else BG4}" '
                 f'stroke="{AC2 if last else BD}" stroke-width="{1.6 if last else 1}"/>')
        g.append(f'<text x="{cx(i)+CW/2}" y="{Y0-16}" text-anchor="middle" font-size="12" '
                 f'font-weight="700" fill="{T}">{lab}</text>')
        if i:
            g.append(f'<line x1="{cx(i)}" y1="{Y0-2}" x2="{cx(i)}" y2="{cy(len(PH_ROWS))-8}" '
                     f'stroke="{BD}" stroke-dasharray="2 6" opacity=".7"/>')
    g.append(f'<text x="{X0+LW/2}" y="{Y0-16}" text-anchor="middle" font-size="11.5" '
             f'font-weight="700" fill="{AC2}" letter-spacing="1">成果物の系統 ↓</text>')

    # 行ラベル
    for r, (lab, ck) in enumerate(PH_ROWS):
        col = COL[ck]
        g.append(f'<rect x="{X0}" y="{cy(r)+8}" width="{LW-10}" height="{RH-20}" rx="9" '
                 f'fill="{BG4}" stroke="{col}" stroke-width="1.6"/>')
        g.append(f'<rect x="{X0}" y="{cy(r)+8}" width="5" height="{RH-20}" rx="2.5" fill="{col}"/>')
        g.append(f'<text x="{X0+18}" y="{cy(r)+RH/2+4}" font-size="12" font-weight="700" fill="{T}">{lab}</text>')

    # 全フェーズ帯（ノードより先に描く）
    for r, title, body_, ck in PH_BANDS:
        col = COL[ck]
        g.append(f'<rect x="{cx(0)+4}" y="{cy(r)+14}" width="{5*CW-12}" height="{RH-34}" rx="10" '
                 f'fill="color-mix(in srgb,{col} 8%,{BG3})" stroke="{col}" stroke-dasharray="6 5"/>')
        g.append(f'<text x="{cx(0)+18}" y="{cy(r)+36}" font-size="11.5" font-weight="700" fill="{T}">{title}</text>')
        g.append(f'<text x="{cx(0)+18}" y="{cy(r)+52}" font-size="10" fill="{M}">{body_}</text>')
        # c3/c4 にノードがある行では、右端に置くとラベルが隠れる（実測 2026-12-09）
        g.append(f'<text x="{cx(3)-14}" y="{cy(r)+44}" text-anchor="end" font-size="9.5" '
                 f'fill="{col}">全フェーズで使う</text>')

    # 辺
    for a, b, lab in PH_EDGES:
        ra, ca, *_ = PH_NODES[a]
        rb, cb, *_ = PH_NODES[b]
        x1, y1 = cx(ca) + CW - 10, cy(ra) + RH / 2
        x2, y2 = cx(cb) + 8, cy(rb) + RH / 2
        mx = (x1 + x2) / 2
        g.append(f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" stroke="{M}" '
                 f'stroke-width="1.6" opacity=".85" marker-end="url(#arE{U})"/>')
        if lab:
            g.append(f'<text x="{mx}" y="{(y1+y2)/2-5}" text-anchor="middle" font-size="8.5" '
                     f'fill="{M}">{lab}</text>')

    # ノード
    for key, (r, c, name, sub, span) in PH_NODES.items():
        col = COL[PH_ROWS[r][1]]
        x, y, w = cx(c) + 8, cy(r) + 14, CW * span - 16
        hl = (key == "next")
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{RH-34}" rx="10" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="{2.4 if hl else 1.8}" filter="url(#sh{U})"/>')
        g.append(f'<text x="{x+w/2}" y="{y+23}" text-anchor="middle" font-size="12" '
                 f'font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{x+w/2}" y="{y+39}" text-anchor="middle" font-size="9" fill="{M}">{sub}</text>')

    ly = cy(len(PH_ROWS)) + 14
    g.append(f'<rect x="{X0}" y="{ly}" width="{W-X0*2}" height="58" rx="11" fill="{BG3}" '
             f'stroke="{AC2}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="{X0+16}" y="{ly+22}" font-size="11" font-weight="700" fill="{T}">'
             f'読み取り: 業務要件が決まらないと、システム要件もデータモデルも書けない。'
             f'概念データモデルは 2 つのフェーズにまたがる</text>')
    g.append(f'<text x="{X0+16}" y="{ly+42}" font-size="10" fill="{M}">'
             f'標準ドキュメントと管理ドキュメントは特定フェーズの成果物ではなく、'
             f'全フェーズで参照・更新し続ける。だから帯で描いている</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="フェーズと成果物の対応図。'
            f'横軸が企画・業務要件・システム要件・概要設計・詳細設計の 5 フェーズ、'
            f'縦軸が企画・業務・システム・データ・外部 IF・方式標準・管理の 7 系統。'
            f'矢印は依存の向きを示し、標準ドキュメントと管理ドキュメントは全フェーズにまたがる帯で表している。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="arE{U}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" '
            f'markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker></defs>\n'
            f'  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# O-08 標準化の 2 軸（開発環境 / プロダクト）
#   同じ「標準化」でも、直せるものと直せないものがある。
#   それを並べて、どちらを先に決めるべきかを示す。
# ════════════════════════════════════════════════════════════
PROD_UNITS = [
    ("共通マスタ DB", "スキーマ・命名・全社 ID の採番", "ic_db"),
    ("共通トランザクション", "伝票明細どうしの関連", "ic_doc"),
    ("イベント定義", "名前・項目・版・互換性", "ic_git"),
    ("API 規約", "OpenAPI・エラー・認可", "ic_plug"),
    ("テナント分離の実装", "判定の置き場所・漏れない保証", "ic_shield"),
    ("監査証跡の形式", "誰が・いつ・何を", "ic_shield"),
    ("法令要件の実装", "電帳法・インボイス", "ic_doc"),
    ("マスタの履歴", "有効期間 / バイテンポラル", "ic_db"),
]
DEV_UNITS = ["CLAUDE.md", "settings.json", ".mcp.json", "rules/", "skills/",
             "agents/", "hooks/", "plugins/", "memory", "agent-teams",
             "keybindings", "statusline 他"]


def std_axes() -> str:
    U = "O8"
    ICONS = {"ic_db": ic_db, "ic_doc": ic_doc, "ic_git": ic_git,
             "ic_plug": ic_plug, "ic_shield": ic_shield}
    W, H = 1000, 486
    LX, LW, RX, RW = 20, 418, 462, 518
    g = [defs(U)]

    def panel(x, y, w, h, title, sub, col, badge):
        o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" '
             f'fill="color-mix(in srgb,{col} 6%,{BG3})" stroke="{col}" stroke-width="1.8"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="14" fill="{col}"/>',
             f'<rect x="{x}" y="{y+22}" width="{w}" height="14" fill="{col}"/>',
             f'<text x="{x+16}" y="{y+24}" font-size="13.5" font-weight="700" fill="#fff">{title}</text>',
             f'<text x="{x+w-16}" y="{y+23}" text-anchor="end" font-size="10.5" fill="#fff" opacity=".9">{badge}</text>',
             f'<text x="{x+16}" y="{y+56}" font-size="10.5" fill="{M}">{sub}</text>']
        return "\n  ".join(o)

    g.append(f'<text x="{LX}" y="24" font-size="14" font-weight="700" fill="{T}">'
             f'標準化の 2 軸 — 直せるものと、直せないもの</text>')

    # 左: 開発環境
    g.append(panel(LX, 44, LW, 300, "開発環境の標準化", "Claude Code / GitHub / クラウド の使い方",
                   AC, "いつでも直せる"))
    for i, nm in enumerate(DEV_UNITS):
        c, r = i % 3, i // 3
        x, y = LX + 16 + c * 130, 74 + r * 42
        g.append(f'<rect x="{x}" y="{y}" width="120" height="32" rx="8" fill="{BG2}" stroke="{BD}"/>')
        g.append(f'<text x="{x+60}" y="{y+20}" text-anchor="middle" font-size="10.5" '
                 f'font-weight="700" fill="{T}">{nm}</text>')
    g.append(f'<text x="{LX+16}" y="{262}" font-size="10" fill="{M}">'
             f'変えると開発のやり方が変わる。走りながら直してよい</text>')
    g.append(f'<rect x="{LX+16}" y="{276}" width="{LW-32}" height="52" rx="9" fill="{BG2}" '
             f'stroke="{AC}" stroke-dasharray="5 4"/>')
    g.append(f'<text x="{LX+30}" y="{296}" font-size="10.5" font-weight="700" fill="{T}">'
             f'現状: 標準あり 5 / 一部 4 / 無し 3</text>')
    g.append(f'<text x="{LX+30}" y="{314}" font-size="9.5" fill="{M}">'
             f'詳細は §4.1〜4.5 と O-05 の図</text>')

    # 右: プロダクト
    g.append(panel(RX, 44, RW, 368, "プロダクトの標準化", "製品のデータ構造・API・イベント",
                   AC2, "後から直せない"))
    for i, (nm, sb, icn) in enumerate(PROD_UNITS):
        c, r = i % 2, i // 2
        x, y = RX + 16 + c * 246, 74 + r * 62
        g.append(f'<rect x="{x}" y="{y}" width="236" height="52" rx="10" fill="{BG2}" '
                 f'stroke="{AC2}" stroke-width="1.6" filter="url(#sh{U})"/>')
        g.append(iconbadge(x + 26, y + 26, 14, AC2, ICONS[icn]))
        g.append(f'<text x="{x+50}" y="{y+22}" font-size="11.5" font-weight="700" fill="{T}">{nm}</text>')
        g.append(f'<text x="{x+50}" y="{y+39}" font-size="9" fill="{M}">{sb}</text>')
    g.append(f'<rect x="{RX+16}" y="{332}" width="{RW-32}" height="62" rx="9" fill="{BG2}" '
             f'stroke="{WARN}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    g.append(f'<text x="{RX+30}" y="{352}" font-size="10.5" font-weight="700" fill="{T}">'
             f'現状: 8 単位すべて未着手</text>')
    g.append(f'<text x="{RX+30}" y="{370}" font-size="9.5" fill="{M}">'
             f'変えると顧客のデータが影響を受ける。移行が必要になる</text>')
    g.append(f'<text x="{RX+30}" y="{386}" font-size="9.5" fill="{WARN}">'
             f'だから概要設計までに決める（1 月の対象）</text>')

    # 下帯
    g.append(f'<rect x="{LX}" y="{424}" width="{W-LX*2}" height="46" rx="11" fill="{BG3}" '
             f'stroke="{AC2}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="{LX+18}" y="{444}" font-size="11.5" font-weight="700" fill="{T}">'
             f'先に決めるのは右側。取り返しがつかないのは右側だから</text>')
    g.append(f'<text x="{LX+18}" y="{462}" font-size="10" fill="{M}">'
             f'左は後から直しても開発者が困るだけだが、右を後から直すと顧客のデータ移行が発生する</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="標準化の 2 軸。'
            f'左が開発環境の標準化（いつでも直せる）、右がプロダクトの標準化（後から直せない）。'
            f'右の 8 単位はすべて未着手で、概要設計までに決める必要がある。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;'
            f'display:block;margin:4px auto;font-family:system-ui,sans-serif">\n  {body}\n</svg>')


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
                               ("o-07", dev_overview()),
                               ("a-01", architecture())],
        "system-implementation-design": [
            ("o-01", positioning("system-implementation-design")),
            ("e-04", stack()),
            ("o-05", standard_units()),
            ("e-05", doc_pipeline()),
            ("o-08", std_axes()),
            ("o-04", card_review()),
        ],
        "requirements-deliverables": [("o-01", positioning("requirements-deliverables")),
                                      ("r-03", phase_map())],
        "open-questions": [("o-01", positioning("open-questions"))],
        "diagram-inventory": [("o-01", positioning("diagram-inventory"))],
        "basics/01-erp-toha": [("b-01", erp_solves()), ("b-02", journal_sources())],
        "basics/04-invoice-denchoho": [("b-03", tax_credit())],
        "basics/06-erp-landscape": [("y-02", positioning_price()),
                                    ("y-04", feature_matrix())],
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
