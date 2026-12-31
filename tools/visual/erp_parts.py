"""ERP の図の共通の部品。

どの図も同じ字の大きさ・箱・矢印・凡例で描くための道具。図ごとの関数は「何をどこに置くか」と
「どこからどこへ線を引くか」だけを書き、見た目の決まりはここに集める。

決まり（描いた後に check() が確かめ、外れたら止める）:
- 幅は本文の幅と同じ 1084。縮めずに表示するので、書いた字の大きさがそのまま読む大きさになる
- 名前は 14px、補いは 12px。12px より小さい字は使わない
- 箱は 1 種類。強調（この図の主役・現在地）だけ緑の枠にする。未決は「未決」の札で示す
- 線は同じ色と太さ。実線と破線の 2 種類だけで、使い分けた図には凡例が必ず付く
- 線は縦と横だけ。箱の上を通さない。別の線と重ねない。字は箱からはみ出さない
- 色は CSS 変数だけ（明るい表示と暗い表示の両方で読める）
"""
import re
from xml.sax.saxutils import escape

W = 1084
T, M, BD = "var(--text)", "var(--muted)", "var(--border2)"
BG2, BG3, BG4 = "var(--bg2)", "var(--bg3)", "var(--bg4)"
AC, WARN = "var(--accent)", "var(--warn)"
NAME, SUB = 14, 12
HEAD = 28                    # 図の上の余白。頁の「拡大」のボタンが図に掛からないようにする


def tw(s: str, size: float) -> float:
    """字の幅の見積もり（全角 1、半角 0.58）。"""
    return sum(size * (0.58 if ord(c) < 0x2000 else 1.0) for c in s)


class Box:
    def __init__(self, x, y, w, h, name):
        self.x, self.y, self.w, self.h, self.name = x, y, w, h, name

    cx = property(lambda s: s.x + s.w / 2)
    cy = property(lambda s: s.y + s.h / 2)
    r = property(lambda s: s.x + s.w)
    b = property(lambda s: s.y + s.h)
    # 線をつなぐ点
    left = property(lambda s: (s.x, s.cy))
    right = property(lambda s: (s.r, s.cy))
    top = property(lambda s: (s.cx, s.y))
    bottom = property(lambda s: (s.cx, s.b))


