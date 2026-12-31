"""文書の立ち位置の図（o-01）。汎用版の「成果物の関連の図」の道具に、ERP の文書の一覧を渡して描く。

全部の文書で同じ 1 枚を使い、いま開いている文書だけを太い枠にする。文書の名前・段階・領域・成果物は、
各文書の冒頭の表から読む（ここに書き写さない）。文書が増えても、冒頭の表を書けば図に入る。
"""
import pathlib
import re

from erp_parts import DG, HEAD, W  # noqa: F401  （harness の道具を読める場所に入れる）
import doc_map as D
import doc_map_grid as G

ERP = pathlib.Path(__file__).resolve().parents[2] / "docs" / "erp"
PHASES = ["事前整理", "要件定義", "概要設計", "詳細設計", "実装", "リリース", "運用"]     # PJ 運営ガイド §3.1
LEARN = "学習（どの段階でも読む）"
AREAS = ["PJ 運営", "ERP 製品", "AI 駆動開発", LEARN]
SHORT = {"LB-00": "学習ロードマップ"}      # 題が長いものだけ
G.WEB = (W - 8.0, 640.0)                      # 頁の本文の幅に合わせて組む（縮めない）
G.BAND_LABEL = "段階をまたいで使う文書"
G.CSS_COLORS = {**G.CSS_COLORS, "paper": "var(--bg2)", "lane": "var(--bg4)",
                "tint": "color-mix(in srgb,var(--accent) 16%,var(--bg2))"}


def _head(p):
    s = p.read_text(encoding="utf-8").split("\n---", 1)[0]
    g = lambda k: (re.search(r"^\| " + k + r" \| \**([^|]*?)\** \|", s, re.M) or [0, ""])[1].strip()
    t = re.sub(r"^(インプリメント設計\s*)?\d*\s*(—\s*)?", "", s.split("\n")[0].lstrip("# "))
    i = g("文書 ID")
    return dict(id=i, stage=g("段階"), area=g("領域"), dl=re.findall(r"[A-G]-\d", g("成果物")),
                name=SHORT.get(i) or re.sub(r"（.*?）|\s—.*", "", t).strip(), slug=str(p.relative_to(ERP))[:-3])


def documents():
    docs = [_head(p) for p in sorted(ERP.rglob("*.md"))]
    bad = [d["slug"] for d in docs if not d["id"]]
    if bad:
        raise SystemExit("冒頭の表に文書 ID が無い: " + "・".join(bad))
    return {d["id"]: d for d in docs}


def catalog(docs):
    out = [dict(id="BP", name="GrowthNow ブループリント", phase="事前整理", map_area="ERP 製品", feeds=[dict(to="PL", what="読み解き")]),
           dict(id="PL", name="プログラム計画", phase="事前整理", map_area="PJ 運営", feeds=[dict(to="PM-02", what="読解・論点")])]
    for d in docs.values():
        tags = lambda pat: "・".join(x for x in d["dl"] if re.match(pat, x))
        feeds = []
        if tags("[BCD]-|F-2"):                  # 成果物の一覧の分け方。要件定義書に入るもの
            feeds.append(dict(to="RD", what=tags("[BCD]-|F-2")))
        if tags("G-"):                          # 概要設計書に入るもの
            feeds.append(dict(to="BD", what=tags("G-")))
        if d["id"] == "PM-02":
            feeds += [dict(to="AR-00", what="計画"), dict(to="AI-00", what="計画")]
        if d["id"] == "AI-00":
            feeds += [dict(to=i, what="親からサブへ") for i in docs if re.match(r"AI-(0[1-9]|10)", i)]
        if d["id"] == "AR-06":
            feeds.append(dict(to="AI-02", what="将来像から方式へ"))
        row = dict(id=d["id"], name=d["name"], map_area=d["area"], feeds=feeds, phase="横断" if d["stage"] == "常設" else d["stage"])
        if d["area"] == "学習":
            row.update(phase="事前整理", map_group="LB", map_area=LEARN)
        elif re.match(r"AR-0[0-5]", d["id"]):
            row["map_group"] = "AR"
        elif re.match(r"AI-(0[1-9]|10)", d["id"]):
            row["map_group"] = "AI"
        out.append(row)
    out += [dict(id="RD", name="要件定義書", phase="要件定義", map_area="ERP 製品", feeds=[dict(to="BD", what="の内容を受けて")]),
            dict(id="BD", name="概要設計書", phase="概要設計", map_area="ERP 製品", feeds=[])]
    return dict(legend=dict(phases=[dict(name=p, letters=[]) for p in PHASES],
                            map_areas=[dict(name=a, letters=[], default=a == "ERP 製品") for a in AREAS]), documents=out)


_CACHE = {}


def doc_map(slug: str) -> str:
    """slug（architecture/00-overview など）の頁に載せる図。"""
    if not _CACHE:
        docs = documents()
        m = D.model(catalog(docs))
        plan = G.web_plan(m)
        bad = [str(x) for x in G.undrawn(plan) + D.backward(m) + G.problems(plan["lay"])]
        if bad:
            raise SystemExit("立ち位置の図: " + "\n  ".join(bad))
        _CACHE.update(docs=docs, plan=plan)
    docs, plan = _CACHE["docs"], _CACHE["plan"]
    here = next((i for i, d in docs.items() if d["slug"] == slug), None)
    if here is None:
        raise SystemExit(f"文書が無い: {slug}")
    up = "../" * slug.count("/")
    lay = plan["lay"]
    s = G.svg(lay, plan["m"], focus=here, uid="dm", label="文書の立ち位置。横が段階、縦が領域。太い枠がこの文書",
              link=lambda i: f"{up}{docs[i]['slug']}.html" if i in docs and i != here else None)
    px = G.FONT * W / (lay["w"] + 4)
    if px < 12:
        raise SystemExit(f"立ち位置の図の字が {px:.1f}px（12px より小さい）")
    s = re.sub(r"width:min\([^;\"]*\)", f"width:100%;min-width:{W}px;max-width:{W}px", s, count=1)
    s = s.replace(' xmlns="http://www.w3.org/2000/svg"', '', 1)       # 頁に埋め込むので要らない
    # 「拡大」のボタンが重ならないように上を空ける
    k = (lay["w"] + 4) / W
    return re.sub(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',
                  lambda x: f'viewBox="0 {-HEAD * k:.1f} {x[1]} {float(x[2]) + HEAD * k:.1f}"', s, count=1)
