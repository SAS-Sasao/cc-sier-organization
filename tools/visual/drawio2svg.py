#!/usr/bin/env python3
"""draw.io（.drawio、非圧縮 XML）を、ERP ページに埋め込む SVG に変換する。

draw.io は図の原本（人が開いて直せる）、SVG は配信用。draw.io の書き出し機能は
手元に無く、外部のレンダラに図を送ることもしないため、必要な分だけをここで描く。

扱う範囲（これ以外の図形は描かない。使うなら足すこと）:
  - 角丸の矩形（fillColor / strokeColor / strokeWidth / dashed / shadow / swimlane は矩形扱い）
  - text 形状（枠なしの文字）
  - ラベルの html: <b> / <br> / <font color> のみ。align / verticalAlign=top / spacingTop
  - 辺: 折れ点（<Array as="points">）をそのまま結ぶ。端点も折れ点に入れておくこと
  - アイコン: label 形状の image に入れた SVG の data URI（data:image/svg+xml,BASE64）。
    imageWidth / imageHeight / imageAlign（left・center・right）/ imageVerticalAlign（top・middle・bottom）。
    SVG の中の path だけを取り出し、fill の色を CSS 変数に置き換えて <g transform> で描く（文字や画像の参照は描かない）
  - verticalAlign=bottom（spacingBottom）

色は draw.io 上の固定色を CSS 変数に置き換える（ダーク / ライト両対応のため）。
表に無い色はそのまま出す。
"""
import base64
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
    # アイコンの色（ブランド色はそのまま、黒の GitHub は文字色に合わせる）
    "#d97757": "#d97757", "#ff9900": "#ff9900",
    # 2026-12-16 追加（A-20）: ブループリントの黄色・標語の帯・本体の紺・ハブ・目標の赤・請負の緑
    "#fff7c2": "color-mix(in srgb,#e0b800 24%,var(--bg2))", "#b59a00": "#c9a800",
    "#eef2e6": "color-mix(in srgb,#7d8a5a 16%,var(--bg2))", "#7d8a5a": "#8c9a66",
    "#d6ecd9": "color-mix(in srgb,var(--ok) 24%,var(--bg2))",
    "#e3e7f3": "color-mix(in srgb,#5b6ea8 18%,var(--bg2))", "#3b4a7a": "#5b6ea8",
    "#dbe7f8": "color-mix(in srgb,var(--info) 22%,var(--bg2))",
    "#fdecea": "color-mix(in srgb,#d9534f 14%,var(--bg2))", "#c0392b": "#d9534f",
    "#e4efe6": "color-mix(in srgb,var(--ok) 15%,var(--bg2))", "#8a8f98": "var(--muted)",
    # 黒に近いブランド色（GitHub・Vercel・Anthropic）はダーク表示で消えるため文字色にする
    "#181717": "var(--text)", "#000000": "var(--text)", "#191919": "var(--text)",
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


def _icon(st, x, y, w, h):
    """label 形状の image（SVG の data URI）を、<g transform> で描く（入れ子の svg にしない）。"""
    img = st.get("image", "")
    if not img.startswith("data:image/svg+xml,"):
        return ""
    svg = base64.b64decode(img.split(",", 1)[1]).decode()
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    m = re.search(r'fill="([^"]+)"', svg)
    col = _c(m.group(1), "var(--text)") if m else "var(--text)"
    iw, ih = float(st.get("imageWidth", 24)), float(st.get("imageHeight", 24))
    sp = 7
    ia, iva = st.get("imageAlign", "left"), st.get("imageVerticalAlign", "top")
    ix = {"left": x + sp, "center": x + w / 2 - iw / 2}.get(ia, x + w - iw - sp)
    iy = {"top": y + sp, "middle": y + h / 2 - ih / 2}.get(iva, y + h - ih - sp)
    # 2026-12-16: AWS のアーキテクチャアイコンのように、path ごとに色を持つ SVG も描く（背景の四角 + 白い図柄）
    paths = ""
    for attrs in re.findall(r'<path([^>]*)/?>', svg):
        d = re.search(r'\sd="([^"]+)"', attrs)
        if not d:
            continue
        pf = re.search(r'fill="([^"]+)"', attrs)
        paths += f'<path d="{d.group(1)}"' + (f' fill="{_c(pf.group(1))}"' if pf else "") + "/>"
    if col == "none" and "fill=" in paths:
        col = "var(--text)"
    if "evenodd" in svg:
        col += '" fill-rule="evenodd'
    # 入れ子の <svg> にしない（ERP の HTML 生成器は最初の </svg> で図の終わりと判定するため）
    vx, vy, vw, vh = (float(v) for v in vb.split())
    sx, sy = iw / vw, ih / vh
    return (f'<g transform="translate({ix:g},{iy:g}) scale({sx:g},{sy:g}) translate({-vx:g},{-vy:g})" '
            f'fill="{col}">{paths}</g>')


