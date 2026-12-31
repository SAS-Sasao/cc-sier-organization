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
from erp_docmap import doc_map  # noqa: E402
import erp_figs_intro_a as IA  # noqa: E402
import erp_figs_intro_b as IB  # noqa: E402
import erp_figs_arch_a as ARCH_A  # noqa: E402
import erp_figs_arch_b as ARCH_B  # noqa: E402
import erp_figs_arch_c as ARCH_C  # noqa: E402
import erp_figs_arch_d as ARCH_D  # noqa: E402
import erp_figs_impl_a as IMPL_A  # noqa: E402
import erp_figs_impl_b as IMPL_B  # noqa: E402
import erp_figs_impl_c as IMPL_C  # noqa: E402
import erp_figs_impl_d as IMPL_D  # noqa: E402
from erp_figs import (architecture_v2, business_v2, handoff_v2, maturity_v2, overview_v2,  # noqa: E402
                      seisan_cycles_v2, seisan_flow_all)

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


def ic_person(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.22:.2f}" stroke-linecap="round">'
            f'<circle cx="{cx}" cy="{cy-r*0.42}" r="{r*0.34}"/>'
            f'<path d="M{cx-r*0.62},{cy+r*0.72} a{r*0.62},{r*0.58} 0 0 1 {r*1.24},0"/></g>')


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


def ic_brain(cx, cy, r, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="{r*0.18:.2f}" stroke-linecap="round">'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.62}"/>'
            f'<path d="M{cx-r*0.62},{cy} h{r*1.24}"/><path d="M{cx},{cy-r*0.62} v{r*1.24}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.18}" fill="{col}" stroke="none"/></g>')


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