class Fig:
    def __init__(self, uid: str, height: int, label: str):
        self.uid, self.H, self.label = uid, height, label
        self.back, self.lines, self.front = [], [], []
        self.boxes, self.segs, self.texts = [], [], []
        self.used = []          # 凡例に出す記号（使った順）
        self.err = []

    # ── 字 ──
    def text(self, x, y, s, size=NAME, weight=400, col=T, anchor="start", bg=False, layer=None):
        if size < SUB:
            self.err.append(f"字が {size}px: {s}")
        w = tw(s, size)
        x0 = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        if x0 < -1 or x0 + w > W + 1:
            self.err.append(f"字が図の外: {s}")
        self.texts.append((x0, y - size * .82, x0 + w, y + size * .18, s))
        halo = f' paint-order="stroke" stroke="{BG3}" stroke-width="5" stroke-linejoin="round"' if bg else ""
        (self.front if layer is None else layer).append(
            f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size:g}" '
            f'font-weight="{weight}" fill="{col}"{halo}>{escape(s)}</text>')

    # ── 帯（段・レーン）。中に箱を置く地 ──
    def band(self, x, y, w, h, tone=BG4, stroke="none", dash=False):
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.back.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="4" '
                         f'fill="{tone}" stroke="{stroke}"{d}/>')

    # ── 箱 ──
    def box(self, x, y, w, h, name, subs=(), *, main=False, num=None, tag=None, future=False,
            align="middle", size=NAME):
        b = Box(x, y, w, h, name)
        self.boxes.append(b)
        names = name.split("\n")
        if main:
            self.use("main")
        if future:
            self.use("future")
        st = f'stroke="{AC}" stroke-width="2.4"' if main else f'stroke="{M}" stroke-width="1.2"'
        d = ' stroke-dasharray="6 4"' if future else ""
        self.front.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="4" fill="{BG2}" {st}{d}/>')
        subs = [subs] if isinstance(subs, str) else list(subs)
        lh, ls = size + 4, SUB + 5
        tot = lh * len(names) + ls * len(subs)
        yy = y + (h - tot) / 2 + size - 0.5
        tx = x + w / 2 if align == "middle" else x + 10
        for s in names:
            if tw(s, size) > w - 4:
                self.err.append(f"箱から字がはみ出す: {s}（{tw(s, size):.0f} > {w - 4:g}）")
            self.text(tx, yy, s, size, 700, T, align)
            yy += lh
        yy -= 1
        for s in subs:
            if tw(s, SUB) > w - 6:
                self.err.append(f"箱から字がはみ出す: {s}（{tw(s, SUB):.0f} > {w - 6:g}）")
            self.text(tx, yy, s, SUB, 400, M, align)
            yy += ls
        if tot > h - 2:
            self.err.append(f"箱の高さが足りない: {names[0]}（{tot} > {h - 2}）")
        if num is not None:
            self.badge(x + 3, y - 4, str(num))
        if tag:
            self.tag(x + w - 4, y, tag)
        return b

    def badge(self, cx, cy, s):
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="9.5" fill="{T}"/>')
        self.front.append(f'<text x="{cx:g}" y="{cy + 4.3:g}" text-anchor="middle" font-size="12" '
                          f'font-weight="700" fill="{BG2}">{escape(s)}</text>')

    def tag(self, right, cy, s):
        """未決などの札。箱の右上の角に載せる。"""
        w = tw(s, SUB) + 12
        self.use("tag")
        self.front.append(f'<rect x="{right - w:g}" y="{cy - 9:g}" width="{w:g}" height="18" rx="9" '
                          f'fill="{BG2}" stroke="{WARN}" stroke-width="1.4"/>')
        self.text(right - w / 2, cy + 4.3, s, SUB, 700, WARN, "middle")

    # ── 業務フローの記号（始まり・終わり・分岐・結合子）──
    def start(self, cx, cy):
        self.use("start")
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="8" fill="{T}"/>')
        return Box(cx - 8, cy - 8, 16, 16, "始まり")

    def end(self, cx, cy):
        self.use("end")
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="9" fill="{BG2}" stroke="{T}" stroke-width="1.6"/>'
                          f'<circle cx="{cx:g}" cy="{cy:g}" r="5" fill="{T}"/>')
        return Box(cx - 9, cy - 9, 18, 18, "終わり")

    def diamond(self, cx, cy, w, h, s):
        self.use("diamond")
        b = Box(cx - w / 2, cy - h / 2, w, h, s)
        self.boxes.append(b)
        self.front.append(f'<path d="M{cx:g} {b.y:g} L{b.r:g} {cy:g} L{cx:g} {b.b:g} L{b.x:g} {cy:g} Z" '
                          f'fill="{BG2}" stroke="{M}" stroke-width="1.2"/>')
        self.text(cx, cy + 4.5, s, 13, 700, T, "middle")
        return b

    def jump(self, cx, cy, s):
        """結合子。離れた工程へ飛ぶ所を番号で示す（長い線を引かない）。"""
        self.use("jump")
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="11" fill="{BG2}" stroke="{T}" stroke-width="1.4"/>')
        self.text(cx, cy + 4.3, s, SUB, 700, T, "middle")
        return Box(cx - 11, cy - 11, 22, 22, s)

    # ── 線 ──
    def link(self, *pts, dash=False, label=None, at=None, anchor="middle", both=False, head=True, join=False):
        """pts は角の点。縦と横だけ。join=True は、別の線に合流する線（重なりの検査から外す）。"""
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if abs(x1 - x2) > .6 and abs(y1 - y2) > .6:
                self.err.append(f"斜めの線: {pts}")
            self.segs.append((x1, y1, x2, y2, len(self.lines), join))
        self.use("dash" if dash else "solid")
        d = "M" + " L".join(f"{x:g} {y:g}" for x, y in pts)
        mk = (f' marker-end="url(#a{self.uid})"' if head else "") + (f' marker-start="url(#b{self.uid})"' if both else "")
        self.lines.append(f'<path d="{d}" fill="none" stroke="{M}" stroke-width="1.6"'
                          f'{" stroke-dasharray=" + chr(34) + "6 4" + chr(34) if dash else ""}{mk}/>')
        if label:
            self.text(at[0], at[1], label, SUB, 400, T, anchor, bg=True)

    def use(self, k):
        if k not in self.used:
            self.used.append(k)

    # ── 凡例。使った記号だけを、いつも同じ並びで出す ──
    ORDER = ["start", "end", "diamond", "jump", "main", "future", "tag", "solid", "dash"]

    def legend(self, y, words: dict, x=10):
        self.text(x, y + 4, "凡例", SUB, 700, M)
        x += 40
        kinds = [k for k in self.ORDER if k in self.used]
        if "dash" not in self.used and "solid" not in words:
            kinds = [k for k in kinds if k != "solid"]
        for k in kinds:
            if k not in words:
                self.err.append(f"凡例の言葉が無い: {k}")
                continue
            g = self.front
            if k == "start":
                g.append(f'<circle cx="{x + 9}" cy="{y}" r="8" fill="{T}"/>'); w = 24
            elif k == "end":
                g.append(f'<circle cx="{x + 9}" cy="{y}" r="9" fill="{BG2}" stroke="{T}" stroke-width="1.6"/>'
                         f'<circle cx="{x + 9}" cy="{y}" r="5" fill="{T}"/>'); w = 24
            elif k == "diamond":
                g.append(f'<path d="M{x + 14} {y - 9} L{x + 28} {y} L{x + 14} {y + 9} L{x} {y} Z" fill="{BG2}" stroke="{M}" stroke-width="1.2"/>'); w = 34
            elif k == "jump":
                g.append(f'<circle cx="{x + 10}" cy="{y}" r="9.5" fill="{BG2}" stroke="{T}" stroke-width="1.4"/>'); w = 26
            elif k in ("main", "future"):
                st = f'stroke="{AC}" stroke-width="2.4"' if k == "main" else f'stroke="{M}" stroke-width="1.2" stroke-dasharray="6 4"'
                g.append(f'<rect x="{x}" y="{y - 8}" width="26" height="16" rx="3" fill="{BG2}" {st}/>'); w = 32
            elif k == "tag":
                g.append(f'<rect x="{x}" y="{y - 9}" width="36" height="18" rx="9" fill="{BG2}" stroke="{WARN}" stroke-width="1.4"/>')
                g.append(f'<text x="{x + 18}" y="{y + 4.3}" text-anchor="middle" font-size="12" font-weight="700" fill="{WARN}">未決</text>'); w = 42
            else:
                dd = ' stroke-dasharray="6 4"' if k == "dash" else ""
                g.append(f'<path d="M{x} {y} L{x + 34} {y}" stroke="{M}" stroke-width="1.6" fill="none"{dd} marker-end="url(#a{self.uid})"/>'); w = 40
            self.text(x + w, y + 4, words[k], SUB, 400, T)
            x += w + tw(words[k], SUB) + 22

    # ── 検査 ──
    def check(self):
        bs = self.boxes
        for i, a in enumerate(bs):
            if a.x < 0 or a.r > W or a.b > self.H:
                self.err.append(f"箱が図の外: {a.name}")
            for b in bs[i + 1:]:
                if min(a.r, b.r) - max(a.x, b.x) > 1 and min(a.b, b.b) - max(a.y, b.y) > 1:
                    self.err.append(f"箱が重なる: {a.name} / {b.name}")
        for x1, y1, x2, y2, _, _ in self.segs:
            lo_x, hi_x, lo_y, hi_y = min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)
            for b in bs:
                if hi_x > b.x + 1 and lo_x < b.r - 1 and hi_y > b.y + 1 and lo_y < b.b - 1:
                    self.err.append(f"線が箱を横切る: {b.name!r} ({x1:g},{y1:g})-({x2:g},{y2:g})")
        for i, s in enumerate(self.segs):
            for t in self.segs[i + 1:]:
                if s[4] == t[4] or s[5] or t[5]:
                    continue
                for p, q in ((0, 1), (1, 0)):
                    if abs(s[p] - s[p + 2]) < .6 and abs(t[p] - t[p + 2]) < .6 and abs(s[p] - t[p]) < 3:
                        ov = min(max(s[q], s[q + 2]), max(t[q], t[q + 2])) - max(min(s[q], s[q + 2]), min(t[q], t[q + 2]))
                        if ov > 4:
                            self.err.append(f"線が重なる: {s[:4]} / {t[:4]}")
        for i, a in enumerate(self.texts):
            for b in self.texts[i + 1:]:
                if min(a[2], b[2]) - max(a[0], b[0]) > 2 and min(a[3], b[3]) - max(a[1], b[1]) > 2:
                    self.err.append(f"字が重なる: {a[4]} / {b[4]}")
        if ("dash" in self.used or "tag" in self.used or "future" in self.used or "diamond" in self.used) \
                and not any(t[4] == "凡例" for t in self.texts):
            self.err.append("凡例が無い")
        if self.err:
            raise SystemExit(f"図 {self.uid}: " + "\n  ".join(dict.fromkeys(self.err)))

    def svg(self) -> str:
        self.check()
        u = self.uid
        d = (f'<defs><marker id="a{u}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" '
             f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>'
             f'<marker id="b{u}" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" '
             f'markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="{M}"/></marker></defs>')
        body = "\n  ".join([d] + self.back + self.lines + self.front)
        return (f'<svg viewBox="0 {-HEAD} {W} {self.H + HEAD}" role="img" aria-label="{escape(self.label)}" '
                f'style="width:100%;height:auto;min-width:{W}px;max-width:{W}px;display:block;margin:0 auto;'
                f'font-family:inherit">\n  {body}\n</svg>')
