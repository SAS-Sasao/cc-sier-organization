#!/usr/bin/env python3
"""draw.io（.drawio、非圧縮 XML）を、ERP ページに埋め込む SVG に変換する。

draw.io は図の原本（人が開いて直せる）、SVG は配信用。draw.io の書き出し機能は
手元に無く、外部のレンダラに図を送ることもしないため、必要な分だけをここで描く。

扱う範囲（これ以外の図形は描かない。使うなら足すこと）:
  - 角丸の矩形（fillColor / strokeColor / strokeWidth / dashed / shadow / swimlane は矩形扱い）
  - text 形状（枠なしの文字）
  - ラベルの html: <b> / <br> / <font color> のみ。align / verticalAlign=top / spacingTop
  - 辺: 折れ点（<Array as="points">）をそのまま結ぶ。端点も折れ点に入れておくこと

色は draw.io 上の固定色を CSS 変数に置き換える（ダーク / ライト両対応のため）。
表に無い色はそのまま出す。
"""
import html
import re
import xml.etree.ElementTree as ET
from pathlib import Path

COLOR = {
    # 人・AI・GitHub・AWS の線と、その薄い塗り
    "#d9822b": "var(--warn)", "#fff4e5": "color-mix(in srgb,var(--warn) 11%,var(--bg2))",
    "#7c5cbf": "var(--accent2)", "#f1ecfb": "color-mix(in srgb,var(--accent2) 11%,var(--bg2))",
    "#2da44e": "var(--ok)", "#eaf6ec": "color-mix(in srgb,var(--ok) 11%,var(--bg2))",
    "#2f6fbf": "var(--info)", "#e8f0fb": "color-mix(in srgb,var(--info) 11%,var(--bg2))",
    # 地の色
    "#f7f9fb": "var(--bg2)", "#eef2f7": "var(--bg3)", "#c3ccd8": "var(--border2)",
    "#6b7280": "var(--muted)", "#1f2937": "var(--text)", "#374151": "var(--text)",
    "#ffffff": "var(--bg)",
}


def _c(v, default="none"):
    if not v or v == "none":
        return default
    return COLOR.get(v.lower(), v)


def _style(s):
    d = {}
    for part in (s or "").split(";"):
        if not part:
            continue
        k, _, v = part.partition("=")
        d[k] = v if _ else "1"
    return d


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _lines(value, default_color):
    """html のラベルを行ごとの [(文字, 太字か, 色)] に分ける。"""
    out = []
    for raw in re.split(r"<br\s*/?>", value or ""):
        bold = "<b>" in raw
        m = re.search(r'<font color="([^"]+)">', raw)
        color = _c(m.group(1)) if m else default_color
        text = html.unescape(re.sub(r"<[^>]+>", "", raw))
        out.append((text, bold, color))
    return out


def drawio_svg(path, uid, label):
    root = ET.parse(path).getroot()
    model = root.find(".//mxGraphModel")
    W, H = int(float(model.get("pageWidth"))), int(float(model.get("pageHeight")))
    cells = model.find("root")

    colors_used = set()
    shapes, edges = [], []
    for cell in cells:
        st = _style(cell.get("style"))
        geo = cell.find("mxGeometry")
        if cell.get("vertex") == "1":
            x, y = float(geo.get("x", 0)), float(geo.get("y", 0))
            w, h = float(geo.get("width")), float(geo.get("height"))
            fs = float(st.get("fontSize", 11))
            fc = _c(st.get("fontColor"), "var(--text)")
            g = []
            if "text" not in st:
                arc = min(float(st.get("arcSize", 10)) / 100 * min(w, h), 12)
                dash = ' stroke-dasharray="5 4"' if st.get("dashed") == "1" else ""
                sw = st.get("strokeWidth", "1.3")
                sh = f' filter="url(#sh{uid})"' if st.get("shadow") == "1" else ""
                g.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{arc:g}" '
                         f'fill="{_c(st.get("fillColor"), "var(--bg2)")}" stroke="{_c(st.get("strokeColor"))}" '
                         f'stroke-width="{sw}"{dash}{sh}/>')
            lines = _lines(html.unescape(cell.get("value", "")), fc) if cell.get("value") else []
            if lines:
                lh = fs * 1.36
                align = st.get("align", "center")
                if align == "left":
                    tx, anchor = x + float(st.get("spacingLeft", 0)), "start"
                else:
                    tx, anchor = x + w / 2, "middle"
                if st.get("verticalAlign") == "top":
                    ty = y + float(st.get("spacingTop", 4)) + fs
                else:
                    ty = y + h / 2 - (len(lines) - 1) * lh / 2 + fs * 0.36
                for i, (t, b, col) in enumerate(lines):
                    size = fs if (b or i == 0) else fs - 0.8
                    wt = ' font-weight="700"' if b else ""
                    g.append(f'<text x="{tx:g}" y="{ty + i * lh:.1f}" text-anchor="{anchor}" '
                             f'font-size="{size:g}"{wt} fill="{col}">{_esc(t)}</text>')
            shapes.append("".join(g))
        elif cell.get("edge") == "1":
            pts = [(float(p.get("x")), float(p.get("y"))) for p in geo.findall("./Array/mxPoint")]
            if len(pts) < 2:
                raise ValueError(f"{path}: 辺 {cell.get('id')} に端点を含む折れ点がありません")
            col = _c(st.get("strokeColor"), "var(--muted)")
            colors_used.add(col)
            dash = ' stroke-dasharray="6 4"' if st.get("dashed") == "1" else ""
            d = "M" + " L".join(f"{x:g},{y:g}" for x, y in pts)
            edges.append((col, f'<path d="{d}" fill="none" stroke="{col}" '
                               f'stroke-width="{st.get("strokeWidth", "1.5")}"{dash} marker-end="url(#{{{col}}})"/>'))
    order = sorted(colors_used)
    marks = {c: f"ar{uid}{i}" for i, c in enumerate(order)}
    defs = ["<defs>"] + [
        f'<marker id="{m}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>' for c, m in marks.items()] + [
        f'<filter id="sh{uid}" x="-25%" y="-25%" width="150%" height="160%">'
        f'<feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>', "</defs>"]
    # 線は箱の上に描く（箱の影で線が切れて見えないように）
    body = defs + shapes + [p.replace("{" + c + "}", marks[c]) for c, p in edges]
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W * 0.82)}px);max-width:{W}px;'
            f'display:block;margin:4px auto;font-family:system-ui,sans-serif">\n  '
            + "\n  ".join(body) + "\n</svg>")


if __name__ == "__main__":
    import sys
    print(drawio_svg(Path(sys.argv[1]), "X", "preview"))
