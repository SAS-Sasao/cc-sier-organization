#!/usr/bin/env python3
"""ERP ドキュメント群の図を生成し、各 MD のマーカー間へ差し込む。

手で SVG を複製しないための生成器。立ち位置図は 6 文書に載せ、
**開いているページだけを現在地として強調する**ため、同じ図の変種が複数要る。
複製すると必ずどれかが古くなるので、ここで一元生成する。

使い方: python3 tools/visual/gen-erp-diagrams.py
マーカー: <!-- diagram:{id} --> ... <!-- /diagram:{id} -->
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from drawio2svg import drawio_svg  # noqa: E402
from erp_icons import icon, guess  # noqa: E402
from erp_layers import with_strip  # noqa: E402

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



# ════════════════════════════════════════════════════════════
# 種別ごとの形（箱を全部同じにすると、何がアプリで何がデータか読めない）
#   app     ウィンドウ（上にタイトルバー）
#   db      円柱
#   store   バケツ（オブジェクトストレージ）
#   api     六角形（IF・ゲートウェイ）
#   queue   重ねた札（イベント・キュー）
#   proc    角丸（処理・ワーカー）
#   ext     雲（外部システム）
# ════════════════════════════════════════════════════════════
def sh_app(x, y, w, h, col, fill=None, dash=""):
    f = fill or BG2
    return (f'<path d="M{x+10},{y} H{x+w-10} A10,10 0 0 1 {x+w},{y+10} V{y+h-10} '
            f'A10,10 0 0 1 {x+w-10},{y+h} H{x+10} A10,10 0 0 1 {x},{y+h-10} V{y+10} '
            f'A10,10 0 0 1 {x+10},{y} Z" fill="{f}" stroke="{col}" stroke-width="1.8"{dash}/>'
            f'<path d="M{x},{y+14} H{x+w}" stroke="{col}" stroke-width="1.2" opacity=".55"/>'
            f'<circle cx="{x+11}" cy="{y+7.5}" r="2.4" fill="{col}" opacity=".7"/>'
            f'<circle cx="{x+20}" cy="{y+7.5}" r="2.4" fill="{col}" opacity=".45"/>')


def sh_db(x, y, w, h, col, fill=None, dash=""):
    f, ry = fill or BG2, 11
    return (f'<path d="M{x},{y+ry} a{w/2},{ry} 0 0 1 {w},0 v{h-2*ry} a{w/2},{ry} 0 0 1 -{w},0 Z" '
            f'fill="{f}" stroke="{col}" stroke-width="1.8"{dash}/>'
            f'<ellipse cx="{x+w/2}" cy="{y+ry}" rx="{w/2}" ry="{ry}" fill="{BG3}" '
            f'stroke="{col}" stroke-width="1.8"{dash}/>')


def sh_store(x, y, w, h, col, fill=None, dash=""):
    f, ry = fill or BG2, 9
    return (f'<path d="M{x},{y+ry} a{w/2},{ry} 0 0 1 {w},0 l-{w*0.09:.1f},{h-2*ry} '
            f'a{w*0.41:.1f},{ry*0.85:.1f} 0 0 1 -{w*0.82:.1f},0 Z" '
            f'fill="{f}" stroke="{col}" stroke-width="1.8"{dash}/>'
            f'<ellipse cx="{x+w/2}" cy="{y+ry}" rx="{w/2}" ry="{ry}" fill="{BG3}" '
            f'stroke="{col}" stroke-width="1.8"{dash}/>')


def sh_api(x, y, w, h, col, fill=None, dash=""):
    f, n = fill or BG2, 13
    return (f'<path d="M{x+n},{y} H{x+w-n} L{x+w},{y+h/2} L{x+w-n},{y+h} H{x+n} '
            f'L{x},{y+h/2} Z" fill="{f}" stroke="{col}" stroke-width="1.8"{dash}/>')


def sh_queue(x, y, w, h, col, fill=None, dash=""):
    f = fill or BG2
    o = []
    for d in (8, 4):
        o.append(f'<rect x="{x+d}" y="{y-d}" width="{w-8}" height="{h}" rx="8" fill="{BG3}" '
                 f'stroke="{col}" stroke-width="1.1" opacity=".55"/>')
    o.append(f'<rect x="{x}" y="{y}" width="{w-8}" height="{h}" rx="8" fill="{f}" '
             f'stroke="{col}" stroke-width="1.8"{dash}/>')
    return "".join(o)


def sh_proc(x, y, w, h, col, fill=None, dash=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill or BG2}" '
            f'stroke="{col}" stroke-width="1.8"{dash}/>')


def sh_ext(x, y, w, h, col, fill=None, dash=""):
    return cloud(x, y, w, h, col, fill or BG2, dash=dash.replace(' stroke-dasharray="', '').replace('"', '') or None)


SHAPES = {"app": sh_app, "db": sh_db, "store": sh_store, "api": sh_api,
          "queue": sh_queue, "proc": sh_proc, "ext": sh_ext}
SHAPE_LABEL = {"app": "アプリ", "db": "データベース", "store": "ストレージ",
               "api": "IF・ゲートウェイ", "queue": "イベント・キュー", "proc": "処理", "ext": "外部"}

def docpath(x, y, w, h):
    """書類の形（下辺が波打つ長方形）。パワポの資料アイコンに寄せた。"""
    r = 8
    # 低い箱は波を浅くする。同じ振幅だと左半分で本文に波が重なる
    # （実測 2026-12-10: 高さ 54 の箱を現在地にすると太線が文字を横切った）。
    e, c1, c2 = (13, 5, -27) if h >= 70 else (8, 1, -17)
    return (f"M{x+r},{y} H{x+w-r} A{r},{r} 0 0 1 {x+w},{y+r} V{y+h-e} "
            f"C{x+w*0.72:.1f},{y+h+c1} {x+w*0.28:.1f},{y+h+c2} {x},{y+h-e} "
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
    ty = y + (40 if h < 70 else 46)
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


def ledger_counts() -> list[str]:
    """未決事項台帳 §3 の集計から、図に出す件数を読む。"""
    s = (Path(__file__).resolve().parents[2] / "docs/erp/open-questions.md").read_text(encoding="utf-8")
    return [f"{k} " + re.search(rf"^\| \S+ {k} \| \**(\d+)", s, re.M)[1] for k in ("未決", "確認中", "決定")]


def positioning(current: str, sub: str = "") -> str:
    """sub を渡すと、シリーズのサブ文書として右上に「この文書」を出す（2026-12-17 オーナー指示）。"""
    cx = [x + w / 2 for x, w in COLS]
    g = []
    if sub:
        g.append(f'<text x="96" y="19" text-anchor="start" font-size="11.5" font-weight="700" fill="{AC}">'
                 f'この文書: {sub}<tspan font-weight="400" fill="{M}">（下の太枠のシリーズの 1 本）</tspan></text>')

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
             f'fill="{AC2}" letter-spacing="2">層</text>')
    for lab, y in ROWS:
        g.append(f'<text x="46" y="{y+34}" text-anchor="middle" font-size="13" '
                 f'font-weight="700" fill="{T}">{lab}</text>')

    # ── 入力 ──
    g.append(docbox(cx[1] - 150, 80, 300, 64, "GrowthNow ブループリント",
                    [("画像 PDF・テキスト層なし / 目視で書き起こし", 10.5, M, 400)], tone=BG3))
    g.append(arrow(cx[1] - 140, 146, cx[1] - 140, 172))

    # ── 計画 ──
    # 2026-12-16（D-10）: 1/31 は「2 月に要件定義を始められる状態」にする期限になり、
    # プログラム計画の下に事前整理の計画（PM-02）が入った。
    g.append(docbox(cx[1] - 310, 176, 290, 64, "プログラム計画",
                    [("読解・外部 IF・論点（12/07）", 11, M, 400)]))
    g.append(arrow(cx[1] - 18, 208, cx[1] + 16, 208))
    g.append(docbox(cx[1] + 20, 176, 290, 64, "PM-02 事前整理の計画",
                    [("〜1/29・企画 / アーキ / インプリの 3 本", 11, M, 400)],
                    current=(current == "pre-project-plan")))
    g.append(line(cx[1] + 165, 242, cx[1] + 165, 256))
    g.append(line(cx[0], 256, cx[2], 256))
    for i in range(3):
        g.append(arrow(cx[i], 256, cx[i], 274))

    # ── 基準 ──
    g.append(docbox(COLS[0][0], 278, COLS[0][1], 114, "PM-01 PJ 運営ガイド",
                    [("どう進めるか", 15, AC, 700), ("体制・進め方・管理の各章", 10.5, M, 400)],
                    current=(current == "pj-operation-guide")))
    # 「どう作るか」は 2 冊。製品の構造（アーキテクチャ）と開発の仕組み（インプリメント設計）。
    # 2026-12-09 までアーキテクチャを PJ 運営ガイドに積んでいたため、列が 1 冊だった。
    g.append(docbox(COLS[1][0], 278, COLS[1][1], 54, "アーキテクチャシリーズ",
                    [("全体像ほか 7 本。製品の構造", 10.5, M, 400)],
                    current=(current == "architecture")))
    g.append(docbox(COLS[1][0], 338, COLS[1][1], 54, "システムインプリメント設計",
                    [("親 1 本 + 10 本。開発の仕組み", 10.5, M, 400)],
                    current=(current == "system-implementation-design")))
    g.append(docbox(COLS[2][0], 278, COLS[2][1], 54, "PM-03 成果物一覧",
                    [("要件定義まで 21 / から 24", 10.5, M, 400)],
                    current=(current == "requirements-deliverables")))
    g.append(docbox(COLS[2][0], 338, COLS[2][1], 54, "PM-05 図の棚卸し",
                    [("図 88 件 / 実装済み 69", 10.5, M, 400)],
                    current=(current == "diagram-inventory")))

    for i in range(3):
        g.append(line(cx[i], 394, cx[i], 408))
    g.append(line(cx[0], 408, cx[2], 408))
    g.append(arrow(cx[1], 408, cx[1], 430))

    # ── 状態 ──
    g.append(docbox(cx[1] - 180, 434, 360, 72, "PM-04 未決事項台帳",
                    [("何が決まっていないか — {}・{} / {}".format(*ledger_counts()), 11, M, 400)],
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
                       ("2 月〜・合意・投資判断・開発指示", 10, M, 400)], accent=AC2))
    g.append(f'<line x1="416" y1="608" x2="476" y2="608" stroke="{AC2}" stroke-width="2.4" '
             f'marker-end="url(#ah)"/>')
    g.append(f'<text x="446" y="598" text-anchor="middle" font-size="10.5" font-weight="700" '
             f'fill="{AC2}">の内容を受けて</text>')
    g.append(stackbox(484, 568, 290, 84, "概要設計書（文書群）",
                      [("アーキ方針 / データモデル / 外部 IF / テナント / 移行", 9.5, M, 400),
                       ("G 群（案）・方式を決める", 10, M, 400)], accent=AC2))
    g.append(f'<rect x="800" y="568" width="126" height="60" rx="10" fill="none" '
             f'stroke="#ef4444" stroke-dasharray="4 3" stroke-width="1.6"/>')
    g.append(f'<text x="863" y="594" text-anchor="middle" font-size="12.5" font-weight="700" '
             f'fill="#ef4444">2027-01-31</text>')
    g.append(f'<text x="863" y="610" text-anchor="middle" font-size="10.5" fill="{M}">事前整理の期限</text>')
    g.append(f'<text x="863" y="623" text-anchor="middle" font-size="9.5" fill="{M}">（D-10）</text>')
    g.append(f'<text x="446" y="672" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'どちらも 1 冊ではなく、2 月の PJ 開始後に書く。章ごとに版を切り、要件が固まった章から設計へ送る</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 944 696" role="img" aria-label="ERP ドキュメント体系図。'
            f'縦軸は層（入力・計画・基準・状態・成果）、横軸は問い（どう進めるか・どう作るか・何を出すか）。'
            f'現在開いているページを現在地として強調している。" '
            f'style="width:100%;height:auto;min-width:774px;max-width:944px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>'
            f'<filter id="shD" x="-25%" y="-25%" width="150%" height="160%">'
            f'<feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter></defs>\n'
            f'  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# Y-06 事業の全体と、GrowthNow への道筋 — 2026-12-17 オーナー指示（顧客・入口の事業・GrowthNow）
# ════════════════════════════════════════════════════════════
def _bbox(x, y, w, h, title, subs, *, col=None, dash=False, fill=None, tsize=13):
    d = ' stroke-dasharray="5 4"' if dash else ''
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill or BG2}" '
         f'stroke="{col or BD}" stroke-width="{1.8 if col else 1.4}"{d}/>',
         f'<text x="{x+12}" y="{y+21}" font-size="{tsize}" font-weight="700" fill="{T}">{title}</text>']
    for i, t in enumerate(subs):
        o.append(f'<text x="{x+12}" y="{y+40+i*16}" font-size="10.5" fill="{M}">{t}</text>')
    return "\n  ".join(o)


def business_map() -> str:
    G = OK
    g = []
    # 列の見出し
    for x, w, t in [(20, 260, "顧客（どれも §2.1 の条件で絞る）"), (340, 300, "入口の事業（一回・人月の収益）"), (740, 400, "GrowthNow（月額で積み上がる収益）")]:
        g.append(f'<text x="{x}" y="30" font-size="13.5" font-weight="700" fill="{AC2}">{t}</text>')
    # 顧客
    g.append(_bbox(20, 84, 260, 92, "既存: 勤怠・経費・明細の利用企業",
                   ["現状クラウドサービスの 830 社・18 万 Lic", "と読める（Q-15: 数字の突き合わせ）", "業種・規模の内訳は未確認"]))
    g.append(_bbox(20, 192, 260, 88, "既存: 案件で取引のある企業",
                   ["AX・受託・SES・ERP カスタマイズの取引先", "ERP カスタマイズ・AX → 置き換え（読み）", "SES・無関係の受託 → クロスセルにも（見立て）"]))
    g.append(_bbox(20, 292, 260, 108, "新規: DX レベル 3 以下の中小企業",
                   ["業種: 製造（生産管理）・販売", "規模: 年商 20 億円以上（目安）", "地域: 国内（当面）", "オーナー決定 D-16"], col=AC))
    # 入口の事業
    entries = [(84, "AX コンサルティング", "業務と AI 活用の支援 / コンサルフィー"),
               (164, "AX マイグレーション", "現行レガシーの移行 / 請負"),
               (244, "受託開発・ERP カスタマイズ", "他新規開発・AI 受託開発 / 請負"),
               (324, "SES", "要員の提供 / 人月")]
    for y, t, sub in entries:
        g.append(_bbox(340, y, 300, 64, t, [sub]))
    # 顧客 → 入口（縦の母線）
    g.append(line(280, 234, 306, 234))
    g.append(line(280, 346, 306, 346))
    g.append(line(306, 116, 306, 356))
    for y in (116, 196, 276, 356):
        g.append(f'<line x1="306" y1="{y}" x2="336" y2="{y}" stroke="{M}" stroke-width="1.5" marker-end="url(#y6a)"/>')
    # GrowthNow
    g.append(f'<rect x="740" y="84" width="400" height="304" rx="12" fill="color-mix(in srgb,{G} 7%,{BG2})" stroke="{G}" stroke-width="2"/>')
    g.append(f'<text x="756" y="108" font-size="14" font-weight="700" fill="{T}">GrowthNow</text>')
    g.append(f'<text x="1124" y="108" text-anchor="end" font-size="10.5" fill="{M}">全業務アプリ + 全データを保有</text>')
    rows = [("ライセンスフィー（月額・継続）", "@8,000 円 / 月の想定。課金単位は Q-41"),
            ("初期移行費用（一回）", "既存データの取り込み・名寄せ"),
            ("受託追加開発・アドオン（一回）", "ユーザー固有アドオン環境"),
            ("導入・活用の AX コンサル（一回）", "製品の「コンサル不要」と逆向き（§1.3）")]
    for i, (t, sub) in enumerate(rows):
        y = 122 + i * 64
        g.append(_bbox(756, y, 368, 54, t, [sub], tsize=12))
    # 入口 → GrowthNow
    for y, lab in ((116, "導入へつなぐ"), (196, "移行先に提案")):
        g.append(f'<line x1="640" y1="{y}" x2="736" y2="{y}" stroke="{G}" stroke-width="2.4" marker-end="url(#y6g)"/>')
        g.append(f'<text x="688" y="{y-8}" text-anchor="middle" font-size="10" font-weight="700" fill="{G}">{lab}</text>')
    g.append(f'<line x1="640" y1="276" x2="736" y2="276" stroke="{G}" stroke-width="1.6" stroke-dasharray="4 4" marker-end="url(#y6g)"/>')
    g.append(f'<text x="688" y="268" text-anchor="middle" font-size="10" fill="{M}">将来（素案）</text>')
    # 既存の利用企業 → GrowthNow（アップセル。入口の事業の上を通す）
    g.append(f'<path d="M20,234 H10 V62 H940 V80" fill="none" stroke="{G}" stroke-width="2.4" marker-end="url(#y6g)"/>')
    g.append(f'<path d="M150,84 V62" fill="none" stroke="{G}" stroke-width="2.4"/>')
    g.append(f'<rect x="370" y="52" width="260" height="20" rx="4" fill="{BG2}"/>')
    g.append(f'<text x="500" y="66" text-anchor="middle" font-size="10.5" font-weight="700" fill="{G}">'
             f'既存顧客は GrowthNow へ広げる（アップセル。D-16）</text>')
    # 土台: AI 駆動開発
    g.append(f'<rect x="20" y="420" width="1120" height="48" rx="10" fill="{BG3}" stroke="{BD}" stroke-width="1.2"/>')
    g.append(f'<text x="580" y="449" text-anchor="middle" font-size="12" fill="{T}">'
             f'<tspan font-weight="700">AI 駆動開発（Claude Code）</tspan> — 自社の開発力。受託・移行・GrowthNow の開発の原価を下げる（原価の側に置いたのは執筆者の整理）</text>')
    g.append(f'<text x="580" y="494" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'緑の実線は D-16（オーナー決定 2026-12-17）の道筋。取引先の箱の置き換え・クロスセルは読みと見立てで未決。入口の事業の売上と、GrowthNow へ移る割合は、まだ 1 つも数字が無い</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 1160 510" role="img" aria-label="事業の全体と、GrowthNow への道筋。左に顧客 3 種（既存の勤怠・経費・明細の利用企業、'
            f'既存の案件で取引のある企業、新規の DX レベル 3 以下の中小企業: 製造・販売、年商 20 億円以上の目安、国内）。'
            f'中央に入口の事業 4 つ（AX コンサルティング、AX マイグレーション、受託開発・ERP カスタマイズ、SES）で、一回・人月の収益。'
            f'右に GrowthNow で、ライセンスフィー（月額）・初期移行費用・受託追加開発・導入と活用の AX コンサルの 4 つの収益。顧客はどれも、国内・中小・DX レベル 3 以下・製造と販売・年商 20 億円以上の目安の条件で絞る。'
            f'緑の実線は D-16（オーナー決定）の道筋で、AX コンサルティングと AX マイグレーションから GrowthNow へ、既存顧客（勤怠・経費・明細の利用企業と、案件で取引のある企業）から GrowthNow へ広げるアップセル。案件の取引先の売り方の目安として、ERP カスタマイズと AX の取引先は置き換え（執筆者の読み）、SES と ERP と無関係の受託の取引先はクロスセルにもなる（オーナーの見立て 2026-12-18）。'
            f'受託開発からは将来の素案として点線。下に、原価の側の土台として AI 駆動開発。" '
            f'style="width:100%;height:auto;min-width:900px;max-width:1160px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="y6a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>'
            f'<marker id="y6g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{G}"/></marker></defs>\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# Y-07 DX レベルの判定と入口への振り分け（案）— 2026-12-17 オーナー指示: DX 推進指標で測る
# ════════════════════════════════════════════════════════════
def dx_level_map() -> str:
    g = []
    g.append(f'<text x="20" y="22" font-size="13.5" font-weight="700" fill="{AC2}">DX 推進指標の成熟度レベル（全設問共通の考え方）と、狙う範囲</text>')
    lv = [("0", "未着手"), ("1", "一部の部門で散発的"), ("2", "全社戦略・一部の部門"),
          ("3", "全社戦略・各部門"), ("4", "不断の見直し・部門横断"), ("5", "社会価値を創出")]
    for i, (n, t) in enumerate(lv):
        x = 20 + i * 188
        col = WARN if i <= 1 else (OK if i <= 3 else BD)
        fill = f"color-mix(in srgb,{col} 10%,{BG2})" if i <= 3 else BG2
        d = '' if i <= 3 else ' stroke-dasharray="5 4"'
        g.append(f'<rect x="{x}" y="66" width="180" height="52" rx="8" fill="{fill}" stroke="{col}" stroke-width="{1.8 if i <= 3 else 1.2}"{d}/>')
        g.append(f'<text x="{x+90}" y="88" text-anchor="middle" font-size="13" font-weight="700" fill="{T}">レベル {n}</text>')
        g.append(f'<text x="{x+90}" y="107" text-anchor="middle" font-size="10.5" fill="{M}">{t}</text>')
    for x0, x1, col, lab in ((20, 388, WARN, "DX が進んでいない"),
                             (396, 764, OK, "既存システムの移行の対象（オーナー決定 12/18）"),
                             (772, 1140, M, "狙う範囲に入れるかは未決（N40）")):
        g.append(f'<path d="M{x0},60 V54 H{x1} V60" fill="none" stroke="{col}" stroke-width="1.6"/>')
        g.append(f'<text x="{(x0+x1)/2}" y="48" text-anchor="middle" font-size="11" font-weight="700" fill="{col}">{lab}</text>')
    g.append(f'<text x="20" y="146" font-size="13.5" font-weight="700" fill="{AC2}">2 つの群がどちらもレベル 3 以下なら狙う範囲。群のレベルで入口へ振り分ける（群への当て方と振り分けは執筆者の案）</text>')
    X0, Y0, CW, CH = 250, 196, 300, 96
    g.append(f'<text x="{X0+CW}" y="{Y0-14}" text-anchor="middle" font-size="12" font-weight="700" fill="{T}">戦略・体制の設問（4・10・17）のレベル</text>')
    for j, t in enumerate(["レベル 0〜1", "レベル 2〜3"]):
        g.append(f'<text x="{X0+CW*j+CW/2}" y="{Y0+4}" text-anchor="middle" font-size="11" fill="{M}">{t}</text>')
    g.append(f'<text x="20" y="{Y0+CH/2+24}" font-size="12" font-weight="700" fill="{T}">IT システムの設問</text>')
    g.append(f'<text x="20" y="{Y0+CH/2+42}" font-size="12" font-weight="700" fill="{T}">（23・24・25）のレベル</text>')
    for i, t in enumerate(["レベル 0〜1", "レベル 2〜3"]):
        g.append(f'<text x="{X0-12}" y="{Y0+14+CH*i+CH/2}" text-anchor="end" font-size="11" fill="{M}">{t}</text>')
    cells = [(0, 0, "AX コンサル → AX マイグレーション", "経営の DX が未着手で、システムも足かせ", "業務の見直しから入る", AC),
             (1, 0, "AX マイグレーション", "全社戦略はあるが、システムが足かせ", "移行先として GrowthNow", OK),
             (0, 1, "AX コンサルティング", "IT の方針はあるが、DX 戦略が不明確", "業務の見直しから GrowthNow へ", OK),
             (1, 1, "既存システムの移行", "戦略もシステムもあるが部門ごとの寄せ集め", "GrowthNow へ移す（オーナー決定 12/18）", OK)]
    for c, r, t, s1, s2, col in cells:
        x = X0 + c * CW + 6; y = Y0 + 14 + r * CH
        g.append(f'<rect x="{x}" y="{y}" width="{CW-12}" height="{CH-12}" rx="9" fill="{BG2}" stroke="{col}" stroke-width="2"/>')
        g.append(f'<text x="{x+14}" y="{y+26}" font-size="13" font-weight="700" fill="{T}">{t}</text>')
        g.append(f'<text x="{x+14}" y="{y+48}" font-size="10.5" fill="{M}">{s1}</text>')
        g.append(f'<text x="{x+14}" y="{y+66}" font-size="10.5" fill="{M}">{s2}</text>')
    nx = X0 + 2 * CW + 14
    g.append(_bbox(nx, Y0 + 14, 1140 - nx, 180, "ほかの設問の使い方",
                   ["データ（5・6）: 訴求点の選び方", "人材（22）: 伴走の重み", "定量: データ鮮度・決算の日数・", "  業務のデジタル化率 → 削減の根拠",
                    "どちらかがレベル 4 以上 → 未決（N40）", "しきい値も未決（N40）"], tsize=12))
    g.append(f'<text x="580" y="424" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'レベルの定義は「DX推進指標」のガイダンス（経済産業省・IPA、2026 年 8 月）PDF の p.18。設問の絞り込み・群の分け方・振り分けは執筆者の案で、オーナー未確認</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 1160 440" role="img" aria-label="DX レベルの判定と入口への振り分け。上に DX 推進指標の成熟度レベル 0〜5'
            f'（未着手、一部の部門で散発的、全社戦略に基づく一部の部門、各部門、不断の見直しと部門横断、社会価値の創出）。'
            f'レベル 0〜1 は DX が進んでいない企業、レベル 2〜3 は既存システムの移行の対象（オーナー決定 2026-12-18）、レベル 4〜5 は狙う範囲に入れるかが未決。'
            f'下に 2 行 2 列の振り分け案: 横は戦略・体制の設問 4・10・17、縦は IT システムの設問 23・24・25 のレベル（0〜1 / 2〜3）。'
            f'両方 0〜1 は AX コンサルティングから AX マイグレーション、戦略 2〜3 で IT 0〜1 は AX マイグレーション、'
            f'戦略 0〜1 で IT 2〜3（IT の方針はあるが DX 戦略が明確でない）は AX コンサルティング、両方 2〜3 は既存システムの移行で GrowthNow へ。'
            f'データの設問 5・6 は訴求点の選び方、人材の設問 22 は伴走の重み、定量指標のデータ鮮度・決算の日数・業務のデジタル化率は削減の根拠に使う。どちらかがレベル 4 以上の企業としきい値は未決。" '
            f'style="width:100%;height:auto;min-width:900px;max-width:1160px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# Y-08 最終的なターゲット — 2026-12-18 オーナー指示: 最終的なターゲットは絵で分かりやすく
#   条件を入れ子の枠で絞り、一番内側（DX レベル 3 以下）を 0〜1 / 2〜3 に分ける。右にどこから当たるか。
# ════════════════════════════════════════════════════════════
def target_map() -> str:
    G = OK
    g = []
    layers = [(20, 40, 700, 470, "法人 233 万社・企業 163 万社", "ブループリントの数字（関係と国内かは未確認）", BD, BG3, 1.2),
              (40, 84, 660, 414, "中小企業・年商 20 億円以上（目安）", "社数は未確認", BD, BG2, 1.2),
              (60, 128, 620, 358, "製造（生産管理）・販売が主", "社数は未確認", BD, BG3, 1.2),
              (80, 172, 580, 302, "DX レベル 3 以下 — 狙う顧客（D-16）", "レベル 4〜5 は未決（N40）", G,
               f"color-mix(in srgb,{G} 6%,{BG2})", 2.4)]
    for x, y, w, h, t, r, col, fill, sw in layers:
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>')
        g.append(f'<text x="{x+16}" y="{y+27}" font-size="13.5" font-weight="700" fill="{T}">{t}</text>')
        g.append(f'<text x="{x+w-16}" y="{y+27}" text-anchor="end" font-size="10.5" fill="{M}">{r}</text>')
    cards = [(100, WARN, "レベル 0〜1", "DX が進んでいない",
              ["入口: AX コンサルティング・", "　AX マイグレーション（道筋 1・2）", "訴求: 守り — 二重入力と突合を", "　減らす（案）", "業務の見直しとシステムの入れ替えの", "両方が要る（案）"]),
             (375, G, "レベル 2〜3", "既存システムの移行の対象",
              ["入口: AX マイグレーション、または", "　直接の導入（どちらかは未確認）", "訴求: 攻め — 1 つに持ったデータで", "　経営を決める（案）", "部門ごとのシステムの寄せ集めを", "1 つにまとめる（案）"])]
    for x, col, t, sub, lines in cards:
        g.append(f'<rect x="{x}" y="214" width="265" height="240" rx="10" fill="{BG2}" stroke="{col}" stroke-width="2"/>')
        g.append(f'<text x="{x+16}" y="244" font-size="15" font-weight="700" fill="{col}">{t}</text>')
        g.append(f'<text x="{x+16}" y="266" font-size="12.5" font-weight="700" fill="{T}">{sub}</text>')
        g.append(f'<line x1="{x+16}" y1="280" x2="{x+249}" y2="280" stroke="{B}"/>')
        for i, ln in enumerate(lines):
            g.append(f'<text x="{x+16}" y="{302+i*22}" font-size="11" fill="{M if i >= 4 else T}">{ln}</text>')
    g.append(f'<text x="770" y="30" font-size="13.5" font-weight="700" fill="{AC2}">どこから当たるか</text>')
    srcs = [(70, "既存: 勤怠・経費・明細の利用企業",
             ["830 社・18 万 Lic と読める（Q-15）", "→ アップセル（道筋 3。D-16）", "勤怠・経費・明細 → HCM・会計 → ERP（案）", "条件に合わない企業は HCM・会計まで（案）"], True),
            (200, "既存: 案件で取引のある企業",
             ["ERP カスタマイズ・AX → 置き換え（案）", "SES・ERP と無関係の受託", "　→ クロスセルにもなる（見立て）", "数と内訳は未確認"], False),
            (330, "新規",
             ["入口の事業から（道筋 1・2。D-16）", "AX マイグレーション・AX コンサルティング", "届け方はマーケティング素案（A-9）で決める"], True)]
    for y, t, subs, solid in srcs:
        g.append(_bbox(770, y, 370, 110, t, subs, col=G if solid else None))
        d = '' if solid else ' stroke-dasharray="5 4"'
        g.append(f'<line x1="770" y1="{y+55}" x2="664" y2="{y+55}" stroke="{G}" stroke-width="2.2"{d} marker-end="url(#y8g)"/>')
    g.append(f'<text x="580" y="540" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'緑の実線は D-16（オーナー決定）。点線は売り方が案・見立てで未決。外側の 233 万社・163 万社（ブループリント）を除き、どの層も社数は未確認。実際の振り分けは戦略・体制と IT システムの 2 群の組み合わせで決める（§2.5.4）</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 1160 556" role="img" aria-label="最終的なターゲット。左は条件を入れ子の枠で絞った図で、外から法人 233 万社・企業 163 万社（ブループリントの数字。2 つの関係と国内かは未確認）、'
            f'中小企業・年商 20 億円以上（目安）、製造（生産管理）・販売が主、DX レベル 3 以下（狙う顧客、D-16）。社数は外側以外は未確認。レベル 4〜5 は未決。'
            f'一番内側を 2 つに分け、レベル 0〜1 は DX が進んでいない企業で、入口は AX コンサルティングと AX マイグレーション、訴求は守り（案）。'
            f'レベル 2〜3 は既存システムの移行の対象で、入口は AX マイグレーションか直接の導入（未確認）、訴求は攻め（案）。'
            f'右はどこから当たるか: 既存の勤怠・経費・明細の利用企業（830 社）はアップセル（D-16）で、勤怠・経費・明細から HCM・会計・ERP へ段階的に広げる案。'
            f'既存の案件で取引のある企業は、ERP カスタマイズと AX の取引先は置き換え（案）、SES と ERP と無関係の受託の取引先はクロスセル（見立て）。新規は入口の事業から（D-16）。" '
            f'style="width:100%;height:auto;min-width:900px;max-width:1160px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="y8g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{G}"/></marker></defs>\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# A-25 環境のデータが回る流れ — 2026-12-18 オーナー指示: IaC で環境を作り、環境のデータを Claude Code に使わせる。
#   運用保守まで AI と協業する（AWS Ops Agent。旧 DevOps Agent）。
# ════════════════════════════════════════════════════════════
def env_loop() -> str:
    G = OK
    g = []
    def box(x, y, w, h, title, subs, col=None, fill=None, tag=None):
        g.append(_bbox(x, y, w, h, title, subs, col=col, fill=fill))
        if tag:
            g.append(f'<text x="{x+w-12}" y="{y+21}" text-anchor="end" font-size="10" font-weight="700" fill="{tag[1]}">{tag[0]}</text>')
    def arr(x1, y1, x2, y2, col=M, dash=False, lab=None, lx=None, ly=None, mk="a25m"):
        d = ' stroke-dasharray="5 4"' if dash else ''
        g.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1.8"{d} marker-end="url(#{mk})"/>')
        if lab:
            g.append(f'<text x="{lx if lx is not None else (x1+x2)/2}" y="{ly if ly is not None else (y1+y2)/2-7}" text-anchor="middle" font-size="10" fill="{M}">{lab}</text>')
    g.append(f'<text x="20" y="26" font-size="13.5" font-weight="700" fill="{AC2}">作る — 環境もコードで書き、PR で変え、Actions で反映する</text>')
    box(20, 44, 250, 92, "IaC のコード", ["スタックの定義（GitHub）", "何で書くかは未決（N41）", "CDK / CloudFormation / Terraform"])
    box(320, 44, 250, 92, "PR と検査", ["差分・検査・AI のレビュー", "人が承認する", "（近い将来は §9.5 の範囲で自動）"], tag=("人が承認", WARN))
    box(620, 44, 250, 92, "反映", ["GitHub Actions が OIDC で反映", "長期の鍵を置かない", "AI に書き込みの鍵は渡さない"])
    box(920, 44, 220, 92, "AWS の環境", ["ネットワーク・ECS・Aurora など", "検証環境ができてから", "（いまは無い。D-12）"], col=AC2)
    arr(270, 90, 316, 90); arr(570, 90, 616, 90); arr(870, 90, 916, 90)
    arr(1030, 136, 1030, 196, lab="状態・ログ・費用", lx=1092, ly=170)
    g.append(f'<text x="410" y="186" font-size="13.5" font-weight="700" fill="{AC2}">読む — 環境のデータを AI が読む（読み取りだけ）</text>')
    box(780, 200, 360, 120, "環境のデータ", ["意図: IaC のコード", "変更の記録: PR・反映の結果・変更セット", "実際の状態: スタック・リソース・ドリフト", "運用の記録: メトリクス・ログ・CloudTrail・費用"], col=AC2)
    box(410, 200, 320, 120, "AI が読んで、調べて、案を出す", ["Claude Code（AWS の MCP サーバー）", "AWS Ops Agent（旧 DevOps Agent）:", "  障害の調査・原因・対処手順・予防策", "  PR のリスク判定（SAFE / CAUTION / BLOCK）"], col=G, fill=f"color-mix(in srgb,{G} 7%,{BG2})")
    arr(776, 260, 734, 260, col=G, mk="a25g")
    box(20, 200, 300, 120, "人が判断する", ["原因の判断・顧客への連絡", "復旧の操作を 1 件ごとに承認", "改善の PR をチェックして取り込む", "検査とルールを弱める変更は人だけ"], col=WARN)
    arr(406, 260, 324, 260, col=G, mk="a25g")
    g.append(f'<text x="365" y="248" text-anchor="middle" font-size="10" fill="{M}">調査の結果</text>')
    g.append(f'<text x="365" y="278" text-anchor="middle" font-size="10" fill="{M}">改善の PR</text>')
    # 人 → IaC（再発防止は IaC の PR で戻す）
    g.append(f'<path d="M140,200 V140" fill="none" stroke="{G}" stroke-width="2" marker-end="url(#a25g)"/>')
    g.append(f'<text x="150" y="176" font-size="10" fill="{G}" font-weight="700">直すのは IaC の PR で</text>')
    # 承認された操作だけ環境へ（点線）
    g.append(f'<path d="M570,320 V350 H1170 V90 H1144" fill="none" stroke="{WARN}" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#a25w)"/>')
    g.append(f'<text x="860" y="366" text-anchor="middle" font-size="10" fill="{WARN}">復旧の操作は、人が承認したものだけ（Ops Agent の承認付きの操作。既定は無効）</text>')
    g.append(f'<text x="580" y="396" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'全体が案。IaC を何で書くか（N41）と、運用で AI に任せる範囲・承認する人・費用の上限（N42）は未決。Ops Agent の機能は 2026-12-18 に公式情報で確認</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 1180 410" role="img" aria-label="環境のデータが回る流れ（案）。上段は作る流れで、IaC のコード（何で書くかは未決）から PR と検査（人が承認）、'
            f'GitHub Actions による反映（OIDC、AI に書き込みの鍵は渡さない）を経て AWS の環境（ネットワーク・ECS・Aurora・権限・監視。検証環境ができてから、いまは無い）ができる。'
            f'環境を使うと環境のデータが出る: 意図（IaC のコード）、変更の記録、実際の状態（スタック・リソース・ドリフト）、運用の記録（メトリクス・ログ・CloudTrail・費用）。'
            f'下段は読む流れで、Claude Code（AWS の MCP サーバー）と AWS Ops Agent（旧 DevOps Agent）が読み取りだけで環境のデータを読み、障害の調査・原因・対処手順・予防策・PR のリスク判定を出す。'
            f'人が原因を判断し、復旧の操作を 1 件ごとに承認し、改善の PR を取り込む。直すのは IaC の PR で、復旧の操作は人が承認したものだけが環境に届く。" '
            f'style="width:100%;height:auto;min-width:900px;max-width:1180px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n'
            f'  <defs><marker id="a25m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>'
            f'<marker id="a25g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{G}"/></marker>'
            f'<marker id="a25w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{WARN}"/></marker></defs>\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# H-02 体制図（仮置き）— 2026-12-17 オーナー指示: 具体案は未定なので箱と線だけ置く
# ════════════════════════════════════════════════════════════
def _orgbox(x, y, w, h, title, sub, *, dash=False, who=True, accent=None):
    d = ' stroke-dasharray="5 4"' if dash else ''
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{BG2}" '
         f'stroke="{accent or BD}" stroke-width="{1.8 if accent else 1.4}"{d}/>',
         f'<text x="{x+w/2}" y="{y+21}" text-anchor="middle" font-size="13" font-weight="700" fill="{T}">{title}</text>',
         f'<text x="{x+w/2}" y="{y+40}" text-anchor="middle" font-size="10.5" fill="{M}">{sub}</text>']
    if who:
        o.append(f'<text x="{x+w/2}" y="{y+h-11}" text-anchor="middle" font-size="10.5" '
                 f'font-weight="700" fill="{WARN}">担当: 未定</text>')
    return "\n  ".join(o)


def org_chart() -> str:
    g = []
    g.append(f'<text x="30" y="22" font-size="12" font-weight="700" fill="{WARN}">'
             f'仮置き — 役割の箱だけ。人の割り当て・兼務・決裁の経路は未定（Q-25: 実際の体制 / Q-26: 投資判断の決裁）</text>')
    g.append(_orgbox(340, 38, 240, 70, "決裁者", "投資判断・顧客合意"))
    g.append(_orgbox(340, 128, 240, 70, "PJ 責任者", "範囲・優先順位・トレードオフ"))
    g.append(_orgbox(30, 128, 220, 70, "顧客・ユーザー企業", "要件の確認・受け入れ", dash=True, who=False))
    g.append(f'<text x="140" y="186" text-anchor="middle" font-size="10.5" fill="{M}">（案件が決まってから）</text>')
    g.append(_orgbox(340, 218, 240, 70, "PM", "進捗・課題・リスク・未決の台帳"))
    g.append(line(460, 108, 460, 128))
    g.append(line(460, 198, 460, 218))
    g.append(f'<line x1="250" y1="163" x2="340" y2="163" stroke="{M}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    teams = [("業務・要件", "業務とデータの知識"), ("アーキテクチャ", "方式・データモデル"),
             ("開発", "AI への指示と確認"), ("品質・レビュー", "受け入れ・人が見る変更"),
             ("インフラ・運用", "AWS・引渡し")]
    g.append(line(460, 288, 460, 304))
    xs = [30 + i * 175 for i in range(5)]
    g.append(line(xs[0] + 80, 304, xs[-1] + 80, 304))
    for x, (t, sub) in zip(xs, teams):
        g.append(line(x + 80, 304, x + 80, 318))
        g.append(_orgbox(x, 318, 160, 74, t, sub))
        g.append(f'<line x1="{x+80}" y1="392" x2="{x+80}" y2="420" stroke="{AC2}" stroke-width="1.5" stroke-dasharray="2 4"/>')
    g.append(f'<rect x="30" y="420" width="860" height="62" rx="10" fill="color-mix(in srgb,{AC2} 8%,{BG2})" '
             f'stroke="{AC2}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    g.append(f'<text x="460" y="442" text-anchor="middle" font-size="13" font-weight="700" fill="{AC2}">'
             f'AI（開発は Claude Code。製品の中の AI は Claude Code と Claude、D-11）</text>')
    g.append(f'<text x="460" y="460" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'各チームの「作る」を受け持つ。直近は案まで作り人が承認する（AI 駆動開発のブループリント。図 A-10）</text>')
    g.append(f'<text x="460" y="476" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'近い将来は人へ回す例外以外を自動で流す素案（GrowthNow のソフトウェアファクトリー。図 A-24・N33: 人へ回す例外の範囲）</text>')
    g.append(f'<rect x="30" y="494" width="860" height="40" rx="10" fill="{BG3}" stroke="{BD}" stroke-width="1.2"/>')
    g.append(f'<text x="460" y="519" text-anchor="middle" font-size="12" fill="{T}">'
             f'<tspan font-weight="700">仕組み</tspan> — CI・機械 / 構造 / 独立レビュー（L0〜L2）・記録（未決事項台帳・task-log）</text>')
    g.append(f'<text x="460" y="558" text-anchor="middle" font-size="10.5" fill="{M}">'
             f'箱は役割で、人数ではない。1 人が複数の箱を兼ねてよいが、誰が兼ねるかを含め人の割り当ては Q-25（実際の体制）で決める</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 920 572" role="img" aria-label="体制図（仮置き）。上から決裁者、PJ 責任者、PM の順に並び、'
            f'PM の下に業務・要件、アーキテクチャ、開発、品質・レビュー、インフラ・運用の 5 つの役割が並ぶ。'
            f'PJ 責任者の左に顧客・ユーザー企業を破線で置く。すべての箱の担当は未定。5 つの役割の下に、'
            f'「作る」を受け持つ AI（Claude Code / Claude）の帯と、CI・レビュー・記録の仕組みの帯がある。" '
            f'style="width:100%;height:auto;min-width:720px;max-width:920px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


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
    g.append(f'<text x="76" y="67" font-size="10.5" fill="{M}">オーナーの PC。ここで対話し、ここで AI が動く。開発環境は Ubuntu と Docker（D-21）</text>')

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
    for bx, name, note, icn in ((224, "AWS", "本番（D-12）・基幹データ", ic_server),
                                (496, "Vercel", "PoC 段階（D-12）・画面", ic_plug)):
        g.append(f'<rect x="{bx}" y="492" width="180" height="62" rx="12" fill="{BG2}" '
                 f'stroke="{BD}" stroke-width="1.6" filter="url(#sh{U})"/>')
        g.append(iconbadge(bx + 32, 523, 17, INFO, icn))
        g.append(f'<text x="{bx+58}" y="517" font-size="13.5" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{bx+58}" y="535" font-size="9.5" fill="{M}">{note}</text>')
    g.append(f'<text x="450" y="528" text-anchor="middle" font-size="11.5" font-weight="700" '
             f'fill="{M}">＋</text>')
    g.append(f'<text x="450" y="574" text-anchor="middle" font-size="10.5" fill="{WARN}">'
             f'本番は AWS、PoC 段階は Vercel（D-12）。PoC から本番へ移す扱いと、Vercel を扱う標準は未整備</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} 610" role="img" aria-label="前提とする構成。'
            f'手元のローカル端末でオーナーが決め Claude Code が作り、'
            f'クラウドの GitHub で回し、本番は AWS、PoC 段階は Vercel の実行環境に載せる（D-12）。手元の開発環境は Ubuntu と Docker（D-21）。" '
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
             f'<tspan fill="{WARN}">数値は目標値（D-03）。現状の数字は Q-15 で要確認</tspan></text>')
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
#   3 ゾーン構成 / 種別ごとに形を変える / 未決は橙の破線
#   分析基盤は「将来」扱い（作るかどうか自体が未決のため）
# ════════════════════════════════════════════════════════════
def architecture() -> str:
    U = "A1"
    W, H = 1180, 1020
    g = [defs(U)]
    INFO = "var(--info)"

    def zone(x, y, w, h, title, sub, col, future=False):
        d = ' stroke-dasharray="8 6"' if future else ''
        op = '.55' if future else '.95'
        o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" '
             f'fill="color-mix(in srgb,{col} 6%,{BG3})" stroke="{col}" stroke-width="1.6"{d} opacity="{op}"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="14" fill="{col}" opacity="{".7" if future else "1"}"/>',
             f'<rect x="{x}" y="{y+20}" width="{w}" height="14" fill="{col}" opacity="{".7" if future else "1"}"/>',
             f'<text x="{x+14}" y="{y+23}" font-size="13.5" font-weight="700" fill="#fff">{title}</text>']
        if sub:
            o.append(f'<text x="{x+w-14}" y="{y+22}" text-anchor="end" font-size="10" '
                     f'fill="#fff" opacity=".9">{sub}</text>')
        return "\n  ".join(o)

    def item(kind, x, y, w, h, name, *lines, col=AC, badge=None, undecided=False, faded=False, icons=()):
        c = WARN if undecided else col
        d = ' stroke-dasharray="6 4"' if undecided or faded else ''
        o = [SHAPES[kind](x, y, w, h, c, None, d)]
        # アイコン（AWS・製品のロゴ）は左上。円柱・バケツは上の絞りを避けて下げる
        iy = {"db": y + 20, "store": y + 20, "app": y + 20 + (h - 20) / 2 - 9}.get(kind, y + 6)
        for k, nm in enumerate(icons):
            o.append(icon(nm, x + 8 + k * 21, iy, 18))
        # 円柱・バケツは上下とも絞られるので、上下に余白を取る
        top = 26 if kind in ("db", "store") else (20 if kind == "app" else 0)
        bot = 14 if kind in ("db", "store") else 0
        ty = y + top + (h - top - bot) / 2 - (len(lines) * 7) + 4
        o.append(f'<text x="{x+w/2}" y="{ty:.0f}" text-anchor="middle" font-size="11.5" '
                 f'font-weight="700" fill="{T}">{name}</text>')
        for ln in lines:
            ty += 14
            o.append(f'<text x="{x+w/2}" y="{ty:.0f}" text-anchor="middle" font-size="9" fill="{M}">{ln}</text>')
        if badge:
            bc = {"ほぼ完成": OK, "ベータ": AC, "PoC": WARN}.get(badge, M)
            bw = sum(10 if ord(ch) > 0x2E80 else 6 for ch in badge) + 14
            o.append(f'<rect x="{x+w-bw-6}" y="{y+3}" width="{bw}" height="14" rx="7" '
                     f'fill="color-mix(in srgb,{bc} 20%,{BG2})" stroke="{bc}" stroke-width="1"/>')
            o.append(f'<text x="{x+w-bw/2-6}" y="{y+13.5}" text-anchor="middle" font-size="8.5" '
                     f'font-weight="700" fill="{bc}">{badge}</text>')
        return "\n  ".join(o)

    def arr(x1, y1, x2, y2, col=None, bidi=False, dash=False):
        c = col or M
        d = ' stroke-dasharray="5 4"' if dash else ''
        ms = f' marker-start="url(#arS{U})"' if bidi else ''
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.8"{d}'
                f'{ms} marker-end="url(#arE{U})"/>')

    # ── A-20 からのスコープ（オーナー指示 2026-12-16: 全体イメージからアプリケーションへ絞った感じを出す）──
    g.append(f'<text x="20" y="24" font-size="15" font-weight="700" fill="{T}">'
             f'GrowthNow システムアーキテクチャ全体図 — 全体イメージ詳細（図 A-20）から「GrowthNow 本体」へ絞る</text>')
    g.append(f'<text x="20" y="42" font-size="10" fill="{WARN}">'
             f'橙の破線＝まだ決まっていない要素。形は種別を表す（下の凡例）</text>')
    g.append(f'<text x="20" y="80" font-size="10" font-weight="700" fill="{M}">全体イメージ</text>')
    g.append(f'<text x="20" y="94" font-size="9" fill="{M}">詳細の段</text>')
    chips = [("ユーザー企業", 0), ("AX 化", 0), ("GrowthNow 本体", 1), ("データモデル", 0),
             ("AI 駆動開発", 0), ("開発 / インフラ", 0), ("請負・受託", 0)]
    cx, sel = 100, None
    for nm, hi in chips:
        w = 230 if hi else 126
        if hi:
            sel = (cx, cx + w)
            g.append(f'<rect x="{cx}" y="64" width="{w}" height="36" rx="8" '
                     f'fill="color-mix(in srgb,{AC2} 22%,{BG2})" stroke="{AC2}" stroke-width="2.6"/>')
            g.append(f'<text x="{cx+w/2}" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="{T}">'
                     f'{nm}（この図の範囲）</text>')
        else:
            g.append(f'<rect x="{cx}" y="68" width="{w}" height="28" rx="7" fill="{BG3}" stroke="{BD}" opacity=".85"/>')
            g.append(f'<text x="{cx+w/2}" y="86" text-anchor="middle" font-size="10" fill="{M}">{nm}</text>')
        cx += w + 10
    FY0 = 150
    g.append(f'<path d="M{sel[0]},100 L20,{FY0} M{sel[1]},100 L1160,{FY0}" fill="none" stroke="{AC2}" '
             f'stroke-width="1.4" stroke-dasharray="6 5"/>')
    g.append(f'<path d="M{sel[0]},100 L20,{FY0} L1160,{FY0} L{sel[1]},100 Z" fill="{AC2}" opacity=".06"/>')
    g.append(f'<text x="590" y="136" text-anchor="middle" font-size="10" fill="{M}">'
             f'本体の段だけを拡大（アプリケーションの範囲）。ほかの段は図の下「本図の外」と全体イメージ詳細（図 A-20）で見る</text>')

    # ── 本体の枠 ──
    FY1 = 832
    g.append(f'<rect x="20" y="{FY0}" width="1140" height="{FY1-FY0}" rx="14" fill="none" stroke="{AC2}" stroke-width="2.4"/>')
    g.append(f'<text x="36" y="{FY0+22}" font-size="13" font-weight="700" fill="{T}">GrowthNow 本体'
             f'<tspan font-size="10" font-weight="400" fill="{M}">　全業務アプリ ＋ 全データを保有（★）。AWS 上（D-12）・テナント方式</tspan></text>')
    # 入口
    g.append(item("app", 36, 186, 230, 54, "画面", "TypeScript（枠組みは未決）", col=AC2, icons=("typescript",)))
    g.append(item("proc", 284, 186, 196, 54, "企業 SSO", "Cognito（SAML / OIDC）", col=AC2, icons=("cognito",)))
    g.append(item("api", 498, 186, 646, 54, "API ゲートウェイ — 同期の単一入口",
                  "認証・テナント確定・監査・課金計測（自作 GW と仮置き。インフラ構成）", col=AC))
    g.append(arr(266, 213, 282, 213, AC2))
    g.append(arr(480, 213, 496, 213, AC2))

    ZY0, ZY1 = 256, 692
    g.append(zone(36, ZY0, 240, ZY1 - ZY0, "業務アプリ", "取引の正本（D-14）", AC2))
    g.append(zone(292, ZY0, 578, ZY1 - ZY0, "連携 — 2 つの HUB", "データの置き場所と管理 §1.0", AC))
    g.append(zone(886, ZY0, 258, ZY1 - ZY0, "分析・活用", "将来", OK, future=True))

    # 業務アプリ
    g.append(f'<text x="50" y="{ZY0+52}" font-size="10" font-weight="700" fill="{AC2}">ERP</text>')
    g.append(item("app", 50, ZY0 + 58, 212, 50, "販売管理", "Python", col=AC2, badge="ベータ", icons=("python",)))
    g.append(item("app", 50, ZY0 + 112, 212, 50, "生産管理", "Java と仮置き（Q-38）", col=AC2, badge="PoC", icons=("openjdk",)))
    g.append(item("app", 50, ZY0 + 166, 212, 50, "店舗管理・購買", "有無と中身は未確認（Q-31）", col=AC2, undecided=True))
    g.append(f'<text x="50" y="{ZY0+232}" font-size="10" font-weight="700" fill="{AC2}">会計<tspan font-size="8.5" '
             f'font-weight="400" fill="{WARN}">　群の分け方は仮（Q-39）</tspan></text>')
    g.append(item("app", 50, ZY0 + 238, 212, 50, "会計", "仕訳を受ける側", col=AC2, undecided=True))
    g.append(f'<text x="50" y="{ZY0+304}" font-size="10" font-weight="700" fill="{OK}">HCM</text>')
    g.append(item("app", 50, ZY0 + 310, 212, 50, "HCM", "人事・労務・評価・給与・タレント",
                  col=OK, badge="ほぼ完成"))
    g.append(f'<text x="50" y="{ZY0+376}" font-size="10" font-weight="700" fill="{OK}">勤怠・経費・明細<tspan font-size="8.5" '
             f'font-weight="400" fill="{WARN}">　群は仮（Q-39）</tspan></text>')
    g.append(item("app", 50, ZY0 + 382, 212, 50, "勤怠・経費・明細", "勤怠管理・経費管理・明細発行", col=OK, undecided=True))

    # サービス HUB
    INFO = "var(--info)"
    SY0, SY1 = ZY0 + 42, ZY0 + 206
    g.append(f'<rect x="304" y="{SY0}" width="554" height="{SY1-SY0}" rx="10" fill="none" stroke="{WARN}" '
             f'stroke-width="1.4" stroke-dasharray="6 4"/>')
    g.append(f'<text x="316" y="{SY0+17}" font-size="11" font-weight="700" fill="{T}">サービス HUB — SoE・リアルタイムの中継点'
             f'<tspan font-size="9" font-weight="400" fill="{WARN}">　方式（案 A / B / 折衷）は N21 で未決</tspan></text>')
    g.append(item("api", 316, SY0 + 28, 172, 52, "同期 API", "REST＋JSON・OpenAPI", "認証は Cognito の JWT", col=INFO))
    g.append(item("proc", 500, SY0 + 28, 192, 52, "共通トランザクション", "7W2H で汎化（データモデル §5.6）", "採番・冪等・引当・与信残", col=INFO))
    g.append(item("queue", 704, SY0 + 28, 142, 52, "イベント", "Outbox →", "EventBridge・SQS（仮）", col=INFO, icons=("eventbridge", "sqs")))
    g.append(item("proc", 704, SY0 + 96, 142, 44, "仕訳ゲートウェイ", "仕訳は 1 経路だけ", col=INFO))
    g.append(f'<text x="316" y="{SY0+100}" font-size="9" fill="{WARN}">中は両案に共通する機能の並び。サービスの</text>')
    g.append(f'<text x="316" y="{SY0+112}" font-size="9" fill="{WARN}">切り方・入口の位置・MDM との関係は描かない</text>')
    g.append(f'<text x="316" y="{SY0+140}" font-size="9" fill="{M}">アプリどうしは直接つながず、ここを通す</text>')
    g.append(f'<text x="316" y="{SY0+153}" font-size="9" fill="{M}">（P2P のスパゲッティを避ける）</text>')
    g.append(arr(488, SY0 + 54, 498, SY0 + 54, INFO))
    g.append(arr(692, SY0 + 54, 702, SY0 + 54, INFO))
    g.append(arr(775, SY0 + 80, 775, SY0 + 94, INFO))

    # データ HUB
    DY0, DY1 = SY1 + 14, ZY1 - 12
    g.append(f'<rect x="304" y="{DY0}" width="554" height="{DY1-DY0}" rx="10" fill="none" stroke="{AC}" stroke-width="1.4"/>')
    g.append(f'<text x="316" y="{DY0+17}" font-size="11" font-weight="700" fill="{T}">データ HUB — SoR・唯一の正式データ</text>')
    for i, t in enumerate(["業務ロジックの結果だけを残す", "（計算ロジックはアプリ。D-15）", "両方は完全な正本（D-13）",
                           "取引はアプリの正本から同期（D-14）", "置き場所 N27・登録の場所 N26"]):
        g.append(f'<text x="316" y="{DY0+38+i*13}" font-size="9" fill="{M}">{t}</text>')
    g.append(item("api", 316, DY0 + 112, 172, 48, "ハブサービス（MDM）", "ゴールデンの配信", col=AC))
    g.append(item("db", 500, DY0 + 26, 200, 142, "Aurora PostgreSQL", "1 クラスタ（Q-02・Q-03）", "hub ゴールデンマスタ・",
                  "伝票の連結（在庫は両方。N27）", "確定取引の結果（正本はアプリ）", col=AC, icons=("aurora", "postgresql")))
    g.append(item("store", 716, DY0 + 30, 130, 64, "S3（原本）", "画像・動画・帳票", col=AC, icons=("s3",)))
    g.append(f'<text x="716" y="{DY0+118}" font-size="8.5" fill="{M}">同じクラスタに各アプリの</text>')
    g.append(f'<text x="716" y="{DY0+131}" font-size="8.5" fill="{M}">スキーマ sales・production・</text>')
    g.append(f'<text x="716" y="{DY0+144}" font-size="8.5" fill="{M}">hcm・accounting・ext・</text>')
    g.append(f'<text x="716" y="{DY0+157}" font-size="8.5" fill="{M}">integration（インフラ構成の</text>')
    g.append(f'<text x="716" y="{DY0+170}" font-size="8.5" fill="{M}">仮置き。N27）</text>')
    g.append(arr(488, DY0 + 136, 498, DY0 + 120, AC))

    # 結線（入口 → アプリ・サービス HUB、アプリ ↔ HUB、仕訳 → 会計、データ HUB → 分析）
    g.append(f'<path d="M560,240 V248 H156 V{ZY0}" fill="none" stroke="{AC}" stroke-width="1.8" marker-end="url(#arE{U})"/>')
    g.append(arr(760, 240, 760, SY0 - 1, AC))
    g.append(arr(262, ZY0 + 80, 314, SY0 + 52, INFO, bidi=True))
    g.append(f'<path d="M704,{SY0+118} H284 V{ZY0+263} H264" fill="none" stroke="{INFO}" stroke-width="1.8" '
             f'marker-end="url(#arE{U})"/>')
    g.append(arr(262, ZY0 + 335, 314, DY0 + 136, AC, bidi=True, dash=True))
    g.append(arr(660, SY0 + 80, 660, DY0 + 28, AC, dash=True))
    g.append(f'<text x="666" y="{DY0+6}" font-size="8.5" fill="{AC}">同期</text>')
    g.append(f'<path d="M700,{DY0+100} H878 V{ZY0+76} H898" fill="none" stroke="{OK}" stroke-width="1.6" '
             f'stroke-dasharray="5 4" marker-end="url(#arE{U})"/>')

    # 分析・活用
    g.append(item("store", 900, ZY0 + 44, 230, 62, "S3 データレイク", "Iceberg", col=OK, faded=True, icons=("s3",)))
    g.append(item("db", 900, ZY0 + 116, 230, 68, "DWH・クエリ基盤", "Redshift Serverless が候補（Q-32）", col=OK, undecided=True, icons=("redshift",)))
    g.append(item("proc", 900, ZY0 + 194, 230, 44, "Glue Data Catalog", "意味の正本・原本は GitHub（N7）", col=OK, faded=True, icons=("glue",)))
    g.append(item("app", 900, ZY0 + 248, 230, 56, "組み込み BI", "「BI ツール不要」の実体", col=OK, faded=True))
    g.append(item("proc", 900, ZY0 + 314, 230, 40, "非構造データ処理", "OCR・文字起こし", col=OK, faded=True))
    g.append(f'<text x="900" y="{ZY0+376}" font-size="8.5" fill="{M}">作るかどうか・バッチか CDC か・</text>')
    g.append(f'<text x="900" y="{ZY0+389}" font-size="8.5" fill="{M}">指標定義（Q-06）から決める</text>')

    # 横断 3 帯
    XY = ZY1 + 12
    for i, (nm, sb, und) in enumerate([("A 認証・認可・テナント", "入口で確定・Aurora で RLS（方式は Q-03）", True),
                                       ("B 監査・記録・法令", "操作記録・電帳法・改ざん防止（S3 Object Lock）", False),
                                       ("C 運用", "ジョブ（締め・夜間）・監視・リリース", False)]):
        x = 36 + i * 372
        dd = f' stroke="{WARN}" stroke-dasharray="6 4"' if und else f' stroke="{BD}"'
        g.append(f'<rect x="{x}" y="{XY}" width="360" height="44" rx="9" fill="{BG2}"{dd}/>')
        g.append(f'<text x="{x+180}" y="{XY+19}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{T}">{nm}</text>')
        g.append(f'<text x="{x+180}" y="{XY+34}" text-anchor="middle" font-size="9" fill="{M}">{sb}</text>')
    # 要点
    PY = XY + 56
    g.append(f'<text x="36" y="{PY+12}" font-size="10.5" font-weight="700" fill="{T}">この構成の要点</text>')
    for i, t in enumerate([
        "各アプリは自分の取引の正本を持ち、データ HUB へ同期する（D-14）。アプリどうしは直接つながず、リアルタイムが要る共通の取引はサービス HUB の同期 API を通す",
        "データ HUB は、アプリの業務ロジックの結果だけを時間・日次で集めた唯一の正式データ（計算ロジックはアプリ。D-15）。両方で持つデータは完全な正本（D-13。マスタも置くのは解釈で N26）、取引の正本はアプリ（D-14）",
        "仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路だけ。マスタの参照は基準日を必須にする（履歴が崩れるため）"]):
        g.append(f'<text x="36" y="{PY+30+i*16}" font-size="9.5" fill="{M}">・{t}</text>')

    # ── 本図の外（全体イメージ詳細のほかの段）──
    OY = FY1 + 16
    g.append(f'<text x="20" y="{OY+14}" font-size="10.5" font-weight="700" fill="{T}">本図の外</text>')
    g.append(f'<text x="20" y="{OY+28}" font-size="9" fill="{M}">全体イメージ詳細の</text>')
    g.append(f'<text x="20" y="{OY+40}" font-size="9" fill="{M}">ほかの段</text>')
    outs = [("ユーザー企業", "A〜E 社・AI・市場", False),
            ("AX 化（アドオン環境を含む）", "AI は Claude Code・改修 Q-01", True),
            ("データモデル", "マスタと取引", False),
            ("AI 駆動開発", "Claude Code → GitHub → AWS", False),
            ("開発 / インフラ環境", "本番 AWS・PoC は Vercel（D-12）", False),
            ("請負・受託", "将来は本体・AX 化へ", False)]
    for i, (nm, sb, und) in enumerate(outs):
        x = 128 + i * 172
        dd = f' stroke="{WARN}" stroke-dasharray="6 4"' if und else f' stroke="{BD}"'
        g.append(f'<rect x="{x}" y="{OY}" width="164" height="40" rx="8" fill="{BG3}"{dd}/>')
        g.append(f'<text x="{x+82}" y="{OY+17}" text-anchor="middle" font-size="9.5" font-weight="700" fill="{T}">{nm}</text>')
        g.append(f'<text x="{x+82}" y="{OY+31}" text-anchor="middle" font-size="8" fill="{M}">{sb}</text>')

    # ── 凡例（形 + 色）──
    ly = H - 74
    g.append(f'<text x="20" y="{ly+12}" font-size="10.5" font-weight="700" fill="{T}">形の意味</text>')
    for i, k in enumerate(["app", "db", "store", "api", "queue", "proc"]):
        x = 86 + i * 176
        g.append(SHAPES[k](x, ly - 2, 30, 20, M))
        g.append(f'<text x="{x+38}" y="{ly+12}" font-size="10" fill="{M}">{SHAPE_LABEL[k]}</text>')
    g.append(f'<text x="20" y="{ly+40}" font-size="10.5" font-weight="700" fill="{T}">色の意味</text>')
    for i, (c, t) in enumerate([(AC2, "業務アプリ・入口"), (INFO, "サービス HUB"), (AC, "データ HUB・連携"),
                                (OK, "分析（将来）"), (WARN, "未決・PoC")]):
        x = 86 + i * 190
        g.append(f'<rect x="{x}" y="{ly+30}" width="13" height="13" rx="4" fill="{c}"/>')
        g.append(f'<text x="{x+19}" y="{ly+40}" font-size="10" fill="{M}">{t}</text>')
    g.append(f'<text x="20" y="{ly+60}" font-size="9.5" fill="{M}">'
             f'バッジはアプリの成熟度。点線の矢印は時間・日次の同期と分析へのコピー（方式は未決）。アプリと HUB の線は代表だけを描いた。★ = ブループリントの黄色網掛け。'
             f'<tspan fill="{WARN}">連携機能はどのアプリでも未実装</tspan></text>')

    body = "\n  ".join([x for x in g if x])
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="GrowthNow のシステムアーキテクチャ全体図。'
            f'上に全体イメージ詳細（図 A-20）の段（ユーザー企業・AX 化・GrowthNow 本体・データモデル・AI 駆動開発・開発 / インフラ・請負）を並べ、'
            f'GrowthNow 本体の段だけを拡大してアプリケーションの範囲を描く。本体の中は、入口（画面・企業 SSO・API ゲートウェイ）、'
            f'左に業務アプリ（販売 Python ベータ、生産 Java と仮置き PoC、店舗・購買は Q-31、会計、HCM ほぼ完成、勤怠・経費・明細。群の分け方は仮で Q-39）、'
            f'AWS と製品のアイコン付き。中央に 2 つの HUB（サービス HUB は SoE のリアルタイムの中継点で同期 API・共通トランザクション・イベント・仕訳ゲートウェイ、方式は N21 で未決。'
            f'データ HUB は SoR の唯一の正式データ（両方で持つデータは完全な正本 D-13、マスタも置くのは解釈で N26、取引はアプリの正本から同期 D-14、残すのは業務ロジックの結果だけで計算ロジックはアプリ D-15）で Aurora PostgreSQL の hub（ゴールデンマスタ・伝票の連結）と確定取引の写し、S3 の原本、時間・日次で同期）、'
            f'右に将来の分析（S3 データレイク、DWH は Q-32、Glue Data Catalog、組み込み BI）、下に横断 3 帯と要点。'
            f'本図の外としてユーザー企業、AX 化（アドオン環境を含む）、データモデル、AI 駆動開発、開発 / インフラ環境（本番 AWS・PoC は Vercel。D-12）、請負・受託。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.84)}px);max-width:{W}px;'
            f'display:block;margin:4px auto;font-family:system-ui,sans-serif">\n'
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
    "arch":    (5, 3, "アーキテクチャ方針", "全体図 A-01 の確定版", 1),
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
        g.append(f'<rect x="{cx(0)+10}" y="{cy(r)+14}" width="{5*CW-24}" height="{RH-34}" rx="10" '
                 f'fill="color-mix(in srgb,{col} 8%,{BG3})" stroke="{col}" stroke-dasharray="6 5"/>')
        g.append(f'<text x="{cx(0)+24}" y="{cy(r)+36}" font-size="11.5" font-weight="700" fill="{T}">{title}</text>')
        g.append(f'<text x="{cx(0)+24}" y="{cy(r)+52}" font-size="10" fill="{M}">{body_}</text>')
        # c3/c4 にノードがある行では、右端に置くとラベルが隠れる（実測 2026-12-09）
        g.append(f'<text x="{cx(3)-14}" y="{cy(r)+44}" text-anchor="end" font-size="9.5" '
                 f'fill="{col}">全フェーズで使う</text>')

    # 辺
    for a, b, lab in PH_EDGES:
        ra, ca, *_ = PH_NODES[a]
        rb, cb, *_ = PH_NODES[b]
        x1, y1 = cx(ca) + CW - 28, cy(ra) + RH / 2
        x2, y2 = cx(cb) + 26, cy(rb) + RH / 2
        mx = (x1 + x2) / 2
        g.append(f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" stroke="{M}" '
                 f'stroke-width="1.6" opacity=".85" marker-end="url(#arE{U})"/>')
        if lab:
            g.append(f'<text x="{mx}" y="{(y1+y2)/2-5}" text-anchor="middle" font-size="8.5" '
                     f'fill="{M}">{lab}</text>')

    # ノード
    for key, (r, c, name, sub, span) in PH_NODES.items():
        col = COL[PH_ROWS[r][1]]
        # 隙間を 52px 取る。16px だと矢印の曲線が潰れて見えない（実測 2026-12-09）
        x, y, w = cx(c) + 26, cy(r) + 14, CW * span - 52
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
             f'詳細はインプリメント設計「AI 駆動開発の環境」と図 O-05（標準化の単位）</text>')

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
# A-02 モジュールの成熟度と、欠けている連携
#   「単体は進んでいるが繋がっていない」を 1 枚で示す。
#   モジュールごとの進み具合より、**連携の列が全部空いている**ことが要点。
# ════════════════════════════════════════════════════════════
# (モジュール, 単体機能の状態, 連携機能の状態, 備考)
MATURITY = [
    ("HCM・GW",        "done", "none", "人事・労務・評価・給与"),
    ("販売管理",        "beta", "none", "Python / PostgreSQL"),
    ("生産管理",        "poc",  "none", "PoC レベル"),
    ("店舗管理",        "na",   "none", "既存の有無は未確認（Q-31）"),
    ("会計",            "na",   "none", "仕訳の正本になる"),
    ("勤怠・経費・明細", "na", "none", "未確認（群は仮。Q-39）"),
]
MAT_STATE = {
    "done": ("ほぼ完成", 0.88, "OK"),
    "beta": ("ベータ", 0.60, "AC"),
    "poc":  ("PoC", 0.30, "WARN"),
    "na":   ("未確認 / 未着手", 0.0, "MUTE"),
    "none": ("未実装", 0.0, "NG"),
}


def module_maturity() -> str:
    U = "A2"
    CM = {"OK": OK, "AC": AC, "WARN": WARN, "NG": NG, "MUTE": M}
    W = 960
    LX, LW, BW, GAP, RH, Y0 = 24, 176, 300, 28, 50, 108
    H = Y0 + len(MATURITY) * RH + 150
    g = [defs(U)]

    g.append(f'<text x="{LX}" y="28" font-size="14" font-weight="700" fill="{T}">'
             f'モジュールの成熟度と、欠けている連携</text>')
    g.append(f'<text x="{LX}" y="48" font-size="10.5" fill="{M}">'
             f'オーナー確認（2026-12-09）。単体の作り込みは進んでいるが、'
             f'<tspan font-weight="700" fill="{NG}">連携機能はどのモジュールでも未実装</tspan></text>')

    x1, x2 = LX + LW, LX + LW + BW + GAP
    for i, (lab, col_) in enumerate([("単体機能", AC), ("他システムとの連携", NG)]):
        x = x1 if i == 0 else x2
        g.append(f'<rect x="{x}" y="{Y0-38}" width="{BW}" height="30" rx="8" '
                 f'fill="color-mix(in srgb,{col_} 12%,transparent)" stroke="{col_}" stroke-width="1.6"/>')
        g.append(f'<text x="{x+BW/2}" y="{Y0-18}" text-anchor="middle" font-size="12.5" '
                 f'font-weight="700" fill="{T}">{lab}</text>')

    for r, (name, solo, integ, note) in enumerate(MATURITY):
        y = Y0 + r * RH
        if r % 2 == 0:
            g.append(f'<rect x="{LX}" y="{y}" width="{LW+2*BW+GAP}" height="{RH}" '
                     f'fill="color-mix(in srgb,{BG3} 55%,transparent)"/>')
        g.append(f'<text x="{LX+8}" y="{y+22}" font-size="12" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{LX+8}" y="{y+38}" font-size="8.5" fill="{M}">{note}</text>')
        for k, st in enumerate((solo, integ)):
            lab, frac, ck = MAT_STATE[st]
            col = CM[ck]
            x = x1 if k == 0 else x2
            g.append(f'<rect x="{x}" y="{y+13}" width="{BW}" height="24" rx="12" fill="{BG2}" '
                     f'stroke="{BD}"/>')
            if frac > 0:
                # 塗りに枠線を付けない。付けると別のピルに見え、ラベル位置が不揃いに見える
                g.append(f'<rect x="{x}" y="{y+13}" width="{BW*frac:.0f}" height="24" rx="12" '
                         f'fill="color-mix(in srgb,{col} 26%,transparent)"/>')
            g.append(f'<text x="{x+BW/2}" y="{y+29}" text-anchor="middle" font-size="10.5" '
                     f'font-weight="700" fill="{col}">{lab}</text>')

    by = Y0 + len(MATURITY) * RH + 14
    g.append(f'<rect x="{LX}" y="{by}" width="{W-LX*2}" height="62" rx="11" fill="{BG3}" '
             f'stroke="{NG}" stroke-width="1.8" stroke-dasharray="7 5"/>')
    g.append(f'<text x="{LX+18}" y="{by+24}" font-size="12.5" font-weight="700" fill="{T}">'
             f'残っている仕事の本体は「連携層」</text>')
    g.append(f'<text x="{LX+18}" y="{by+43}" font-size="10.5" fill="{M}">'
             f'右の列が 1 つも埋まっていない。共通マスタ・イベント配信・仕訳の受け渡しが無いため、'
             f'モジュールが個別に完成しても「全データを保有」は成立しない</text>')
    g.append(f'<text x="{LX+18}" y="{by+57}" font-size="10" fill="{WARN}">'
             f'HCM がほぼ完成していながら連携だけ残っているのが、この構図を端的に示している</text>')

    ly = by + 78
    g.append(f'<text x="{LX}" y="{ly+11}" font-size="10.5" font-weight="700" fill="{T}">凡例</text>')
    for i, (ck, t) in enumerate([("OK", "ほぼ完成"), ("AC", "ベータ"), ("WARN", "PoC"),
                                 ("MUTE", "未確認 / 未着手"), ("NG", "未実装")]):
        x = LX + 56 + i * 160
        g.append(f'<rect x="{x}" y="{ly}" width="13" height="13" rx="4" fill="{CM[ck]}"/>')
        g.append(f'<text x="{x+19}" y="{ly+11}" font-size="10" fill="{M}">{t}</text>')

    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="モジュールの成熟度と連携の状況。'
            f'HCM はほぼ完成、販売管理はベータ、生産管理は PoC、残りは未確認または未着手。'
            f'一方で他システムとの連携機能はどのモジュールでも未実装であり、'
            f'残っている仕事の本体は連携層である。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;'
            f'display:block;margin:4px auto;font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# Y-05 業務の流れと、人手が挟まっている箇所
#   「何が減るか」を文章で並べると、どの工程の間の話かが消える。
#   流れの上に番号を打ち、現状（上段）と GrowthNow（下段）を同じ場所に置く。
# ════════════════════════════════════════════════════════════
def biz_flow() -> str:
    U = "Y5"
    W, H = 1200, 800
    INFO = "var(--info)"
    PITCH, SW, SH, X0 = 186, 128, 58, 126        # 列の送り / 工程の幅・高さ / 左端
    CW, CH = 176, 108                             # カード
    TYPE = {"dup": ("二重入力", NG), "chk": ("突合・確認", WARN), "agg": ("集計・待ち", AC2),
            "mst": ("マスタ個別保守", INFO), "unk": ("未確認", M)}
    LANES = [
        ("モノとカネ", ("受注から", "月次締めまで"), 56,
         [("見積・受注", "販売管理", AC2), ("製造指示・在庫引当", "生産管理", AC2),
          ("出荷", "販売管理", AC2), ("請求・入金消込", "販売管理", AC2),
          ("仕訳計上", "会計", AC), ("月次締め", "会計", AC)],
         [(1, "dup", ("受注内容を生産側へ", "打ち直す"), ("受注確定イベントで", "製造指示へ自動連携")),
          (2, "chk", ("在庫と製造の進みを", "電話・Excel で確認"), ("在庫は共通基盤に 1 つ", "販売からも直接見える")),
          (3, "dup", ("出荷実績を請求へ転記", "分納は手で按分"), ("出荷明細の ID で", "請求へそのまま連結")),
          (4, "dup", ("売上・入金を会計へ", "CSV 取込か手入力"), ("仕訳ゲートウェイが", "自動で起票")),
          (5, "chk", ("販売と会計の数字を", "月末に突き合わせる"), ("仕訳から元伝票まで", "ID で辿れる"))]),
        ("ヒト", ("入社から", "人件費の計上まで"), 276,
         [("入社・異動", "人事", OK), ("勤怠", "労務管理", OK),
          ("給与計算", "給与管理", OK), ("仕訳計上（人件費）", "会計", AC)],
         [(6, "mst", ("社員・所属を", "システムごとに登録"), ("組織・従業員マスタを", "ハブが全体へ配信")),
          (7, "unk", ("HCM の中の受け渡し", "連携の実装状況が未確認"), ("確認してから記載", "")),
          (8, "dup", ("給与結果を部門別に", "集計して会計へ入力"), ("人件費の仕訳を自動起票", "（最初の連携候補）"))]),
        ("経営", ("締めから", "判断まで"), 496,
         [("月次締め", "会計", AC), ("経営レポート作成", "経営企画", INFO), ("意思決定", "経営", INFO)],
         [(9, "agg", ("各システムから抽出し", "Excel で集計"), ("データが 1 箇所に揃い", "組み込み分析で出る")),
          (10, "agg", ("指標の定義が人で違い", "数字の説明に時間"), ("指標定義を製品が持つ", "（水準は Q-06 で未決）"))]),
    ]
    g = [defs(U)]
    g.append(f'<text x="16" y="24" font-size="15" font-weight="700" fill="{T}">'
             f'業務の流れと、工程の間の受け渡し 10 箇所（人手は想定・1 箇所は未確認）</text>')
    g.append(f'<text x="16" y="43" font-size="11.5" fill="{M}">'
             f'番号の箇所は、いま人が繋いでいると想定した箇所。カードの上段が現状（想定）、下段が GrowthNow での扱い</text>')

    for name, sub, y0, steps, hands in LANES:
        g.append(f'<rect x="12" y="{y0}" width="{W-24}" height="210" rx="12" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<rect x="12" y="{y0}" width="100" height="210" rx="12" fill="{BG4}" stroke="{BD}"/>')
        g.append(f'<text x="62" y="{y0+88}" text-anchor="middle" font-size="14" font-weight="700" '
                 f'fill="{T}">{name}</text>')
        for i, s in enumerate(sub):
            g.append(f'<text x="62" y="{y0+108+i*14}" text-anchor="middle" font-size="10" fill="{M}">{s}</text>')
        sy = y0 + 14
        for i, (title, mod, col) in enumerate(steps):
            x = X0 + i * PITCH
            g.append(f'<rect x="{x}" y="{sy}" width="{SW}" height="{SH}" rx="10" fill="{BG2}" '
                     f'stroke="{col}" stroke-width="1.8" filter="url(#sh{U})"/>')
            g.append(f'<text x="{x+SW/2}" y="{sy+26}" text-anchor="middle" font-size="13" '
                     f'font-weight="700" fill="{T}">{title}</text>')
            g.append(f'<text x="{x+SW/2}" y="{sy+44}" text-anchor="middle" font-size="10.5" fill="{M}">{mod}</text>')
            if i:
                g.append(f'<line x1="{x-PITCH+SW+3}" y1="{sy+SH/2}" x2="{x-4}" y2="{sy+SH/2}" '
                         f'stroke="{M}" stroke-width="1.6" marker-end="url(#ar{U})"/>')
        for k, (no, ty, now, then) in enumerate(hands):
            tname, tcol = TYPE[ty]
            cx = X0 + k * PITCH + SW + (PITCH - SW) / 2
            cy = sy + SH / 2
            cx0, cy0 = cx - CW / 2, sy + SH + 18
            g.append(f'<line x1="{cx}" y1="{cy+11}" x2="{cx}" y2="{cy0}" stroke="{tcol}" '
                     f'stroke-width="1.4" stroke-dasharray="3 3"/>')
            g.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="{tcol}" stroke="{BG3}" stroke-width="2"/>')
            g.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="11" font-weight="700" '
                     f'fill="#fff">{no}</text>')
            g.append(f'<rect x="{cx0}" y="{cy0}" width="{CW}" height="{CH}" rx="9" fill="{BG2}" '
                     f'stroke="{tcol}" stroke-width="1.4"/>')
            g.append(f'<path d="M{cx0+1},{cy0+56} H{cx0+CW-1}" stroke="{BD}" stroke-dasharray="3 3"/>')
            # 上段: いま
            g.append(f'<text x="{cx0+10}" y="{cy0+16}" font-size="10.5" font-weight="700" fill="{tcol}">いま</text>')
            pw = len(tname) * 10 + 14
            g.append(f'<rect x="{cx0+CW-pw-7}" y="{cy0+5}" width="{pw}" height="16" rx="8" '
                     f'fill="color-mix(in srgb,{tcol} 16%,transparent)" stroke="{tcol}" stroke-width=".8"/>')
            g.append(f'<text x="{cx0+CW-pw/2-7}" y="{cy0+17}" text-anchor="middle" font-size="9.5" '
                     f'font-weight="700" fill="{tcol}">{tname}</text>')
            for j, ln in enumerate(now):
                g.append(f'<text x="{cx0+10}" y="{cy0+34+j*15}" font-size="11.5" fill="{T}">{ln}</text>')
            # 下段: GrowthNow
            lowc = OK if ty != "unk" else M
            g.append(f'<text x="{cx0+10}" y="{cy0+72}" font-size="10.5" font-weight="700" fill="{lowc}">GrowthNow</text>')
            for j, ln in enumerate(then):
                g.append(f'<text x="{cx0+10}" y="{cy0+88+j*15}" font-size="11.5" fill="{T}">{ln}</text>')

    # ── 削減の型（経営レーンの右の空き）──
    lx, ly = 668, 496 + 14
    g.append(f'<rect x="{lx}" y="{ly}" width="504" height="182" rx="10" fill="{BG2}" stroke="{BD}"/>')
    g.append(f'<text x="{lx+16}" y="{ly+24}" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'人手の型と、当たる箇所</text>')
    LEG = [("dup", "同じ内容を別のシステムへ打ち直す", "1 / 3 / 4 / 8"),
           ("chk", "システム間で数字や状況を合わせる", "2 / 5"),
           ("agg", "集めて揃えるまで見えない", "9 / 10"),
           ("mst", "同じマスタを複数箇所で持つ", "6"),
           ("unk", "現状を確認できていない", "7")]
    for i, (ty, desc, nos) in enumerate(LEG):
        tname, tcol = TYPE[ty]
        y = ly + 50 + i * 27
        g.append(f'<rect x="{lx+16}" y="{y-12}" width="104" height="18" rx="9" '
                 f'fill="color-mix(in srgb,{tcol} 16%,transparent)" stroke="{tcol}" stroke-width=".9"/>')
        g.append(f'<text x="{lx+68}" y="{y+1}" text-anchor="middle" font-size="10.5" font-weight="700" '
                 f'fill="{tcol}">{tname}</text>')
        g.append(f'<text x="{lx+132}" y="{y+1}" font-size="11.5" fill="{T}">{desc}</text>')
        g.append(f'<text x="{lx+488}" y="{y+1}" text-anchor="end" font-size="11.5" font-weight="700" '
                 f'fill="{tcol}">{nos}</text>')

    # ── 提供側で減るもの ──
    g.append(f'<rect x="12" y="718" width="{W-24}" height="42" rx="10" fill="{BG3}" '
             f'stroke="{BD}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="28" y="744" font-size="12" fill="{T}">'
             f'<tspan font-weight="700">提供側（自社）で減るもの</tspan>'
             f'　個社カスタムの保守（拡張を本体の外に置けた場合。Q-01 未決。いまの保守量は未確認）</text>')
    g.append(f'<text x="16" y="784" font-size="11" fill="{M}">'
             f'「いま」は、モジュール間の連携が未実装（D-08）であることからの想定。顧客の実業務は未確認</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="業務の流れと、工程の間の受け渡し 10 箇所。現状の人手は想定で、1 箇所は未確認。'
            f'モノとカネの流れ（受注、製造指示、出荷、請求、仕訳、月次締め）、ヒトの流れ（入社、勤怠、給与、仕訳）、'
            f'経営の流れ（締め、レポート、意思決定）の 3 本について、工程の間で人が繋いでいると想定した箇所に番号を付け、'
            f'現状の作業と GrowthNow での扱いを対比している。型は二重入力 4、突合・確認 2、集計・待ち 2、'
            f'マスタ個別保守 1、未確認 1。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# Y-01 目標 120 億への道筋（ライセンス収入のみ）
#   「6 億 × 20 倍」だと掛け算 1 つで終わり、何割が移れば届くかが見えない。
#   移行率を刻んで並べ、目標線を引く。
# ════════════════════════════════════════════════════════════
def revenue_path() -> str:
    U = "Y1"
    W, H = 920, 432
    BX, K = 352, 2.75                      # 棒の左端 / 1 億あたりの px
    ROWS = [("現状（ブループリントの記載）", "6 億", 6.0, M, ""),
            ("現状（18 万 Lic × @400 円 × 12 か月）", "8.64 億", 8.64, M, "記載と 1.44 倍ずれる（Q-15）"),
            ("@8,000 円で 30% が移行（5.4 万 Lic）", "51.8 億", 51.84, AC2, ""),
            ("@8,000 円で 50% が移行（9 万 Lic）", "86.4 億", 86.4, AC2, ""),
            ("@8,000 円で 69% が移行（12.5 万 Lic）", "120 億", 120.0, OK, "ここで目標に届く"),
            ("@8,000 円で全数が移行（18 万 Lic）", "172.8 億", 172.8, AC2, "")]
    g = [defs(U)]
    g.append(f'<text x="20" y="26" font-size="15" font-weight="700" fill="{T}">'
             f'既存 18 万ライセンスの何割が移れば、年 120 億か</text>')
    g.append(f'<text x="20" y="45" font-size="10.5" fill="{M}">'
             f'ライセンス数 × 月額 × 12 か月。ライセンス収入だけを数えている</text>')
    tx = BX + 120 * K
    y0, P = 78, 44
    g.append(f'<line x1="{tx:.0f}" y1="{y0-12}" x2="{tx:.0f}" y2="{y0+len(ROWS)*P-8}" stroke="#ef4444" '
             f'stroke-width="1.8" stroke-dasharray="5 4"/>')
    g.append(f'<text x="{tx:.0f}" y="{y0-18}" text-anchor="middle" font-size="11.5" font-weight="700" '
             f'fill="#ef4444">目標 120 億</text>')
    for i, (lab, val, v, col, note) in enumerate(ROWS):
        y = y0 + i * P
        g.append(f'<text x="20" y="{y+16}" font-size="11.5" fill="{T}" '
                 f'font-weight="{700 if col == OK else 400}">{lab}</text>')
        w = max(v * K, 3)
        g.append(f'<rect x="{BX}" y="{y}" width="{w:.1f}" height="24" rx="5" '
                 f'fill="color-mix(in srgb,{col} {55 if col != M else 40}%,transparent)" stroke="{col}" stroke-width="1.4"/>')
        g.append(f'<text x="{BX+w+8:.1f}" y="{y+17}" font-size="12.5" font-weight="700" fill="{T}">{val}</text>')
        if note:
            nx = BX + w + 8 + len(val) * 9 + 12
            g.append(f'<text x="{nx:.1f}" y="{y+17}" font-size="10.5" fill="{col if col == OK else WARN}" '
                     f'font-weight="700">{note}</text>')
    by = y0 + len(ROWS) * P + 8
    g.append(f'<rect x="20" y="{by}" width="{W-40}" height="58" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="36" y="{by+23}" font-size="10.5" fill="{T}">'
             f'含めていないもの: 新規顧客の獲得 ／ 初期移行費用 ／ 受託追加開発 ／ AX コンサルフィー</text>')
    g.append(f'<text x="36" y="{by+43}" font-size="10.5" fill="{T}">'
             f'確認できていないこと: 120 億が年額か 5 年累計か ／ 18 万 Lic が何を数えた数字か（Q-15）</text>')
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="目標 120 億への道筋。現状はブループリント記載で 6 億、'
            f'18 万ライセンス × 400 円 × 12 か月の計算では 8.64 億。月額 8,000 円で既存 18 万ライセンスの 30% が移行すると 51.8 億、'
            f'50% で 86.4 億、69%（12.5 万ライセンス）で 120 億、全数で 172.8 億。ライセンス収入のみで、新規獲得や初期移行費用は含まない。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# E-01 システム全体構成（AWS サービスレベル・仮案）
#   A-01 は「何をどこに置くか」まで。こちらは使うサービスと、
#   データがどの口から入りどこへ流れるかを番号つきの線で示す。
#   線を増やすと読めなくなるので、主経路 13 本に絞り、残りは本文の表に回す。
# ════════════════════════════════════════════════════════════
def system_landscape() -> str:
    U = "E1"
    W, H = 1412, 884
    INFO = "var(--info)"
    R = {1: 142, 2: 210, 3: 278, 4: 346, 5: 414}     # 行の中心
    W1, W2 = 666, 722                                  # ワーカーの行
    NH = 46
    PLACE = {"pub": WARN, "pri": AC, "iso": NG, "out": M}
    STY = {"api": (AC, "", 2.0), "evt": (AC2, "6 4", 2.0), "file": (WARN, "", 2.8),
           "ana": (INFO, "2 4", 2.2), "sql": (M, "", 1.5)}
    g = ["<defs>"]
    for k, (col, _, _) in STY.items():
        g.append(f'<marker id="m{k}{U}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" '
                 f'markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{col}"/></marker>')
    g.append(f'<filter id="sh{U}" x="-25%" y="-25%" width="150%" height="160%">'
             f'<feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>')
    g.append("</defs>")

    def zone(x, y, w, h, title, sub=""):
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="{x+12}" y="{y+19}" font-size="11.5" font-weight="700" fill="{AC2}">{title}'
                 f'<tspan font-weight="400" fill="{M}" font-size="10">　{sub}</tspan></text>')

    TOFF = {"app": 7, "store": 9, "db": 15}

    def node(kind, x, cy, w, title, sub, col=AC, place=None, dash="", h=NH, fs=11.5):
        y = cy - h / 2
        g.append(SHAPES[kind](x, y, w, h, col, BG2, f' stroke-dasharray="{dash}"' if dash else ""))
        o = TOFF.get(kind, 0)
        # 2026-12-17 オーナー指示: AWS・製品のアイコンを付ける（題名から判定。当たらない箱は付けない）
        ic = guess(re.sub(r"<[^>]+>", "", title), sub) if w >= 120 else None
        tx = x + w / 2 + (10 if ic else 0)
        if ic:
            g.append(icon(ic, x + 9, cy - 9 + o * 0.5, 18))
        g.append(f'<text x="{tx}" y="{cy-2+o if sub else cy+4+o}" text-anchor="middle" font-size="{fs}" '
                 f'font-weight="700" fill="{T}">{title}</text>')
        if sub:
            g.append(f'<text x="{tx}" y="{cy+11+o}" text-anchor="middle" font-size="9.5" fill="{M}">{sub}</text>')
        if place:
            pc = PLACE[place]
            g.append(f'<circle cx="{x+w-5}" cy="{y+3}" r="5" fill="{pc if place != "out" else BG2}" '
                     f'stroke="{pc}" stroke-width="1.6"/>')

    def flow(kind, pts, no=None, bpos=None, both=False):
        col, dash, sw = STY[kind]
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        ms = f' marker-start="url(#m{kind}{U})"' if both else ""
        g.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"{da} '
                 f'marker-end="url(#m{kind}{U})"{ms}/>')
        if no is not None:
            bx, by = bpos or ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
            g.append(f'<circle cx="{bx}" cy="{by}" r="10" fill="{col}" stroke="{BG3}" stroke-width="2"/>')
            g.append(f'<text x="{bx}" y="{by+3.8}" text-anchor="middle" font-size="10.5" font-weight="700" '
                     f'fill="#fff">{no}</text>')

    g.append(f'<text x="16" y="26" font-size="15" font-weight="700" fill="{T}">'
             f'システム全体構成（AWS サービスレベル・仮案）</text>')
    g.append(f'<text x="16" y="46" font-size="11" fill="{M}">'
             f'番号は本文 §2 の「データの流れ」と対応する。破線の箱は未確認・未着手・未決</text>')

    # ── AWS の外枠 ──
    g.append(f'<rect x="222" y="60" width="1184" height="762" rx="16" fill="none" stroke="{BD}" '
             f'stroke-width="1.6" stroke-dasharray="8 6"/>')
    g.append(f'<text x="236" y="80" font-size="11.5" font-weight="700" fill="{M}">'
             f'AWS（東京リージョンを想定・単一リージョン）— 本番（D-12）。PoC 段階の Vercel はこの図の外</text>')

    # ── 利用者・外部 ──
    zone(12, 88, 184, 666, "利用者・外部")
    for cy, title, sub, icn in ((R[1], "利用者", "ブラウザ", ic_person), (R[2], "顧客の ID 基盤", "SAML / OIDC", ic_shield)):
        g.append(f'<rect x="20" y="{cy-23}" width="168" height="46" rx="10" fill="{BG2}" stroke="{BD}" '
                 f'stroke-width="1.4"/>')
        g.append(iconbadge(44, cy, 14, M, icn))
        g.append(f'<text x="66" y="{cy-2}" font-size="11.5" font-weight="700" fill="{T}">{title}</text>')
        g.append(f'<text x="66" y="{cy+12}" font-size="9.5" fill="{M}">{sub}</text>')
    for py, ph, title, items in (
            (250, 196, "API でつなぐ相手", ["決済代行", "電子インボイス（Peppol）", "行政の電子申請（将来）", "銀行 API（将来）"]),
            (560, 188, "ファイルでつなぐ相手", ["顧客の現行システム（移行）", "銀行（振込・入金明細）", "行政（e-Tax・eLTAX・e-Gov）",
                                       "会計事務所（仕訳）", "取引先（EDI）"])):
        g.append(f'<rect x="20" y="{py}" width="168" height="{ph}" rx="10" fill="{BG2}" stroke="{BD}" stroke-width="1.4"/>')
        g.append(f'<text x="30" y="{py+20}" font-size="10.5" font-weight="700" fill="{T}">{title}</text>')
        for i, it in enumerate(items):
            g.append(f'<circle cx="33" cy="{py+40+i*22}" r="2.2" fill="{M}"/>')
            g.append(f'<text x="41" y="{py+44+i*22}" font-size="10" fill="{T}">{it}</text>')

    # ── 入口（VPC の外）──
    zone(228, 88, 188, 666, "入口", "VPC の外")
    node("api", 240, R[1], 164, "CloudFront + AWS WAF", "画面の配信・防御", AC, "out")
    node("proc", 240, R[2], 164, "Amazon Cognito", "利用者認証・企業 SSO", AC, "out")
    node("api", 240, 606, 164, "AWS Transfer Family", "SFTP の受け口", WARN, "out")
    node("store", 240, W1, 164, "S3 取込バケット", "", WARN, "out")
    node("store", 240, W2, 164, "S3 出力バケット", "", WARN, "out")
    g.append(f'<text x="322" y="{R[3]+6}" text-anchor="middle" font-size="9.5" fill="{M}">画面の静的ファイルは</text>')
    g.append(f'<text x="322" y="{R[3]+20}" text-anchor="middle" font-size="9.5" fill="{M}">S3 から CloudFront で配信</text>')

    # ── 業務アプリ ──
    zone(440, 88, 390, 358, "業務アプリ", "ECS on Fargate・コンテナの土台は Ubuntu（仮）")
    node("proc", 450, R[1], 106, "ALB", "負荷分散", AC, "pub")
    node("proc", 450, R[4], 106, "NAT Gateway", "外向きの通信", AC, "pub", fs=11)
    node("api", 572, R[1], 246, "API ゲートウェイ（自作の薄い層）", "認証の検証・テナント確定・監査・計測", AC, "pri", fs=11)
    APPS = [(572, R[2], "販売管理", "Python・ベータ版", AC2, ""), (700, R[2], "生産管理", "PoC・Java と仮置き", AC2, ""),
            (572, R[3], "HCM", "ほぼ完成・言語未確認", AC2, ""), (700, R[3], "会計・勤怠ほか", "経費・明細も。群は Q-39", M, "5 4"),
            (572, R[4], "店舗管理・購買", "有無が未確認 Q-31", M, "5 4"), (700, R[4], "拡張・AI", "顧客改修・Claude", AC, "")]
    for x, cy, t_, s_, col, dash in APPS:
        node("app", x, cy, 118, t_, s_, col, "pri", dash)
    y5 = R[5] - 23
    g.append(f'<rect x="700" y="{y5}" width="118" height="46" rx="10" fill="{BG2}" stroke="{AC}" stroke-width="1.8"/>')
    g.append(f'<circle cx="813" cy="{y5+3}" r="5" fill="{BG2}" stroke="{M}" stroke-width="1.6"/>')
    g.append(f'<text x="759" y="{R[5]-3}" text-anchor="middle" font-size="9.8" font-weight="700" fill="{T}">AWS Lambda（拡張実行）</text>')
    g.append(f'<text x="759" y="{R[5]+12}" text-anchor="middle" font-size="9.8" font-weight="700" fill="{T}">Claude（経路は未決）</text>')

    # ── 統合 ──
    zone(846, 88, 214, 358, "サービス HUB", "SoE・方式 N21")
    node("app", 862, R[2], 186, "ハブサービス（MDM）", "実行はここ・データはデータ HUB", AC, "pri", fs=11)
    node("api", 862, R[3], 186, "仕訳ゲートウェイ", "仕訳の唯一の経路", AC, "pri")
    node("queue", 862, R[4], 186, "EventBridge → SQS", "イベントバス・購読ごとのキュー", AC2, "out")
    node("proc", 862, R[5], 186, "Outbox リレー", "未送信イベントを取り出して送る", AC2, "pri")

    # ── データ ──
    zone(440, 454, 620, 152, "データ", "隔離サブネット。hub スキーマ = データ HUB（SoR）、他は各アプリ（N27）")
    g.append(sh_db(572, 482, 476, 116, AC, BG2))
    g.append(f'<circle cx="1043" cy="493" r="5" fill="{NG}" stroke="{NG}" stroke-width="1.6"/>')
    g.append(f'<text x="810" y="524" text-anchor="middle" font-size="13" font-weight="700" fill="{T}">'
             f'Amazon Aurora PostgreSQL</text>')
    g.append(f'<text x="810" y="541" text-anchor="middle" font-size="10" fill="{M}">'
             f'書き込み 1 + 読み取り 1（複数 AZ）／行レベルセキュリティでテナントを分離</text>')
    for i, sc in enumerate(["hub", "sales", "production", "hcm", "accounting", "integration", "ext"]):
        x = 583 + i * 65
        g.append(f'<rect x="{x}" y="552" width="60" height="22" rx="6" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="{x+30}" y="567" text-anchor="middle" font-size="9.5" fill="{T}">{sc}</text>')
    g.append(f'<text x="506" y="561" text-anchor="middle" font-size="9.5" fill="{M}">スキーマ</text>')
    g.append(f'<text x="506" y="575" text-anchor="middle" font-size="9.5" fill="{M}">（7 つ・仮）</text>')

    # ── ワーカー ──
    zone(440, 614, 620, 140, "ワーカー", "ECS on Fargate")
    node("proc", 572, W1, 180, "取込ワーカー", "件数・合計を照合して登録", WARN, "pri")
    node("proc", 868, W1, 180, "ジョブワーカー", "締め・集計などの非同期処理", AC, "pri")
    node("proc", 700, W2, 210, "出力・外部連携ワーカー", "ファイル生成・外部 API 呼び出し", WARN, "pri")

    # ── 保存・横断・分析 ──
    zone(1076, 88, 324, 666, "保存・横断・分析")
    node("store", 1092, R[1], 296, "S3 証憑・帳票バケット（Object Lock）", "", AC, "out", fs=11)
    g.append(f'<rect x="1088" y="176" width="300" height="270" rx="10" fill="{BG2}" stroke="{BD}"/>')
    g.append(f'<text x="1100" y="196" font-size="10.5" font-weight="700" fill="{T}">横断（全体にかかる）</text>')
    CROSS = [("AWS CloudTrail", "操作の記録"), ("Amazon CloudWatch", "監視・ログ"), ("AWS KMS", "暗号鍵"),
             ("Secrets Manager", "接続情報"), ("AWS Backup", "復元は全テナント単位"), ("Amazon GuardDuty", "脅威の検知"),
             ("EventBridge Scheduler", "定期ジョブの起動"), ("Amazon SES", "メール送信")]
    for i, (t_, s_) in enumerate(CROSS):
        x, y = 1098 + (i % 2) * 144, 206 + (i // 2) * 58
        g.append(f'<rect x="{x}" y="{y}" width="136" height="46" rx="8" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="{x+68}" y="{y+20}" text-anchor="middle" font-size="10.5" font-weight="700" fill="{T}">{t_}</text>')
        g.append(f'<text x="{x+68}" y="{y+35}" text-anchor="middle" font-size="9.5" fill="{M}">{s_}</text>')
    g.append(f'<rect x="1088" y="462" width="300" height="284" rx="10" fill="none" stroke="{INFO}" '
             f'stroke-width="1.6" stroke-dasharray="6 5"/>')
    g.append(f'<text x="1100" y="482" font-size="10.5" font-weight="700" fill="{INFO}">分析基盤（Q-32 未決）</text>')
    node("store", 1100, 520, 276, "S3 データレイク（Iceberg）＋ AWS Glue", "", INFO, "out", "5 4", fs=10.5)
    node("db", 1100, 610, 276, "Amazon Redshift Serverless", "集計済みのデータ", INFO, "pri", "5 4", h=68)
    flow("ana", [(1238, 545), (1238, 573)])
    g.append(f'<text x="1238" y="676" text-anchor="middle" font-size="10" fill="{T}">組み込み分析の画面は</text>')
    g.append(f'<text x="1238" y="692" text-anchor="middle" font-size="10" fill="{T}">API ゲートウェイ経由でここを照会する</text>')
    g.append(f'<text x="1238" y="718" text-anchor="middle" font-size="9.5" fill="{M}">BI ツールを別に持たない前提</text>')

    # ── 流れ ──
    flow("api", [(190, R[1]), (238, R[1])], 1, (214, R[1]))
    flow("api", [(190, R[2]), (238, R[2])], 2, (214, R[2]), both=True)
    flow("api", [(406, R[1]), (448, R[1])], 3, (427, R[1]))
    flow("api", [(558, R[1]), (570, R[1])])
    flow("api", [(695, R[1]+25), (695, R[2]-27)])
    flow("api", [(820, R[2]), (860, R[2])], 4, (840, R[2]), both=True)
    flow("sql", [(631, R[4]+25), (631, 480)], 5, (631, 436))
    flow("evt", [(955, 480), (955, R[5]+25)], 6, (955, 460))
    flow("evt", [(955, R[5]-25), (955, R[4]+25)])
    flow("evt", [(955, R[4]-33), (955, R[3]+25)])
    flow("api", [(860, R[3]), (820, R[3])], 7, (840, R[3]))
    flow("api", [(759, R[4]+25), (759, R[5]-25)])
    flow("file", [(190, 606), (238, 606)], 8, (214, 606))
    flow("file", [(322, 631), (322, 641)])
    flow("file", [(406, W1), (570, W1)], 9, (492, W1))
    flow("file", [(662, W1-25), (662, 600)])
    flow("sql", [(958, W1-25), (958, 600)], both=True)
    flow("file", [(810, 600), (810, W2-25)])
    flow("file", [(698, W2), (406, W2)], 10, (556, W2))
    flow("file", [(238, W2), (190, W2)])
    flow("api", [(448, R[4]), (190, R[4])], 11, (214, R[4]), both=True)
    flow("api", [(820, R[1]), (1090, R[1])], 12, (955, R[1]))
    flow("ana", [(1050, 520), (1098, 520)], 13, (1070, 520))

    # ── 開発・リリース ──
    g.append(f'<rect x="12" y="770" width="{W-24}" height="44" rx="10" fill="{BG3}" stroke="{BD}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="28" y="797" font-size="11.5" font-weight="700" fill="{AC2}">開発・リリース</text>')
    DEV = ["Docker（開発環境・Ubuntu）", "GitHub（原本）", "GitHub Actions（OIDC で AWS に入る）",
           "Amazon ECR（コンテナイメージ）", "ECS on Fargate へ配置"]
    DX = [128, 318, 464, 732, 960]
    DW = [176, 130, 252, 212, 168]
    for i, (lab, x, w) in enumerate(zip(DEV, DX, DW)):
        g.append(f'<rect x="{x}" y="779" width="{w}" height="26" rx="8" fill="{BG2}" stroke="{BD}"/>')
        g.append(f'<text x="{x+w/2}" y="796" text-anchor="middle" font-size="10.5" fill="{T}">{lab}</text>')
        if i:
            g.append(f'<path d="M{DX[i-1]+DW[i-1]+4},792 L{x-4},792" stroke="{M}" stroke-width="1.5" '
                     f'marker-end="url(#msql{U})"/>')
    g.append(f'<text x="1146" y="796" font-size="10.5" fill="{M}">構成のコード化（IaC）は未決</text>')

    # ── 凡例 ──
    LG = [("api", "同期 API（HTTPS）"), ("evt", "非同期イベント"), ("file", "ファイル"), ("ana", "分析への抽出"), ("sql", "SQL")]
    x = 16
    for k, lab in LG:
        col, dash, sw = STY[k]
        da = f' stroke-dasharray="{dash}"' if dash else ""
        g.append(f'<path d="M{x},848 L{x+34},848" stroke="{col}" stroke-width="{sw}"{da}/>')
        g.append(f'<text x="{x+42}" y="852" font-size="10.5" fill="{T}">{lab}</text>')
        x += 54 + len(lab) * 10.5
    x += 20
    g.append(f'<text x="{x}" y="852" font-size="10.5" font-weight="700" fill="{M}">右上の点 = 置き場所</text>')
    x += 132
    for k, lab in (("pub", "公開サブネット"), ("pri", "プライベートサブネット"), ("iso", "隔離サブネット"), ("out", "VPC の外")):
        pc = PLACE[k]
        g.append(f'<circle cx="{x}" cy="848" r="5" fill="{pc if k != "out" else BG2}" stroke="{pc}" stroke-width="1.6"/>')
        g.append(f'<text x="{x+10}" y="852" font-size="10.5" fill="{T}">{lab}</text>')
        x += 26 + len(lab) * 10.5
    body = "\n  ".join(g)
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="GrowthNow のシステム全体構成（AWS サービスレベルの仮案）。'
            f'左に利用者と外部システム、入口に CloudFront と WAF、Cognito、Transfer Family、S3 の取込・出力バケット。'
            f'業務アプリは ECS on Fargate（コンテナの土台は Ubuntu と仮置き）で動き、ALB と自作の API ゲートウェイを通る。生産管理は Java と仮置き、製品の中の AI は Claude（D-11、経路は未決）。'
            f'サービス HUB（SoE、方式は N21）にハブサービス（実行のみ。データはデータ HUB）、仕訳ゲートウェイ、EventBridge と SQS、Outbox リレー。'
            f'データは Aurora PostgreSQL に 7 つのスキーマで置き、行レベルセキュリティでテナントを分離する。そのうち hub スキーマがデータ HUB（SoR）で、両方で持つデータの正本（D-13）とアプリの業務ロジックの結果（D-14・D-15）を持つ。取引の正本は各アプリのスキーマ。置き場所は N27 で未決。'
            f'ファイルは取込ワーカーと出力・外部連携ワーカーが扱う。右に証憑用の S3 Object Lock、横断サービス、未決の分析基盤。'
            f'データの流れを 13 本の番号つきの線で示している。下段の開発・リリースは Docker（開発環境）→ GitHub → GitHub Actions → ECR → ECS。AWS は本番で、PoC 段階の Vercel は図の外（D-12）。" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;display:block;margin:4px auto;'
            f'font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ════════════════════════════════════════════════════════════
# 入門 30 / 31（生産管理）の図
# ════════════════════════════════════════════════════════════
def _svg(W, H, label, body):
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W*0.82)}px);max-width:{W}px;'
            f'display:block;margin:4px auto;font-family:system-ui,sans-serif">\n  {body}\n</svg>')


# ── B-04 生産管理の業務の流れ（部門別） ──
def seisan_flow() -> str:
    U = "B4"
    W, H = 1150, 584
    LX, TOP, LH = 116, 52, 78
    LANES = ["営業", "生産管理", "購買", "製造", "品質・倉庫", "経理"]
    PITCH = (W - LX - 20) / 8
    BW, BH = 104, 44
    # (番号, 列, レーン, 見出し, 補足, 生産管理の範囲か)
    ST = {
        "1":  ("1", 0, 0, "需要を掴む", "受注・内示・予測", False),
        "2":  ("2", 1, 1, "生産計画", "いつ・いくつ作るか", True),
        "3":  ("3", 2, 1, "所要量計算", "何がいくつ足りないか", True),
        "4a": ("4", 3, 2, "購買・外注の手配", "買う・外に出す", False),
        "4b": ("4", 3, 1, "製造指示", "社内で作る", True),
        "5":  ("5", 4, 3, "製造と記録", "着手・完了・不良を記録", True),
        "6":  ("6", 5, 4, "検査・入庫", "合否と保管", True),
        "7":  ("7", 6, 0, "出荷", "ここから販売管理", False),
        "8":  ("8", 7, 5, "原価計算", "会計の仕訳へ", False),
    }

    def cx(c): return LX + PITCH * (c + 0.5)
    def cy(l): return TOP + LH * l + LH / 2
    def L(k): return cx(ST[k][1]) - BW / 2
    def R(k): return cx(ST[k][1]) + BW / 2
    def Y(k): return cy(ST[k][2])

    g = [defs(U)]
    g.append(f'<text x="24" y="26" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'生産管理の業務の流れ（誰が、どの順に）</text>')
    # 凡例
    g.append(f'<rect x="{W-372}" y="13" width="16" height="16" rx="4" fill="{BG2}" stroke="{AC}" stroke-width="2"/>')
    g.append(f'<text x="{W-350}" y="26" font-size="10.5" fill="{M}">生産管理の仕事</text>')
    g.append(f'<rect x="{W-252}" y="13" width="16" height="16" rx="4" fill="{BG2}" stroke="{AC2}" '
             f'stroke-width="2" stroke-dasharray="4 3"/>')
    g.append(f'<text x="{W-230}" y="26" font-size="10.5" fill="{M}">隣の業務（販売・購買・会計）</text>')
    # レーン
    for i, name in enumerate(LANES):
        y = TOP + LH * i
        g.append(f'<rect x="20" y="{y}" width="{W-40}" height="{LH}" fill="{BG3 if i % 2 == 0 else BG2}" '
                 f'stroke="{B}" stroke-width="1"/>')
        g.append(f'<text x="{20 + (LX-20)/2}" y="{y + LH/2 + 4}" text-anchor="middle" font-size="12" '
                 f'font-weight="700" fill="{T}">{name}</text>')
    g.append(f'<line x1="{LX}" y1="{TOP}" x2="{LX}" y2="{TOP + LH*len(LANES)}" stroke="{BD}" stroke-width="1.2"/>')

    def elbow(k1, k2, mid=None):
        x1, y1, x2, y2 = R(k1), Y(k1), L(k2), Y(k2)
        mx = mid if mid is not None else (x1 + x2) / 2
        return (f'<path d="M{x1:.1f},{y1:.1f} H{mx:.1f} V{y2:.1f} H{x2-2:.1f}" fill="none" stroke="{M}" '
                f'stroke-width="1.6" marker-end="url(#ar{U})"/>')
    for a, b in [("1", "2"), ("2", "3"), ("3", "4b"), ("3", "4a"), ("4b", "5"), ("4a", "5"),
                 ("5", "6"), ("6", "7")]:
        g.append(elbow(a, b))
    # 5 → 8（実績が原価計算へ）
    x5, yb5 = cx(4), Y("5") + BH / 2
    g.append(f'<path d="M{x5:.1f},{yb5:.1f} V{Y("8"):.1f} H{L("8")-2:.1f}" fill="none" stroke="{M}" '
             f'stroke-width="1.6" marker-end="url(#ar{U})"/>')
    g.append(f'<text x="{x5 + 12:.1f}" y="{Y("8") - 7:.1f}" font-size="10" fill="{M}">'
             f'実績（材料・時間・完成数）</text>')
    # 5 → 2（ずれを計画へ戻す）
    yf = TOP + LH * 1 + 4
    x2c = cx(1)
    g.append(f'<path d="M{x5:.1f},{Y("5") - BH/2:.1f} V{yf:.1f} H{x2c:.1f} V{Y("2") - BH/2 - 2:.1f}" '
             f'fill="none" stroke="{WARN}" stroke-width="1.8" stroke-dasharray="6 4" '
             f'marker-end="url(#arW{U})"/>')
    g.append(f'<text x="{cx(3):.1f}" y="{TOP + LH - 8:.1f}" text-anchor="middle" font-size="10.5" '
             f'font-weight="700" fill="{WARN}">ずれを見つけて計画へ戻す（生産統制）</text>')
    # 箱
    for k, (no, c, l, title, sub, own) in ST.items():
        x, y = L(k), Y(k) - BH / 2
        col = AC if own else AC2
        dash = "" if own else ' stroke-dasharray="5 3"'
        g.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{BW}" height="{BH}" rx="9" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="2"{dash} filter="url(#sh{U})"/>')
        g.append(f'<text x="{x + BW/2:.1f}" y="{y + 19:.1f}" text-anchor="middle" font-size="12" '
                 f'font-weight="700" fill="{T}">{title}</text>')
        g.append(f'<text x="{x + BW/2:.1f}" y="{y + 34:.1f}" text-anchor="middle" font-size="9" '
                 f'fill="{M}">{sub}</text>')
        g.append(f'<circle cx="{x:.1f}" cy="{y - 3:.1f}" r="9.5" fill="{col}"/>')
        g.append(f'<text x="{x:.1f}" y="{y + 1:.1f}" text-anchor="middle" font-size="10.5" '
                 f'font-weight="700" fill="#fff">{no}</text>')
    # 注記
    ny = TOP + LH * len(LANES) + 14
    g.append(f'<rect x="20" y="{ny}" width="{W-40}" height="34" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="36" y="{ny + 21}" font-size="11" fill="{T}">'
             f'一直線には進まない。<tspan font-weight="700">5 の途中で必ずずれる</tspan>'
             f'（機械が止まる・材料が遅れる・不良が出る・急ぎの注文が入る）。'
             f'ずれを見つけて 2・3 をやり直すのが生産管理の日常</text>')
    return _svg(W, H, "生産管理の業務の流れ。営業が需要を掴み、生産管理が生産計画と所要量計算を行い、"
                "購買と外注の手配と製造指示に分かれ、製造が作って実績を記録し、品質と倉庫が検査して入庫し、"
                "営業が出荷する。製造の実績は経理の原価計算へ流れる。製造の途中でずれが出るたびに、"
                "生産管理が計画をやり直す。", "\n  ".join(g))


# ── B-05 生産形態と、注文を受けてから作り始める位置 ──
def seisan_types() -> str:
    U = "B5"
    W, H = 940, 372
    SX, SW = 214, 100
    STAGES = ["設計", "材料の調達", "部品の加工", "組立", "出荷"]
    # (名前, 英語, 注文より前に済ませる工程数, 先に持っておくもの)
    ROWS = [("見込生産", "MTS", 4, "製品の在庫"),
            ("受注生産", "MTO", 2, "材料の在庫"),
            ("受注仕様組立", "CTO", 3, "部品・ユニットの在庫"),
            ("個別受注設計", "ETO", 0, "持たない")]
    RY, RH = 84, 58
    g = [defs(U)]
    g.append(f'<text x="24" y="26" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'生産形態の違いは「注文を受けてから、どこから作り始めるか」</text>')
    for i, s in enumerate(STAGES):
        g.append(f'<text x="{SX + SW*i + SW/2}" y="66" text-anchor="middle" font-size="11.5" '
                 f'font-weight="700" fill="{T}">{s}</text>')
    g.append(f'<text x="{SX + SW*5 + 18}" y="66" font-size="11" font-weight="700" fill="{T}">'
             f'先に持っておくもの</text>')
    for r, (name, en, pre, stock) in enumerate(ROWS):
        y = RY + RH * r
        g.append(f'<text x="24" y="{y + 22}" font-size="13" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="24" y="{y + 38}" font-size="10" fill="{M}">{en}</text>')
        for i in range(5):
            x = SX + SW * i
            before = i < pre
            fill = BG3 if before else f"color-mix(in srgb,{AC} 22%,{BG2})"
            stroke = BD if before else AC
            g.append(f'<rect x="{x + 3}" y="{y + 6}" width="{SW - 6}" height="34" rx="7" fill="{fill}" '
                     f'stroke="{stroke}" stroke-width="{1.2 if before else 1.8}"/>')
            g.append(f'<text x="{x + SW/2}" y="{y + 27}" text-anchor="middle" font-size="10" '
                     f'font-weight="{400 if before else 700}" fill="{M if before else T}">'
                     f'{"見込みで先に" if before else "注文を受けてから"}</text>')
        # 注文の位置
        ox = SX + SW * pre
        g.append(f'<line x1="{ox}" y1="{y - 1}" x2="{ox}" y2="{y + 46}" stroke="{WARN}" stroke-width="2.4"/>')
        g.append(f'<path d="M{ox - 6},{y - 7} L{ox + 6},{y - 7} L{ox},{y + 2} Z" fill="{WARN}"/>')
        tx = ox + 9 if pre == 0 else ox - 9
        anc = "start" if pre == 0 else "end"
        g.append(f'<text x="{tx}" y="{y - 1}" text-anchor="{anc}" font-size="9.5" font-weight="700" '
                 f'fill="{WARN}">注文</text>')
        g.append(f'<text x="{SX + SW*5 + 18}" y="{y + 27}" font-size="11" fill="{T}">{stock}</text>')
    ny = RY + RH * 4 + 10
    g.append(f'<rect x="20" y="{ny}" width="{W-40}" height="34" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="36" y="{ny + 21}" font-size="11" fill="{T}">'
             f'注文の位置が右にあるほど、<tspan font-weight="700">顧客が待つ時間は短いが、'
             f'売れ残る危険が大きい</tspan>。左にあるほどその逆。1 つの会社に複数の形態が混ざることも多い</text>')
    return _svg(W, H, "生産形態の比較。設計、材料の調達、部品の加工、組立、出荷の 5 段階のうち、"
                "見込生産は組立までを注文の前に済ませて製品を在庫する。受注生産は材料の調達までを先に済ませる。"
                "受注仕様組立は部品の加工までを先に済ませる。個別受注設計は注文を受けてから設計を始める。",
                "\n  ".join(g))


# ── B-06 生産管理システムの機能の全体図 ──
def seisan_functions() -> str:
    U = "B6"
    W, H = 1060, 508
    BX, BWID = 150, 664          # 帯の左端・幅
    BAND_H, GAP, TOP = 84, 22, 48
    FW, FH = 120, 50
    # (段, 補足, [(番号, 名前, 中核か)])
    BANDS = [
        ("定義する", "何を、どう作るか",
         [(1, "品目", False), (2, "部品表（BOM）", True), (3, "工順", False), (4, "設備・カレンダー", False)]),
        ("計画する", "いつ・何を・いくつ",
         [(5, "需要と生産計画", False), (6, "所要量計算（MRP）", True), (7, "負荷・日程計画", False)]),
        ("指示して記録する", "確定と、起きた事実",
         [(8, "製造指図", True), (9, "購買・外注の手配", False), (10, "実績の収集", True),
          (11, "在庫・現品", False), (12, "品質検査", False)]),
        ("評価する", "いくら・予定との差",
         [(13, "原価", True), (14, "進捗・予実の表示", False)]),
    ]
    NEIGH = [
        [("共有する層", "品目の番号・名称")],
        [("販売管理", "受注・内示")],
        [("仕入先・外注先", "注文・納入"), ("現場の端末・MES", "作業の実績"), ("共有する層", "在庫")],
        [("会計", "原価の仕訳")],
    ]
    g = [defs(U)]
    g.append(f'<text x="24" y="26" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'生産管理システムの機能（4 段・14 機能）</text>')
    g.append(f'<rect x="{BX + BWID - 150}" y="13" width="16" height="16" rx="4" fill="{BG2}" '
             f'stroke="{AC}" stroke-width="2.6"/>')
    g.append(f'<text x="{BX + BWID - 128}" y="26" font-size="10.5" fill="{M}">太枠 ＝ 中核の 5 機能</text>')
    g.append(f'<text x="{BX + BWID + 26}" y="26" font-size="11" font-weight="700" fill="{T}">'
             f'つながる相手</text>')
    for b, (title, cap, funcs) in enumerate(BANDS):
        y = TOP + (BAND_H + GAP) * b
        g.append(f'<rect x="20" y="{y}" width="{BX + BWID - 20}" height="{BAND_H}" rx="12" '
                 f'fill="{BG3}" stroke="{B}"/>')
        g.append(f'<text x="34" y="{y + 36}" font-size="13" font-weight="700" fill="{T}">{title}</text>')
        g.append(f'<text x="34" y="{y + 54}" font-size="9.5" fill="{M}">{cap}</text>')
        n = len(funcs)
        gap = (BWID - 14 - n * FW) / (n + 1)
        for i, (no, name, core) in enumerate(funcs):
            x = BX + gap * (i + 1) + FW * i
            fy = y + (BAND_H - FH) / 2
            g.append(f'<rect x="{x:.1f}" y="{fy:.1f}" width="{FW}" height="{FH}" rx="9" fill="{BG2}" '
                     f'stroke="{AC if core else BD}" stroke-width="{2.6 if core else 1.4}" '
                     f'filter="url(#sh{U})"/>')
            g.append(f'<text x="{x + 11:.1f}" y="{fy + 18:.1f}" font-size="10" font-weight="700" '
                     f'fill="{AC if core else M}">{no}</text>')
            g.append(f'<text x="{x + FW/2:.1f}" y="{fy + 36:.1f}" text-anchor="middle" font-size="11.5" '
                     f'font-weight="700" fill="{T}">{name}</text>')
        # 隣の相手
        ns = NEIGH[b]
        nh = 24 if len(ns) > 1 else 40
        tot = len(ns) * nh + (len(ns) - 1) * 4
        ny0 = y + (BAND_H - tot) / 2
        for j, (who, what) in enumerate(ns):
            ny = ny0 + j * (nh + 4)
            nx = BX + BWID + 26
            g.append(f'<line x1="{BX + BWID}" y1="{ny + nh/2:.1f}" x2="{nx - 2}" y2="{ny + nh/2:.1f}" '
                     f'stroke="{AC2}" stroke-width="1.5" stroke-dasharray="4 3"/>')
            g.append(f'<rect x="{nx}" y="{ny:.1f}" width="{W - nx - 20}" height="{nh}" rx="8" fill="{BG2}" '
                     f'stroke="{AC2}" stroke-width="1.5" stroke-dasharray="5 3"/>')
            if nh > 30:
                g.append(f'<text x="{nx + 12}" y="{ny + 17:.1f}" font-size="11.5" font-weight="700" '
                         f'fill="{T}">{who}</text>')
                g.append(f'<text x="{nx + 12}" y="{ny + 32:.1f}" font-size="9.5" fill="{M}">{what}</text>')
            else:
                g.append(f'<text x="{nx + 12}" y="{ny + 16:.1f}" font-size="10.5" fill="{T}">'
                         f'<tspan font-weight="700">{who}</tspan>'
                         f'<tspan fill="{M}" font-size="9.5">　{what}</tspan></text>')
    # 段の間の矢印（帯の四角に隠れないよう、全段を描いたあとに重ねる）
    for b in range(len(BANDS) - 1):
        ya = TOP + (BAND_H + GAP) * b + BAND_H
        g.append(f'<line x1="84" y1="{ya + 2}" x2="84" y2="{ya + GAP - 3}" stroke="{M}" '
                 f'stroke-width="2" marker-end="url(#ar{U})"/>')
    # 実績 → 計画 への戻り
    y2 = TOP + (BAND_H + GAP) * 2
    y1 = TOP + (BAND_H + GAP) * 1
    rx = BX + BWID - 8
    g.append(f'<path d="M{rx},{y2 + 14} V{y1 + BAND_H - 14}" fill="none" stroke="{WARN}" stroke-width="1.8" '
             f'stroke-dasharray="6 4" marker-end="url(#arW{U})"/>')
    ny = TOP + (BAND_H + GAP) * 4 + 4
    g.append(f'<rect x="20" y="{ny}" width="{W-40}" height="34" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="36" y="{ny + 21}" font-size="11" fill="{T}">'
             f'橙の破線 ＝ <tspan font-weight="700">記録した実績と在庫が、次の計画の入力になる</tspan>。'
             f'記録が合っていなければ、計画の計算は間違った答えを出す</text>')
    return _svg(W, H, "生産管理システムの機能の全体図。定義する段に品目、部品表、工順、設備とカレンダー。"
                "計画する段に需要と生産計画、所要量計算、負荷と日程計画。指示して記録する段に製造指図、"
                "購買と外注の手配、実績の収集、在庫と現品、品質検査。評価する段に原価と進捗・予実の表示。"
                "中核は部品表、所要量計算、製造指図、実績の収集、原価の 5 つ。販売管理、仕入先と外注先、"
                "現場の端末、共有する層、会計とつながる。", "\n  ".join(g))


# ── B-07 所要量計算: 納期からさかのぼる ──
def mrp_backward() -> str:
    U = "B7"
    W, H = 940, 318
    TX, WK = 312, 112            # 週の左端・1 週の幅
    ROWS = [("A", "製品 A", "100 個を出荷", 82),
            ("B", "部品 B　× 2", "手持 50", 144),
            ("C", "部品 C　× 1", "手持 20・発注残 30", 206)]
    g = [defs(U)]
    g.append(f'<text x="24" y="26" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'所要量計算は、出荷日からさかのぼって着手日・発注日を決める</text>')
    # 週の目盛
    for i in range(5):
        x = TX + WK * i
        g.append(f'<rect x="{x}" y="44" width="{WK}" height="218" fill="{BG3 if i % 2 == 0 else BG2}" '
                 f'stroke="{B}"/>')
        g.append(f'<text x="{x + WK/2}" y="62" text-anchor="middle" font-size="11" font-weight="700" '
                 f'fill="{T}">第 {i+1} 週</text>')
    # 部品表（左）
    g.append(f'<path d="M44,{ROWS[0][3] + 34} V{ROWS[2][3] + 17} H64 M44,{ROWS[1][3] + 17} H64" fill="none" '
             f'stroke="{M}" stroke-width="1.5"/>')
    for k, name, sub, y in ROWS:
        x = 28 if k == "A" else 64
        w = 250 if k == "A" else 214
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="8" fill="{BG2}" '
                 f'stroke="{AC if k == "A" else BD}" stroke-width="{2 if k == "A" else 1.4}"/>')
        g.append(f'<text x="{x + 12}" y="{y + 21}" font-size="12" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{x + w - 10}" y="{y + 21}" text-anchor="end" font-size="9.5" fill="{M}">{sub}</text>')
    # 棒
    def bar(x1, x2, y, col, text):
        return (f'<rect x="{x1 + 2}" y="{y + 4}" width="{x2 - x1 - 4}" height="26" rx="6" '
                f'fill="color-mix(in srgb,{col} 24%,{BG2})" stroke="{col}" stroke-width="1.8"/>'
                f'<text x="{(x1 + x2)/2}" y="{y + 22}" text-anchor="middle" font-size="10.5" '
                f'font-weight="700" fill="{T}">{text}</text>')
    w4, w5 = TX + WK * 3, TX + WK * 4
    g.append(bar(w4, w5, ROWS[0][3], AC, "組立に 1 週"))
    g.append(bar(TX + WK * 1, w4, ROWS[1][3], OK, "納入まで 2 週"))
    g.append(bar(TX + WK * 2, w4, ROWS[2][3], OK, "納入まで 1 週"))
    # 出荷日・着手日の線
    g.append(f'<line x1="{w5}" y1="70" x2="{w5}" y2="262" stroke="{NG}" stroke-width="2"/>')
    g.append(f'<text x="{w5 + 6}" y="{ROWS[0][3] + 22}" font-size="10.5" font-weight="700" fill="{NG}">'
             f'出荷日</text>')
    g.append(f'<line x1="{w4}" y1="70" x2="{w4}" y2="262" stroke="{WARN}" stroke-width="2" '
             f'stroke-dasharray="6 4"/>')
    g.append(f'<text x="{w4 - 6}" y="255" text-anchor="end" font-size="10.5" font-weight="700" '
             f'fill="{WARN}">A の着手日 ＝ B と C が揃っているべき日</text>')
    # 発注の印
    for xs, y, lab in [(TX + WK * 1, ROWS[1][3], "150 個発注"), (TX + WK * 2, ROWS[2][3], "100 個発注")]:
        g.append(f'<circle cx="{xs}" cy="{y + 17}" r="5" fill="{OK}"/>')
        g.append(f'<text x="{xs - 9}" y="{y + 21}" text-anchor="end" font-size="10" font-weight="700" '
                 f'fill="{OK}">{lab}</text>')
    # さかのぼる向き
    g.append(f'<path d="M{w5 - 8},76 H{TX + WK + 30}" fill="none" stroke="{M}" stroke-width="1.6" '
             f'stroke-dasharray="3 3" marker-end="url(#ar{U})"/>')
    g.append(f'<text x="{TX + WK + 22}" y="80" text-anchor="end" font-size="10" fill="{M}">さかのぼる</text>')
    g.append(f'<rect x="20" y="274" width="{W-40}" height="34" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="36" y="295" font-size="11" fill="{T}">'
             f'部品が要るのは出荷日ではなく<tspan font-weight="700">親の着手日</tspan>。'
             f'そこからリードタイムの分だけ前が発注日になる。階層が深いほど、手配は早く始めなければならない</text>')
    return _svg(W, H, "所要量計算の例。製品 A を第 5 週に 100 個出荷するには、組立に 1 週かかるので第 4 週に着手する。"
                "部品 B と部品 C は第 4 週に揃っている必要があり、納入に 2 週かかる B は第 2 週に 150 個、"
                "1 週かかる C は第 3 週に 100 個を発注する。", "\n  ".join(g))


# ── B-08 製造指図の状態 ──
def order_states() -> str:
    U = "B8"
    W, H = 1020, 232
    BW, GAP, X0, Y0, BH = 114, 22, 42, 52, 72
    ST = [("作成", "手で作る／", "計算の案を確定"),
          ("見積", "材料の予定が立つ", "見積原価を計算"),
          ("日程確定", "着手日・完了日を", "決める"),
          ("リリース", "現場へ出す", "作業票を印刷"),
          ("着手", "材料・時間の", "消費を計上できる"),
          ("完了報告", "完成品の在庫が", "増える"),
          ("終了", "実際原価が確定", "以後は計上不可")]
    def bx(i): return X0 + (BW + GAP) * i
    g = [defs(U)]
    g.append(f'<text x="24" y="26" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'製造指図は状態を持って進む（状態は Dynamics 365 の例。下の 3 区間は本書の整理）</text>')
    for i, (name, s1, s2) in enumerate(ST):
        x = bx(i)
        col = M if i < 3 else (AC if i < 6 else NG)
        g.append(f'<rect x="{x}" y="{Y0}" width="{BW}" height="{BH}" rx="10" fill="{BG2}" '
                 f'stroke="{col}" stroke-width="2" filter="url(#sh{U})"/>')
        g.append(f'<text x="{x + BW/2}" y="{Y0 + 24}" text-anchor="middle" font-size="13" '
                 f'font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{x + BW/2}" y="{Y0 + 44}" text-anchor="middle" font-size="9.5" fill="{M}">{s1}</text>')
        g.append(f'<text x="{x + BW/2}" y="{Y0 + 58}" text-anchor="middle" font-size="9.5" fill="{M}">{s2}</text>')
        if i < len(ST) - 1:
            g.append(f'<line x1="{x + BW + 2}" y1="{Y0 + BH/2}" x2="{x + BW + GAP - 3}" y2="{Y0 + BH/2}" '
                     f'stroke="{M}" stroke-width="1.8" marker-end="url(#ar{U})"/>')
    # 区間
    def span(i1, i2, col, text):
        x1, x2 = bx(i1), bx(i2) + BW
        y = Y0 + BH + 16
        return (f'<path d="M{x1},{y - 6} V{y} H{x2} V{y - 6}" fill="none" stroke="{col}" stroke-width="2"/>'
                f'<text x="{(x1 + x2)/2}" y="{y + 18}" text-anchor="middle" font-size="11" '
                f'font-weight="700" fill="{col}">{text}</text>')
    g.append(span(0, 2, M, "現場に出す前 — 人が見直せる"))
    g.append(span(3, 5, AC, "現場で進行中 — 実績を積む。原則見直さない"))
    g.append(span(6, 6, NG, "締め"))
    g.append(f'<rect x="20" y="186" width="{W-40}" height="34" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="36" y="207" font-size="11" fill="{T}">'
             f'外せない区切りは 2 つ。<tspan font-weight="700">「現場に出す前と後」</tspan>と'
             f'<tspan font-weight="700">「完成の報告と、原価の確定」</tspan>。'
             f'状態の名前と数は製品によって違う</text>')
    return _svg(W, H, "製造指図の状態遷移。作成、見積、日程確定までは現場に出す前の段階で、人が見直せる。"
                "リリース、着手、完了報告は現場で進行中の段階で、実績を積み、原則見直さない。"
                "終了で実際原価が確定し、以後は原価を計上できない。", "\n  ".join(g))


# ── B-09 原価の流れ ──
def cost_flow() -> str:
    U = "B9"
    W, H = 960, 312
    SRC = [("材料費", "材料の消費実績 × 単価", ic_doc),
           ("労務費", "作業時間の実績 × 時間単価", ic_person),
           ("間接費", "家賃・償却・電気代などを配賦", ic_chip)]
    g = [defs(U)]
    g.append(f'<text x="24" y="26" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'原価の流れ — 実績が、在庫の金額と費用になる</text>')
    for i, (name, sub, icn) in enumerate(SRC):
        y = 58 + i * 66
        g.append(f'<rect x="24" y="{y}" width="258" height="54" rx="11" fill="{BG2}" '
                 f'stroke="{AC2}" stroke-width="1.8" filter="url(#sh{U})"/>')
        g.append(iconbadge(54, y + 27, 16, AC2, icn))
        g.append(f'<text x="80" y="{y + 24}" font-size="13" font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="80" y="{y + 41}" font-size="9.5" fill="{M}">{sub}</text>')
        g.append(f'<path d="M290,{y + 27} C330,{y + 27} 322,151 356,151" fill="none" stroke="{M}" '
                 f'stroke-width="1.6" opacity=".85" marker-end="url(#ar{U})"/>')
    def stage(x, w, title, sub1, sub2, col, sw):
        return (f'<rect x="{x}" y="111" width="{w}" height="80" rx="13" fill="{BG2}" stroke="{col}" '
                f'stroke-width="{sw}" filter="url(#shl{U})"/>'
                f'<text x="{x + w/2}" y="141" text-anchor="middle" font-size="15" font-weight="700" '
                f'fill="{T}">{title}</text>'
                f'<text x="{x + w/2}" y="161" text-anchor="middle" font-size="10" fill="{M}">{sub1}</text>'
                f'<text x="{x + w/2}" y="176" text-anchor="middle" font-size="10" fill="{M}">{sub2}</text>')
    g.append(stage(364, 150, "仕掛品", "作りかけの在庫", "（工場の中）", AC, 2.6))
    g.append(stage(578, 150, "製品", "完成した在庫", "（倉庫の中）", AC, 2))
    g.append(stage(792, 148, "売上原価", "売れた分の", "費用", OK, 2))
    for x1, x2, lab in [(516, 574, "完了報告"), (730, 788, "出荷")]:
        g.append(f'<line x1="{x1}" y1="151" x2="{x2}" y2="151" stroke="{M}" stroke-width="1.8" '
                 f'marker-end="url(#ar{U})"/>')
        g.append(f'<text x="{(x1 + x2)/2}" y="142" text-anchor="middle" font-size="10" font-weight="700" '
                 f'fill="{M}">{lab}</text>')
    # 上の括り
    g.append(f'<path d="M364,98 V90 H728 V98" fill="none" stroke="{AC}" stroke-width="1.8"/>')
    g.append(f'<text x="546" y="82" text-anchor="middle" font-size="11" font-weight="700" fill="{AC}">'
             f'まだ売れていない ＝ 会社の資産（在庫）</text>')
    g.append(f'<path d="M792,98 V90 H940 V98" fill="none" stroke="{OK}" stroke-width="1.8"/>')
    g.append(f'<text x="866" y="82" text-anchor="middle" font-size="11" font-weight="700" fill="{OK}">'
             f'売れた ＝ 費用</text>')
    g.append(f'<rect x="20" y="264" width="{W-40}" height="34" rx="10" fill="{BG3}" '
             f'stroke="{WARN}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="36" y="285" font-size="11" fill="{T}">'
             f'月末にまだ完成していない分は<tspan font-weight="700">仕掛品の金額として残る</tspan>。'
             f'実績の入力が締めに間に合わないと、この金額と月の利益が狂う</text>')
    return _svg(W, H, "原価の流れ。材料費、労務費、間接費が仕掛品に集まり、完了報告で製品になり、"
                "出荷で売上原価になる。仕掛品と製品はまだ売れていない在庫で会社の資産、売上原価は売れた分の費用。"
                "月末に完成していない分は仕掛品の金額として残る。", "\n  ".join(g))


# ── B-10 / B-11 生産管理の業務フロー（だれが・いつ・何を） ──
SEISAN_LANES = ["顧客", "営業", "生産管理", "購買", "仕入先・外注先", "製造", "品質管理", "倉庫", "経理"]
SEISAN_EXT = {0, 4}      # 社外の立場
SEISAN_OWN = 2           # 生産管理


def _lane_frame(U, W, ncol, title, phases):
    """9 つの立場の帯と、上の時期の見出しを描く。部品と座標の関数を返す。"""
    LX, TOP, LH = 122, 80, 66
    BW, BH = 74, 42
    n = len(SEISAN_LANES)
    PITCH = (W - LX - 20) / ncol
    pos = {}

    def cx(c): return LX + PITCH * (c + 0.5)
    def cy(l): return TOP + LH * l + LH / 2
    def L(k): return cx(pos[k][0]) - BW / 2
    def R(k): return cx(pos[k][0]) + BW / 2
    def X(k): return cx(pos[k][0])
    def Y(k): return cy(pos[k][1])

    g = [defs(U)]
    g.append(f'<text x="24" y="26" font-size="12.5" font-weight="700" fill="{AC2}">{title}</text>')
    # 凡例
    lx = W - 446
    g.append(f'<rect x="{lx}" y="13" width="16" height="16" rx="4" fill="{BG2}" stroke="{AC}" stroke-width="2.4"/>')
    g.append(f'<text x="{lx+22}" y="26" font-size="10.5" fill="{M}">生産管理の担当</text>')
    g.append(f'<rect x="{lx+118}" y="13" width="16" height="16" rx="4" fill="{BG2}" stroke="{AC2}" stroke-width="1.8"/>')
    g.append(f'<text x="{lx+140}" y="26" font-size="10.5" fill="{M}">社内のほかの立場</text>')
    g.append(f'<rect x="{lx+248}" y="13" width="16" height="16" rx="4" fill="{BG2}" stroke="{M}" '
             f'stroke-width="1.8" stroke-dasharray="4 3"/>')
    g.append(f'<text x="{lx+270}" y="26" font-size="10.5" fill="{M}">社外（顧客・仕入先・外注先）</text>')
    # 時期の見出し
    g.append(f'<text x="{20 + (LX-20)/2}" y="60" text-anchor="middle" font-size="10.5" fill="{M}">いつ</text>')
    for c0, c1, name, when in phases:
        x0, x1 = LX + PITCH * c0 + 4, LX + PITCH * (c1 + 1) - 4
        g.append(f'<rect x="{x0:.1f}" y="42" width="{x1-x0:.1f}" height="28" rx="8" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="{(x0+x1)/2:.1f}" y="60" text-anchor="middle" font-size="11.5" fill="{T}">'
                 f'<tspan font-weight="700">{name}</tspan><tspan fill="{M}" font-size="10.5">　{when}</tspan></text>')
    # 帯
    for i, name in enumerate(SEISAN_LANES):
        y = TOP + LH * i
        fill = BG3 if i % 2 == 0 else BG2
        g.append(f'<rect x="20" y="{y}" width="{W-40}" height="{LH}" fill="{fill}" stroke="{B}" stroke-width="1"/>')
        wt = "700"
        col = AC if i == SEISAN_OWN else T
        g.append(f'<text x="{20 + (LX-20)/2}" y="{y + LH/2 + 4}" text-anchor="middle" font-size="12" '
                 f'font-weight="{wt}" fill="{col}">{name}</text>')
        if i in SEISAN_EXT:
            g.append(f'<text x="{20 + (LX-20)/2}" y="{y + LH/2 + 19}" text-anchor="middle" font-size="9" '
                     f'fill="{M}">社外</text>')
    g.append(f'<line x1="{LX}" y1="{TOP}" x2="{LX}" y2="{TOP + LH*n}" stroke="{BD}" stroke-width="1.2"/>')

    def elbow(a, b, dx=0):
        """同じ帯なら水平。帯をまたぐときは、元の箱の上端か下端から縦に出て、
        相手の帯の高さで右へ曲がり、相手の箱の左端に入る（矢じりは必ず右向き）。"""
        if abs(Y(a) - Y(b)) < 1:
            return (f'<path d="M{R(a):.1f},{Y(a):.1f} H{L(b)-2:.1f}" fill="none" stroke="{M}" stroke-width="1.6" '
                    f'marker-end="url(#ar{U})"/>')
        down = Y(b) > Y(a)
        x0 = X(a) + dx
        y0 = Y(a) + (BH / 2 if down else -BH / 2)
        return (f'<path d="M{x0:.1f},{y0:.1f} V{Y(b):.1f} H{L(b)-2:.1f}" fill="none" stroke="{M}" '
                f'stroke-width="1.6" marker-end="url(#ar{U})"/>')

    def corner(a, b, enter_top):
        """元の箱の右端から水平に出て、相手の箱の真上（または真下）で縦に曲がって入る。"""
        y1 = Y(b) - BH / 2 - 2 if enter_top else Y(b) + BH / 2 + 2
        return (f'<path d="M{R(a):.1f},{Y(a):.1f} H{X(b):.1f} V{y1:.1f}" fill="none" stroke="{M}" '
                f'stroke-width="1.6" marker-end="url(#ar{U})"/>')

    def box(k, no, lines):
        c, l = pos[k]
        x, y = cx(c) - BW / 2, cy(l) - BH / 2
        if l == SEISAN_OWN:
            st = f'stroke="{AC}" stroke-width="2.4"'
        elif l in SEISAN_EXT:
            st = f'stroke="{M}" stroke-width="1.8" stroke-dasharray="5 3"'
        else:
            st = f'stroke="{AC2}" stroke-width="1.8"'
        o = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{BW}" height="{BH}" rx="9" fill="{BG2}" {st} '
             f'filter="url(#sh{U})"/>']
        ys = [y + 26] if len(lines) == 1 else [y + 18, y + 33]
        for ln, ty in zip(lines, ys):
            o.append(f'<text x="{x + BW/2:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="11" '
                     f'font-weight="700" fill="{T}">{ln}</text>')
        bc = AC if l == SEISAN_OWN else (M if l in SEISAN_EXT else AC2)
        o.append(f'<circle cx="{x + 2:.1f}" cy="{y - 1:.1f}" r="10" fill="{bc}"/>')
        o.append(f'<text x="{x + 2:.1f}" y="{y + 3:.1f}" text-anchor="middle" font-size="10" '
                 f'font-weight="700" fill="#fff">{no}</text>')
        return "\n  ".join(o)

    def pill(k, lines):
        c, l = pos[k]
        x, y = cx(c) - BW / 2, cy(l) - BH / 2
        o = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{BW}" height="{BH}" rx="21" fill="{BG3}" '
             f'stroke="{BD}" stroke-width="1.4" stroke-dasharray="4 3"/>']
        ys = [y + 26] if len(lines) == 1 else [y + 18, y + 33]
        for ln, ty in zip(lines, ys):
            o.append(f'<text x="{x + BW/2:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="10" '
                     f'fill="{M}">{ln}</text>')
        return "\n  ".join(o)

    def note(text):
        ny = TOP + LH * n + 14
        return (f'<rect x="20" y="{ny}" width="{W-40}" height="34" rx="10" fill="{BG3}" '
                f'stroke="{WARN}" stroke-dasharray="6 5"/>'
                f'<text x="36" y="{ny + 21}" font-size="11" fill="{T}">{text}</text>')

    geo = dict(cx=cx, cy=cy, L=L, R=R, X=X, Y=Y, LH=LH, BH=BH, BW=BW, TOP=TOP, H=TOP + LH * n + 14 + 34 + 14,
               corner=corner)
    return g, pos, geo, elbow, box, pill, note


def seisan_swim_a() -> str:
    U, W = "B10", 1200
    g, pos, G, elbow, box, pill, note = _lane_frame(
        U, W, 12, "業務フロー 前半 — 計画する・注文を受ける・手配する（工程 1〜12）",
        [(0, 1, "計画する", "月初・毎週"), (2, 5, "注文を受ける", "随時"),
         (6, 10, "手配する", "毎週。急ぎは随時"), (11, 11, "後半へ", "")])
    ST = {
        "1": (0, 1, ["販売見込み"]), "2": (1, 2, ["生産計画"]),
        "3": (2, 0, ["注文・内示"]), "4": (3, 1, ["受注登録"]),
        "5": (4, 2, ["納期を", "見積もる"]), "6": (5, 1, ["納期を回答"]),
        "7": (6, 2, ["所要量計算"]), "8": (7, 2, ["製造指図を", "確定"]),
        "9": (7, 3, ["購買・外注", "の注文"]), "10": (8, 4, ["納入"]),
        "11": (9, 7, ["受入"]), "12": (10, 6, ["受入検査"]),
    }
    for k, (c, l, _) in ST.items():
        pos[k] = (c, l)
    pos["out"] = (11, 2)
    L, R, X, Y, BH, LH = G["L"], G["R"], G["X"], G["Y"], G["BH"], G["LH"]
    for a, b in [("1", "2"), ("3", "4"), ("4", "5"), ("5", "6"), ("6", "7"), ("7", "8"),
                 ("9", "10"), ("10", "11"), ("11", "12"), ("8", "out"), ("12", "out")]:
        g.append(elbow(a, b))
    g.append(elbow("7", "9", dx=14))
    # 2 → 7（計画が所要量計算の入力になる。5 の下を通し、7 の下から入る）
    yb = Y("2") + LH / 2 - 6
    g.append(f'<path d="M{X("2") + 14:.1f},{Y("2") + BH/2:.1f} V{yb:.1f} H{X("7") - 14:.1f} V{Y("7") + BH/2 + 2:.1f}" '
             f'fill="none" stroke="{M}" stroke-width="1.6" marker-end="url(#ar{U})"/>')
    g.append(f'<text x="{(X("2") + X("5"))/2:.1f}" y="{yb - 5:.1f}" text-anchor="middle" font-size="10" '
             f'fill="{M}">生産計画</text>')
    # 矢印の名前
    g.append(f'<text x="{(X("8") + X("out"))/2:.1f}" y="{Y("8") - 7:.1f}" text-anchor="middle" font-size="10" '
             f'fill="{M}">確定した指図</text>')
    g.append(f'<text x="{X("12") + 7:.1f}" y="{G["cy"](4) + 4:.1f}" font-size="10" '
             f'fill="{M}">検査に合格した材料</text>')
    for k, (c, l, lines) in ST.items():
        g.append(box(k, k, lines))
    g.append(pill("out", ["13 指図を", "現場へ出す"]))
    g.append(note('横の帯は部署ではなく<tspan font-weight="700">役割</tspan>。小さな会社では 1 人が複数の帯を兼ねる。'
                  '矢印が帯をまたぐところが<tspan font-weight="700">受け渡し</tspan>で、待ちと連絡漏れが起きやすい。'
                  '製造と経理は前半には出てこない'))
    return _svg(W, G["H"], "生産管理の業務フローの前半。月初に営業が販売見込みを出し、生産管理が生産計画を立てる。"
                "顧客から注文や内示が来ると、営業が受注を登録し、生産管理が納期を見積もり、営業が納期を回答する。"
                "生産管理が毎週、所要量計算を回し、社内で作る分は製造指図として確定し、買う物と外に出す物は購買が注文する。"
                "仕入先と外注先が納入し、倉庫が受け入れ、品質管理が受入検査をする。"
                "確定した指図と検査に合格した材料が、後半の工程 13 へ進む。", "\n  ".join(g))


def seisan_swim_b() -> str:
    U, W = "B11", 1200
    g, pos, G, elbow, box, pill, note = _lane_frame(
        U, W, 12, "業務フロー 後半 — 作る・出荷する・締める（工程 13〜26）",
        [(0, 4, "作る", "毎日"), (5, 7, "出荷する", "納期の日"), (8, 11, "締める", "月末〜月初")])
    ST = {
        "13": (0, 2, ["指図を", "現場へ出す"]), "14": (1, 7, ["材料の出庫"]),
        "15": (2, 5, ["製造と記録"]), "16": (3, 2, ["進み具合の", "確認"]),
        "17": (3, 6, ["完成品検査"]), "18": (4, 7, ["製品の入庫"]),
        "19": (5, 1, ["出荷指示"]), "20": (6, 7, ["出荷"]),
        "21": (7, 0, ["検収"]), "22": (7, 8, ["売上・請求"]),
        "23": (8, 7, ["棚卸し"]), "24": (9, 8, ["支払"]),
        "25": (10, 8, ["原価計算", "月の締め"]), "26": (11, 2, ["振り返り"]),
    }
    for k, (c, l, _) in ST.items():
        pos[k] = (c, l)
    pos["in"] = (8, 8)
    pos["23m"] = (8, 5)
    L, R, X, Y, BH, LH, TOP = G["L"], G["R"], G["X"], G["Y"], G["BH"], G["LH"], G["TOP"]
    for a, b in [("13", "14"), ("14", "15"), ("15", "16"), ("15", "17"), ("17", "18"), ("18", "19"),
                 ("19", "20"), ("20", "21"), ("20", "22"), ("in", "24")]:
        g.append(elbow(a, b))
    # 23 → 25（倉庫の帯を右へ進み、25 の真上から入る）／ 25 → 26（右へ出て、26 の真下から入る）
    g.append(G["corner"]("23", "25", enter_top=True))
    g.append(G["corner"]("25", "26", enter_top=False))
    # 15 → 25（実績が原価計算へ。経理の帯の下端を通し、25 の下から入る）
    yb = Y("25") + LH / 2 - 6
    g.append(f'<path d="M{X("15") - 14:.1f},{Y("15") + BH/2:.1f} V{yb:.1f} H{X("25") - 14:.1f} V{Y("25") + BH/2 + 2:.1f}" '
             f'fill="none" stroke="{M}" stroke-width="1.6" marker-end="url(#ar{U})"/>')
    g.append(f'<text x="{X("18"):.1f}" y="{yb - 5:.1f}" text-anchor="middle" font-size="10" fill="{M}">'
             f'作業の実績・材料の消費</text>')
    # 16 → 13（遅れたら順番を見直す）
    yf = TOP + LH * SEISAN_OWN + 6
    g.append(f'<path d="M{X("16"):.1f},{Y("16") - BH/2:.1f} V{yf:.1f} H{X("13") + 14:.1f} V{Y("13") - BH/2 - 2:.1f}" '
             f'fill="none" stroke="{WARN}" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arW{U})"/>')
    g.append(f'<text x="{(X("13") + X("16"))/2 + 6:.1f}" y="{yf + 15:.1f}" text-anchor="middle" font-size="10.5" '
             f'font-weight="700" fill="{WARN}">遅れたら順番を見直す</text>')
    # 26 → 翌月
    g.append(f'<text x="{X("26"):.1f}" y="{TOP + LH * SEISAN_OWN - 8:.1f}" text-anchor="middle" font-size="10" '
             f'fill="{M}">↑ 翌月の 1・2 へ</text>')
    # 23 は倉庫と製造の両方で行う。製造の帯に点線の箱を置いて結ぶ
    g.append(f'<path d="M{X("23m"):.1f},{Y("23m") + BH/2:.1f} V{Y("23") - BH/2 - 12:.1f}" fill="none" '
             f'stroke="{AC2}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    for k, (c, l, lines) in ST.items():
        g.append(box(k, k, lines))
    g.append(pill("in", ["11 の", "受入の記録"]))
    g.append(pill("23m", ["23 作りかけ", "も数える"]))
    g.append(note('<tspan font-weight="700">15 の記録が遅れると、16 の判断と 25 の締めの両方が止まる。</tspan>'
                  '完成（18）から出荷（20）までに営業を 1 回はさむ。売上と請求（22）は、会社によって出荷か検収のどちらかを起点にする'))
    return _svg(W, G["H"], "生産管理の業務フローの後半。生産管理が指図を現場へ出し、倉庫が材料を出庫し、"
                "製造が作って実績を記録する。生産管理が毎日進み具合を確認し、遅れていれば作る順番を見直す。"
                "品質管理が完成品を検査し、倉庫が製品を入庫する。営業が出荷を指示し、倉庫が出荷し、顧客が検収し、"
                "経理が売上を計上して請求する。月末に倉庫と製造が棚卸しをし、経理が受入の記録をもとに支払い、"
                "作業の実績と棚卸しの結果から原価を計算して月を締める。最後に生産管理が振り返り、翌月の計画へ反映する。",
                "\n  ".join(g))


# ── B-12 周期で見る（月・週・日・随時） ──
def seisan_cycles() -> str:
    U = "B12"
    W, H = 1040, 432
    LX, AX0, AX1 = 122, 140, W - 30
    AW = AX1 - AX0
    RH, TOP = 76, 78
    g = [defs(U)]
    g.append(f'<text x="24" y="26" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'同じ 26 工程を「いつやるか」で並べ直す（1 か月の例）</text>')
    # 時間の軸
    g.append(f'<line x1="{AX0}" y1="62" x2="{AX1}" y2="62" stroke="{M}" stroke-width="1.6" marker-end="url(#ar{U})"/>')
    for i, name in enumerate(["第 1 週", "第 2 週", "第 3 週", "第 4 週"]):
        x = AX0 + AW * i / 4
        g.append(f'<line x1="{x:.1f}" y1="56" x2="{x:.1f}" y2="68" stroke="{M}" stroke-width="1.4"/>')
        g.append(f'<text x="{x + AW/8:.1f}" y="52" text-anchor="middle" font-size="10.5" fill="{M}">{name}</text>')
    g.append(f'<text x="{AX0}" y="44" font-size="10.5" font-weight="700" fill="{T}">月初</text>')
    g.append(f'<text x="{AX1 - 6}" y="44" text-anchor="end" font-size="10.5" font-weight="700" fill="{T}">月末 → 翌月初</text>')
    rows = [("月次", "日程が決まっている"), ("週次", "変化をまとめて反映"),
            ("日次", "現場が毎日回す"), ("随時", "注文・納期しだい")]
    for i, (name, sub) in enumerate(rows):
        y = TOP + RH * i
        g.append(f'<rect x="20" y="{y}" width="{W-40}" height="{RH}" fill="{BG3 if i % 2 == 0 else BG2}" stroke="{B}"/>')
        g.append(f'<text x="{20 + (LX-20)/2}" y="{y + RH/2 - 2}" text-anchor="middle" font-size="13" '
                 f'font-weight="700" fill="{T}">{name}</text>')
        g.append(f'<text x="{20 + (LX-20)/2}" y="{y + RH/2 + 15}" text-anchor="middle" font-size="9.5" '
                 f'fill="{M}">{sub}</text>')
    g.append(f'<line x1="{LX}" y1="{TOP}" x2="{LX}" y2="{TOP + RH*4}" stroke="{BD}" stroke-width="1.2"/>')

    def chip(x, y, w, h, lines, col, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        o = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="9" fill="{BG2}" stroke="{col}" '
             f'stroke-width="2"{d} filter="url(#sh{U})"/>']
        ys = [y + h/2 + 4] if len(lines) == 1 else [y + h/2 - 4, y + h/2 + 11]
        for ln, ty in zip(lines, ys):
            o.append(f'<text x="{x + w/2:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="10.5" fill="{T}">{ln}</text>')
        return "\n  ".join(o)

    # 月次: 月初と月末
    y = TOP + 14
    g.append(chip(AX0 + 4, y, 196, 48, ['<tspan font-weight="700">1</tspan> 販売見込み',
                                         '<tspan font-weight="700">2</tspan> 生産計画'], AC))
    g.append(chip(AX1 - 316, y, 312, 48,
                  ['<tspan font-weight="700">23</tspan> 棚卸し　<tspan font-weight="700">24</tspan> 支払　'
                   '<tspan font-weight="700">25</tspan> 原価計算・締め',
                   '<tspan font-weight="700">26</tspan> 振り返り → 翌月の計画へ'], AC))
    # 週次: 4 回
    y = TOP + RH + 14
    for i in range(4):
        x = AX0 + AW * i / 4 + 4
        g.append(chip(x, y, AW / 4 - 12, 48,
                      ['<tspan font-weight="700">2</tspan> 計画の見直し　<tspan font-weight="700">7</tspan> 所要量計算',
                       '<tspan font-weight="700">8</tspan> 指図の確定　<tspan font-weight="700">9</tspan> 注文'], AC2))
    # 日次: 20 日ぶんの目盛りと 1 本の帯
    y = TOP + RH * 2 + 12
    g.append(f'<rect x="{AX0 + 4}" y="{y}" width="{AW - 12}" height="36" rx="9" fill="{BG2}" stroke="{OK}" '
             f'stroke-width="2" filter="url(#sh{U})"/>')
    g.append(f'<text x="{AX0 + AW/2:.1f}" y="{y + 23}" text-anchor="middle" font-size="10.5" fill="{T}">'
             f'<tspan font-weight="700">13</tspan> 指図を出す → <tspan font-weight="700">14</tspan> 材料の出庫 → '
             f'<tspan font-weight="700">15</tspan> 製造と記録 → <tspan font-weight="700">16</tspan> 進み具合の確認 → '
             f'<tspan font-weight="700">17</tspan> 完成品検査 → <tspan font-weight="700">18</tspan> 製品の入庫</text>')
    for d in range(20):
        x = AX0 + 10 + (AW - 24) * (d + 0.5) / 20
        g.append(f'<circle cx="{x:.1f}" cy="{y + 46}" r="3.2" fill="{OK}"/>')
    g.append(f'<text x="{AX1 - 8}" y="{y + 66}" text-anchor="end" font-size="9.5" fill="{M}">点 1 つが 1 日。毎日くり返す</text>')
    # 随時: 不規則な印
    y = TOP + RH * 3
    kinds = [("注文が来る", "3 → 4 → 5 → 6", WARN, [0.06, 0.21, 0.27, 0.52, 0.70, 0.74, 0.93]),
             ("納入される", "10 → 11 → 12", AC2, [0.12, 0.33, 0.46, 0.63, 0.81]),
             ("出荷する", "19 → 20 → 21 → 22", AC, [0.17, 0.39, 0.57, 0.66, 0.87])]
    for j, (name, steps, col, xs) in enumerate(kinds):
        my = y + 16 + j * 12
        for f in xs:
            x = AX0 + AW * f
            if j == 0:
                g.append(f'<path d="M{x-6:.1f},{my-5:.1f} h12 l-6,10 z" fill="{col}"/>')
            elif j == 1:
                g.append(f'<rect x="{x-5:.1f}" y="{my-5:.1f}" width="10" height="10" fill="{col}"/>')
            else:
                g.append(f'<circle cx="{x:.1f}" cy="{my:.1f}" r="5.5" fill="{col}"/>')
    lx = AX0 + 4
    ly = y + RH - 10
    g.append(f'<path d="M{lx:.1f},{ly-9:.1f} h12 l-6,10 z" fill="{WARN}"/>')
    g.append(f'<text x="{lx + 18:.1f}" y="{ly}" font-size="10.5" fill="{T}">注文が来る（'
             f'<tspan font-weight="700">3 → 4 → 5 → 6</tspan>）</text>')
    g.append(f'<rect x="{lx + 226:.1f}" y="{ly-9:.1f}" width="10" height="10" fill="{AC2}"/>')
    g.append(f'<text x="{lx + 242:.1f}" y="{ly}" font-size="10.5" fill="{T}">納入される（'
             f'<tspan font-weight="700">10 → 11 → 12</tspan>）</text>')
    g.append(f'<circle cx="{lx + 446:.1f}" cy="{ly-4:.1f}" r="5.5" fill="{AC}"/>')
    g.append(f'<text x="{lx + 458:.1f}" y="{ly}" font-size="10.5" fill="{T}">出荷する（'
             f'<tspan font-weight="700">19 → 20 → 21 → 22</tspan>）</text>')
    g.append(f'<text x="{AX1 - 8}" y="{ly}" text-anchor="end" font-size="9.5" fill="{M}">印の位置は例。日付は注文と納期で決まる</text>')
    # 注記
    ny = TOP + RH * 4 + 12
    g.append(f'<text x="24" y="{ny + 12}" font-size="10.5" fill="{M}">'
             f'周期の長さは会社によって違う（所要量計算を毎日回す会社も、月 1 回の会社もある）。'
             f'上の 3 段は自分たちで決められる周期、いちばん下は注文や納期に合わせて起きる仕事</text>')
    return _svg(W, H, "生産管理の 26 工程を周期で並べ直した図。月次は月初の販売見込みと生産計画、"
                "月末から月初の棚卸し、支払、原価計算と締め、振り返り。週次は計画の見直し、所要量計算、指図の確定、注文を毎週くり返す。"
                "日次は指図を出す、材料の出庫、製造と記録、進み具合の確認、完成品検査、製品の入庫を毎日くり返す。"
                "随時は、注文が来る、納入される、出荷する、の 3 種類で、注文と納期に合わせて起きる。", "\n  ".join(g))


# ════════════════════════════════════════════════════════════
# アーキテクチャ 04 データアーキテクチャ（A-04 / A-05 / A-06）
# ════════════════════════════════════════════════════════════
# 区分ごとの見た目。ゴールデン=塗り / 共通コード=灰 / 共通トランザクション=橙 / 個別=破線
DATA_KIND = {
    "g": (f"color-mix(in srgb,{AC} 26%,{BG2})", AC, "1.6", "", T, 700),
    "c": (BG3, BD, "1.1", "", T, 400),
    "t": (f"color-mix(in srgb,{WARN} 22%,{BG2})", WARN, "1.5", "", T, 700),
    "i": ("none", M, "1.1", ' stroke-dasharray="4 3"', M, 400),
}


def _data_pill(x, y, w, h, kind, label):
    fill, stroke, sw, dash, fg, fw = DATA_KIND[kind]
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"{dash}/>'
            f'<text x="{x + 7}" y="{y + h/2 + 3.6}" font-size="10" font-weight="{fw}" fill="{fg}">{label}</text>')


# ── ER 風の図の共通部品（A-04 / A-11） ──
def _erbox(x, y, w, h, kind, title, sub="", dashed=False):
    fill, stroke, sw, dash, fg, fw = DATA_KIND[kind]
    if dashed:
        dash = ' stroke-dasharray="5 3"'
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" '
         f'stroke-width="{sw}"{dash}/>'
         f'<text x="{x + w/2}" y="{y + (16 if sub else h/2 + 4)}" text-anchor="middle" font-size="10.2" '
         f'font-weight="700" fill="{T if kind != "i" else M}">{title}</text>')
    if sub:
        s += (f'<text x="{x + w/2}" y="{y + 30}" text-anchor="middle" font-size="8.6" '
              f'fill="{M}">{sub}</text>')
    return s


def _crow(p, q, col):
    """多（N）の側に鳥の足を描く。p が端点、q が次の点。"""
    dx, dy = q[0] - p[0], q[1] - p[1]
    ln = (dx * dx + dy * dy) ** 0.5 or 1
    ux, uy = dx / ln, dy / ln
    nx, ny = -uy, ux
    bx, by = p[0] + ux * 9, p[1] + uy * 9
    pts = [(p[0] + nx * 5, p[1] + ny * 5), p, (p[0] - nx * 5, p[1] - ny * 5)]
    return "".join(f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{a:.1f}" y2="{b:.1f}" stroke="{col}" '
                   f'stroke-width="1.3"/>' for a, b in pts)


def _eredge(U, pts, crow=True, dashed=False, col=None):
    col = col or M
    d = "M" + " L".join(f"{a},{b}" for a, b in pts)
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    s = (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.4"{dash} '
         f'marker-end="url(#ar{U})"/>')
    if crow:
        s += _crow(pts[0], pts[1], col)
    return s


# ── A-04 汎化したデータモデル（ER 風。5 層 × 4 主題） ──
def data_matrix() -> str:
    U = "A4"
    W, H = 1244, 532
    COLS = [("自社組織", 116, 372), ("取引先", 488, 248), ("品目", 736, 248), ("横断", 984, 248)]
    BANDS = [("リファレンス", "", 74, 52), ("リソース", "", 132, 124), ("関係", "", 262, 62),
             ("ビジネス", "ルール", 330, 62), ("トランザク", "ション・残高", 398, 62)]
    BW, BH = 100, 38
    # (x, y, 区分, 名前, 補足, 破線)
    E = {
        "hrc": (248, 82, "c", "役職・組織種別", "O1・O2"),
        "emt": (372, 82, "i", "雇用区分", "O3（HCM）"),
        "pc": (496, 82, "c", "取引先区分・締め", "P1・P2"),
        "ic": (744, 82, "c", "品目区分・分類", "I1・I2"),
        "xc": (992, 82, "c", "通貨・税・単位・暦", "X1〜X5"),
        "acct": (1116, 82, "c", "勘定科目", "X6"),
        "org": (124, 144, "g", "組織", "O6"),
        "co": (248, 144, "g", "会社", "O4"),
        "legal": (372, 144, "g", "法人", "共通の台帳（N2）", True),
        "bp": (496, 144, "g", "取引先", "P3"),
        "bps": (620, 144, "g", "取引先の拠点・口座", "P4・P5"),
        "item": (744, 144, "g", "品目", "I3"),
        "lot": (868, 144, "t", "ロット・シリアル", "I4"),
        "emp": (124, 206, "g", "従業員", "O7"),
        "site": (248, 206, "g", "拠点・倉庫・店舗", "O5・O8・O9"),
        "cc": (372, 206, "g", "原価センタ", "O10"),
        "ct": (620, 206, "i", "取引先の担当者", "P6"),
        "asg": (124, 274, "g", "所属", "O13 ×組織×役職"),
        "occ": (372, 274, "g", "組織×原価センタ", "O14"),
        "acc": (496, 274, "g", "取引口座・役割", "P9 会社×取引先・P7"),
        "its": (744, 274, "g", "品目×拠点", "I5（仮）"),
        "alt": (868, 274, "g", "代替・後継", "I6"),
        "xref": (992, 274, "g", "コード対応表", "X7 全社 ID↔各アプリ"),
        "hrr": (124, 342, "i", "承認・人事の規程", "O15〜O17 ※"),
        "term": (496, 342, "g", "取引条件", "P11 付帯"),
        "price": (620, 342, "i", "与信・価格・単価", "P12〜P14"),
        "uom": (744, 342, "g", "換算・在庫ルール", "I8・I9 付帯"),
        "bom": (868, 342, "i", "部品表・価格・補充", "I10〜I12"),
        "numr": (992, 342, "c", "採番・端数処理", "X9・X10"),
        "jr": (1116, 342, "i", "仕訳の決め方", "X11"),
        "att": (124, 410, "i", "勤怠・給与・評価", "O18"),
        "vch": (496, 410, "i", "各アプリの伝票", "P15・P16・I15・I16"),
        "stk": (744, 410, "t", "在庫の移動・残高", "I13（仮）"),
        "alc": (868, 410, "t", "引当", "I14 ※"),
        "lnk": (992, 410, "t", "伝票の連結", "X8"),
        "jnl": (1116, 410, "i", "仕訳・元帳", "X12"),
    }
    g = [defs(U)]
    g.append(f'<text x="20" y="24" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'全社 ID を持つリソース（上）を、関係・ルール・伝票（下）が指す。'
             f'ゴールデンマスタはリソースと関係の段に集まる</text>')
    for name, x, w in COLS:
        g.append(f'<rect x="{x + 3}" y="38" width="{w - 6}" height="26" rx="7" fill="{BG3}" stroke="{BD}"/>'
                 f'<text x="{x + w/2}" y="55" text-anchor="middle" font-size="12" font-weight="700" '
                 f'fill="{T}">{name}</text>')
    for i, (l1, l2, y, h) in enumerate(BANDS):
        g.append(f'<rect x="14" y="{y}" width="{W - 26}" height="{h}" rx="8" '
                 f'fill="{BG2 if i % 2 == 0 else "none"}" stroke="{B}"/>')
        if l2:
            g.append(f'<text x="22" y="{y + h/2 - 3}" font-size="10.5" font-weight="700" fill="{T}">{l1}</text>'
                     f'<text x="22" y="{y + h/2 + 11}" font-size="10.5" font-weight="700" fill="{T}">{l2}</text>')
        else:
            g.append(f'<text x="22" y="{y + h/2 + 4}" font-size="11" font-weight="700" fill="{T}">{l1}</text>')
    for x0 in (480, 728, 976):
        g.append(f'<line x1="{x0}" y1="70" x2="{x0}" y2="464" stroke="{BD}" stroke-dasharray="2 5" opacity=".7"/>')

    # 線を先に描き、箱で上書きする
    ed = []
    ed.append(_eredge(U, [(348, 163), (370, 163)], crow=False))            # 会社 → 法人
    ed.append(_eredge(U, [(496, 163), (474, 163)], crow=False))            # 取引先 → 法人
    ed.append(_eredge(U, [(224, 163), (246, 163)]))                        # 組織 → 会社
    ed.append(_eredge(U, [(290, 206), (290, 184)]))                        # 拠点 → 会社
    ed.append(_eredge(U, [(174, 274), (174, 246)]))                        # 所属 → 従業員
    ed.append(_eredge(U, [(124, 300), (108, 300), (108, 172), (122, 172)]))  # 所属 → 組織
    ed.append(_eredge(U, [(546, 274), (546, 184)]))                        # 取引口座 → 取引先
    ed.append(_eredge(U, [(496, 300), (484, 300), (484, 194), (330, 194), (330, 184)]))  # 取引口座 → 会社
    ed.append(_eredge(U, [(620, 163), (598, 163)]))                        # 取引先の拠点 → 取引先
    ed.append(_eredge(U, [(620, 225), (574, 225), (574, 184)]))            # 担当者 → 取引先
    ed.append(_eredge(U, [(546, 342), (546, 314)], crow=False))            # 取引条件 → 取引口座
    ed.append(_eredge(U, [(670, 342), (670, 296), (598, 296)], dashed=True))  # 価格 → 取引口座
    ed.append(_eredge(U, [(596, 420), (608, 420), (608, 306), (598, 306)], dashed=True))  # 伝票 → 取引口座
    ed.append(_eredge(U, [(794, 144), (794, 122)]))                        # 品目 → 品目区分
    ed.append(_eredge(U, [(868, 163), (846, 163)]))                        # ロット → 品目
    ed.append(_eredge(U, [(794, 274), (794, 184)]))                        # 品目×拠点 → 品目
    ed.append(_eredge(U, [(760, 274), (760, 254), (320, 254), (320, 246)]))  # 品目×拠点 → 拠点
    ed.append(_eredge(U, [(900, 274), (900, 228), (832, 228), (832, 184)]))  # 代替 → 品目
    ed.append(_eredge(U, [(744, 361), (732, 361), (732, 172), (742, 172)]))  # 換算・在庫ルール → 品目
    ed.append(_eredge(U, [(422, 274), (422, 246)]))                        # 組織×原価C → 原価センタ
    ed.append(_eredge(U, [(372, 293), (236, 293), (236, 178), (226, 178)]))  # 組織×原価C → 組織
    ed.append(_eredge(U, [(844, 420), (856, 420), (856, 300), (846, 300)]))  # 在庫 → 品目×拠点
    ed.append(_eredge(U, [(868, 438), (846, 438)]))                        # 引当 → 在庫
    ed.append(_eredge(U, [(1042, 448), (1042, 456), (560, 456), (560, 450)]))  # 伝票の連結 → 伝票
    ed.append(_eredge(U, [(800, 456), (800, 450)], crow=False))            # 伝票の連結 → 在庫（分岐）
    ed.append(_eredge(U, [(1166, 342), (1166, 122)], dashed=True))         # 仕訳の決め方 → 勘定科目
    ed.append(_eredge(U, [(1216, 429), (1228, 429), (1228, 101), (1218, 101)], dashed=True))  # 仕訳 → 勘定科目
    # 自己参照: 組織の階層（O12）・取引先どうし（P8）
    ed.append(f'<path d="M150,144 C150,122 198,122 198,142" fill="none" stroke="{M}" stroke-width="1.4" '
              f'marker-end="url(#ar{U})"/>'
              f'<text x="174" y="118" text-anchor="middle" font-size="8.8" fill="{M}">親子 O12</text>')
    ed.append(f'<path d="M506,182 C506,204 530,204 530,184" fill="none" stroke="{M}" stroke-width="1.4" '
              f'marker-end="url(#ar{U})"/>'
              f'<text x="518" y="214" text-anchor="middle" font-size="8.8" fill="{M}">P8</text>')
    g.extend(ed)
    for v in E.values():
        x, y, k, t, s = v[:5]
        g.append(_erbox(x, y, BW, BH, k, t, s, dashed=len(v) > 5))

    # 凡例
    ly = 476
    LEG = [("g", "ゴールデンマスタ（ハブ）"), ("c", "共通コード"), ("t", "共通トランザクション（仮）"),
           ("i", "個別アプリ")]
    lx = 20
    for kind, label in LEG:
        g.append(_data_pill(lx, ly, 20, 14, kind, ""))
        g.append(f'<text x="{lx + 26}" y="{ly + 11}" font-size="10.5" fill="{T}">{label}</text>')
        lx += 170
    g.append(f'<line x1="{lx}" y1="{ly + 7}" x2="{lx + 40}" y2="{ly + 7}" stroke="{M}" stroke-width="1.4" '
             f'marker-end="url(#ar{U})"/>' + _crow((lx, ly + 7), (lx + 40, ly + 7), M) +
             f'<text x="{lx + 48}" y="{ly + 11}" font-size="10.5" fill="{T}">参照（鳥の足 = 多、矢印の先 = 1）</text>')
    lx += 260
    g.append(f'<line x1="{lx}" y1="{ly + 7}" x2="{lx + 34}" y2="{ly + 7}" stroke="{M}" stroke-width="1.4" '
             f'stroke-dasharray="5 4" marker-end="url(#ar{U})"/>'
             f'<text x="{lx + 42}" y="{ly + 11}" font-size="10.5" fill="{T}">個別アプリからの参照（主なもの）</text>')
    g.append(f'<text x="20" y="{ly + 34}" font-size="10" fill="{M}">63 件のうち 57 件を 35 箱に汎化（ID は §3.3）。'
             f'O12・P8 は自己参照の線、O11・P10・I7（個別）は省略、X13 は MDM の外。法人は推奨案で未決（N2）。※ 要判断。'
             f'個別アプリの多くは全社 ID でハブを指すが、矢印は主なものだけ描いた</text>')
    return _svg(W, H, "汎化したデータモデルの全体配置を ER 風に描いた図。横は自社組織・取引先・品目・横断の 4 列、"
                "縦はリファレンス・リソース・関係・ビジネスルール・トランザクションと残高の 5 段。"
                "63 のエンティティのうち 57 件を 35 の箱にまとめ、参照の向きを矢印で示した（鳥の足が多の側）。"
                "会社と取引先はどちらも法人を指す（推奨案 N2）。組織・拠点は会社を、所属は従業員と組織を、組織×原価センタは組織と原価センタを、担当者は取引先を、"
                "取引口座は会社と取引先を、取引条件は取引口座を指す。品目×拠点は品目と拠点を、"
                "換算・在庫ルールは品目を、在庫の移動は品目×拠点を、引当は在庫を指す。伝票の連結は各アプリの伝票と在庫を結ぶ。"
                "ゴールデンマスタはリソースと関係の段に集まり、ビジネスルールの段は多くが個別アプリに残る。",
                "\n  ".join(g))


# ── A-05 ゴールデンマスタの共通の型 ──
def golden_pattern() -> str:
    U = "A5"
    W, H = 1100, 488
    g = [defs(U)]

    def box(x, y, w, h, title, sub, kind="c", sub2=""):
        fill, stroke, sw, dash, fg, _ = DATA_KIND[kind]
        s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" '
             f'stroke-width="{sw}"{dash} filter="url(#sh{U})"/>'
             f'<text x="{x + w/2}" y="{y + 24}" text-anchor="middle" font-size="12.5" font-weight="700" '
             f'fill="{T}">{title}</text>'
             f'<text x="{x + w/2}" y="{y + 43}" text-anchor="middle" font-size="10" fill="{T}">{sub}</text>')
        if sub2:
            s += (f'<text x="{x + w/2}" y="{y + 59}" text-anchor="middle" font-size="9.5" '
                  f'fill="{M}">{sub2}</text>')
        return s

    def lab(x, y, t, anc="middle"):
        return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="9.5" fill="{M}">{t}</text>'

    arrow = f'fill="none" stroke="{M}" stroke-width="1.5" marker-end="url(#ar{U})"'
    # 枠
    g.append(f'<rect x="16" y="44" width="{W - 32}" height="262" rx="12" fill="{BG2}" stroke="{AC}" '
             f'stroke-width="1.4"/>')
    g.append(f'<text x="30" y="64" font-size="11.5" font-weight="700" fill="{AC}">'
             f'hub スキーマ — ゴールデンマスタ（品目の例）</text>')
    g.append(f'<rect x="16" y="326" width="{W - 32}" height="146" rx="12" fill="none" stroke="{BD}" '
             f'stroke-dasharray="6 5"/>')
    g.append(f'<text x="30" y="346" font-size="11.5" font-weight="700" fill="{T}">'
             f'各アプリのスキーマ — アプリだけが使う属性</text>')
    g.append(f'<text x="20" y="28" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'変わらない ID 台帳を中心に置き、変わるもの（版・関係）と区分（共通コード）を外に出す</text>')
    # 1 段目
    g.append(box(40, 92, 200, 70, "コード対応表", "販売の商品コード ↔ 全社 ID", "g", "移行期は必須"))
    g.append(box(310, 92, 200, 70, "ID 台帳", "全社品目 ID・作った日・廃止した日", "g", "中身は変えない"))
    for k in (2, 1):
        g.append(f'<rect x="{590 + 6*k}" y="{92 - 6*k}" width="200" height="70" rx="10" '
                 f'fill="{BG3}" stroke="{BD}"/>')
    g.append(box(590, 92, 200, 70, "版", "名称・基準単位・税区分・JAN", "g", "有効期間 4/1〜（版を足していく）"))
    g.append(box(860, 92, 200, 70, "共通コード", "品目区分・単位・税区分", "c", "区分の名前が変わっても版は直さない"))
    g.append(f'<path d="M240,127 H306" {arrow}/>')
    g.append(lab(273, 120, "対応"))
    g.append(f'<path d="M590,127 H514" {arrow}/>')
    g.append(lab(552, 120, "ID を持つ"))
    g.append(f'<path d="M790,127 H856" {arrow}/>')
    g.append(lab(823, 120, "コード値"))
    # 2 段目
    g.append(box(590, 206, 200, 70, "関係", "ID・ID・種類・有効期間", "g", "品目 × 拠点、代替品など"))
    g.append(box(860, 206, 200, 70, "別の ID 台帳", "拠点・組織・取引先", "g", "同じ型で作る"))
    g.append(f'<path d="M590,241 H490 V166" {arrow}/>')
    g.append(f'<path d="M790,241 H856" {arrow}/>')
    g.append(box(40, 206, 200, 70, "付帯ルール", "単位換算・在庫の管理ルール", "g", "1 件に付く値だけハブ（§3.2）"))
    # アプリ
    apps = [(40, "販売（sales）", "販売単位・標準売価・販売の可否"),
            (390, "生産（production）", "部品表・工順・リードタイム"),
            (760, "拡張（ext）", "顧客が足した項目")]
    for x, t, s in apps:
        g.append(box(x, 372, 300, 70, t, s, "i", "全社品目 ID を外部キーで持つ"))
    g.append(f'<path d="M330,372 V166" {arrow}/>')
    g.append(f'<path d="M410,372 V166" {arrow}/>')
    g.append(f'<path d="M790,372 V318 H455 V166" {arrow}/>')
    g.append(lab(322, 296, "ID 台帳を指す（版は指さない）", "end"))
    return _svg(W, H, "ゴールデンマスタの共通の型。品目を例に、hub スキーマの中心に全社 ID だけを持つ ID 台帳を置く。"
                "名称や税区分などの属性は有効期間つきの版として足していき、版は ID 台帳を指す。"
                "版は区分を共通コードのコード値で持つ。関係は 2 つの ID と種類と有効期間を持ち、別の ID 台帳と結ぶ。"
                "コード対応表は各アプリのコードと全社 ID を結ぶ。販売・生産・拡張の各スキーマは、"
                "アプリだけが使う属性を持ち、版ではなく ID 台帳を外部キーで指す。ハブには品目 1 件に付く付帯ルール（単位換算・在庫の管理ルール）だけを置き、価格表や部品表は各アプリの専用の表にする。",
                "\n  ".join(g))


# ── A-06 ゴールデンマスタか、個別アプリかの判定 ──
def master_decision() -> str:
    U = "A6"
    W, H = 1010, 478
    g = [defs(U)]
    arrow = f'fill="none" stroke="{M}" stroke-width="1.5" marker-end="url(#ar{U})"'

    def q(x, y, t1, t2):
        return (f'<rect x="{x}" y="{y}" width="180" height="70" rx="12" fill="{BG3}" stroke="{BD}" '
                f'stroke-width="1.3" filter="url(#sh{U})"/>'
                f'<text x="{x + 90}" y="{y + 30}" text-anchor="middle" font-size="11.5" font-weight="700" '
                f'fill="{T}">{t1}</text>'
                f'<text x="{x + 90}" y="{y + 50}" text-anchor="middle" font-size="9.5" fill="{M}">{t2}</text>')

    def out(x, y, kind, t1, t2):
        fill, stroke, sw, dash, fg, _ = DATA_KIND[kind]
        return (f'<rect x="{x}" y="{y}" width="180" height="66" rx="10" fill="{fill}" stroke="{stroke}" '
                f'stroke-width="{sw}"{dash}/>'
                f'<text x="{x + 90}" y="{y + 28}" text-anchor="middle" font-size="12" font-weight="700" '
                f'fill="{T}">{t1}</text>'
                f'<text x="{x + 90}" y="{y + 47}" text-anchor="middle" font-size="9.5" fill="{M}">{t2}</text>')

    def yn(x, y, t, anc="start"):
        return (f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="10" font-weight="700" '
                f'fill="{AC2}">{t}</text>')

    g.append(f'<text x="20" y="28" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'最初の問いで「照会だけ・分析だけ」と「アプリごとに別の値」は数えない。数えると、ほとんどのデータがハブに上がる</text>')
    g.append(q(30, 60, "2 つ以上のアプリが", "処理中に同じ値を使うか"))
    g.append(q(280, 60, "日々増える記録か", "受注・在庫の移動など"))
    g.append(q(530, 60, "名寄せが要るか", "またはその 1 件に付く値か"))
    g.append(q(780, 60, "法令や標準で", "決まるか"))
    g.append(q(280, 196, "2 つ以上のアプリが", "書くか（増減させるか）"))
    g.append(f'<path d="M210,95 H276" {arrow}/>' + yn(222, 88, "はい"))
    g.append(f'<path d="M460,95 H526" {arrow}/>' + yn(472, 88, "いいえ"))
    g.append(f'<path d="M710,95 H776" {arrow}/>' + yn(722, 88, "いいえ"))
    g.append(f'<path d="M370,130 V192" {arrow}/>' + yn(378, 166, "はい"))
    # 結果
    g.append(out(30, 340, "i", "個別アプリ", "そのアプリのスキーマ（全社 ID は持つ）"))
    g.append(out(280, 340, "t", "共通トランザクション", "ハブ（仮。Q-40）例: 在庫"))
    g.append(out(530, 340, "g", "ゴールデンマスタ", "ハブ。申請と承認で更新"))
    g.append(out(780, 196, "c", "共通コード（製品共通）", "提供元が全テナントへ配る"))
    g.append(out(780, 340, "c", "共通コード（テナント設定）", "ハブ。顧客が管理画面で設定"))
    g.append(f'<path d="M90,130 V336" {arrow}/>' + yn(98, 240, "いいえ"))
    g.append(f'<path d="M280,231 H160 V336" {arrow}/>' + yn(266, 224, "いいえ", "end"))
    g.append(f'<text x="168" y="300" font-size="9" fill="{M}">ハブには伝票の連結だけ</text>')
    g.append(f'<path d="M370,266 V336" {arrow}/>' + yn(378, 306, "はい"))
    g.append(f'<path d="M620,130 V336" {arrow}/>' + yn(628, 240, "はい"))
    g.append(f'<path d="M870,130 V192" {arrow}/>' + yn(878, 166, "はい"))
    g.append(f'<path d="M960,95 H988 V373 H964" {arrow}/>' + yn(992, 240, "いいえ", "end"))
    g.append(f'<rect x="20" y="424" width="{W - 40}" height="38" rx="10" fill="{BG3}" stroke="{WARN}" '
             f'stroke-dasharray="6 5"/>')
    g.append(f'<text x="36" y="447" font-size="10.5" fill="{T}">1 つのエンティティを丸ごと仕分けるのではない。'
             f'<tspan font-weight="700">属性ごとに同じ問いを当てる</tspan>'
             f'（品目なら、税区分はゴールデン・部品表は個別。§4）</text>')
    return _svg(W, H, "ゴールデンマスタか個別アプリかの判定の流れ。2 つ以上のアプリが業務の処理中に同じ値を使わなければ個別アプリ（照会だけ・分析だけ・アプリごとに別の値は数えない）。"
                "使う場合、日々増える記録なら、2 つ以上のアプリが書くときは共通トランザクション、"
                "書かないときは個別アプリでハブには伝票の連結だけを置く。記録でない場合、"
                "名寄せが要るか、ゴールデンマスタの 1 件に付く値ならゴールデンマスタ。必要がなく、法令や標準で決まるなら"
                "製品共通の共通コード、決まらないならテナント設定の共通コード。属性ごとに同じ問いを当てる。",
                "\n  ".join(g))


# ════════════════════════════════════════════════════════════
# アーキテクチャ 05 データ管理の将来像（A-07 / A-08 / A-09）
# ════════════════════════════════════════════════════════════
# 提供元の色。GitHub=灰 / AWS=accent / Claude=accent2。破線=候補・未提供
VENDOR = {
    "gh": (BG3, T),
    "aws": (f"color-mix(in srgb,{AC} 20%,{BG2})", AC),
    "cl": (f"color-mix(in srgb,{AC2} 18%,{BG2})", AC2),
}


def _vbox(U, x, y, w, h, vendor, title, sub="", sub2="", dashed=False, shadow=True):
    fill, stroke = VENDOR[vendor]
    dash = ' stroke-dasharray="6 4"' if dashed else ""
    sh = f' filter="url(#sh{U})"' if shadow and not dashed else ""
    # 2026-12-17 オーナー指示: 製品の箱には製品のアイコンを付ける（題名から判定）
    ic = guess(re.sub(r"<[^>]+>", "", title)) if w >= 140 else None
    cx = x + w / 2 + (11 if ic else 0)
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill if not dashed else "none"}" '
         f'stroke="{stroke}" stroke-width="1.5"{dash}{sh}/>'
         f'<text x="{cx}" y="{y + (22 if sub else h/2 + 4)}" text-anchor="middle" font-size="12" '
         f'font-weight="700" fill="{T}">{title}</text>')
    if ic:
        s += icon(ic, x + 10, y + (8 if sub else h / 2 - 9), 18)
    if sub:
        s += (f'<text x="{cx}" y="{y + 40}" text-anchor="middle" font-size="9.8" fill="{T}">{sub}</text>')
    if sub2:
        s += (f'<text x="{cx}" y="{y + 55}" text-anchor="middle" font-size="9.2" fill="{M}">{sub2}</text>')
    return s


# ── A-07 データ管理の将来像（全体図） ──
def data_future() -> str:
    U = "A7"
    W, H = 1180, 612
    g = [defs(U)]
    ar = f'fill="none" stroke="{M}" stroke-width="1.5" marker-end="url(#ar{U})"'
    ard = f'fill="none" stroke="{M}" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#ar{U})"'

    def lab(x, y, t, anc="middle", col=None):
        return (f'<text x="{x}" y="{y}" text-anchor="{anc}" font-size="9.5" '
                f'fill="{col or M}">{t}</text>')

    g.append(f'<text x="20" y="22" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'定義の原本は GitHub、意味の台帳は Glue Data Catalog、値の正本は Aurora のハブ。人も AI も同じカタログを見る</text>')
    # GitHub 枠
    g.append(f'<rect x="20" y="60" width="240" height="262" rx="12" fill="none" stroke="{BD}" stroke-width="1.3"/>')
    g.append(f'<text x="34" y="80" font-size="11.5" font-weight="700" fill="{T}">GitHub — 定義の原本</text>')
    g.append(_vbox(U, 34, 92, 212, 50, "gh", "用語集", "Markdown（純売上・ゴールデンマスタ…）"))
    g.append(_vbox(U, 34, 152, 212, 50, "gh", "データの約束ごと", "YAML（データモデルの区分・決める人・正本）"))
    g.append(_vbox(U, 34, 212, 212, 50, "gh", "スキーマの定義", "マイグレーション"))
    g.append(f'<rect x="34" y="274" width="212" height="34" rx="17" fill="{BG2}" stroke="{BD}"/>')
    g.append(f'<text x="140" y="295" text-anchor="middle" font-size="10" font-weight="700" fill="{T}">'
             f'PR で承認（CODEOWNERS = スチュワード）</text>')
    # Actions
    g.append(_vbox(U, 284, 150, 150, 60, "gh", "GitHub Actions", "検査して反映する"))
    g.append(f'<path d="M246,117 H264 V170 H280" {ar}/>')
    g.append(f'<path d="M246,177 H280" {ar}/>')
    g.append(f'<path d="M246,237 H264 V190 H280" {ar}/>')
    # Glue
    gx, gy, gw, gh = 490, 44, 400, 290
    g.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="12" fill="{VENDOR["aws"][0]}" '
             f'stroke="{AC}" stroke-width="1.8" filter="url(#sh{U})"/>')
    g.append(f'<text x="{gx + 16}" y="{gy + 22}" font-size="12.5" font-weight="700" fill="{T}">'
             f'AWS Glue Data Catalog — 意味の台帳</text>')
    g.append(f'<text x="{gx + 16}" y="{gy + 38}" font-size="9.5" fill="{M}">業務文脈・検索は一般提供（32 リージョン。東京は未確認）</text>')
    cells = [("資産（自動検出）", "Aurora の列・制約はプレビュー"), ("用語集", "業務の言葉と定義"),
             ("フォーム", "区分・決める人・正本"), ("参照リンク", "Git の 04-data.md・見本 SQL"),
             ("リネージ", "どこから作られたか"), ("システムテーブル", "SQL で登録漏れを点検")]
    for i, (t, s) in enumerate(cells):
        cx = gx + 16 + (i % 2) * 188
        cy = gy + 52 + (i // 2) * 76
        g.append(f'<rect x="{cx}" y="{cy}" width="178" height="62" rx="9" fill="{BG2}" stroke="{AC}" stroke-width="1"/>')
        g.append(f'<text x="{cx + 89}" y="{cy + 26}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{T}">{t}</text>')
        g.append(f'<text x="{cx + 89}" y="{cy + 45}" text-anchor="middle" font-size="9.6" fill="{M}">{s}</text>')
    g.append(f'<path d="M434,180 H486" {ar}/>')
    g.append(lab(460, 172, "書き込む"))
    # 参照リンクが Git を指す（上を回る）
    g.append(f'<path d="M{gx + 300},{gy} V36 H140 V56" {ard}/>')
    g.append(lab(470, 32, "参照リンクは GitHub の文書を指す"))
    # 使う側
    ux = 930
    g.append(f'<text x="{ux}" y="58" font-size="11.5" font-weight="700" fill="{T}">使う側</text>')
    g.append(_vbox(U, ux, 68, 230, 62, "gh", "人（スチュワード・分析者）", "コンソール・Athena の SQL"))
    g.append(_vbox(U, ux, 146, 230, 62, "cl", "Claude Code + Skill", "SearchAssets → GetAsset → 照会", "re:Invent のデモの形（東京は未確認）"))
    g.append(_vbox(U, ux, 224, 230, 62, "aws", "AWS Context（MCP）", "コンテキストグラフ・出典つきの答え", "", dashed=True))
    g.append(f'<rect x="{ux + 128}" y="276" width="96" height="20" rx="10" fill="{WARN}"/>')
    g.append(f'<text x="{ux + 176}" y="290" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">東京は未提供</text>')
    g.append(f'<path d="M890,99 H926" {ar}/>')
    g.append(f'<path d="M890,177 H926" {ar}/>')
    g.append(f'<path d="M890,255 H926" {ard}/>')
    # データ帯
    g.append(f'<rect x="20" y="372" width="{W - 40}" height="150" rx="12" fill="none" stroke="{BD}" stroke-dasharray="6 5"/>')
    g.append(f'<text x="34" y="392" font-size="11.5" font-weight="700" fill="{T}">データ — 値の正本（AWS・東京を想定）</text>')
    g.append(_vbox(U, 34, 410, 212, 92, "aws", "AWS Entity Resolution", "名寄せの候補を出す", "承認してからハブへ（東京は未確認）", dashed=True))
    g.append(_vbox(U, 296, 410, 270, 92, "aws", "Aurora PostgreSQL", "hub / sales / production / hcm / ext", "データモデルの仕分けどおり"))
    g.append(_vbox(U, 606, 410, 270, 92, "aws", "S3・Iceberg・Redshift", "分析基盤（Q-32）", "Lake Formation で権限・Data Quality で検査"))
    g.append(_vbox(U, 916, 410, 230, 92, "cl", "製品の画面（顧客向け）", "テナントごとの用語・指標", "Q-06・N8。カタログとは別", dashed=True))
    g.append(f'<path d="M246,456 H292" {ard}/>')
    g.append(f'<path d="M359,210 V406" {ar}/>')
    g.append(lab(367, 300, "スキーマを適用", "start"))
    g.append(f'<path d="M520,410 V338" {ar}/>')
    g.append(lab(528, 360, "自動検出", "start"))
    g.append(f'<path d="M720,410 V338" {ar}/>')
    g.append(lab(728, 360, "自動検出", "start"))
    # 凡例
    ly = 548
    lx = 20
    for v, t in [("gh", "GitHub ／ 人"), ("aws", "AWS"), ("cl", "Claude ／ 製品")]:
        fill, stroke = VENDOR[v]
        g.append(f'<rect x="{lx}" y="{ly}" width="22" height="16" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
        g.append(f'<text x="{lx + 30}" y="{ly + 12}" font-size="10.5" fill="{T}">{t}</text>')
        lx += 150
    g.append(f'<rect x="{lx}" y="{ly}" width="22" height="16" rx="5" fill="none" stroke="{M}" stroke-dasharray="4 3"/>')
    g.append(f'<text x="{lx + 30}" y="{ly + 12}" font-size="10.5" fill="{T}">破線 = 候補・未提供・別の仕組み</text>')
    g.append(f'<text x="20" y="{ly + 40}" font-size="10" fill="{M}">どれも決定ではない。'
             f'データ管理の段階 1（GitHub と Claude Code）は AWS の環境（D-12）を待たずに始められる</text>')
    return _svg(W, H, "データ管理の将来像。GitHub に用語集・データの約束ごと・スキーマの定義を置き、PR でスチュワードが承認する。"
                "GitHub Actions が検査して、AWS Glue Data Catalog に用語・フォーム・参照リンクを書き込み、Aurora にスキーマを適用する。"
                "Glue Data Catalog は Aurora と分析基盤から資産を自動で取り込み（Aurora のテーブルの中身はプレビュー）、用語集・フォーム・参照リンク・リネージ・"
                "システムテーブルを持つ。参照リンクは GitHub の文書を指す。人はコンソールと SQL で、Claude Code は Skill を読んで"
                "検索 API で同じカタログを使う。AWS Context は東京リージョンで提供されていないため破線。AWS Entity Resolution は"
                "名寄せの候補を出す役で、東京で使えるかは未確認。顧客向けの用語・指標は製品の画面に別に持つ。", "\n  ".join(g))


# ── A-08 データモデルの 1 行がカタログでどう見えるか ──
def catalog_asset() -> str:
    U = "A8"
    W, H = 1120, 560
    g = [defs(U)]
    ar = f'fill="none" stroke="{M}" stroke-width="1.4" marker-end="url(#ar{U})"'
    g.append(f'<text x="20" y="24" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'データモデルの表の列は、そのままカタログのフォームと用語になる（品目 I3 の例。テーブル名は仮）</text>')
    # 左: データモデルの行
    g.append(f'<rect x="20" y="44" width="300" height="490" rx="12" fill="{BG2}" stroke="{BD}"/>')
    g.append(f'<text x="36" y="68" font-size="12" font-weight="700" fill="{T}">データモデル §3.3 の 1 行（I3 品目）</text>')
    ROWS = [("区分", "ゴールデン"), ("決める（業務）", "マスタ管理が採番"), ("正本", "ハブ"),
            ("使うアプリ", "全アプリ"), ("履歴", "有効期間"), ("範囲", "テナント"),
            ("用語（データモデル §7）", "ゴールデンマスタ・全社 ID"), ("判定の理由（§3.2・§4）", "本文"),
            ("照会の規則（§2.2）", "基準日を付ける")]
    ys = []
    for i, (k, v) in enumerate(ROWS):
        y = 84 + i * 48
        ys.append(y + 18)
        g.append(f'<rect x="34" y="{y}" width="272" height="36" rx="7" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="44" y="{y + 15}" font-size="9.5" fill="{M}">{k}</text>')
        g.append(f'<text x="44" y="{y + 30}" font-size="11" font-weight="700" fill="{T}">{v}</text>')
    # 右: カタログの資産カード
    cx, cy, cw, ch = 420, 44, 680, 490
    g.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="{VENDOR["aws"][0]}" '
             f'stroke="{AC}" stroke-width="1.8" filter="url(#sh{U})"/>')
    g.append(f'<text x="{cx + 20}" y="{cy + 28}" font-size="13.5" font-weight="700" fill="{T}">hub.item_version</text>')
    g.append(f'<text x="{cx + 190}" y="{cy + 28}" font-size="10" fill="{M}">資産の種類 amazon.rds::Table（Aurora から自動検出。プレビュー）</text>')
    g.append(f'<text x="{cx + 20}" y="{cy + 48}" font-size="10" fill="{T}">説明: 全社品目の属性。有効期間つきの版。'
             f'<tspan font-weight="700">販売価格・部品表はここに無い</tspan>（各アプリ）</text>')

    def sect(y, h, title):
        return (f'<rect x="{cx + 16}" y="{y}" width="{cw - 32}" height="{h}" rx="9" fill="{BG2}" stroke="{B}"/>'
                f'<text x="{cx + 30}" y="{y + 19}" font-size="10.5" font-weight="700" fill="{AC}">{title}</text>')
    # フォーム
    fy = cy + 62
    g.append(sect(fy, 196, "フォーム「MDM 台帳」（スチュワードが入れる）"))
    FORM = [("区分", "ゴールデンマスタ"), ("スチュワード", "マスタ管理"), ("正本", "ハブ（hub スキーマ）"),
            ("使うアプリ", "全アプリ"), ("履歴", "有効期間"), ("範囲", "テナント")]
    for i, (k, v) in enumerate(FORM):
        y = fy + 30 + i * 27
        g.append(f'<text x="{cx + 34}" y="{y + 12}" font-size="10" fill="{M}">{k}</text>')
        g.append(f'<rect x="{cx + 150}" y="{y}" width="230" height="20" rx="5" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="{cx + 158}" y="{y + 14}" font-size="10.5" font-weight="700" fill="{T}">{v}</text>')
    g.append(f'<text x="{cx + 400}" y="{fy + 48}" font-size="9.5" fill="{M}">自動で入るもの（プレビュー）</text>')
    for i, t in enumerate(["列・型・主キー・外部キー", "制約・インデックス", "行レベルセキュリティの設定"]):
        g.append(f'<text x="{cx + 400}" y="{fy + 70 + i * 20}" font-size="10" fill="{T}">・{t}</text>')
    # 用語
    ty = fy + 206
    g.append(sect(ty, 58, "用語集"))
    lx = cx + 34
    for t in ["ゴールデンマスタ", "全社 ID", "品目", "有効期間"]:
        w = 18 + len(t) * 11
        g.append(f'<rect x="{lx}" y="{ty + 28}" width="{w}" height="20" rx="10" fill="color-mix(in srgb,{AC} 24%,{BG2})" stroke="{AC}"/>')
        g.append(f'<text x="{lx + w/2}" y="{ty + 42}" text-anchor="middle" font-size="10" font-weight="700" fill="{T}">{t}</text>')
        lx += w + 8
    # 参照リンク
    ry = ty + 68
    g.append(sect(ry, 74, "参照リンク（AI エージェントが読む）"))
    g.append(f'<text x="{cx + 34}" y="{ry + 40}" font-size="10.5" fill="{T}">・GitHub の docs/erp/architecture/04-data.md（§3.2 判定の理由・§4.1 属性の割り振り）</text>')
    g.append(f'<text x="{cx + 34}" y="{ry + 60}" font-size="10.5" fill="{T}">・基準日を付けて版を引く見本の SQL</text>')
    # リネージ
    ly2 = ry + 84
    g.append(sect(ly2, 50, "リネージ"))
    g.append(f'<text x="{cx + 34}" y="{ly2 + 38}" font-size="10.5" fill="{T}">'
             f'ハブの API → hub.item_version → 分析基盤の品目（取り込みの方式は Q-32）</text>')
    # 対応の矢印
    mapping = [(0, fy + 40), (1, fy + 67), (2, fy + 94), (3, fy + 121), (4, fy + 148), (5, fy + 175),
               (6, ty + 38), (7, ry + 36), (8, ry + 56)]
    for i, ty2 in mapping:
        y0 = ys[i]
        mid = 360 + (i % 3) * 14
        g.append(f'<path d="M306,{y0} H{mid} V{ty2} H{cx + 26}" {ar} stroke-opacity="0.7"/>')
    return _svg(W, H, "データモデルの 1 行がカタログでどう見えるか。品目 I3 を例に、データモデルの表の区分・決める人・正本・使うアプリ・履歴・範囲を、"
                "Glue Data Catalog の資産 hub.item_version（Aurora から自動検出したテーブル。この取り込みはプレビュー。名前は仮）のフォーム「MDM 台帳」の項目に写す。"
                "列・制約・行レベルセキュリティの設定は自動で入る。データモデルの用語は用語集に、判定の理由と照会の規則は"
                "GitHub の 04-data.md と見本の SQL への参照リンクにする。リネージはハブの API から分析基盤までをつなぐ。",
                "\n  ".join(g))


# ── A-09 段階 — いつ何を使うか ──
def future_stages() -> str:
    U = "A9"
    W, H = 1100, 404
    g = [defs(U)]
    LX, CW, TOP, RH = 150, 312, 74, 86
    STAGES = [("データ管理の段階 1", "事前整理中（〜1 月）"), ("データ管理の段階 2", "検証環境"), ("データ管理の段階 3", "本番・製品機能")]
    LANES = [("GitHub", "gh"), ("AWS", "aws"), ("Claude", "cl")]
    CELLS = {
        (0, 0): [("用語集・約束ごとの YAML", False), ("PR + CODEOWNERS で承認・Actions で検査", False)],
        (0, 1): [("Actions から Glue へ書き込み", False)],
        (0, 2): [("申請の受付を Issues か画面か", True)],
        (1, 0): [("（使わない）", None)],
        (1, 1): [("Glue 自動検出・業務文脈", False), ("システムテーブルで点検", False)],
        (1, 2): [("Entity Resolution で名寄せ", True), ("AWS Context（東京提供後）", True)],
        (2, 0): [("Claude Code の Skill で YAML を読む", False)],
        (2, 1): [("Skill で Glue の検索 API", False)],
        (2, 2): [("スチュワード補助のエージェント", True), ("顧客向けの用語・指標（Q-06）", True)],
    }
    g.append(f'<text x="20" y="26" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'データ管理の段階 1 は GitHub と Claude Code だけで始められる。AWS の製品はデータ管理の段階 2 から（AWS の検証環境ができてから。D-12）</text>')
    for si, (s, sub) in enumerate(STAGES):
        x = LX + CW * si
        g.append(f'<rect x="{x + 4}" y="40" width="{CW - 8}" height="28" rx="7" fill="{BG3}" stroke="{BD}"/>')
        g.append(f'<text x="{x + CW/2}" y="58" text-anchor="middle" font-size="11.5" fill="{T}">'
                 f'<tspan font-weight="700">{s}</tspan>　{sub}</text>')
    for li, (lname, v) in enumerate(LANES):
        y = TOP + li * (RH + 8)
        fill, stroke = VENDOR[v]
        g.append(f'<rect x="20" y="{y}" width="{W - 40}" height="{RH}" rx="10" fill="none" stroke="{B}"/>')
        g.append(f'<rect x="20" y="{y}" width="118" height="{RH}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
        g.append(f'<text x="79" y="{y + RH/2 + 5}" text-anchor="middle" font-size="12.5" font-weight="700" fill="{T}">{lname}</text>')
        for si in range(3):
            items = CELLS[(li, si)]
            x = LX + CW * si + 10
            for k, (t, dashed) in enumerate(items):
                py = y + 12 + k * 36
                if dashed is None:
                    g.append(f'<text x="{x + 6}" y="{py + 18}" font-size="10.5" fill="{M}">{t}</text>')
                    continue
                dash = ' stroke-dasharray="5 4"' if dashed else ""
                g.append(f'<rect x="{x}" y="{py}" width="{CW - 28}" height="28" rx="8" '
                         f'fill="{"none" if dashed else fill}" stroke="{stroke}" stroke-width="1.3"{dash}/>')
                g.append(f'<text x="{x + 10}" y="{py + 18}" font-size="10.5" font-weight="{400 if dashed else 700}" '
                         f'fill="{T}">{t}</text>')
    by = TOP + 3 * (RH + 8) + 4
    g.append(f'<text x="20" y="{by + 12}" font-size="10" fill="{M}">破線 = 条件つき（東京での提供・費用の試算・Q-06 などが先）。'
             f'時期はすべて案で、合意していない</text>')
    return _svg(W, H, "データ管理の段階。段階 1（事前整理中）は GitHub に用語集と約束ごとの YAML を置き、Actions で検査し、"
                "Claude Code の Skill で読む。AWS は使わない。段階 2（検証環境）は Actions から Glue Data Catalog へ書き込み、"
                "自動検出と業務文脈、システムテーブルでの点検を使い、Claude Code の Skill から Glue の検索 API を呼ぶ。"
                "段階 3（本番・製品機能）は条件つきで、Entity Resolution での名寄せ、東京で提供された後の AWS Context、"
                "スチュワード補助のエージェント、顧客向けの用語・指標を検討する。", "\n  ".join(g))


# ════════════════════════════════════════════════════════════
# 差し込み
# ════════════════════════════════════════════════════════════
# ════════════════════════════════════════════════════════════
# アーキテクチャ 06 AI 駆動開発の将来像（A-10 / A-11 / A-12）
# ════════════════════════════════════════════════════════════
def _num(x, y, n, col=None):
    col = col or AC2
    return (f'<circle cx="{x}" cy="{y}" r="9" fill="{col}"/>'
            f'<text x="{x}" y="{y + 3.6}" text-anchor="middle" font-size="10" font-weight="700" '
            f'fill="var(--bg)">{n}</text>')


# ── O-09 インプリメント設計の親とサブ ──
O09_DRAWIO = ERP / "drawio/o-09-implementation-map.drawio"
O09_LABEL = ("インプリメント設計の構成。親のシステムインプリメント設計（目指す姿・必要な仕組み 35 項目・現状・作る順・完了判定）の下に、"
             "3 つのまとまりでサブ設計 10 本を置く。AI 駆動開発: 01 環境（Claude Code）、02 知識からの生成（知識の正本と、過去の受託・SES の知識の取り込みを含む）、"
             "08 エージェントチームとハーネス（要件定義・設計・実装の 3 チーム）、09 BDD のループ（Gherkin の仕様書から E2E とエビデンスまで）、10 ハーネスの知見集（汎用版と試しの案件で分かったこと）。"
             "ソリューション: 03 GitHub、04 クラウド（AWS / Vercel）。プロダクトと周辺: 05 プロダクトの標準、06 ドキュメント生成、07 顧客改修受付。"
             "各箱に扱う仕組みの ID を添えている。")


# ── A-10 AI 駆動開発のブループリント ──
# 原本は draw.io（docs/erp/architecture/drawio/a-10-blueprint.drawio）。人が draw.io で直し、ここで SVG にする。
N01_DRAWIO = ERP / "drawio/n-01-pre-project-plan.drawio"
N01_LABEL = ("事前整理の週次計画（12/16〜1/29）。週は矢羽で、P1 12/16〜18、P2 12/21〜25、年末年始 12/28〜1/4（休みと仮定）、P3 1/5〜8、P4 1/12〜15、P5 1/18〜22、P6 1/25〜29、右端が 2 月の PJ 開始。"
             "行は柱 1 企画（期限が 12/12 の未決 7 件の確認、背景・競合・ターゲット、価格と開発・運用費の試算、目標シナリオとブランディング、マーケティングとロードマップ、通し読み）、"
             "柱 2 アーキ（共通トランザクションとサービス HUB 2 案、全体図の更新と MDM の入口、スタックの前提と論点の起票、食い違いの反映、整合の確認、通し読み）、"
             "柱 3 インプリ（位置づけの案、穴の明示、小さな試行は任意、素案の確定、通し読み）、オーナーの判断（比較の観点と重みとリアルタイムの線 N20、ターゲット（D-16 で決定）と削除の扱い N22、課金単位とクラウドと HUB の方式 N21・N25、価格 Q-14、MVP の範囲、2 月の入口）。"
             "灰の矢印は柱の中の流れ。青は柱をまたぐ依存で、HUB 2 案の比較から観点と重みの判断へ、スタックの前提から穴の明示へ。"
             "橙はオーナーの判断が効く先で、費用の試算から HUB の方式の判断へ、その判断から食い違いの反映へ、ターゲットから目標シナリオ・ブランディングへ、価格からマーケティングへ、MVP の範囲から素案の確定へ。緑は各行の通し読みから 2 月へ。")
A16_DRAWIO = ERP / "architecture/drawio/a-16-hub-extend.drawio"
A16_LABEL = ("案 A 今のハブを広げる。利用者は画面から業務アプリ（販売・生産・店舗・購買・会計・HCM・勤怠・経費・明細）を使う。販売・生産・店舗・購買は同期 API でハブサービスの共通トランザクションのモジュール（在庫の照会・引当・移動・ロット、与信は候補）を呼び、"
             "HCM は発令でマスタを更新し、仕訳ゲートウェイはイベントで会計へ仕訳を渡す。ハブには採番・伝票の連結・承認（候補）・操作の記録（候補）・イベントの送り出しもある。デプロイは 1 つで、Aurora の 1 クラスタにハブとアプリのスキーマが同居し、"
             "ハブの中（在庫・引当・与信）は 1 トランザクションにできるが、受注と引当は別のトランザクション。ハブが止まると登録・変更（採番・引当・移動・与信）と、それを使う受注が止まる。配信方式の段階 1 では、照会は hub の直接読みで続く。外部向けの入口は未整理。"
             "同期 API は HTTPS と JSON（REST）、契約は OpenAPI、利用者の JWT（Cognito）。ハブは Python と ASGI で ECS Fargate に置く仮置き。スキーマは hub・sales・production・hcm・accounting で、店舗・購買は未割当。")
A17_DRAWIO = ERP / "architecture/drawio/a-17-service-hub.drawio"
A17_LABEL = ("案 B 共通ごとにサービスに分け、入口を置く（元の名前はサービス HUB 層を新設）。業務アプリ（会計はイベントで受けるだけ）と外部は API の入口（認証・認可・流量の制御・操作の記録・API の版）を同期 API で呼ぶ。入口の後ろに在庫サービス・引当サービス・与信サービス（候補）・承認サービス（候補）・ハブサービス（MDM）・仕訳ゲートウェイが並び、"
             "サービスの間はイベントの通り道でつながり、仕訳ゲートウェイは通り道からイベントを受けて会計へ渡す。Aurora はサービスごとにスキーマ（または DB）を分け、サービスをまたいで 1 つのトランザクションにはできない。影響を分けられるが入口が止まると全部止まる。入口の候補は自前の API ゲートウェイ（ECS）・Amazon API Gateway の HTTP API・ALB だけ、後ろのサービスへは ECS Service Connect か内部 ALB（候補）。")
A18_LABEL = ("取引を許容する遅れで 4 段に並べた図。即時（操作の応答の中、目安 1 秒）は在庫の照会・引当・移動・ロット、与信（候補）、採番、承認の受付（候補）で、同期 API。"
             "分は受注の確定・出荷の確定・伝票の連結・操作の記録（候補）でイベント。時間は請求・発注・受入・POS の売上・仕訳・入金・経費でイベント（会計へは仕訳ゲートウェイの 1 経路）。"
             "日次以降は製造原価・所要量計算・勤怠の締め・給与で、定時の処理・ファイルまたは締めのイベント。与信と承認は §3.3 では個別（P12）・要判断（N3）、操作の記録は §3.3 の 63 件に無い候補。線 1〜3 の位置は案。")
A18_DRAWIO = ERP / "architecture/drawio/a-18-latency-map.drawio"
A21_DRAWIO = ERP / "architecture/drawio/a-21-sync-api-tech.drawio"
A21_LABEL = ("同期 API の技術の候補を 7 段の矢羽で並べた図。推しまたは仮置きの経路は、利用者の画面 → HTTPS と JSON の REST（契約は OpenAPI）→ Cognito が発行した利用者の JWT → "
             "自前の API ゲートウェイ（ECS Fargate・Python、インフラ構成の仮置き、CloudFront と ALB の後ろ）→ 業務アプリ（Python と ASGI、生産管理は Java の仮置き）→ 案 A では業務アプリがハブを入口を通さず直接呼ぶ → Aurora PostgreSQL（RLS）。"
             "候補は、外部と定時の処理、gRPC と GraphQL、サービス間の OAuth 2.0 client credentials と IAM 署名、Amazon API Gateway の HTTP API（インフラ構成 §9 で一度不採用）と ALB だけ、案 B の入口を通す呼び出しと ECS Service Connect か内部 ALB、RDS Proxy。"
             "どの技術でも決めること: 版、冪等キー、時間切れと再試行、基準日、相関 ID、エラーの形。AWS の仕様と費用は公式で未確認。")
A22_DRAWIO = ERP / "architecture/drawio/a-22-transaction-model.drawio"
A22_LABEL = ("取引テーブルの汎化の素案。上の段は汎化した取引で、取引ヘッダ（取引 ID・テナント・種類・Who・When・Where・Why・状態、追記のみ）と取引明細（What・FromWhere・ToWhere・How は数量などお金以外・How much はお金）。"
             "残高は明細の集計、伝票の連結は元と先の取引を結ぶ。中の段は 4 つの種類で、約定・移動・金銭・記録がそれぞれ上の列を引き継ぎ固有の列を足す。"
             "下の段は各アプリの個別テーブルで、約定は受注・発注・引当・与信の消費、移動は在庫の移動・出荷・受入・製造の実績、金銭は請求・入金と消込・経費精算・給与・仕訳・POS の売上、記録は勤怠・承認・操作の記録・評価。"
             "右に受注のテーブルへ 7W2H を当てた例。汎化は列の名前と意味を揃える論理の汎化で、物理の表は各アプリに置く。")
A23_DRAWIO = ERP / "architecture/drawio/a-23-service-data-hub.drawio"
A23_LABEL = ("サービス HUB とデータ HUB のオーナーのイメージ。利用者と外部は業務アプリ（販売・生産・店舗・購買・会計・HCM・勤怠・経費・明細）を使い、各アプリは自分のデータを持ち取引の正本はアプリ（D-14）だが、アプリ同士は直接つながない。"
             "サービス HUB は複数のアプリが使い、アプリごとに持つと絡まる共通を整理する中継点で、筆者の当てはめでは SCM の共通（在庫の照会・引当・在庫の移動・ロット）と取引の共通（与信・採番・承認の受付）、アプリ間の中継を持ち、同期 API で呼ばれる。"
             "会計は同期 API を呼ばず、仕訳ゲートウェイからイベントで仕訳を受ける。確定した取引とサービス HUB の結果は、イベントと定時の同期で時間または日次にデータ HUB へ送られる。データ HUB はマスタ（MDM）・トランザクション・伝票の連結・履歴を持つ唯一の正式データ（両方で持つデータは完全な正本 D-13、マスタも置くのは解釈で N26、取引はアプリから同期した写し D-14、残すのは業務ロジックの結果だけ D-15）で、マスタを各アプリへ配信し、分析・AI・BI が読む。"
             "下段は持つ場所の 3 区分の案で、サービス HUB だけ（採番の連番・冪等キー・流量と認可の状態・中継の送り状態）、両方（在庫の数・引当・ロット・与信の残り・承認の途中。いまの値はサービス HUB、正式はデータ HUB）、データ HUB だけ（マスタのゴールデン・個別アプリの確定取引・伝票の連結・操作の記録・履歴・残高の集計）。"
             "右上は 7 アプリを直接つなぐと 21 本、サービス HUB を通すと 7 本という比較。SoE と SoR はオーナーの言葉からの解釈。")
A19_DRAWIO = ERP / "architecture/drawio/a-19-system-layers.drawio"
A20_DRAWIO = ERP / "architecture/drawio/a-20-growthnow-overview.drawio"
A20_LABEL = ("GrowthNow 全体イメージ詳細。ブループリントの並びで、上からユーザー企業（A〜E 社と AI、市場は法人 233 万社・企業 163 万社・労働者 7,000 万人）、"
             "標語の帯「すべてのユーザー企業における様々な成長を GrowthNow と AX 化にてフルサポート」、"
             "AX 化の段（AX コンサルティング、黄色の AI エージェント・AI フリー開発は Claude Code で実施し知識は AWS 側に持つ（AI 駆動開発の将来像では原本は GitHub）、製品内の AI エージェントも Claude Code・Claude に寄せる（D-11。経路は未決）、BI ツール不要・コンサル不要、キントーン化（顧客がアプリを改修できる仕組み）、ユーザー固有アドオン環境、公開 API、D365 と SAS の比較）、"
             "GrowthNow 本体（全業務アプリと全データを保有。本番は AWS（D-12）。入口は画面・企業 SSO・テナント方式・ツールと API ゲートウェイ。業務アプリは ERP の販売管理 Python・生産管理 Java（OpenJDK のアイコン）と仮置き・店舗・購買、会計、HCM・GW の人事労務・評価・給与・タレントマネジメント、勤怠・経費・明細。"
             "サービス HUB（SoE・リアルタイムの中継点。方式は N21）は同期 API・共通トランザクション・イベント・仕訳ゲートウェイで、アプリどうしは直接つながずここを通す。データ HUB（SoR・唯一の正式データ）は業務ロジックの結果だけを残し（D-15）、両方で持つデータは完全な正本（D-13）、取引の正本はアプリで結果を同期する（D-14。間隔は N27）。マスタも置くのは データの置き場所と管理 §1.0 からの解釈（登録の場所は N26）。ハブサービス（MDM）と Aurora PostgreSQL（置き場所は N27）。分析・活用（将来）は S3 データレイク、Redshift、組み込み BI、Glue Data Catalog、S3 Object Lock。横断 3 帯）、"
             "データモデル（縦 5 段 × 横 4 列。ゴールデンマスタと共通トランザクションに印）、AI 駆動開発（人 → Claude Code → GitHub → GitHub Actions → AWS（G3 で定義の同期先）と、行き来する札 8 種、還流。過去の受託・SES の業務知識を Claude Code が読む（請負・受託・SES の段から紫の点線））、"
             "開発 / インフラ環境（AWS は本番（D-12）、OS・ミドルは Ubuntu（Linux）と仮置き、開発環境で Docker、GitHub、Claude Code、Vercel は PoC 段階、PostgreSQL、Python、Java（OpenJDK のアイコン））、請負・受託・SES（ERP カスタマイズ、AX マイグレーション、他新規開発、SES、AI 受託開発。将来の移行として GrowthNow 本体と AX コンサルティングへ緑の点線）。"
             "右の列は現状クラウドサービス 6 億（@400 円/月。年額かは未確認）・830 社・18 万 Lic（勤怠・経費・明細から矢印）、目標 120 億 / 5 年以内、収益源 4 つ。")
A19_LABEL = ("システム構成のレイヤー。上から L1 利用者接点（社員・店舗スタッフの画面、顧客企業の利用者の企業 SSO、外部システム・取引先）、"
             "L2 拡張・自動化（顧客改修機構、ノーコード設定、AI エージェントは Claude（D-11、経路は未決）。本体の外側）、入口バーの API ゲートウェイ（同期の単一入口。認証・監査・課金計測。自作の薄い層と仮置きで、前段は CloudFront・ALB、認証は Cognito）、"
             "L3 業務アプリ（販売管理は既存ベータで Python、生産管理は既存 PoC で Java と仮置き、店舗管理・購買は未確認で Q-31、HCM は既存、勤怠・経費・明細と会計は群の分け方が仮で Q-39）、"
             "L4 サービス HUB（SoE、方式は N21。同期 API の受け口、共通トランザクション〈在庫の照会・引当・移動・ロット、採番。与信・承認は候補〉、イベントの中継〈Outbox から EventBridge・SQS、仮置きで Q-34〉、仕訳ゲートウェイ、取込。アプリどうしは直接つながずここを通す）、"
             "L5 データ基盤（Aurora PostgreSQL 1 クラスタは仮置きで N27。3 区画で、各アプリのスキーマ sales・production・hcm・accounting は取引の正本〈D-14〉、店舗・購買・勤怠・経費・明細のスキーマは未割り当て、"
             "サービス HUB のデータは integration と在庫のいまの値・採番の連番・冪等キー〈置き場所は N27〉、hub がデータ HUB〈SoR〉でゴールデンマスタ〈登録の場所は N26〉と「両方」で持つデータの正本〈D-13〉と業務ロジックの結果〈D-15〉、ほかに顧客が足した項目の ext）、"
             "L6 分析・活用（S3 データレイク、Glue Data Catalog は意味の台帳で原本は GitHub〈N7〉、Redshift Serverless）、L7 実行基盤（本番 AWS〈D-12〉。ECS on Fargate〈コンテナの土台は Ubuntu と仮置き〉、Lambda、EventBridge と SQS、S3・Secrets・KMS、PoC 段階の Vercel）。"
             "右に横断 3 帯（A 認証・認可・テナントは L1 で識別・入口で確定・L5 で RLS、B 監査・記録・法令、C 運用）。"
             "線は L1 と L2 から入口へ、入口から各アプリへ、アプリと自分のスキーマの読み書き、生産管理から同期 API の受け口を経て共通トランザクションへ、共通トランザクションからサービス HUB のデータへ、"
             "hub から業務アプリへのマスタの配信〈L4 を通らない。配信方式の段階 1 は各アプリが hub を直接読む〉、各アプリのスキーマとサービス HUB のデータから hub への同期〈D-14・D-13〉、"
             "イベントの中継から仕訳ゲートウェイを経て accounting へ、hub から S3 データレイクへのコピー。下の注記に、L4・L5 の詳細はサービス HUB とデータ HUB（図 A-23）である旨。")
B13_DRAWIO = ERP / "basics/drawio/b-13-metadata-hub.drawio"
B13_LABEL = ("メタデータハブの全体像（re:Invent 2026 ANT313 の記事から）。上に 3 つの役割（管理者・データスチュワード・利用者）。"
             "左のデータのある場所（AWS のサービスと、Snowflake・Databricks の外部カタログ）から、自動検出と接続による定期同期（デモでは毎日）で AWS Glue Data Catalog に情報が集まる。"
             "カタログにはテクニカルメタデータ・ビジネスメタデータ・リネージ・参照リンクが入り、システムテーブルを SQL で点検できる。"
             "スチュワードが業務の意味を足し（Enrich）、分析担当は業務の言葉で検索し（Discover）、AI エージェントの Claude Code は参照リンクの見本の SQL をたどる（Power Agents）。"
             "カタログに入るのはメタデータだけで、データを読む権限は元のサービス側で管理する。")
B14_DRAWIO = ERP / "basics/drawio/b-14-claude-demo.drawio"
B15_DRAWIO = ERP / "basics/drawio/b-15-agent-data-foundation.drawio"
B15_LABEL = ("エージェントのためのデータ基盤（AWS ブログ 2026-12-15、re:Invent 2026）。上に記事の問題意識: エージェントは人と違い、マシンの速さで DB を作りスキーマを変え、1 つの質問が数百のクエリになり得て、データの意味を知る必要がある。"
             "3 つの分野。データベース: Aurora PostgreSQL のブランチング、データグループ、データベースクラスターグループ、S3 Tables との統合（いずれもプレビュー）。"
             "分析: DuckDB を搭載した Athena と DuckDB Scales（プレビュー）、EMR と Redshift への組み込み（予定）。"
             "ビジネスの文脈: AWS Context（一般提供。東京には無い。使うほど賢くなる、IAM の継承と根拠の追跡）、オントロジーと他社カタログと自動検出（プレビュー）、Context for Code（予定）。"
             "下段は GrowthNow で当たる場所（筆者の考え）: テナント分離と AI 駆動開発とデータ HUB の抽出、分析基盤の比較、知識を Markdown とスキルで持つ今の形。")
B14_LABEL = ("デモ: Claude Code が先四半期の純売上高を地域別に答えるまで。① 質問、② カタログの使い方を書いたスキルを読む、③ SearchAssets で検索、"
             "④ GetAsset で財務部門が認定した prod_txn_fact_v2 の詳細を取る、⑤ 参照リンクから見本の SQL を読む、⑥ Athena で集計、⑦ 根拠を添えて回答。"
             "候補の revenue_final・mktg_revenue_attribution・revenue_do_not_use は理由つきで見送った。数字はデモ用。")
A13_DRAWIO = ERP / "architecture/drawio/a-13-aurora-glue-entry.drawio"
A13_LABEL = ("Aurora と Glue Data Catalog への入口と経路（素案）。入口は 5 つ。① 構造（版番号つき SQL）・② リファレンス値・③ 意味（用語集・フォーム・参照リンク）は"
             "GitHub が原本で、同じ PR で審査し、マージ後に Actions の deploy-db と sync-catalog が OIDC で環境ごとの IAM ロールを引き受ける。"
             "Aurora は隔離サブネットにあり外と通信しないため、deploy-db は ECS の 1 回実行タスクを動かし、タスクが DDL を当ててからリファレンス値を upsert する。"
             "Glue は VPC の外の API なので sync-catalog が直接書く。技術メタは Glue が Aurora から自動検出する（プレビュー、破線）。"
             "④ 業務の値は画面・API から業務アプリとハブサービスを通って、⑤ 初期移行は S3 取込バケットと取込ワーカーを通って Aurora に入る。④⑤ は GitHub を通さない。")
A14_DRAWIO = ERP / "architecture/drawio/a-14-schema-release.drawio"
A14_LABEL = ("スキーマ変更を反映する順番（素案）。列は ① PR・② 開発・③ 検証・④ 本番・⑤ 点検、行は人・GitHub Actions・Aurora・Glue Data Catalog。"
             "PR はアーキ担当とスチュワードが承認し、validate が使い捨ての PostgreSQL に全版を当て直す。マージで開発に自動適用し、"
             "検証と本番は承認者が承認してから適用する。本番は適用前にスナップショットを取り、全テナントに同時に効く。各環境で DB が成功してからカタログを同期し、"
             "最後にシステムテーブルでフォームの無い表を抜き出してスチュワードが直す。下段は変え方で、拡張・移行・縮約の 3 回に分け、本番で戻す版は流さない。")
A15_DRAWIO = ERP / "architecture/drawio/a-15-where-managed.drawio"
A15_LABEL = ("どこで何を管理するか。置き場所は 4 つ。製品共通には法令・標準で決まるコード（通貨・国・税率・祝日）と、標準を配って顧客が足すコードの標準部分。"
             "ハブ（hub スキーマ・ハブサービス）にはゴールデンマスタ 23 件（自社組織・取引先・品目・コード対応表）、共通コード（テナント設定）、"
             "共通トランザクション（在庫の移動と残高・伝票の連結など）が入る。各アプリのスキーマには個別の 21 件（販売・購買・生産・店舗・HCM・会計）。"
             "ハブの外は認証基盤の利用者・権限。各アプリはハブの API で書き、ハブの値は読み取り専用で読む。")
A10_DRAWIO = ERP / "architecture/drawio/a-10-blueprint.drawio"
A10_LABEL = ("AI 駆動開発のブループリント。縦に観点（人・AI＝Claude Code・ソリューション＝GitHub と AWS）、"
             "横に段階（1 依頼する、2 知識を読む、3 作る、4 確かめる、5 決める、6 反映・還流、7 運用する）を取った表。"
             "PM が Issue に書き、Skill が Issue と knowledge/ を読み、Subagent がデータモデル案と構成案を作り PR を出す。"
             "Actions が検査 V1〜V8 と L2 を走らせ、人が結果を読んで承認するか差し戻す。差し戻しは AI が直して同じ PR に push する。"
             "承認はルールセットと CODEOWNERS で必須にし、main にマージされた差分が knowledge/ に還流して次の案件で読まれる。"
             "Subagent は構成と一緒に IaC も書き、Actions が IaC の差分を出し、承認されたものを AWS の環境へ反映する（検証環境から）。"
             "7 運用するでは、AWS Ops Agent と Claude Code が CloudWatch・CloudTrail などの環境のデータを読み取りで読み、障害の原因と予防策を出して人へ結果を返し、Issue と IaC・コードの改善の PR にする（次の 1 の依頼になる）。人は原因を判断し、環境の操作を 1 件ずつ承認する。"
             "AWS（Glue Data Catalog の検索、AWS の環境、Aurora への DDL 適用とカタログ同期、運用の AWS）は G3 から点線で示す。"
             "最下段は各段階で扱うもの（オブジェクト）。1 は Issue とテンプレート、2 は knowledge/ の YAML（業務・台帳・判定・標準・決定）と CLAUDE.md、"
             "3 は台帳の差分 entities-diff.yaml・ER 図・DDL 案・arch.md と adr.md・IaC のコード（インフラのリポジトリ）、プログラム（API・画面・テスト）は点線で未設計、"
             "4 は検査 tools/validate/・schemas/・チェック結果・L2 の講評・IaC の差分、5 は CODEOWNERS と承認の記録、"
             "6 は knowledge/ とタグ・db/migrations/ の版番号つき SQL・db/reference/・台帳と ER の HTML・task-log と Memory・環境（IaC で反映した状態）、"
             "7 は環境のデータ（状態・ログ・CloudTrail・費用）・調査の記録・Issue。"
             "人・Claude Code・GitHub・GitHub Actions・AWS とオブジェクトの種類をアイコンで示す。")

A03_DRAWIO = ERP / "architecture/drawio/a-03-product-structure.drawio"
A03_LABEL = ("GrowthNow の製品構成。上段は業務アプリで、ERP（販売管理・生産管理・店舗管理と購買）、会計、"
             "HCM（人事・労務管理・評価制度・給与管理・タレントマネジメント）、勤怠・経費・明細（勤怠管理・経費管理・明細発行）の 4 群（ブループリント原本の配置。群の分け方は仮で Q-39）。各アプリは自分のデータを持ち、アプリどうしは直接つながない。"
             "中段はサービス HUB（リアルタイムの中継点。方式は N21）で、同期 API・共通トランザクション（在庫の照会・引当。与信・承認は候補で N22・N3）・仕訳ゲートウェイ・イベントを持つ。"
             "下段はデータ HUB（唯一の正式データ）で、ハブサービス（MDM）が共通マスタのゴールデンを持ち各アプリへ配信する（ここに置くのはデータの置き場所と管理 §1.0 からの解釈、登録の場所は N26）。"
             "「両方」で持つデータ（在庫の数・引当・与信の残りなど。案）はサービス HUB から確定分を同期し、食い違えばデータ HUB が正本（D-13）。"
             "アプリの確定した取引も同期する（正本はアプリ、D-14）。業務ロジックの結果だけを残す（D-15）。置き場所と同期の間隔は N27、どこまで HUB に上げるかは Q-40")
A24_DRAWIO = ERP / "architecture/drawio/a-24-software-factory.drawio"
A24_LABEL = ("GrowthNow のソフトウェアファクトリー（近い将来・素案）。上段は人の仕事（PM・開発担当者・業務の担当）で、知識ベースを整理する（過去案件を知識にし、AI の改善案をチェックして取り込む）、"
             "次のアプリの仕様と事業を考える、ループ中の例外を確認・判断する、打鍵の結果を確認する、の 4 つ。"
             "中段は AI の自動ループで、両端を楕円の弧でつないだトラック型に、投入口（仕様のチケット）→ 設計（データモデル・構成・IaC）→ AI が承認 → 開発 → AI が承認 → テスト → AI が承認 → リリース（Actions が IaC とアプリを本番 AWS へ）→ "
             "段階反映（AI が判定）→ 打鍵（AI が Playwright で操作し録画・画面・ログを残す。人は後から結果を確認）→ 運用・監視（CloudWatch と AWS Ops Agent が障害を調べ、原因・予防策をチケットにする）→ 投入口へ戻る。"
             "ループの内側に、各工程の中も AI が回す小さなループ（作る＝Claude Code → レビュー＝別の AI → 承認＝AI、だめなら AI が差し戻す）と、"
             "例外だけ人へ呼ぶ枠（判定基準を満たせない・AI の差し戻しで直らない、区分の確定・会計・税・電子帳簿保存法・権限・テナント・公開 API の契約、検査を弱める変更、本番環境の操作（N42）、予算を超える）。"
             "左は知識ベース（AWS）で、Amazon S3・AWS Glue Data Catalog・Amazon Aurora のアイコンと、製品の知識 K1〜K8・過去案件 K9・開発の仕方 K10（案）・環境の知識 K11（案）。"
             "左の知識ベースから投入口へ、ループが知識を読む線がある。下段はラインを直すループで、設計・開発・テスト・リリースから実行の記録（PR・Issue・Actions の結果。打鍵・運用を含む全工程）へ矢印が向き、GitHub Actions × Claude Code が定期に集計し、"
             "Claude Code が改善案の PR を出し、人がチェックして取り込み、知識ベースに戻る。最下段は土台（ハーネス・GitHub・GitHub Actions・Claude Code・モデル Claude・Playwright・Ubuntu のランナー・Docker）。"
             "土台に AWS Ops Agent（障害の調査・リスク判定）と IaC（書き方は N41）を含む。")


# ── A-11 知識のメタモデル（ER 風） ──
KN_KIND = {
    "biz": (BG3, BD, "業務"),
    "data": (f"color-mix(in srgb,{AC} 20%,{BG2})", AC, "データ"),
    "arch": (f"color-mix(in srgb,{AC2} 18%,{BG2})", AC2, "アーキ"),
    "dec": (f"color-mix(in srgb,{WARN} 18%,{BG2})", WARN, "判断"),
}


def _kbox(x, y, kind, name, attrs, w=170, h=96):
    fill, stroke, tag = KN_KIND[kind]
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{BG2}" stroke="{stroke}" stroke-width="1.6"/>'
         f'<path d="M{x},{y + 8} a8,8 0 0 1 8,-8 h{w - 16} a8,8 0 0 1 8,8 v18 h-{w} z" fill="{fill}"/>'
         f'<line x1="{x}" y1="{y + 26}" x2="{x + w}" y2="{y + 26}" stroke="{stroke}"/>'
         f'<text x="{x + 10}" y="{y + 18}" font-size="11.5" font-weight="700" fill="{T}">{name}</text>'
         f'<text x="{x + w - 8}" y="{y + 18}" text-anchor="end" font-size="9" fill="{M}">{tag}</text>')
    for i, a in enumerate(attrs):
        s += f'<text x="{x + 10}" y="{y + 44 + i * 17}" font-size="9.8" fill="{T}">{a}</text>'
    return s


def _nn(U, pts, label="", lx=None, ly=None):
    """多対多。両端に鳥の足、矢印なし。"""
    d = "M" + " L".join(f"{a},{b}" for a, b in pts)
    s = (f'<path d="{d}" fill="none" stroke="{M}" stroke-width="1.4"/>' + _crow(pts[0], pts[1], M) +
         _crow(pts[-1], pts[-2], M))
    if label:
        s += f'<text x="{lx}" y="{ly}" text-anchor="middle" font-size="9.5" fill="{M}">{label}</text>'
    return s


def knowledge_model() -> str:
    U = "A11"
    W, H = 1110, 560
    g = [defs(U)]

    def lab(x, y, t):
        return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="9.5" fill="{M}">{t}</text>'

    g.append(f'<text x="20" y="24" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'Claude Code に渡す知識のつながり。「利用」がゴールデンマスタの判定を、'
             f'「関連」と「ルール」がデータモデルの骨格を決める</text>')
    E = [
        (30, 50, "biz", "案件", ["案件 ID・顧客（テナント）", "規模・既存システム", "対象の業務"]),
        (250, 50, "biz", "要求", ["要求 ID・内容", "優先度", "案件 ID"]),
        (470, 50, "biz", "業務プロセス", ["プロセス ID・名前", "部門・頻度", "入力と出力"]),
        (690, 50, "biz", "業務用語", ["用語・定義", "同義語・使う部門", "出典"]),
        (910, 50, "data", "分類", ["層（5）・主題（4）", "区分（ゴールデン等）", "データモデル §1・§3.1"]),
        (30, 216, "arch", "アプリ", ["アプリ ID・スキーマ", "持ち主の部門", "販売・生産・HCM…"]),
        (250, 216, "data", "利用", ["アプリ × エンティティ", "読む・書く・正本", "処理中か・同じ値か"]),
        (470, 216, "data", "エンティティ", ["エンティティ ID・名前", "分類・決める人", "正本・履歴・範囲"]),
        (690, 216, "data", "属性", ["属性名・型・必須", "用語", "個人情報か"]),
        (30, 382, "dec", "決定・未決", ["D-NN・Q-NN・N-NN", "決める人・期限", "状態"]),
        (250, 382, "dec", "ADR", ["採った案", "捨てた案と理由", "決定 ID"]),
        (470, 382, "data", "ビジネスルール", ["ルール ID・条件・値", "有効期間", "対象のエンティティ"]),
        (690, 382, "data", "関連", ["元・先のエンティティ", "多重度", "有効期間の有無"]),
    ]
    ed = []
    ed.append(_eredge(U, [(250, 98), (202, 98)]))                                   # 要求 → 案件
    ed.append(_nn(U, [(420, 98), (470, 98)], "対象", 445, 90))                      # 要求 — 業務プロセス
    ed.append(_nn(U, [(690, 98), (640, 98)], "使う", 665, 90))                      # 業務用語 — 業務プロセス
    ed.append(_eredge(U, [(600, 216), (600, 186), (995, 186), (995, 148)]))         # エンティティ → 分類
    ed.append(f'<text x="880" y="180" text-anchor="middle" font-size="9.5" fill="{M}">分類される</text>')
    ed.append(_eredge(U, [(775, 216), (775, 148)]))                                 # 属性 → 業務用語
    ed.append(lab(800, 208, "表す"))
    ed.append(_eredge(U, [(690, 264), (642, 264)]))                                 # 属性 → エンティティ
    ed.append(_eredge(U, [(420, 264), (468, 264)]))                                 # 利用 → エンティティ
    ed.append(_eredge(U, [(250, 264), (202, 264)]))                                 # 利用 → アプリ
    ed.append(_eredge(U, [(706, 382), (706, 346), (612, 346), (612, 314)]))         # 関連 → エンティティ（元）
    ed.append(_eredge(U, [(726, 382), (726, 356), (628, 356), (628, 314)]))         # 関連 → エンティティ（先）
    ed.append(lab(668, 340, "元・先"))
    ed.append(_nn(U, [(540, 382), (540, 312)], "制約する", 576, 350))               # ルール — エンティティ
    ed.append(_nn(U, [(115, 146), (115, 216)], "導入する", 150, 186))              # 案件 — アプリ
    ed.append(_nn(U, [(115, 382), (115, 312)], "決める", 146, 350))                 # 決定 — アプリ
    ed.append(_nn(U, [(115, 478), (115, 500), (555, 500), (555, 478)], "決める", 335, 516))  # 決定 — ルール
    ed.append(_eredge(U, [(250, 430), (202, 430)]))                                 # ADR → 決定
    ed.append(_nn(U, [(185, 382), (185, 358), (490, 358), (490, 312)], "依存する", 330, 352))  # 決定 — エンティティ
    g.extend(ed)
    for x, y, k, n, a in E:
        g.append(_kbox(x, y, k, n, a))
    # 右下: 判定と生成への効き方
    g.append(f'<rect x="900" y="216" width="190" height="262" rx="10" fill="none" stroke="{BD}" '
             f'stroke-dasharray="5 4"/>')
    NOTE = ["どの知識が何を決めるか", "", "利用 → ゴールデンか個別か", "（処理中に同じ値を使うか）",
            "", "関連 → 外部キーと多重度", "", "ルール → アプリに残す処理", "", "決定・未決 → 仮置きの印",
            "", "業務用語 → テーブル・列の名前"]
    for i, t in enumerate(NOTE):
        g.append(f'<text x="912" y="{240 + i * 18}" font-size="{10.5 if i == 0 else 9.8}" '
                 f'font-weight="{700 if i == 0 else 400}" fill="{T if i == 0 or "→" in t else M}">{t}</text>')
    # 凡例
    lx, ly = 20, 534
    for kind in ("biz", "data", "arch", "dec"):
        fill, stroke, tag = KN_KIND[kind]
        g.append(f'<rect x="{lx}" y="{ly - 10}" width="18" height="13" rx="3" fill="{fill}" stroke="{stroke}"/>'
                 f'<text x="{lx + 24}" y="{ly}" font-size="10.5" fill="{T}">{tag}</text>')
        lx += 90
    g.append(f'<line x1="{lx}" y1="{ly - 4}" x2="{lx + 40}" y2="{ly - 4}" stroke="{M}" stroke-width="1.4" '
             f'marker-end="url(#ar{U})"/>' + _crow((lx, ly - 4), (lx + 40, ly - 4), M) +
             f'<text x="{lx + 48}" y="{ly}" font-size="10.5" fill="{T}">多対 1（矢印の先が 1）</text>')
    lx += 200
    g.append(_nn(U, [(lx, ly - 4), (lx + 40, ly - 4)]) +
             f'<text x="{lx + 48}" y="{ly}" font-size="10.5" fill="{T}">多対多</text>')
    g.append(f'<text x="{lx + 110}" y="{ly}" font-size="10" fill="{M}">項目は例。形式はインプリメント設計「知識からデータモデル・アプリ構成を作る」§3（N10 で決める）</text>')
    return _svg(W, H, "Claude Code に渡す知識のメタモデルを ER 風に描いた図。業務の知識（案件、要求、業務プロセス、業務用語）、"
                "データの知識（分類、利用、エンティティ、属性、ビジネスルール、関連）、アーキの知識（アプリ）、"
                "判断の知識（決定・未決、ADR）の 13 個。要求は案件を指し、要求と業務プロセス、業務用語と業務プロセスは多対多。"
                "案件とアプリは多対多（導入する）。エンティティは分類を指し、属性はエンティティと業務用語を指す。利用はアプリとエンティティを結び、"
                "ゴールデンマスタかどうかの判定に使う。関連はエンティティどうしを結び、ビジネスルールはエンティティを制約する。"
                "決定・未決はアプリとルールを決め、エンティティは未決に依存することがある。ADR は決定を記録する。",
                "\n  ".join(g))


# ── A-12 生成の流れ（GitHub 上の 9 手順） ──
def ai_flow() -> str:
    U = "A12"
    W, H = 1190, 452
    g = [defs(U)]
    ar = f'fill="none" stroke="{M}" stroke-width="1.5" marker-end="url(#ar{U})"'
    arW = f'fill="none" stroke="{WARN}" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arW{U})"'
    arA = f'fill="none" stroke="{AC2}" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arA{U})"'
    g.append(f'<text x="20" y="24" font-size="12.5" font-weight="700" fill="{AC2}">'
             f'1 件の案件を、Issue から main まで 9 手順で通す。'
             f'AI が書くのは 2〜5、決めるのは 7 の人</text>')
    LANES = [("人", "PM・スチュワード", WARN), ("GitHub", "", T), ("Claude Code", "", AC2), ("Actions", "検証・反映", AC)]
    LY = [44, 124, 204, 284]
    for (n, s, col), y in zip(LANES, LY):
        g.append(f'<rect x="14" y="{y}" width="{W - 26}" height="72" rx="8" fill="{BG2}" stroke="{B}"/>'
                 f'<rect x="14" y="{y}" width="104" height="72" rx="8" fill="{BG3}" stroke="{B}"/>'
                 f'<text x="66" y="{y + (34 if s else 40)}" text-anchor="middle" font-size="11.5" '
                 f'font-weight="700" fill="{col}">{n}</text>')
        if s:
            g.append(f'<text x="66" y="{y + 52}" text-anchor="middle" font-size="9.2" fill="{M}">{s}</text>')
    STEPS = [(0, "Issue を起票", "案件・要求", ""), (2, "知識を選ぶ", "Skill が読む範囲", "を決める"),
             (2, "データモデル案", "data-architect", "台帳差分・ER・DDL"),
             (2, "アプリ構成案", "system-architect", "スキーマ・イベント"),
             (1, "PR を作る", "差分・検証結果", "・理由を添える"), (3, "検証", "L0（V1〜V8）", "L2 独立レビュー"),
             (0, "レビュー・承認", "CODEOWNERS", "の担当が判断"), (1, "main へマージ", "knowledge/ と", "製品のコード"),
             (3, "反映", "DDL・カタログ", "（G3）")]
    pos = []
    for i, (lane, t, s1, s2) in enumerate(STEPS):
        x, y = 130 + i * 116, LY[lane] + 8
        pos.append((x, y))
        col = [WARN, T, AC2, AC][lane]
        g.append(f'<rect x="{x}" y="{y}" width="104" height="56" rx="8" fill="var(--bg)" stroke="{col}" '
                 f'stroke-width="1.6" filter="url(#sh{U})"/>'
                 f'<text x="{x + 52}" y="{y + 19}" text-anchor="middle" font-size="10.5" font-weight="700" '
                 f'fill="{T}">{t}</text>'
                 f'<text x="{x + 52}" y="{y + 34}" text-anchor="middle" font-size="8.8" fill="{M}">{s1}</text>'
                 f'<text x="{x + 52}" y="{y + 47}" text-anchor="middle" font-size="8.8" fill="{M}">{s2}</text>')
        g.append(_num(x + 4, y + 2, i + 1, col))
    # 隣の手順へは L 字でつなぐ: 箱の右端から次の箱の中心の真上（真下）まで横に進み、縦に入る。
    # 旧版は横→縦→横で、最後の横線が 4px しかなく矢印が崩れて見えた（2026-12-15 オーナー指摘）
    for i in range(8):
        (x1, y1), (x2, y2) = pos[i], pos[i + 1]
        if y1 == y2:
            g.append(f'<path d="M{x1 + 104},{y1 + 28} L{x2 - 2},{y2 + 28}" {ar}/>')
        else:
            cx = x2 + 52
            ty = y2 - 2 if y2 > y1 else y2 + 58
            g.append(f'<path d="M{x1 + 104},{y1 + 28} L{cx},{y1 + 28} L{cx},{ty}" {ar}/>')
    # 不合格・差し戻し → 3 へ
    x6, y6 = pos[5]
    x3, y3 = pos[2]
    g.append(f'<path d="M{x6 + 52},{y6 + 56} L{x6 + 52},{y6 + 76} L{x3 + 40},{y6 + 76} L{x3 + 40},{y3 + 58}" {arW}/>')
    g.append(f'<text x="{(x6 + x3) / 2 + 40}" y="{y6 + 92}" text-anchor="middle" font-size="9.8" fill="{WARN}">'
             f'不合格・差し戻しは 3 に戻る（自動の直しは 1 回まで）</text>')
    # 還流 8 → 2
    x8, y8 = pos[7]
    x2, y2 = pos[1]
    g.append(f'<path d="M{x8 + 40},{y8 + 56} L{x8 + 40},{424} '
             f'L{x2 + 52},{424} L{x2 + 52},{y2 + 58}" {arA}/>')
    g.append(f'<text x="{x2 + 70}" y="{418}" font-size="9.8" fill="{AC2}">'
             f'還流: 次の案件の 2 は、承認済みの知識から読む</text>')
    return _svg(W, H, "AI でデータモデルとアプリ構成を作る 9 手順を、人・GitHub・Claude Code・Actions の 4 レーンに置いた図。"
                "1 人が Issue を起票、2 Claude Code が読む知識を選ぶ、3 データモデル案、4 アプリ構成案、"
                "5 PR を作る、6 Actions が検証（L0 と L2）、7 人がレビュー・承認、8 main へマージ、9 Actions が反映（G3）。"
                "6 の不合格や 7 の差し戻しは 3 に戻る。8 でマージした知識は次の案件の 2 で読まれる。",
                "\n  ".join(g))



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


# ════════════════════════════════════════════════════════════
# A-26〜A-32 エージェントチームとハーネス・BDD のループ — 2026-12-18 オーナー指示
#   （3 つのチームとハーネス、チームの中身は絵に。GitHub と AWS の扱いも）
# ════════════════════════════════════════════════════════════
def _mk(u):
    cs = {"m": M, "a": AC2, "w": WARN, "g": OK, "c": AC}
    return "<defs>" + "".join(
        f'<marker id="{u}{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" '
        f'orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{v}"/></marker>' for k, v in cs.items()) + "</defs>"


def _ar(g, u, pts, col=M, k="m", dash=False, w=1.8):
    d = ' stroke-dasharray="5 4"' if dash else ''
    p = "M" + " L".join(f"{x},{y}" for x, y in pts)
    g.append(f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{w}"{d} marker-end="url(#{u}{k})"/>')


def _tx(g, x, y, s, size=10.5, col=None, wt=400, anchor="start"):
    g.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
             f'font-weight="{wt}" fill="{col or M}">{s}</text>')


def _tint(col, pct=8):
    return f"color-mix(in srgb,{col} {pct}%,{BG2})"


def _gatebox(g, x, y, w, h, lines):
    g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(h, w) / 2 if w < 90 else 10}" '
             f'fill="{_tint(WARN, 14)}" stroke="{WARN}" stroke-width="1.8"/>')
    n = len(lines)
    for i, (s, wt) in enumerate(lines):
        _tx(g, x + w / 2, y + h / 2 - (n - 1) * 7.5 + i * 15 + 4, s, 10.5 if wt == 700 else 10,
            WARN if wt == 700 else M, wt, "middle")


def _member(g, x, y, w, h, name, role, detail, src, col, *, dash=False, num=None):
    d = ' stroke-dasharray="5 4"' if dash else ''
    g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{_tint(col, 6)}" '
             f'stroke="{col}" stroke-width="1.4"{d}/>')
    g.append(f'<rect x="{x}" y="{y + 8}" width="3.5" height="{h - 16}" rx="1.5" fill="{col}"/>')
    _tx(g, x + 12, y + 19, name, 11.5, T, 700)
    _tx(g, x + 12, y + 37, role, 11, T, 700)
    _tx(g, x + 12, y + 54, detail, 10, M)
    _tx(g, x + 12, y + 72, src, 9.5, col, 700)
    if num:
        g.append(_num(x + w - 14, y + 15, num, col))


def teams_overview() -> str:
    u = "a26"
    g = [_mk(u)]
    _tx(g, 20, 24, "3 つのチームと人の関門（環境はインフラのリポジトリのチーム） — チーム間はファイルとタグで渡す", 13.5, AC2, 700)
    g.append(_bbox(20, 44, 190, 196, "顧客との接点", ["RFP・議事録・チャット", "チケット（Backlog・Jira・", "GitHub Issues）", "→ MCP で読む（読むだけ）", "既存資料", "過去案件の知識（K9）"]))
    teams = [
        (250, 240, "要件定義チーム", "手元・Agent Teams", AC2,
         ["リード: PM（Skill req-team）", "要望の抽出・スコープ・WBS", "機能・非機能・構成と利用技術",
          "PJ 計画・課題とリスク・見積もり", "問合せ一覧・レビュー 4 観点", "出す: docs/01-requirements/"]),
        (580, 240, "設計チーム", "手元・Agent Teams", AC2,
         ["リード: 設計の担当（design-team）", "機能・画面・IF・API・データ", "アーキテクチャ・諸元・モジュール",
          "AI 用の設計書・単体テスト仕様", "攻めるレビュー・3 観点", "出す: docs/02-design/・specs/"]),
        (910, 250, "実装チーム", "Actions・Subagent", OK,
         ["オーケストレーター（build-loop）", "テストを先に書く（仕様から起こす）", "実装（仕様書と期待値は直せない）",
          "観点別のレビュー・リリース", "エビデンス・運用の調査", "出す: src/・tests/（IaC は別）"]),
    ]
    for x, w, t, tag, col, subs in teams:
        g.append(_bbox(x, 44, w, 196, t, subs, col=col, fill=_tint(col, 6)))
        _tx(g, x + w - 12, 65, tag, 10, col, 700, "end")
    _ar(g, u, [(210, 142), (246, 142)])
    _ar(g, u, [(490, 142), (576, 142)], WARN, "w")
    _ar(g, u, [(820, 142), (906, 142)], WARN, "w")
    _gatebox(g, 500, 104, 70, 76, [("要件の", 700), ("承認", 700), ("req/vN", 400)])
    _gatebox(g, 830, 104, 70, 76, [("設計の", 700), ("承認", 700), ("spec/vN", 400)])
    _ar(g, u, [(1035, 240), (1035, 260)], WARN, "w")
    _gatebox(g, 930, 264, 210, 46, [("受入: 人がエビデンスを確かめる", 700), ("PR を承認（CODEOWNERS）→ リリース", 400)])
    # ハーネス
    g.append(f'<rect x="20" y="330" width="1140" height="62" rx="9" fill="{_tint(AC2, 7)}" stroke="{AC2}" stroke-width="1.6"/>')
    _tx(g, 32, 352, "ハーネス — 汎用版から案件へ写し、直しは同期の PR で届けて 3 チームを囲む", 13, T, 700)
    _tx(g, 32, 374, "CLAUDE.md（200 行未満）・ルール（対象パスつき）・Skill・Subagent・hooks H1〜H13（案件の設定に置く）・"
        "settings.json（権限）・.mcp.json（版を固定）", 10.5, M)
    # GitHub
    g.append(_bbox(20, 410, 190, 96, "GitHub（正本）", ["案件ごとに 2 つ: アプリ", "とインフラ。版はタグ", "承認は CODEOWNERS"], col=T))
    cells = [(250, 240, "docs/01-requirements/", ["要件定義書一式（YAML が原本）", "タグ req/vN（要件の承認）"]),
             (580, 240, "docs/02-design/・specs/", ["設計書・Gherkin・詳細の YAML", "タグ spec/vN（仕様書の凍結）"]),
             (910, 250, "src/・tests/ と IaC", ["IaC はインフラのリポジトリ", "タグ vX.Y.Z（リリース）"])]
    for x, w, t, subs in cells:
        g.append(_bbox(x, 410, w, 96, t, subs))
    _ar(g, u, [(490, 458), (576, 458)])
    _tx(g, 533, 450, "読む", 10, M, 400, "middle")
    _ar(g, u, [(820, 458), (906, 458)])
    _tx(g, 863, 450, "読む", 10, M, 400, "middle")
    # AWS
    g.append(_bbox(20, 524, 190, 76, "AWS", ["直近と近い将来"], col=AC))
    _tx(g, 370, 566, "（要件定義では使わない）", 10.5, M, 400, "middle")
    g.append(_bbox(580, 524, 240, 76, "仕様のカタログ（近い将来）", ["S3・Glue の業務文脈・AWS Context", "GitHub から同期（N44）"], col=AC, dash=True))
    g.append(_bbox(910, 524, 250, 76, "検証環境とエビデンス", ["IaC で作った環境で E2E（OIDC）", "エビデンスは S3（いまは artifact）"], col=AC))
    _ar(g, u, [(700, 506), (700, 520)], AC, "c", dash=True)
    _ar(g, u, [(1035, 506), (1035, 520)], AC, "c")
    _tx(g, 590, 628, "全体が案。Agent Teams は実験的な機能で、対話のセッションでしか作れない（2026-12-18 に公式ドキュメントで確認）。"
        "そのため実装は Actions で Subagent として回す", 10.5, M, 400, "middle")
    _tx(g, 590, 646, "種別がマイグレか混在の案件は、要件定義の前にマイグレのチームも呼ぶ（§7。この図には描いていない）", 10.5, M, 400, "middle")
    return _svg(1180, 662,
                "3 つのエージェントチームと人の関門（案）。顧客との接点（議事録・チケット・チャット・既存資料・過去案件の知識）を要件定義チームが読み、"
                "要件の承認（タグ req/vN）を経て設計チームが読み、設計の承認（仕様書の凍結、タグ spec/vN）を経て実装チームが読む。"
                "要件定義と設計は手元の対話のセッションで Agent Teams として、実装は GitHub Actions で Subagent として動く。"
                "実装の最後に人がエビデンスを確かめて PR を承認する受入がある。環境は、設計で確定した技術スタックから、インフラのリポジトリのチーム（Skill infra-team）が IaC で作る。全体をハーネス（CLAUDE.md・ルール・Skill・Subagent・hooks・設定）が囲む。"
                "GitHub が正本で、案件ごとにアプリのリポジトリ（docs/01-requirements、docs/02-design と specs、src・tests）とインフラのリポジトリ（IaC）の 2 つを置く。"
                "種別がマイグレか混在の案件は、要件定義の前にマイグレのチーム（/mig-team）も呼ぶ（図 A-33。この図には描かない）。"
                "AWS は検証環境での E2E とエビデンスの置き場所、近い将来は仕様のカタログ（GitHub から同期）に使う。",
                "\n  ".join(g))


def req_team() -> str:
    u = "a30"
    g = [_mk(u)]
    _tx(g, 20, 24, "要件定義チーム — PMBOK 第 8 版の 7 つのパフォーマンス領域と、SIer の要件定義に固有の担当", 13.5, AC2, 700)
    g.append(_bbox(20, 112, 180, 198, "入力（MCP で読む）", ["RFP（PDF・Word・PPT・Excel）", "議事録・チャット（M365）", "チケット（Backlog・Jira）", "議事録などは H13 で", "伏せ字にして渡す", "過去案件の型（K9）"]))
    g.append(_bbox(240, 44, 600, 54, "リード: PM のセッション + Skill req-team", ["計画・割り振り・突き合わせ。問合せ一覧（INQ）をまとめ、PM が顧客に送る"], col=T))
    P, S = AC2, AC
    rows = [
        [("req-elicitor", "RFP・入力の取り込み", "RFP 項目（RFP）・要望一覧（RQ）", "PMBOK: スコープ（引き出し）", P),
         ("stakeholder-analyst", "ステークホルダー", "決める人・関心・会議体", "PMBOK: ステークホルダー", P),
         ("scope-analyst", "スコープと WBS", "対象・対象外・未決（Q）", "PMBOK: スコープ（定義・構造）", P)],
        [("pm-planner", "PJ 計画書・日程", "体制・会議体・変更管理", "PMBOK: ガバナンス・日程・資源", P),
         ("risk-manager", "課題とリスク", "影響・対応・期限・持ち主", "PMBOK: リスク", P),
         ("estimator", "見積もり（案）", "工数・金額。過去案件が根拠", "PMBOK: ファイナンス", P)],
    ]
    req = [("biz-analyst", "業務要件", "誰の業務をどう変えるか", "SIer 固有（BR）", S),
           ("fr-analyst", "システム要件: 機能", "機能・画面・帳票・IF", "SIer 固有（FN）", S),
           ("nfr-analyst", "システム要件: 非機能", "非機能要求グレード", "SIer 固有（NF）", S),
           ("system-architect", "構成と利用技術", "ハード・OS・ミドル", "SIer 固有", S)]
    for c, row in enumerate(rows[0]):
        _member(g, 240 + c * 205, 112, 190, 84, *row)
    for c, row in enumerate(req):
        _member(g, 240 + c * 152, 206, 142, 84, *row)
    _ar(g, u, [(382, 248), (391, 248)])
    for c, row in enumerate(rows[1]):
        _member(g, 240 + c * 205, 300, 190, 84, *row)
    _ar(g, u, [(200, 196), (236, 196)])
    _ar(g, u, [(540, 98), (540, 108)])
    g.append(_bbox(240, 410, 600, 54, "req-reviewer ×4（新しい文脈で採点）", ["網羅・整合・顧客の言葉との対応・設計できる粒度か。0.85 未満なら 1 回だけ直す"], col=T, dash=True))
    _ar(g, u, [(540, 394), (540, 406)])
    g.append(_bbox(880, 44, 280, 250, "出すもの（docs/01-requirements/）",
                   ["RFP 項目一覧・入力の整理表", "要望一覧（RQ）・スコープ定義", "未決の一覧（Q）・問合せ一覧（INQ）", "ステークホルダー一覧・会議体", "WBS・スケジュール",
                    "課題・リスク管理表（IS・RK）", "PJ 計画書", "業務要件（BR・BP。誰の業務か）", "システム要件: 機能（FN）・非機能（NF）",
                    "構成の全体イメージ・利用技術", "見積もり（工数・金額）", "用語集（TM。確定は人）"], col=AC))
    _ar(g, u, [(840, 250), (876, 250)])
    _ar(g, u, [(1020, 294), (1020, 308)], WARN, "w")
    _gatebox(g, 880, 312, 280, 70, [("要件の承認（人）", 700), ("顧客と読み合わせ・設計を止める問合せは回答済み", 400), ("金額は人が決める → タグ req/vN", 400)])
    _ar(g, u, [(1020, 382), (1020, 420)], WARN, "w")
    _tx(g, 1020, 438, "設計チームへ（req/vN を読む）", 11, T, 700, "middle")
    _tx(g, 20, 494, "青 = PMBOK ガイド第 8 版（2025）の 7 つのパフォーマンス領域（ガバナンス・スコープ・スケジュール・ファイナンス・ステークホルダー・資源・リスク）から引いた担当。"
        "緑 = PMBOK に無く、SIer の要件定義に固有の担当", 10.5, M)
    _tx(g, 20, 514, "メンバーどうしは直接メッセージで食い違いを指摘し合う（Agent Teams）。領域とプロセスの名前は二次情報で確認し、PMI の原文では確かめていない。全体が案", 10.5, M)
    return _svg(1180, 530,
                "要件定義チームの構成（案）。入力は顧客の RFP（PDF・Word・PowerPoint・Excel）・議事録・チャット・チケット（MCP で読むだけにし、議事録・チャット・チケットは hooks H13 で伏せ字にしてから渡す。RFP は伏せない）・既存資料・過去案件の型。リードは PM のセッションと Skill req-team。"
                "メンバーは PMBOK 第 8 版の領域から引いた 6 つ: req-elicitor（要望を出典つきで抜き出す、スコープ）、stakeholder-analyst（ステークホルダー）、"
                "scope-analyst（スコープと WBS・未決）、pm-planner（PJ 計画書・日程、ガバナンス・スケジュール・資源）、risk-manager（課題とリスク）、"
                "estimator（工数・金額の見積もりの案、ファイナンス）。SIer の要件定義に固有の 4 つ: biz-analyst（業務要件。誰の業務をどう変えるか）、fr-analyst（システム要件の機能要件）、nfr-analyst（システム要件の非機能要件、非機能要求グレード）、"
                "system-architect（構成と利用技術）。req-reviewer が 4 観点（網羅・整合・顧客の言葉との対応・設計できる粒度か）で採点する。リードが問合せ一覧（INQ）をまとめ、PM が顧客に送る。出すものは要件定義書一式 12 種（業務要件とシステム要件に分ける）と RFP 項目一覧・入力の整理表・問合せ一覧・用語集（確定は PM と業務の担当。顧客の承認は N51）で、要件定義書一式を人（PM と顧客）が承認してタグ req/vN を打ち、設計チームへ渡す。",
                "\n  ".join(g))


def design_team() -> str:
    u = "a31"
    g = [_mk(u)]
    _tx(g, 20, 24, "設計チーム — 特許庁の設計書関連図・C4 モデル・arc42、BDD の記事から引いた担当", 13.5, AC2, 700)
    g.append(_bbox(20, 112, 180, 198, "入力", ["承認済みの要件", "（タグ req/vN）", "知識（K1〜K9）", "過去案件の設計", "プロダクトの標準"]))
    g.append(_bbox(240, 44, 600, 54, "リード: 設計の担当 + Skill design-team", ["要件の版を固定して読む。割り振り、ID のつながりを検査する（Skill trace-check）"], col=T))
    A, D, S = AC2, T, AC
    rows = [
        [("system-architect", "アーキテクチャと諸元", "C4 のコンテナ図・配置・ADR", "C4・arc42（横断の概念）", A, False, "1"),
         ("data-architect", "データ設計", "エンティティ定義の YAML・ER・CRUD", "特許庁: エンティティ一覧・定義", A, False, "2"),
         ("module-designer", "モジュール構成とクラス", "層・依存の向き・主要なクラス", "arc42: ビルディングブロック", A, False, "2")],
        [("function-designer", "機能とバッチ", "機能一覧・機能設計書・バッチ", "特許庁: 機能一覧・バッチ一覧", D, False, "2"),
         ("ux-designer", "画面と帳票（UI/UX）", "画面一覧・遷移図・画面設計書", "特許庁: 画面一覧・遷移図", D, False, "2"),
         ("interface-designer", "IF と API・入出力", "外部 IF・API・データフロー", "特許庁: 外部 IF・サービス IF", D, False, "2")],
        [("spec-writer", "AI 用の設計書", "Gherkin のシナリオと詳細 YAML", "BDD（発見・定式化・自動化）", S, False, "3"),
         ("test-designer", "単体テスト仕様", "パターン網羅と期待値（UT）", "同値・境界値・決定表・状態遷移", S, False, "3"),
         ("spec-challenger", "仕様を攻める", "抜け・矛盾・テストできない書き方", "O'Reilly: 下書き → 攻める → 人", S, False, "3")],
    ]
    for r, row in enumerate(rows):
        for c, (n, ro, de, sr, col, dash, num) in enumerate(row):
            _member(g, 240 + c * 205, 112 + r * 94, 190, 84, n, ro, de, sr, col, dash=dash, num=num)
    _ar(g, u, [(200, 196), (236, 196)])
    _ar(g, u, [(540, 98), (540, 108)])
    g.append(_bbox(240, 410, 600, 54, "design-reviewer ×3（新しい文脈で採点）", ["データ・セキュリティ・テストのしやすさの観点。0.85 未満なら 1 回だけ直す"], col=T, dash=True))
    _ar(g, u, [(540, 394), (540, 406)])
    g.append(_bbox(880, 44, 280, 264, "出すもの",
                   ["docs/02-design/（人が読む・YAML が原本）", "  機能一覧・機能設計書（FN）・バッチ（BT）", "  画面一覧・遷移図・画面設計書（SC）・帳票",
                    "  外部 IF（IF）・API（API）・データフロー", "  エンティティ・ER・CRUD マトリックス", "  アーキテクチャ・ADR・諸元",
                    "  モジュール構成・クラス（MD）", "specs/（AI 用の設計書）", "  features/ … Gherkin（要件 ID のタグ）",
                    "  design/ … 画面・API・データ・ルール", "  unit/ … 単体テスト仕様（UT）"], col=AC))
    _ar(g, u, [(840, 250), (876, 250)])
    _ar(g, u, [(1020, 308), (1020, 318)], WARN, "w")
    _gatebox(g, 880, 322, 280, 70, [("設計の承認（人）", 700), ("設計の担当・PM・業務の担当", 400), ("仕様書を凍結 → タグ spec/vN", 400)])
    _ar(g, u, [(1020, 392), (1020, 420)], WARN, "w")
    _tx(g, 1020, 438, "実装チームへ（spec/vN を読む）", 11, T, 700, "middle")
    _tx(g, 20, 494, "番号は書く順: 1 を先に出し（ほかの前提）、2 は並行、3 は 2 のあとで書く。青 = 構造とデータ、無彩色 = 機能・画面・IF、緑 = AI 用の設計書。"
        "点線 = 採点だけするレビュアー", 10.5, M)
    _tx(g, 20, 514, "クラス設計は、モジュールの境界・依存の向き・業務の言葉と対応する主要なクラスまでを設計で決め、細かいクラス図はコードから生成して検査に使う（案）", 10.5, M)
    return _svg(1180, 530,
                "設計チームの構成（案）。入力は承認済みの要件（req/vN）・知識・過去案件の設計・プロダクトの標準。リードは設計の担当と Skill design-team。"
                "先に system-architect が C4 のコンテナ図・配置・ADR・諸元を出す。並行して data-architect（エンティティ定義の YAML・ER・CRUD。DDL は生成器が作る）、module-designer（モジュール構成と主要なクラス）、"
                "function-designer（機能一覧・機能設計書・バッチ）、ux-designer（画面一覧・遷移図・画面設計書・帳票）、interface-designer（外部 IF・API・データフロー）が書く。"
                "そのあと spec-writer が Gherkin のシナリオと詳細の YAML を書き、test-designer が単体テスト仕様（パターン網羅と期待値）を書き、spec-challenger が攻める。リードは Skill trace-check で要件から機能・画面・API・データへの ID のつながりを検査する。"
                "担当は特許庁の設計書関連図、C4 モデル、arc42 と、BDD の記事（Cucumber・O'Reilly Radar）から引いた。design-reviewer が 3 観点で採点し、人が承認して仕様書を凍結（タグ spec/vN）し、実装チームへ渡す。",
                "\n  ".join(g))


def bdd_loop() -> str:
    u = "a27"
    g = [_mk(u)]
    _tx(g, 20, 24, "BDD のループ（実装チーム） — 凍結した仕様書を読み、E2E まで通してから人を呼ぶ", 13.5, AC2, 700)
    top = [("1 読む", "Skill build-loop", ["Issue に loop:run → Actions が起動", "仕様書（spec/vN）・設計の YAML", "知識（版を指定）を読む"], T),
           ("2 テストの仕様を読む", "test-writer", ["単体テスト仕様（UT）と", "シナリオの層のタグを読む", "穴があれば止めて設計へ"], AC),
           ("3 テストを先に書く", "test-writer", ["ステップ定義と単体テスト", "1 パターン 1 テスト（UT の ID）", "落ちることを確かめる（赤）"], AC),
           ("4 実装する", "implementer", ["API・画面・移行のコード", "仕様書と期待値は直せない", "（hooks H3 が止める）"], OK)]
    bot = [("5 回す", "Actions（ci・e2e）", ["単体 → API → E2E の順", "E2E はプレビューの環境", "落ちたら記録して戻る"], OK),
           ("6 AI がレビューする", "review ×3", ["仕様との一致・セキュリティ", "保守性と規約", "指摘があれば 4 へ戻る"], AC),
           ("7 E2E とエビデンス", "evidence-reporter", ["結果・スクリーンショット・動画", "trace・ログ・版・費用", "要件とシナリオの対応表"], AC),
           ("8 人の受入", "PM・業務の担当", ["エビデンスを確かめる", "PR を承認（CODEOWNERS）", "→ マージとリリース"], WARN)]
    X = [20, 310, 600, 890]
    for i, (t, who, subs, col) in enumerate(top):
        g.append(_bbox(X[i], 70, 270, 104, t, subs, col=col, fill=_tint(col, 6) if col != T else None))
        _tx(g, X[i] + 258, 91, who, 10, col if col != T else M, 700, "end")
    for i, (t, who, subs, col) in enumerate(bot):
        x = X[3 - i]
        g.append(_bbox(x, 236, 270, 104, t, subs, col=col, fill=_tint(col, 6 if col != WARN else 12)))
        _tx(g, x + 258, 257, who, 10, col, 700, "end")
    for i in range(3):
        _ar(g, u, [(X[i] + 270, 122), (X[i + 1] - 4, 122)])
    _ar(g, u, [(1025, 174), (1025, 232)])
    for i in range(3):
        _ar(g, u, [(X[3 - i], 288), (X[3 - i] - 36, 288)], WARN if i == 2 else M, "w" if i == 2 else "m")
    # 落ちたら戻る
    g.append(f'<path d="M1160,288 H1172 V48 H735 V66" fill="none" stroke="{NG}" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#{u}w)"/>')
    _tx(g, 950, 43, "落ちた: 失敗を記録して 3・4 へ戻る（上限 5 周の案）", 10.5, NG, 700, "middle")
    # 下段: 止める・守る・残す
    g.append(_bbox(20, 370, 370, 104, "人を呼んで止める（loop:blocked）", ["やり直しの上限に達した", "仕様の誤りの疑い（シナリオが矛盾する）",
                                                                     "検査やテストを弱めたい", "費用の上限に達した"], col=WARN, dash=True))
    g.append(_bbox(410, 370, 370, 104, "ループの外で守る（AI が変えられない）", ["hooks H3: 仕様書（features・design・unit）と期待値の書き換えを止める",
                                                                         "hooks H6: 速い検査が通るまで終わらせない", "CODEOWNERS: specs/ は PM と業務の担当",
                                                                         "ルールセット: main は PR と検査の合格が必須"], col=AC2))
    g.append(_bbox(800, 370, 360, 104, "残すもの", ["エビデンス: Actions の成果物 → S3（AWS ができたら）", "実行の記録: 周回の数・費用・人の介入",
                                                  "状態はランナーの外（Issue と PR）に置く", "不安定なテストは隔離して Issue にする"]))
    _tx(g, 590, 500, "全体が案。上限の周回の数・費用の上限・E2E の道具（N43）は未決。合格の条件（仕様書と期待値）は、ループの中の AI が変えられない場所に置く", 10.5, M, 400, "middle")
    return _svg(1180, 516,
                "BDD のループ（案）。実装チームが GitHub Actions で回す。1 読む: Issue のラベル loop:run で起動し、凍結した仕様書（spec/vN）・設計の YAML・知識を読む。"
                "2 test-writer が凍結した単体テスト仕様（設計チームの test-designer が書いたパターンと期待値）とシナリオの層のタグを読む。3 test-writer がステップ定義と単体テスト（1 パターン 1 テスト）を先に書き、落ちることを確かめる。"
                "4 implementer が実装する（仕様書と期待値は直せない）。5 単体・API・E2E の順に回し、落ちたら記録して 3・4 へ戻る（上限 5 周の案）。6 観点を分けた AI のレビュー。"
                "7 E2E とエビデンス（結果・スクリーンショット・動画・trace・ログ・版・費用・対応表）。8 人の受入（エビデンスを確かめて PR を承認）。"
                "上限・仕様の誤りの疑い・検査を弱めたい・費用の上限のときは人を呼んで止める。hooks・CODEOWNERS・ルールセットがループの外から合格の条件を守る。",
                "\n  ".join(g))


def repos_aws() -> str:
    u = "a28"
    g = [_mk(u)]
    _tx(g, 20, 24, "GitHub のリポジトリと AWS の置き場所 — 案件ごとにアプリとインフラの 2 つ。正本と承認は GitHub", 13.5, AC2, 700)
    _tx(g, 20, 48, "共通（案件のメンバーは触らない）", 11, M, 700)
    g.append(_bbox(20, 58, 250, 120, "ハーネス（汎用版）", ["3 チームの Skill・Subagent", "hooks のスクリプト・検査", "マイグレのチーム（/mig-team）", "写して配り、同期は PR"], col=AC2, fill=_tint(AC2, 6)))
    g.append(_bbox(20, 196, 250, 120, "知識", ["K1〜K10（業務・データの型・台帳", "判定・アーキ・決定・過去案件）", "読むだけ。持ち主ごとに承認", "置き場所は未決（N11）"], col=AC2, fill=_tint(AC2, 6)))
    _tx(g, 145, 342, "版を指定して読む", 10, M, 400, "middle")
    _tx(g, 145, 358, "（どの版の知識で作ったかを残す）", 10, M, 400, "middle")
    # app
    g.append(f'<rect x="320" y="40" width="440" height="330" rx="10" fill="{BG2}" stroke="{T}" stroke-width="1.8"/>')
    _tx(g, 334, 62, "{案件}-app — 案件のメンバーが毎日触る", 13, T, 700)
    rows = [("docs/01-requirements/", "要件定義書一式", "req/vN", "PM"),
            ("docs/02-design/", "基本設計書一式", "—", "設計の担当"),
            ("specs/features/", "Gherkin（受け入れの条件）", "spec/vN", "PM・業務の担当"),
            ("specs/design/", "詳細の YAML・対応表", "spec/vN", "PM・業務の担当"),
            ("src/・tests/", "コードとテスト（golden）", "vX.Y.Z", "開発の担当"),
            (".claude/・CLAUDE.md", "案件の設定・種別・hooks", "—", "ハーネスの担当")]
    _tx(g, 334, 86, "置き場所", 10, M, 700); _tx(g, 480, 86, "中身", 10, M, 700)
    _tx(g, 616, 86, "タグ", 10, M, 700); _tx(g, 670, 86, "承認", 10, M, 700)
    for i, (p, d, t, o) in enumerate(rows):
        y = 108 + i * 28
        g.append(f'<line x1="330" y1="{y - 16}" x2="750" y2="{y - 16}" stroke="{B}"/>')
        _tx(g, 334, y, p, 10.5, T, 700)
        _tx(g, 480, y, d, 10, M)
        _tx(g, 616, y, t, 10, AC2 if t != "—" else M, 700)
        _tx(g, 670, y, o, 9.5, WARN if "PM" in o else M, 700 if "PM" in o else 400)
    g.append(f'<rect x="334" y="270" width="412" height="88" rx="8" fill="{_tint(OK, 7)}" stroke="{OK}" stroke-width="1.4"/>')
    _tx(g, 346, 290, ".github/workflows/", 11, T, 700)
    _tx(g, 346, 308, "spec-check・ci・review・build-loop（loop:run）・e2e", 10, M)
    _tx(g, 346, 324, "release: アプリとスキーマの反映だけ（環境は変えない）", 10, M)
    _tx(g, 346, 344, "ルールセット: PR 必須・検査の合格・CODEOWNERS・force push 禁止", 9.5, OK, 700)
    # infra
    g.append(f'<rect x="320" y="400" width="440" height="128" rx="10" fill="{BG2}" stroke="{T}" stroke-width="1.8"/>')
    _tx(g, 334, 422, "{案件}-infra — インフラの担当と IaC を書く担当だけ", 13, T, 700)
    _tx(g, 334, 444, "IaC: 環境ごと（プレビュー・検証・本番）。何で書くかは N41", 10.5, M)
    _tx(g, 334, 462, "workflows: 差分の確認（PR ごと）・反映（マージ後。本番は人の承認）", 10.5, M)
    _tx(g, 334, 480, "環境（ネットワーク・DB の設定・IAM）を変える権限はここだけ", 10.5, WARN, 700)
    _tx(g, 334, 498, "Issue は立てない。PR はアプリの Issue を指す", 10.5, M)
    _tx(g, 334, 516, "環境の変更はインフラの PR を先にマージする", 10.5, M)
    _ar(g, u, [(540, 400), (540, 374)], M, "m", dash=True)
    _tx(g, 548, 390, "接続先などは AWS 側から読む（二重に持たない）", 9.5, M)
    _ar(g, u, [(270, 108), (316, 108)], AC2, "a")
    _tx(g, 293, 100, "導入", 10, AC2, 700, "middle")
    _ar(g, u, [(270, 256), (316, 256)], AC2, "a")
    _tx(g, 293, 248, "読む", 10, AC2, 700, "middle")
    g.append(_bbox(20, 400, 250, 128, "Projects（案件ボード 1 枚）", ["アプリとインフラの Issue・PR を", "1 枚に載せる", "自動で載せる workflow は", "リポジトリごと（Free は 1 つまで）"], col=T))
    # AWS
    g.append(f'<rect x="810" y="40" width="350" height="488" rx="10" fill="{_tint(AC, 5)}" stroke="{AC}" stroke-width="1.8"/>')
    _tx(g, 824, 62, "AWS", 13, T, 700)
    g.append(_bbox(826, 76, 318, 92, "直近: 検証環境（ECS・Aurora）", ["インフラのリポジトリが IaC で作る", "E2E の実行先（いまは Vercel のプレビュー）", "AI に書き込みの鍵は渡さない（OIDC）"], col=AC))
    g.append(_bbox(826, 180, 318, 76, "直近: エビデンスの置き場所（S3）", ["いまは Actions の成果物（保存の期間は未確認）", "現新比較の結果もここへ"], col=AC))
    g.append(_bbox(826, 268, 318, 92, "近い将来: 仕様のカタログ", ["ファイル: S3（GitHub から同期）", "項目の対応: Glue Data Catalog の業務文脈", "AI へ: AWS Context か Bedrock KB"], col=AC, dash=True))
    g.append(_bbox(826, 372, 318, 48, "G3: ループを回すランナー（ECS など）", []))
    _ar(g, u, [(746, 300), (786, 300), (786, 130), (822, 130)], AC, "c")
    _tx(g, 778, 296, "アプリ", 9.5, AC, 700, "end")
    _ar(g, u, [(760, 450), (798, 450), (798, 150), (822, 150)], AC, "c")
    _tx(g, 790, 446, "環境", 9.5, AC, 700, "end")
    _ar(g, u, [(746, 316), (774, 316), (774, 226), (822, 226)], AC, "c")
    _ar(g, u, [(746, 336), (762, 336), (762, 314), (822, 314)], AC, "c", dash=True)
    _tx(g, 590, 556, "全体が案。仕様書の正本はアプリのリポジトリに残し、AWS のカタログへは同期だけ（正本を移すかは N44）。2 つに分けるかは N46", 10.5, M, 400, "middle")
    _tx(g, 590, 574, "AWS Context は東京で提供されていない。検証環境はまだ無い（D-12）", 10.5, M, 400, "middle")
    return _svg(1180, 588,
                "GitHub のリポジトリと AWS の置き場所（案）。案件ごとのリポジトリはアプリ（{案件}-app）とインフラ（{案件}-infra）の 2 つ。"
                "アプリには docs/01-requirements（タグ req/vN、承認は PM）、docs/02-design、specs/features（Gherkin、タグ spec/vN、承認は PM と業務の担当）、specs/design（詳細の YAML・対応表）、src と tests、.claude を置き、"
                "workflows は spec-check・ci・review・build-loop・e2e・release（アプリの反映だけ）。案件のメンバーが毎日触るのはアプリだけ。"
                "インフラには環境ごとの IaC と、差分の確認・反映の workflows を置き、環境を変える権限はここだけに渡す。Issue はアプリにだけ立て、インフラの PR はアプリの Issue を指す。"
                "ハーネス（汎用版。案件へ写して同期する）と知識は案件をまたぐ共通のもので、案件のメンバーは汎用版を直さず、知識は読むだけ。Projects は 1 枚に両方の Issue・PR を載せる。"
                "AWS は直近に検証環境とエビデンスの置き場所（S3）、近い将来に仕様のカタログ（GitHub から同期）、G3 でループを回すランナーに使う。",
                "\n  ".join(g))


def migration_profile() -> str:
    """案件の種別とチーム（2026-12-22 の決定に合わせた形）。#1148 で原稿の側に描いた絵をここへ移した。"""
    return """<svg viewBox="0 0 1180 540" role="img" aria-label="案件の種別とチーム（2026-12-22 の決定）。PJ 管理チームが案件の種別（スクラッチ・マイグレ・混在・未定）を確定する。人が選び、AI は RFP と食い違えば警告する。種別がマイグレか混在のときだけマイグレのチーム mig-team を呼ぶ。担当は legacy-analyst（現行の解析）と migration-mapper（非互換と変換の材料）。要件定義・設計・実装のチームはどの種別でも回す。データ移行は種別とは別の印 data_migration（既定は有）で決め、有なら移行計画書・照合とリハーサル・移行結果報告書を要件定義の移行計画の担当が主（インフラは副。照合の SQL は設計）で、移行設計書・対応表・移行ツール・変換仕様のデータの部分を設計が主で作る。移行手順書は全種別で作り、要件定義の移行計画の担当とインフラが主。共同の成果物は、現行を知る側が書くものはマイグレが主、新しい作りを決めるものは設計が主。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a33m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a33a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a33w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a33g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a33c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" font-size="13.5" font-weight="700" fill="var(--accent2)">案件の種別とチーム — マイグレは別のチーム、データ移行は別の印</text>
  <rect x="20" y="44" width="250" height="132" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="65" font-size="13" font-weight="700" fill="var(--text)">PJ 管理チーム</text>
  <text x="32" y="85" font-size="10.5" fill="var(--muted)">案件の種別を確定する</text>
  <text x="32" y="101" font-size="10.5" fill="var(--muted)">スクラッチ・マイグレ・混在・未定</text>
  <text x="32" y="121" font-size="10.5" fill="var(--muted)">人が選び、AI は RFP と</text>
  <text x="32" y="137" font-size="10.5" fill="var(--muted)">食い違えば警告する</text>
  <text x="32" y="161" font-size="10.5" fill="var(--muted)">データ移行の印（有・無）も決める</text>
  <rect x="330" y="44" width="830" height="132" rx="9" fill="color-mix(in srgb,var(--warn) 6%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="342" y="65" font-size="12" font-weight="700" fill="var(--warn)">マイグレのチーム /mig-team — 種別がマイグレか混在のときだけ呼ぶ（混在は現行を引き継ぐまとまりだけ）</text>
  <rect x="342" y="76" width="398" height="90" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="354" y="96" font-size="11.5" font-weight="700" fill="var(--text)">legacy-analyst（現行の解析）</text>
  <text x="354" y="115" font-size="10.5" fill="var(--muted)">現行資産一覧・現行仕様書</text>
  <text x="354" y="132" font-size="10.5" fill="var(--muted)">現新比較の方針と差の原因の分類（出力の比較）</text>
  <text x="354" y="149" font-size="10.5" fill="var(--muted)">凍結の後の現行の変更の追随</text>
  <rect x="750" y="76" width="398" height="90" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="762" y="96" font-size="11.5" font-weight="700" fill="var(--text)">migration-mapper（非互換と変換の材料）</text>
  <text x="762" y="115" font-size="10.5" fill="var(--muted)">非互換の一覧の下書き</text>
  <text x="762" y="132" font-size="10.5" fill="var(--muted)">プログラムやジョブの移し方の材料</text>
  <text x="762" y="149" font-size="10.5" fill="var(--muted)">トレーサビリティマトリックスの現行の列</text>
  <path d="M270,100 L326,100" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a33w)"/>
  <text x="299" y="90" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">マイグレ</text>
  <text x="299" y="116" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">混在</text>
  <text x="1160" y="204" text-anchor="end" font-size="11" font-weight="700" fill="var(--accent2)">どの種別でも回すチーム（人の関門の数と位置は同じ）</text>
  <rect x="330" y="214" width="250" height="66" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="342" y="235" font-size="13" font-weight="700" fill="var(--text)">要件定義チーム</text>
  <text x="342" y="253" font-size="10.5" fill="var(--muted)">次期の要件を決める</text>
  <text x="342" y="269" font-size="10.5" fill="var(--muted)">移行計画の担当を含む</text>
  <rect x="620" y="214" width="250" height="66" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="632" y="235" font-size="13" font-weight="700" fill="var(--text)">設計チーム</text>
  <text x="632" y="253" font-size="10.5" fill="var(--muted)">新しい作りを決める</text>
  <text x="632" y="269" font-size="10.5" fill="var(--muted)">変換仕様書・移行設計書は設計が主</text>
  <rect x="910" y="214" width="250" height="66" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="922" y="235" font-size="13" font-weight="700" fill="var(--text)">実装チーム</text>
  <text x="922" y="253" font-size="10.5" fill="var(--muted)">開発とテストのループ</text>
  <text x="922" y="269" font-size="10.5" fill="var(--muted)">移行ツールの実装を含む</text>
  <path d="M145,176 V247 H326" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a33m)"/>
  <text x="152" y="240" font-size="9.5" font-weight="700" fill="var(--muted)">全種別</text>
  <path d="M580,247 L616,247" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a33w)"/>
  <path d="M870,247 L906,247" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a33w)"/>
  <text x="598" y="238" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">承認</text>
  <text x="888" y="238" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">承認</text>
  <path d="M455,176 L455,210" fill="none" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a33w)"/>
  <text x="465" y="190" font-size="9.5" font-weight="700" fill="var(--warn)">現行の側の材料を渡す（マイグレと混在のときだけ）</text>
  <rect x="20" y="304" width="1140" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="32" y="325" font-size="12" font-weight="700" fill="var(--accent)">データ移行 — 種別とは別の印 data_migration（既定は「有」）。「有」なら種別に関わらず作る</text>
  <text x="32" y="346" font-size="10.5" fill="var(--muted)">移行計画書・移行設計書・データの対応表・移行ツール・データの照合と移行リハーサル・変換仕様書のデータの部分・移行結果報告書</text>
  <text x="32" y="363" font-size="10.5" fill="var(--muted)">主: 計画書・照合・リハーサル・結果報告書は migration-planner（インフラは副。照合の SQL は設計）。設計書・対応表・ツール・変換仕様は設計</text>
  <text x="32" y="379" font-size="10.5" fill="var(--muted)">マイグレの案件では、マイグレのチームが現行の側の材料を足す</text>
  <text x="32" y="398" font-size="11" font-weight="700" fill="var(--text)">移行手順書は、印が「無」でも全種別で作る（主は migration-planner とインフラ）</text>
  <rect x="20" y="424" width="560" height="70" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="445" font-size="12" font-weight="700" fill="var(--text)">共同の成果物の主と副</text>
  <text x="32" y="465" font-size="10.5" fill="var(--muted)">現行を知る側が書くもの → マイグレが主</text>
  <text x="32" y="482" font-size="10.5" fill="var(--muted)">新しい作りを決めるもの（変換仕様書・移行設計書の章） → 設計が主</text>
  <rect x="620" y="424" width="540" height="70" rx="9" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="890" y="452" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">受入（マイグレ・混在）: E2E のエビデンス + 現新比較の結果</text>
  <text x="890" y="474" text-anchor="middle" font-size="10" fill="var(--muted)">切り替えの判断は人だけが決める</text>
  <text x="590" y="524" text-anchor="middle" font-size="10.5" fill="var(--muted)">チームの分け方・担当・データ移行の印は決定（2026-12-22）。汎用版での実装と試しはまだ無い。PJ 管理チームの構成は本書に未記載</text>
</svg>"""


def ddl_flow() -> str:
    u = "a35"
    g = [_mk(u)]
    _tx(g, 20, 24, "DB の設計から DDL とスキーマのマイグレーションまで — AI は YAML だけを書き、DDL と版はプログラムと Actions が作る", 13.5, AC2, 700)
    g.append(_bbox(20, 48, 210, 196, "何で起こすか（詳細の YAML）", ["振る舞い → Gherkin", "画面 → 画面定義の YAML", "API → OpenAPI", "データ → エンティティ定義の YAML", "ルール → 決定表の YAML", "人が読む形はどれも生成する"], col=T, fill=_tint(T, 6)))
    g.append(_bbox(260, 48, 190, 96, "エンティティ定義", ["YAML（台帳 K3 の差分）", "data-architect が書く", "データスチュワードが承認"], col=T))
    g.append(_bbox(480, 48, 150, 96, "生成器（プログラム）", ["AI を使わない", "台帳（K3）の版と合わせる", "テナントの表に RLS の", "ひな形（N1・N16）"], col=AC2, fill=_tint(AC2, 6)))
    g.append(_bbox(660, 48, 140, 96, "db/schema.sql", ["あるべき姿の DDL", "生成物。手で直さない"]))
    g.append(_bbox(830, 48, 160, 96, "Actions db-migrate", ["PR ごとに差分を取る", "次の版を PR に足す", "main を取り込んだら", "作り直す"], col=OK, fill=_tint(OK, 6)))
    g.append(_bbox(1020, 48, 140, 96, "db/migrations", ["版つきの SQL", "マージ後は", "直さない"]))
    _ar(g, u, [(230, 96), (256, 96)])
    _ar(g, u, [(450, 96), (476, 96)])
    _ar(g, u, [(630, 96), (656, 96)])
    _ar(g, u, [(800, 96), (826, 96)])
    _ar(g, u, [(990, 96), (1016, 96)])
    g.append(_bbox(280, 176, 430, 68, "検査（PR に結果を書く）", ["破壊的な変更（表・列の削除）・データ次第で失敗する変更（NOT NULL の追加など）", "後方互換の崩れ・長いロック。同じ workflow で検査まで終える"], col=WARN, fill=_tint(WARN, 6)))
    g.append(_bbox(740, 176, 190, 68, "人の承認", ["データスチュワードが承認", "破壊的な変更はラベルで示す"]))
    g.append(_bbox(960, 176, 200, 68, "反映", ["release の前に deploy-db", "ECS の 1 回実行タスク → Aurora"], col=OK))
    _ar(g, u, [(1090, 144), (1090, 160), (495, 160), (495, 172)])
    _ar(g, u, [(710, 210), (736, 210)])
    _ar(g, u, [(930, 210), (956, 210)])
    _tx(g, 280, 276, "差分から作れないもの（変え方の意図は差分に出ない）", 11.5, M, 700)
    g.append(_bbox(280, 288, 290, 76, "名前の変更（表・列）", ["差分では削除と追加に見え、データが消える", "YAML の renamed_from から生成器が出す"], col=WARN))
    g.append(_bbox(590, 288, 280, 76, "データの移し替え", ["空の列を埋める・表を分ける", "db/data/ に人が書き、版と順番を合わせる"]))
    g.append(_bbox(890, 288, 270, 76, "道具が扱えないもの", ["RLS のポリシーは Atlas では有償版", "道具は N15 で決める"]))
    g.append(_bbox(20, 268, 210, 96, "AI（data-architect）", ["YAML を書く・直す", "DDL とマイグレーションは", "書かない（hooks H3）"], col=T))
    _tx(g, 590, 396, "全体が案。生成器と db-migrate は作っていない。差分を取る道具の候補は Atlas・sqldef・Alembic（N15）", 10.5, M, 400, "middle")
    _tx(g, 590, 414, "台帳を正本にし DDL を台帳から作る方針（AI 駆動開発の将来像 §7.3）を、実装の手順まで下ろしたもの", 10.5, M, 400, "middle")
    return _svg(1180, 428,
                "DB の設計から DDL とスキーマのマイグレーションまで（案）。詳細の YAML は、画面は画面定義の YAML、API は OpenAPI、データはエンティティ定義の YAML、ルールは決定表の YAML で書き、振る舞いは Gherkin で書く。"
                "data-architect がエンティティ定義の YAML（台帳 K3 の差分）を書き、AI を使わない生成器が db/schema.sql（あるべき姿の DDL）を作る。"
                "Actions の db-migrate が PR ごとに差分を取り、次の版のマイグレーションを db/migrations/ に足して検査する（破壊的な変更・データ次第で失敗する変更・後方互換の崩れ・長いロック）。"
                "YAML と版はデータスチュワードが承認し（破壊的な変更はラベルで示す）、release の前に deploy-db が ECS の 1 回実行タスクで Aurora に当てる。"
                "名前の変更（YAML の renamed_from）とデータの移し替え（db/data/ に人が書く）は差分から作れない。道具は N15 で決める。",
                "\n  ".join(g))


def compare_flow() -> str:
    u = "a34"
    g = [_mk(u)]
    _tx(g, 20, 24, "現新比較 — 同じ入力を現行と新に流し、揺れる値を伏せて比べ、差を 4 つに分ける", 13.5, AC2, 700)
    g.append(_bbox(20, 48, 190, 176, "同じ入力", ["業務の期間（日次・月次・締め・", "年次）と境界から選ぶ", "件数で網羅したと言わない", "本番の写しを使うなら", "どこでどう伏せるかは N48"], col=T))
    g.append(_bbox(250, 48, 180, 76, "現行のシステム", ["顧客の環境で動かすか", "出力をもらう"]))
    g.append(_bbox(250, 148, 180, 76, "新のシステム", ["検証環境（BDD のループ）"], col=OK))
    g.append(_bbox(470, 48, 210, 76, "現行の出力（golden master）", ["tests/golden/ に置く", "AI は直せない（hooks H3）"], col=WARN, fill=_tint(WARN, 6)))
    g.append(_bbox(470, 148, 210, 76, "新の出力", ["DB の更新・帳票・IF・画面"]))
    g.append(_bbox(720, 48, 160, 176, "揺れる値を伏せる", ["日時・採番", "並び順", "伏せる項目は", "現新比較方針書に書き", "人が承認する"]))
    g.append(_bbox(920, 48, 240, 176, "比べる観点", ["件数（テーブルごと）", "合計（金額・数量、科目別・月別）", "キー（漏れ・余り・重複）", "値（変換の規則どおりか）", "処理の結果（DB・帳票・IF・画面）", "期間の処理・時間・切替"], col=AC2, fill=_tint(AC2, 6)))
    _ar(g, u, [(210, 86), (246, 86)])
    _ar(g, u, [(210, 186), (246, 186)])
    _ar(g, u, [(430, 86), (466, 86)])
    _ar(g, u, [(430, 186), (466, 186)])
    _ar(g, u, [(680, 86), (716, 86)])
    _ar(g, u, [(680, 186), (716, 186)])
    _ar(g, u, [(880, 136), (916, 136)])
    cls = [(20, "一致", ["そのまま合格"], OK, False),
           (308, "許容する差", ["日時の形式・並び順・採番", "伏せて比べる。人が承認した範囲だけ"], T, False),
           (596, "意図した差", ["仕様の変更・不具合の修正・端数処理", "非互換の一覧などに載せ、人が承認する"], AC2, False),
           (884, "不一致", ["不具合か方針の漏れ", "ループへ戻す（AI は分類し直せない）"], WARN, False)]
    g.append(f'<path d="M1040,224 V246 H150 V258 M438,246 V258 M726,246 V258 M1014,246 V258" fill="none" stroke="{M}" stroke-width="1.6"/>')
    for x, t, ls, col, d in cls:
        g.append(_bbox(x, 262, 276, 76, t, ls, col=col, fill=_tint(col, 6)))
    _gatebox(g, 20, 360, 1140, 46, [("受入の証拠: 観点ごとの差の件数と分類・不一致 0・承認した許容と意図の差の一覧（BDD のループの 7 と 8）", 700), ("現新比較の結果は E2E のエビデンスと一緒に PR に付ける", 400)])
    _tx(g, 590, 432, "全体が案。golden master は現行の動きを記録するだけで、正しさは示さない（characterization test）。現行の不具合を引き継ぐか直すかは人が決める", 10.5, M, 400, "middle")
    _tx(g, 590, 450, "許容する差の範囲と合格の条件を誰が決めるかは N47", 10.5, M, 400, "middle")
    _tx(g, 590, 470, "件数・合計・キー・値の照合はデータ移行の共通の作業、処理の結果・期間の処理の比較はマイグレのチーム（§7.4 の表）", 10.5, AC, 700, "middle")
    return _svg(1180, 484,
                "現新比較（案）。業務の期間と境界から選んだ同じ入力を、現行のシステムと新のシステムに流す。現行の出力は golden master として tests/golden/ に置き、AI は直せない。"
                "日時・採番・並び順など揺れる値を伏せてから、件数・合計・キー・値・処理の結果・期間の処理・時間・切替の観点で比べる。"
                "差は一致・許容する差（人が承認した範囲）・意図した差（非互換の一覧などに載せて人が承認したもの）・不一致（不具合か方針の漏れ、ループへ戻す）の 4 つに分ける。"
                "受入の証拠は観点ごとの差の件数と分類、不一致 0、承認した許容と意図の差の一覧。件数・合計・キー・値の照合はデータ移行の共通の作業で、処理の結果と期間の処理の比較はマイグレのチームが受け持つ。",
                "\n  ".join(g))


def design_trace() -> str:
    u = "a29"
    g = [_mk(u)]
    _tx(g, 20, 24, "設計書のつながり — 一覧は 1 行を ID で特定し、ほかの設計書はその ID を外部キーで持つ", 13.5, AC2, 700)

    def doc(x, y, title, pk, fks, col=T, dash=False, w=200):
        h = 44 + 16 * len(fks)
        d = ' stroke-dasharray="5 4"' if dash else ''
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{BG2}" stroke="{col}" stroke-width="1.5"{d}/>')
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="7" fill="{_tint(col, 18)}"/>')
        _tx(g, x + 10, y + 17, title, 11.5, T, 700)
        _tx(g, x + 10, y + 40, pk, 10, T, 700)
        for i, f in enumerate(fks):
            _tx(g, x + 10, y + 56 + i * 16, f, 10, M)
        return h
    doc(20, 60, "要望一覧（要件定義）", "RQ-001 要望・出典", ["扱い（要件にした／対象外）"], AC)
    doc(20, 190, "業務要件・業務フロー", "BR-NNN 業務要件・BP-NN", ["要望 ID（FK）・誰の業務か"], AC)
    doc(270, 120, "機能一覧", "FN-NNN 機能", ["業務要件 ID（多対多）・要望 ID（FK）"], AC2)
    doc(520, 48, "画面一覧・画面設計書", "SC-NNN 画面", ["機能 ID（FK）・画面の項目"], AC2)
    doc(520, 140, "API 一覧・API 定義", "API-NNN エンドポイント", ["機能 ID（FK）・入出力の項目"], AC2)
    doc(520, 232, "バッチ一覧", "BT-NN バッチ", ["機能 ID（FK）・入出力"], AC2)
    doc(770, 140, "CRUD マトリックス", "機能 ID × エンティティ ID", ["C / R / U / D"], OK)
    doc(770, 262, "外部 IF 一覧・IF 定義", "IF-NN 相手・方向・方式", ["機能 ID（FK）・項目の行き先"], AC2)
    doc(970, 60, "エンティティ一覧・定義", "エンティティ ID（台帳 K3）", ["属性・型・制約"], OK, w=190)
    doc(270, 350, "シナリオ（*.feature）", "Scenario（要件 ID のタグ）", ["@RQ・@FN（FK）"], WARN)
    doc(520, 350, "テストと結果", "テスト（tests/）", ["シナリオ（FK）・結果"], WARN)
    # 矢印（FK の向き: 持つ側 → 参照先）
    _ar(g, u, [(120, 190), (120, 124)])
    _ar(g, u, [(270, 160), (224, 100)])
    _ar(g, u, [(270, 175), (224, 225)])
    _ar(g, u, [(520, 80), (474, 150)])
    _ar(g, u, [(520, 170), (474, 170)])
    _ar(g, u, [(520, 260), (474, 190)])
    _ar(g, u, [(770, 172), (724, 172)])
    _ar(g, u, [(970, 172), (970, 124)], OK, "g")
    g.append(f'<path d="M970,124 H974" stroke="none"/>')
    _ar(g, u, [(870, 140), (966, 100)], OK, "g")
    _ar(g, u, [(870, 262), (870, 212)], OK, "g")
    _tx(g, 878, 242, "項目の行き先", 9.5, OK, 700)
    _ar(g, u, [(720, 64), (966, 76)], OK, "g", dash=True)
    _tx(g, 845, 60, "画面の項目 = 属性", 9.5, OK, 700, "middle")
    _ar(g, u, [(370, 350), (370, 172)], WARN, "w")
    _ar(g, u, [(270, 392), (240, 392), (240, 84), (224, 84)], WARN, "w")
    _ar(g, u, [(520, 380), (474, 380)], WARN, "w")
    # 検査の凡例
    g.append(_bbox(770, 340, 390, 112, "検査（trace-check の案）", ["要件にした要望が、業務要件を通じて機能につながらない",
                                                            "機能に画面・API・バッチのどれもつながっていない",
                                                            "画面・API の項目がエンティティの属性に無い", "要件に受け入れのシナリオが 1 本も無い"], col=WARN, dash=True))
    _tx(g, 590, 480, "矢印 = 外部キー（矢印の元が、先の ID を持つ）。特許庁の設計書関連図（様式案 1）の考え方を借り、ID は本案件の台帳と要件の ID に合わせた（案）", 10.5, M, 400, "middle")
    return _svg(1180, 496,
                "設計書のつながり（案）。要望一覧（RQ）と業務要件・業務フロー（BR・BP）から機能一覧（FN）がつながり、機能 ID を画面一覧・画面設計書（SC）、API 一覧・定義、バッチ一覧（BT）、外部 IF 一覧（IF）が外部キーで持つ。"
                "CRUD マトリックスが機能とエンティティ（台帳 K3）をつなぎ、画面の項目と IF の項目はエンティティの属性を指す。シナリオ（*.feature）は要件 ID のタグで要望と機能を指し、テストと結果はシナリオを指す。"
                "trace-check の検査は、要望が業務要件を通じて機能につながらない・機能に画面や API が無い・項目が属性に無い・要件にシナリオが無いを見つける。特許庁の設計書関連図（様式案 1）の考え方を借りた。",
                "\n  ".join(g))


def harness_hooks() -> str:
    u = "a32"
    g = [_mk(u)]
    _tx(g, 20, 24, "ハーネスの部品 — どこに置き、hooks がセッションのどの時点で効くか", 13.5, AC2, 700)
    cols = [(20, "汎用版のリポジトリ（写して同期する）", AC2,
             ["Skill: req-team・design-team・build-loop", "  req-extract・estimate・design-docs", "  trace-check・spec-gen・test-plan",
              "  e2e-evidence・review・status ほか", "Subagent 約 30・マイグレのチーム（/mig-team）", "hooks のスクリプト（H1〜H13）", "検査のスクリプト・テンプレート"]),
            (410, "アプリのリポジトリ（案件ごと）", T,
             ["CLAUDE.md（200 行未満）", "  チームと触ってよい場所・人の関門", "  やってはいけないこと・完了の言い方",
              ".claude/rules/（対象パスつき）", "  requirements・design・spec-writing", "  testing・coding・infra・security",
              ".claude/settings.json・.mcp.json（版を固定）"]),
            (800, "各人の手元（~/.claude/）", M,
             ["Agent Teams を有効にする設定", "  （実験的。要件定義と設計の人だけ）", "表示の好み",
              "", "※ 定義に書いた hooks は、プロジェクトの", "  Subagent では -p で動かず、Plugin の", "  Subagent では無視される → 案件の設定へ"])]
    for x, t, col, subs in cols:
        g.append(_bbox(x, 44, 360, 150, t, subs, col=col, fill=_tint(col, 5) if col != M else None))
    # タイムライン
    _tx(g, 20, 230, "hooks が効く時点（1 セッションの流れ）", 12.5, T, 700)
    g.append(f'<line x1="40" y1="262" x2="1150" y2="262" stroke="{BD}" stroke-width="3"/>')
    ev = [(70, "SessionStart", "H1 状態を読む", None),
          (190, "UserPromptSubmit", "H2 顧客名を警告", None),
          (330, "PreToolUse", "H3 仕様書の書き換え", "止める"),
          (330, "", "H4 force push・本番", "止める"),
          (330, "", "H12 書いてよい場所", "止める"),
          (480, "PostToolUse", "H5 整形・lint・構文", None),
          (480, "", "H13 MCP の出力を伏せる", "置き換える"),
          (630, "SubagentStop", "H7 出力の形・証拠", "続けさせる"),
          (770, "TaskCompleted", "H8 成果物と検査", "止める"),
          (770, "TeammateIdle", "H9 未提出なら続ける", None),
          (920, "Stop", "H6 速い検査", "続けさせる"),
          (1020, "PreCompact", "H10 途中の状態", None),
          (1110, "SessionEnd", "H11 実行の記録", None)]
    seen = {}
    for x, name, what, act in ev:
        k = seen.get(x, 0); seen[x] = k + 1
        if k == 0:
            g.append(f'<circle cx="{x}" cy="262" r="6" fill="{AC2 if act else BG2}" stroke="{AC2}" stroke-width="2"/>')
            _tx(g, x, 250, name, 10, T, 700, "middle")
        y = 286 + k * 44 if not name or k == 0 else 286 + k * 44
        if name and k == 1:
            _tx(g, x, y - 2, name, 10, T, 700, "middle")
            y += 14
        _tx(g, x, y, what, 10, M, 400, "middle")
        if act:
            _tx(g, x, y + 15, act, 9.5, WARN, 700, "middle")
    g.append(_bbox(20, 380, 560, 76, "H3 が要の理由", ["AI は、通らないテストを消す・期待値を書き換える・検査の仕掛けを触る近道を取ることがある",
                                                  "合格の条件（仕様書と期待値）を、ループの中の AI が変えられない場所に置く（agent_type で判定）"], col=WARN))
    g.append(_bbox(600, 380, 560, 76, "公式の決まり（2026-12-18 に確認）", ["Stop で続けさせるのは連続 8 回で打ち切り（環境変数で変更可）",
                                                                   "TaskCompleted・TeammateIdle は終了コード 2 で完了を止めて差し戻す（Agent Teams）"], col=AC))
    _tx(g, 590, 482, "全体が案。取り方は D-17・D-19（MCP で都度読み、原文を置かない。RFP は伏せない）、議事録などの伏せ字の範囲は N50、Skill と Subagent の数は試しに 1 機能を通してから見直す", 10.5, M, 400, "middle")
    return _svg(1180, 498,
                "ハーネスの部品と hooks（案）。置き場所は 3 つ: 汎用版のリポジトリ（案件へ写して同期する。Skill: req-team・design-team・build-loop など約 20、Subagent 約 30、hooks のスクリプト、検査とテンプレート、マイグレのチーム（/mig-team））、"
                "アプリのリポジトリ（CLAUDE.md 200 行未満、対象パスつきのルール、settings.json と .mcp.json）、各人の手元（Agent Teams を有効にする設定）。"
                "hooks はセッションの流れの各時点で効く: SessionStart で状態を読む、UserPromptSubmit で顧客名を警告、PreToolUse で仕様書と期待値の書き換え・force push と本番の操作・書いてよい場所の外への書き込みを止める、"
                "PostToolUse で整形・lint と、MCP の出力（チケット・チャット・議事録）を伏せ字に置き換える、SubagentStop で出力の形、TaskCompleted と TeammateIdle で成果物と検査、Stop で速い検査が通るまで続けさせる、PreCompact で途中の状態、SessionEnd で実行の記録。"
                "Subagent の定義に書いた hooks は、プロジェクトの Subagent では -p で動かず、Plugin の Subagent では無視されるため、案件の設定に置く。",
                "\n  ".join(g))



if __name__ == "__main__":
    targets = {
        # A-01 は 2 箇所に載せる（運営ガイド §1.2 とアーキ 00 §1.2）。A-20 は 3 箇所（アーキ 00 §1.1・運営ガイド §1.1・事前整理の計画 §2.2）。
        # 詳細（A-02 / A-03）はアーキテクチャ側だけ。
        "pj-operation-guide": [("o-01", positioning("pj-operation-guide")),
                               ("h-02", org_chart()),
                               ("o-07", dev_overview()),
                               ("a-01", with_strip(architecture(), {"L1", "GW", "L3", "L4", "L5", "L6", "X"})),
                               ("a-20", drawio_svg(A20_DRAWIO, "A20", A20_LABEL))],
        "architecture/00-overview": [("o-01", positioning("architecture")),
                                     ("a-20", drawio_svg(A20_DRAWIO, "A20", A20_LABEL)),
                                     ("a-01", with_strip(architecture(), {"L1", "GW", "L3", "L4", "L5", "L6", "X"})),
                                     ("a-02", module_maturity()),
                                     ("a-03", drawio_svg(A03_DRAWIO, "A03", A03_LABEL))],
        "architecture/01-business": [("y-06", business_map()), ("y-08", target_map()), ("y-07", dx_level_map()), ("y-05", biz_flow()), ("y-01", revenue_path())],
        "architecture/03-infrastructure": [("e-01", with_strip(system_landscape(), {"L1", "L2", "GW", "L3", "L4", "L5", "L6", "L7", "X"})),
                                          ("a-13", drawio_svg(A13_DRAWIO, "A13", A13_LABEL)),
                                          ("a-14", drawio_svg(A14_DRAWIO, "A14", A14_LABEL))],
        # 2026-12-16 再編: 旧 07 の取引（A-18・A-22）は 04、2 つの HUB（A-16・A-17・A-21・A-23）は 05、旧 08 の A-20 は 00
        "architecture/04-data": [("a-04", data_matrix()), ("a-05", golden_pattern()),
                                 ("a-06", master_decision()),
                                 ("a-15", drawio_svg(A15_DRAWIO, "A15", A15_LABEL)),
                                 ("a-18", drawio_svg(A18_DRAWIO, "A18", A18_LABEL)),
                                 ("a-22", drawio_svg(A22_DRAWIO, "A22", A22_LABEL))],
        "architecture/05-data-future": [("a-23", drawio_svg(A23_DRAWIO, "A23", A23_LABEL)),
                                        ("a-16", drawio_svg(A16_DRAWIO, "A16", A16_LABEL)),
                                        ("a-17", drawio_svg(A17_DRAWIO, "A17", A17_LABEL)),
                                        ("a-21", drawio_svg(A21_DRAWIO, "A21", A21_LABEL)),
                                        ("a-07", with_strip(data_future(), {"L5", "L6"})), ("a-08", catalog_asset()),
                                        ("a-09", future_stages())],
        "architecture/06-ai-driven-future": [("a-10", drawio_svg(A10_DRAWIO, "A10", A10_LABEL)), ("a-11", knowledge_model()),
                                             ("a-12", ai_flow()),
                                             ("a-24", drawio_svg(A24_DRAWIO, "A24", A24_LABEL)),
                                             ("a-25", env_loop())],
        "system-implementation-design": [
            ("o-01", positioning("system-implementation-design")),
            ("a-10", drawio_svg(A10_DRAWIO, "A10", A10_LABEL)),
            ("e-04", stack()),
            ("o-09", drawio_svg(O09_DRAWIO, "O09", O09_LABEL)),
        ],
        # 2026-12-15 に親からサブ設計へ移した図
        "implementation/01-claude-code": [("o-05", standard_units())],
        "implementation/05-product-standards": [("o-08", std_axes())],
        "implementation/06-docs-generation": [("e-05", doc_pipeline())],
        "implementation/07-change-intake": [("o-04", card_review())],
        "implementation/08-agent-teams": [("a-26", teams_overview()), ("a-33", migration_profile()), ("a-34", compare_flow()), ("a-35", ddl_flow()), ("a-30", req_team()),
                                          ("a-31", design_team()), ("a-29", design_trace()),
                                          ("a-27", bdd_loop()), ("a-32", harness_hooks()),
                                          ("a-28", repos_aws())],
        "implementation/09-bdd-loop": [("a-27", bdd_loop())],
        "requirements-deliverables": [("o-01", positioning("requirements-deliverables")),
                                      ("r-03", phase_map())],
        "open-questions": [("o-01", positioning("open-questions"))],
        "diagram-inventory": [("o-01", positioning("diagram-inventory"))],
        "basics/01-erp-toha": [("b-01", erp_solves()), ("b-02", journal_sources())],
        "basics/04-invoice-denchoho": [("b-03", tax_credit())],
        "basics/06-erp-landscape": [("y-02", positioning_price()),
                                    ("y-04", feature_matrix())],
        "basics/30-seisan-gyomu": [("b-04", seisan_flow()), ("b-05", seisan_types())],
        "pre-project-plan": [("o-01", positioning("pre-project-plan")),
                         ("n-01", drawio_svg(N01_DRAWIO, "N01", N01_LABEL)),
                         ("a-20", drawio_svg(A20_DRAWIO, "A20", A20_LABEL))],
        "architecture/02-system": [("a-19", drawio_svg(A19_DRAWIO, "A19", A19_LABEL))],
        "basics/60-metadata-hub": [("b-13", drawio_svg(B13_DRAWIO, "B13", B13_LABEL)),
                                   ("b-14", drawio_svg(B14_DRAWIO, "B14", B14_LABEL)),
                                   ("b-15", drawio_svg(B15_DRAWIO, "B15", B15_LABEL))],
        "basics/31-seisan-kinou": [("b-06", seisan_functions()), ("b-07", mrp_backward()),
                                   ("b-08", order_states()), ("b-09", cost_flow())],
        "basics/32-seisan-flow": [("b-10", seisan_swim_a()), ("b-11", seisan_swim_b()),
                                  ("b-12", seisan_cycles())],
    }
    # 2026-12-17 オーナー指示: サブ系の文書（アーキテクチャ 01〜06・インプリメント設計 01〜10）の冒頭にも立ち位置の図
    for sub_md in sorted(list((ERP / "architecture").glob("0[1-9]-*.md")) + list((ERP / "implementation").glob("[0-9][0-9]-*.md"))):
        slug = f"{sub_md.parent.name}/{sub_md.stem}"
        h1 = sub_md.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        label = re.sub(r"^\d\d\s*(—\s*)?", "", h1)            # 「01 — 」を外す
        label = re.sub(r"（.*$", "", label).split(" — ")[0].strip()  # 末尾の（…）と副題を外す
        series = "architecture" if sub_md.parent.name == "architecture" else "system-implementation-design"
        targets.setdefault(slug, []).insert(0, ("o-01", positioning(series, sub=label)))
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
