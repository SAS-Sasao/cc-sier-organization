"""文書の立ち位置の図（o-01）と、一緒に載せる「この文書が受ける物・渡す物」の文。

文は図の下に置く。分けた頁だけは、太い枠が元の文書を指すので、その説明を図の上に置く。

全部の文書で同じ 1 枚を使い、いま開いている文書だけを太い枠にする。文書の名前・段階・領域・成果物は、
各文書の冒頭の表から読む（ここに書き写さない）。文書が増えても、冒頭の表を書けば図に入る。

線は文書ごとに引かず、まとまり（枠）から枠へ 1 本に束ねる。個別のつながりは feeds() が持ち、図の下の文に出す。
"""
import pathlib
import re
from xml.sax.saxutils import escape

from erp_parts import AC, BG2, BG4, M, NAME, SUB, T, W, Box, Fig, tw

ERP = pathlib.Path(__file__).resolve().parents[2] / "docs" / "erp"
SHORT = {"LB-00": "学習ロードマップ"}      # 題が長いものだけ
OUT = {"RD": "要件定義書", "BD": "概要設計書", "BP": "GrowthNow ブループリント", "PL": "プログラム計画"}   # 冒頭の表を持たない文書


def _head(p):
    raw = p.read_text(encoding="utf-8")
    # 管理の表（「文書 ID」の行がある表）は、頁の頭にも末尾にも置ける
    tab = re.search(r"(?m)(?:^\|.*\n)*^\| 文書 ID \|.*\n(?:^\|.*\n?)*", raw)
    s = raw.split("\n", 1)[0] + "\n" + (tab[0] if tab else "")
    g = lambda k: (re.search(r"^\| " + k + r" \| \**([^|]*?)\** \|", s, re.M) or [0, ""])[1].strip()
    t = re.sub(r"^(インプリメント設計\s*)?\d*\s*(—\s*)?", "", s.split("\n")[0].lstrip("# "))
    i = g("文書 ID")
    return dict(id=i, stage=g("段階"), area=g("領域"), dl=re.findall(r"[A-G]-\d", g("成果物")),
                parent=g("元の文書"), name=SHORT.get(i) or re.sub(r"（.*?）|\s—.*", "", t).strip(), slug=str(p.relative_to(ERP))[:-3])


def documents():
    docs = [_head(p) for p in sorted(ERP.rglob("*.md"))]
    bad = [d["slug"] for d in docs if not d["id"]]
    if bad:
        raise SystemExit("冒頭の表に文書 ID が無い: " + "・".join(bad))
    return {d["id"]: d for d in docs}


def deliverables():
    """成果物の ID → 名前（成果物一覧の表から読む）。"""
    s = (ERP / "requirements-deliverables.md").read_text(encoding="utf-8")
    return {i: re.sub(r"（.*?）|\*\*", "", n).strip() for i, n in re.findall(r"^\| ([A-G]-\d) \| (.*?) \|", s, re.M)}


def feeds(docs):
    """文書どうしの個別のつながり [(渡す側, 受ける側, 中身の成果物 ID)]。"""
    out = [("BP", "PL", []), ("PL", "PM-02", []), ("PM-02", "AR-00", []), ("PM-02", "AI-00", []), ("AR-06", "AI-02", [])]
    out += [("AI-00", i, []) for i in docs if re.match(r"AI-(0[1-9]|10)", i)]
    for i, d in docs.items():                    # 成果物の一覧の分け方。B〜D と F-2 は要件定義書、G は概要設計書に入る
        for to, pat in (("RD", r"[BCD]-|F-2"), ("BD", r"G-")):
            t = [x for x in d["dl"] if re.match(pat, x)]
            if t:
                out.append((i, to, t))
    return out


_CACHE = {}


def _load():
    if not _CACHE:
        docs = documents()
        _CACHE.update(docs=docs, feeds=feeds(docs), dl=deliverables())
    return _CACHE