def line(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{M}" stroke-width="1.5"/>'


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


# ── N-01 週次スケジュール（事前整理）──
# 原本は draw.io（docs/erp/drawio/n-01-pre-project-plan.drawio）。人が draw.io で直し、ここで SVG にする。
N01_DRAWIO = ERP / "drawio/n-01-pre-project-plan.drawio"
N01_LABEL = ("事前整理の週次計画（12/16〜1/29）。週は矢羽で、P1 12/16〜18、P2 12/21〜25、年末年始 12/28〜1/4（休みと仮定）、P3 1/5〜8、P4 1/12〜15、P5 1/18〜22、P6 1/25〜29、右端が 2 月の PJ 開始。"
             "行は柱 1 企画（期限が 12/12 の未決 7 件の確認、背景・競合・ターゲット、価格と開発・運用費の試算、目標シナリオとブランディング、マーケティングとロードマップ、通し読み）、"
             "柱 2 アーキ（共通トランザクションとサービス HUB 2 案、全体図の更新と MDM の入口、スタックの前提と論点の起票、食い違いの反映、整合の確認、通し読み）、"
             "柱 3 インプリ（位置づけの案、穴の明示、小さな試行は任意、素案の確定、通し読み）、オーナーの判断（比較の観点と重みとリアルタイムの線 N20、ターゲット（D-16 で決定）と削除の扱い N22、課金単位とクラウドと HUB の方式 N21・N25、価格 Q-14、MVP の範囲、2 月の入口）。"
             "灰の矢印は柱の中の流れ。青は柱をまたぐ依存で、HUB 2 案の比較から観点と重みの判断へ、スタックの前提から穴の明示へ。"
             "橙はオーナーの判断が効く先で、費用の試算から HUB の方式の判断へ、その判断から食い違いの反映へ、ターゲットから目標シナリオ・ブランディングへ、価格からマーケティングへ、MVP の範囲から素案の確定へ。緑は各行の通し読みから 2 月へ。")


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
        # A-01 は 2 箇所に載せる（運営ガイド §1.2 とアーキ 00 §1.2）。A-20 は 3 箇所（アーキ 00 §1.1・運営ガイド §1.1・事前整理の計画 §2.2）。
        # 詳細（A-02 / A-03）はアーキテクチャ側だけ。
        "pj-operation-guide": [("h-02", org_chart()),
                               ("o-07", dev_overview()),
                               ("a-01", architecture_v2()),
                               ("a-20", overview_v2())],
        "architecture/00-overview": [("a-20", overview_v2()),
                                     ("a-01", architecture_v2()), ("a-02", maturity_v2())],
        "architecture/01-business": [("y-06", business_v2()),
                                     ("y-08", ARCH_A.target_map_v2()),
                                     ("y-07", ARCH_A.dx_level_map_v2()),
                                     ("y-05", handoff_v2()),
                                     ("y-01", ARCH_A.revenue_path_v2())],
        "architecture/03-infrastructure": [("e-01", ARCH_A.system_landscape_v2()),
                                           ("a-13", ARCH_A.catalog_entry()),
                                           ("a-14", ARCH_A.schema_release())],
        # 2026-12-16 再編: 旧 07 の取引（A-18・A-22）は 04、2 つの HUB（A-16・A-17・A-21・A-23）は 05、旧 08 の A-20 は 00
        "architecture/04-data": [("a-04", ARCH_B.data_matrix_v2()),
                                 ("a-05", ARCH_B.golden_pattern_v2()),
                                 ("a-06", ARCH_B.master_decision_v2()),
                                 ("a-15", ARCH_B.manage_place()),
                                 ("a-18", ARCH_B.latency_map()),
                                 ("a-22", ARCH_B.transaction_model())],
        "architecture/05-data-future": [("a-23", ARCH_C.two_hubs()),
                                        ("a-16", ARCH_C.hub_plan_a()),
                                        ("a-17", ARCH_C.hub_plan_b()),
                                        ("a-21", ARCH_C.sync_api()),
                                        ("a-07", ARCH_C.data_flow_future()),
                                        ("a-08", ARCH_C.catalog_asset_v2()),
                                        ("a-09", ARCH_C.future_stages_v2())],
        "architecture/06-ai-driven-future": [("a-10", ARCH_D.ai_blueprint()),
                                             ("a-11", ARCH_D.knowledge_model_v2()),
                                             ("a-12", ARCH_D.ai_steps()),
                                             ("a-24", ARCH_D.software_factory()),
                                             ("a-25", ARCH_D.env_loop_v2())],
        "system-implementation-design": [
            ("a-10", ARCH_D.ai_blueprint()),
            ("e-04", IMPL_D.stack_v2()),
            ("o-09", IMPL_D.impl_map()),
        ],
        # 2026-12-15 に親からサブ設計へ移した図
        "implementation/01-claude-code": [("o-05", IMPL_C.standard_units_v2())],
        "implementation/05-product-standards": [("o-08", IMPL_C.std_axes_v2())],
        "implementation/06-docs-generation": [("e-05", IMPL_D.doc_pipeline_v2())],
        "implementation/07-change-intake": [("o-04", IMPL_D.card_review_v2())],
        "implementation/08-agent-teams": [("a-26", IMPL_A.teams_overview_v2()), ("a-33", IMPL_B.case_types_v2()), ("a-34", IMPL_B.compare_flow_v2()), ("a-35", IMPL_B.ddl_flow_v2()), ("a-30", IMPL_A.req_team_v2()),
                                          ("a-31", IMPL_A.design_team_v2()), ("a-29", IMPL_B.design_trace_v2()),
                                          ("a-27", IMPL_B.bdd_loop_v2()), ("a-32", IMPL_B.harness_parts_v2()),
                                          ("a-28", IMPL_B.repos_aws_v2())],
        "implementation/09-bdd-loop": [("a-27", IMPL_B.bdd_loop_v2())],
        "requirements-deliverables": [("r-03", phase_map())],
        "basics/01-erp-toha": [("b-01", IA.erp_solves()), ("b-02", IA.journal_sources())],
        "basics/03-master-rireki": [("b-16", IA.history_period())],
        "basics/04-invoice-denchoho": [("b-03", IA.tax_credit())],
        "basics/06-erp-landscape": [("y-02", IA.price_position()),
                                    ("y-04", IA.feature_matrix_v2())],
        "basics/30-seisan-gyomu": [("b-04", IB.seisan_overview()), ("b-05", IB.seisan_types_v2())],
        "pre-project-plan": [("n-01", drawio_svg(N01_DRAWIO, "N01", N01_LABEL)),
                         ("a-20", overview_v2())],
        "architecture/02-system": [("a-19", ARCH_A.system_layers())],
        "basics/60-metadata-hub": [("b-13", IB.hub_overview()),
                                   ("b-14", IB.claude_demo()),
                                   ("b-15", IB.agent_foundation())],
        "basics/31-seisan-kinou": [("b-06", IB.seisan_functions_v2()), ("b-07", IB.mrp_backward_v2()),
                                   ("b-08", IB.order_states_v2()), ("b-09", IB.cost_flow_v2())],
        "basics/32-seisan-flow": [("b-10", seisan_flow_all()), ("b-12", seisan_cycles_v2())],
    }
    # 文書の立ち位置は、全部の文書に同じ 1 枚を載せる
    for md in sorted(ERP.rglob("*.md")):
        slug = str(md.relative_to(ERP))[:-3]
        targets.setdefault(slug, []).insert(0, ("o-01", doc_map(slug)))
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
