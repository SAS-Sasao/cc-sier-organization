"""システム構成のレイヤー（図 A-19）での位置を示す札の帯。

2026-12-17 オーナー指示: アーキテクチャの図はどれも、L1〜L7 のどの層を描いた図かが分かるようにする。
サービス HUB（L4）・データ HUB（L5 の hub スキーマ）を詳しく描いた図は、その 2 層を濃く塗る。

帯は図の下端に足す（本体の座標は動かさない）。
- 生成器（gen-erp-diagrams.py）: with_strip() が viewBox の高さを STRIP_H 伸ばし、下端に帯を描く
- draw.io: strip_cells() のセルを pageHeight の下に足し、pageHeight を STRIP_H 伸ばす
"""
from xml.sax.saxutils import escape

STRIP_H = 30
# (キー, 札の文字, 幅)。並びは図 A-19 の上から下
LAYERS = [("L1", "L1 利用者接点", 84), ("GW", "入口バー", 62), ("L2", "L2 拡張・自動化", 94),
          ("L3", "L3 業務アプリ", 84), ("L4", "L4 サービス HUB", 96), ("L5", "L5 データ基盤", 84),
          ("L6", "L6 分析・活用", 82), ("L7", "L7 実行基盤", 74), ("X", "横断 3 帯", 62)]
LEAD = "システム構成のレイヤー（図 A-19）での位置:"


def _width():
    return sum(w for _, _, w in LAYERS) + 4 * (len(LAYERS) - 1)


def strip_svg(W, hi, note="", y0=0):
    """右寄せの札の帯。hi は濃く塗る層のキー（例 {"L4", "L5"}）。"""
    x = W - 20 - _width()
    out = [f'<text x="{x - 8}" y="{y0 + 19}" text-anchor="end" font-size="9.5" fill="var(--muted)">'
           f'{escape(LEAD)}{escape("　" + note) if note else ""}</text>']
    for k, t, w in LAYERS:
        on = k in hi
        fill = "var(--info)" if on else "var(--bg3)"
        col = "#fff" if on else "var(--muted)"
        stroke = "var(--info)" if on else "var(--border2)"
        out.append(f'<rect x="{x}" y="{y0 + 6}" width="{w}" height="18" rx="9" fill="{fill}" stroke="{stroke}"/>'
                   f'<text x="{x + w / 2:g}" y="{y0 + 18.5}" text-anchor="middle" font-size="9" '
                   f'font-weight="{700 if on else 400}" fill="{col}">{escape(t)}</text>')
        x += w + 4
    return "".join(out)


def strip_cells(W, hi, note="", prefix="lyr"):
    """draw.io の mxCell の XML（parent="1"）。"""
    x = W - 20 - _width()
    lead = escape(LEAD + ("　" + note if note else ""))
    cells = [f'<mxCell id="{prefix}_lead" value="{lead}" style="text;html=1;align=right;verticalAlign=middle;'
             f'fontSize=9.5;fontColor=#6b7280;strokeColor=none;fillColor=none;" vertex="1" parent="1">'
             f'<mxGeometry x="{x - 8 - min(600, x - 28):g}" y="6" width="{min(600, x - 28):g}" height="18" as="geometry"/></mxCell>']
    for k, t, w in LAYERS:
        on = k in hi
        # 色は drawio2svg.py の対応表にある色を使う（#2f6fbf = info、#eef2f7 = bg3、#c3ccd8 = border2）
        st = ("rounded=1;arcSize=50;whiteSpace=wrap;html=1;fontSize=9;"
              + ("fillColor=#2f6fbf;strokeColor=#2f6fbf;fontColor=#fefefe;" if on
                 else "fillColor=#eef2f7;strokeColor=#c3ccd8;fontColor=#6b7280;"))
        v = escape(f"<b>{t}</b>") if on else escape(t)
        cells.append(f'<mxCell id="{prefix}_{k}" value="{v}" style="{st}" vertex="1" parent="1">'
                     f'<mxGeometry x="{x}" y="6" width="{w}" height="18" as="geometry"/></mxCell>')
        x += w + 4
    return cells


def with_strip(svg, hi, note=""):
    """生成器の SVG の下端に帯を足す（viewBox の高さを STRIP_H 伸ばす）。"""
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    W, H = float(m.group(1)), float(m.group(2))
    svg = svg.replace(m.group(0), f'viewBox="0 0 {W:g} {H + STRIP_H:g}"', 1)
    i = svg.rindex("</svg>")
    return svg[:i] + strip_svg(W, hi, note, y0=H - 2) + "\n" + svg[i:]