def doc_note(slug: str) -> str:
    """図と一緒に載せる 1〜2 行。この文書が受ける物・渡す物。分けた頁は、元の文書。"""
    c = _load()
    docs, dl = c["docs"], c["dl"]
    me = next(d for d in docs.values() if d["slug"] == slug)
    up = "../" * slug.count("/")
    if me["parent"]:
        p = docs[me["parent"]]
        return f"**この文書**: [{p['name']}]({up}{p['slug']}.md)から分けた頁。図では、元の文書を太い枠で示す。"
    name = lambda i: f"[{docs[i]['name']}]({up}{docs[i]['slug']}.md)" if i in docs else OUT[i]
    items = lambda t: "".join(f"「{x} {dl[x]}」" for x in t)
    src = [name(a) for a, b, _ in c["feeds"] if b == me["id"]]
    dst = [(b, t) for a, b, t in c["feeds"] if a == me["id"]]
    give = [f"{name(b)}へ{items(t)}" for b, t in dst if t]
    plain = [name(b) for b, t in dst if not t]
    if len(plain) > 3:
        plain = [f"サブの {len(plain)} 本（図の「システムインプリメント設計」の下）"]
    give += plain
    out = []
    if src:
        out.append(f"**受ける物**: {'・'.join(src)}。")
    if give:
        out.append(f"**渡す物**: {'、'.join(give)}。")
    own = [x for x in me["dl"] if not any(x in t for _, t in dst)]
    if own:
        out.append(f"**この文書で受け持つ成果物**: {items(own)}。")
    if not out:
        out.append("**受ける物・渡す物**: 決まった相手は無い。" + ("どの段階でも読む。" if me["area"] == "学習" else "どの段階でも開いて使う。"))
    return "".join(out)