def drawio_svg(path, uid, label):
    root = ET.parse(path).getroot()
    model = root.find(".//mxGraphModel")
    W, H = int(float(model.get("pageWidth"))), int(float(model.get("pageHeight")))
    cells = model.find("root")

    colors_used, start_used = set(), set()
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
                fill_, stroke_ = _c(st.get("fillColor"), "var(--bg2)"), _c(st.get("strokeColor"))
                paint = f'fill="{fill_}" stroke="{stroke_}" stroke-width="{sw}"{dash}{sh}'
                shp = st.get("shape", "")
                if shp == "step":
                    # 矢羽（draw.io の step）。size は fixedSize=1 なら px、無ければ幅に対する比
                    sz = float(st.get("size", 0.2))
                    k = sz if st.get("fixedSize") == "1" else w * sz
                    notch = "" if st.get("first") == "1" else f" {x + k:g},{y + h / 2:g}"
                    g.append(f'<polygon points="{x:g},{y:g} {x + w - k:g},{y:g} {x + w:g},{y + h / 2:g} '
                             f'{x + w - k:g},{y + h:g} {x:g},{y + h:g}{notch}" {paint}/>')
                elif shp == "cylinder3":
                    # DB の円柱。上面の楕円の高さは size（px）
                    e = float(st.get("size", 10))
                    g.append(f'<path d="M{x:g},{y + e:g} A{w / 2:g},{e:g} 0 0 1 {x + w:g},{y + e:g} '
                             f'V{y + h - e:g} A{w / 2:g},{e:g} 0 0 1 {x:g},{y + h - e:g} Z" {paint}/>')
                    g.append(f'<path d="M{x:g},{y + e:g} A{w / 2:g},{e:g} 0 0 0 {x + w:g},{y + e:g}" '
                             f'fill="none" stroke="{stroke_}" stroke-width="{sw}"/>')
                elif shp == "ellipse" or "ellipse" in st:
                    g.append(f'<ellipse cx="{x + w / 2:g}" cy="{y + h / 2:g}" rx="{w / 2:g}" ry="{h / 2:g}" {paint}/>')
                else:
                    g.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{arc:g}" {paint}/>')
                g.append(_icon(st, x, y, w, h))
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
                elif st.get("verticalAlign") == "bottom":
                    ty = y + h - float(st.get("spacingBottom", 6)) - (len(lines) - 1) * lh - fs * 0.3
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
            me = "" if st.get("endArrow") == "none" else f' marker-end="url(#{{{col}}})"'
            ms = ""
            if st.get("startArrow") not in (None, "", "none"):
                ms = f' marker-start="url(#{{{col}}}s)"'
                start_used.add(col)
            edges.append((col, f'<path d="{d}" fill="none" stroke="{col}" '
                               f'stroke-width="{st.get("strokeWidth", "1.5")}"{dash}{me}{ms}/>'))
    order = sorted(colors_used)
    marks = {c: f"ar{uid}{i}" for i, c in enumerate(order)}
    defs = ["<defs>"] + [
        f'<marker id="{m}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>' for c, m in marks.items()] + [
        f'<marker id="{m}s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="{c}"/></marker>' for c, m in marks.items() if c in start_used] + [
        f'<filter id="sh{uid}" x="-25%" y="-25%" width="150%" height="160%">'
        f'<feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>', "</defs>"]
    # 線は箱の上に描く（箱の影で線が切れて見えないように）
    body = defs + shapes + [p.replace("{" + c + "}s", marks[c] + "s").replace("{" + c + "}", marks[c])
                            for c, p in edges]
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{label}" '
            f'style="width:100%;height:auto;min-width:min(100%,{int(W * 0.82)}px);max-width:{W}px;'
            f'display:block;margin:4px auto;font-family:system-ui,sans-serif">\n  '
            + "\n  ".join(body) + "\n</svg>")


if __name__ == "__main__":
    import sys
    print(drawio_svg(Path(sys.argv[1]), "X", "preview"))