def doc_map(slug: str) -> str:
    """slug（architecture/00-overview など）の頁に載せる図と文。"""
    docs = _load()["docs"]
    here = next((i for i, d in docs.items() if d["slug"] == slug), None)
    if here is None:
        raise SystemExit(f"文書が無い: {slug}")
    # 分けた頁は箱を増やさず、元の文書の場所を示す
    split = bool(docs[here]["parent"])
    here = docs[here]["parent"] or here
    docs = {i: d for i, d in docs.items() if not d["parent"]}
    up = "../" * slug.count("/")
    drawn = set()
    f = Fig("dm", 600, "文書の立ち位置。左から、入力と計画、事前整理で作る設計の文書、要件定義から先の文書。下はどの段階でも使う文書。"
            + ("太い枠は、この頁の元の文書" if split else "太い枠がこの文書"))
    f.skip_icon("GitHub", "文書の名前で、製品の箱ではない")

    def item(i, x, y, w, h=28, bold=False):
        """文書 1 本の箱。押すと開く。開いている文書だけ太い枠。"""
        drawn.add(i)
        n = docs[i]["name"] if i in docs else OUT[i]
        on = i == here
        if on:
            f.use("main")
        b = Box(x, y, w, h, n)
        f.boxes.append(b)
        f.edge(x, y, w, h)
        k = len(f.front)
        fill = f"color-mix(in srgb,{AC} 16%,{BG2})" if on else BG2
        f.front.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="3" fill="{fill}" '
                       f'stroke="{AC if on else "var(--border2)"}" stroke-width="{2.6 if on else 1}"/>')
        ls = n.split("\n") if tw(n, NAME) <= w - 14 else [n.split(" ")[0], " ".join(n.split(" ")[1:])]
        for j, s in enumerate(ls):
            if tw(s, NAME) > w - 14:
                f.err.append(f"箱から字がはみ出す: {s}")
            f.text(x + 9, y + h / 2 + 5 + (j - (len(ls) - 1) / 2) * 18, s, NAME, 700 if on or bold else 400)
        if i in docs and not on:
            f.front[k:] = [f'<a href="{up}{docs[i]["slug"]}.html"><title>{escape(n)}を開く</title>'] + f.front[k:] + ["</a>"]
        return b

    def group(x, y, w, h, title, sub=""):
        f.band(x, y, w, h, BG4, "var(--border2)")
        f.text(x + 12, y + 20, title, NAME, 700, AC)
        if sub:
            f.text(x + 12 + tw(title, NAME) * 1.06 + 8, y + 20, sub, SUB, 400, M)
        return Box(x, y, w, h, title)

    # ── 上の区分。左から右へ段階が進む ──
    XA, WA, XB, WB, XC = 0, 170, 206, 554, 796
    WC = W - XC
    f.chevron(XA, XB + WB + 20, 0, 30, "事前整理")
    f.chevron(XC - 20, XC + WC / 2 - 1, 0, 30, "要件定義", alt=True)
    f.chevron(XC + WC / 2 - 4, W, 0, 30, "概要設計", alt=True)

    # ── 中: 事前整理で作る設計の文書 ──
    prod = [i for i, d in docs.items() if d["area"] == "ERP 製品" and d["stage"] == "事前整理"]
    ai = [i for i, d in docs.items() if d["area"] == "AI 駆動開発"]
    parent, first = "AI-00", "AR-06"
    subs = [i for i in ai if i not in (parent, first)]
    y0, P, RH = 42, 10, 32
    w1, w2 = 284, WB - P * 4 - 8 - 284
    half = lambda n: (n + 1) // 2
    hp = 30 + half(len(prod)) * RH + 6
    ha = 30 + RH + 24 + half(len(subs)) * RH + 6
    hb = 34 + hp + 10 + ha + 10
    big = Box(XB, y0, WB, hb, "設計の文書")
    f.edge(XB, y0, WB, hb)
    f.back.append(f'<rect x="{XB}" y="{y0}" width="{WB}" height="{hb}" rx="6" fill="{BG2}" stroke="{M}" stroke-width="1.4"/>')
    f.text(XB + 12, y0 + 22, "事前整理で作る設計の文書", NAME, 700)

    def two(ids, x, y):
        n = half(len(ids))
        for k, i in enumerate(ids):
            col = k // n
            item(i, x + col * (w1 + 8), y + (k % n) * RH, w1 if col == 0 else w2)
    gy = y0 + 34
    group(XB + P, gy, WB - 2 * P, hp, "ERP 製品", "製品の構造")
    two(prod, XB + 2 * P, gy + 30)
    gy += hp + 10
    group(XB + P, gy, WB - 2 * P, ha, "AI 駆動開発", "作り方")
    item(parent, XB + 2 * P, gy + 30, w1)
    item(first, XB + 2 * P + w1 + 8, gy + 30, w2)
    f.text(XB + 2 * P + 2, gy + 30 + RH + 14, f"システムインプリメント設計のサブ {len(subs)} 本", SUB, 400, M)
    two(subs, XB + 2 * P, gy + 30 + RH + 24)

    # ── 左: 入力と計画。真ん中の高さを、右への線にそろえる ──
    mid = big.cy
    ga = group(XA, mid - 118, WA, 236, "入力と計画", "")
    bw = WA - 20
    a = [item("BP", XA + 10, mid - 84, bw, 46), item("PL", XA + 10, mid - 8, bw, 34), item("PM-02", XA + 10, mid + 56, bw, 34)]
    f.link(a[0].bottom, a[1].top)
    f.link(a[1].bottom, a[2].top)

    # ── 右: 要件定義から先の文書 ──
    gc = group(XC, mid - 62, WC, 124, "要件定義から先の文書", "")
    cw = (WC - 20 - 36) / 2
    r = item("RD", XC + 10, mid - 20, cw, 40)
    b = item("BD", XC + 10 + cw + 36, mid - 20, cw, 40)
    f.link(r.right, b.left)
    f.text(XC + 12, mid + 46, "どちらも 2 月の PJ 開始の後に書く", SUB, 400, M)
    f.link(ga.right, big.left)
    f.link(big.right, gc.left)

    # ── 下: どの段階でも使う文書 ──
    y = big.b + 14
    for title, ids in (("PJ 運営", [i for i, d in docs.items() if d["area"] == "PJ 運営" and d["stage"] == "常設"]),
                       ("学習", [i for i, d in docs.items() if d["area"] == "学習"])):
        x, yy, rows, x1 = 150, y + 8, 1, W - 10
        pos = []
        for i in ids:
            w = tw(docs[i]["name"], NAME) * 1.03 + 20
            if x + w > x1:
                x, yy, rows = 150, yy + RH, rows + 1
            pos.append((i, x, yy, w))
            x += w + 8
        h = rows * RH + 12
        f.band(0, y, W, h, BG4, "var(--border2)")
        f.text(12, y + h / 2 - 3, title, NAME, 700, AC)
        f.text(12, y + h / 2 + 14, "どの段階でも" + ("使う" if title == "PJ 運営" else "読む"), SUB, 400, M)
        for q in pos:
            item(*q)
        y += h + 8
    f.H = y
    miss = [d["name"] for i, d in docs.items() if i not in drawn]
    if miss:
        f.err.append("図に入っていない文書: " + "・".join(miss))
    if len(f.lines) > 6:
        f.err.append(f"線が {len(f.lines)} 本（6 本まで）")
    return "\n\n".join([doc_note(slug), f.svg()] if split else [f.svg(), doc_note(slug)])
