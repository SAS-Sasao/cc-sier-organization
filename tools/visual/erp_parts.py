"""ERP の図の共通の部品。

どの図も同じ字の大きさ・箱・矢印・凡例で描くための道具。図ごとの関数は「何をどこに置くか」と
「どこからどこへ線を引くか」だけを書き、見た目の決まりはここに集める。

決まり（描いた後に check() が確かめ、外れたら止める）:
- 幅は本文の幅と同じ 1084。どの図も、ノートパソコンの 1 画面に全体が入る高さまで頁の側で縮める（generate-erp-html.sh の svg.fit）。
  縮めた後の箱の名前が 9px を下回る高さ（1084 の幅で 805 を超える図）は止める。横長に組み直す
- 名前は 14px、補いは 12px。12px より小さい字は使わない
- 箱の形と塗りは汎用版の図の決まりに合わせる（画面・API・DB・保管・キュー・外部のシステムは形で、
  作るシステムの内と外は塗りで見分ける）。使う技術はアイコンで添える。形を使った図には凡例が必ず付く
- 強調（この図の主役・現在地）だけ太い緑の枠にする。未決は「未決」の札で示す
- 線は同じ色と太さ。実線と破線の 2 種類だけで、使い分けた図には凡例が必ず付く
- 線は縦と横だけ。箱の上を通さない。別の線と重ねない。字は箱からはみ出さない
- 字の上を線が通らない。札・番号・小さな印は、互いにも、字にも、矢印の先にも重ねない
- 「・」や閉じかっこを行の頭に置かない
- 線の両端は、箱か枠の辺（または合流する別の線）に触れている。相手が段の全体のときは target() で枠を引いて、その辺に付ける
- 色は CSS 変数だけ（明るい表示と暗い表示の両方で読める）
"""
import json
import pathlib
import re
import sys
from xml.sax.saxutils import escape

# 形・アイコン・印・塗りは、汎用版の図の道具をそのまま使う（写しは harness/。更新は sync-harness.py）
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "harness" / "tools"))
import diagrams as DG  # noqa: E402
from erp_icons import ICONS  # noqa: E402

W = 1084
T, M, BD = "var(--text)", "var(--muted)", "var(--border2)"
BG2, BG3, BG4 = "var(--bg2)", "var(--bg3)", "var(--bg4)"
AC, WARN = "var(--accent)", "var(--warn)"
NAME, SUB = 14, 12
NO_HEAD = "・、。，．）」』】〉？！ー々ぁぃぅぇぉっゃゅょァィゥェォッャュョ%"      # 行の頭に置かない字
# 小さいノートパソコン（1366×768）の表示域 625 から、上の帯 49・枠 30・すき間 10 を引いた、図に使える高さ
LOW_H = 625 - 89
WIDE = 1.85                  # 広く組んだ図の、幅と高さの比の下限。低い画面で本文の幅の 9 割以上を使う
NAME_MIN = 9                 # 縮めた後の箱の名前の下限（px）
# 9px を下回ってよい図: uid → (下限の px, 理由)。撮影の検査（capture.mjs）も同じ一覧を読む。
# 増やさない・下げない（test_erp_parts.py が止める）。組み直したら消す
SMALL_OK = {k: tuple(v) for k, v in json.loads(pathlib.Path(__file__).with_name("small-ok.json").read_text(encoding="utf-8")).items()}
HEAD = 28                    # 図の上の余白。頁の「拡大」のボタンが図に掛からないようにする


def tw(s: str, size: float) -> float:
    """字の幅の見積もり（全角 1、半角 0.58）。"""
    return sum(size * (0.58 if ord(c) < 0x2000 else 1.0) for c in s)


# 汎用版の一覧に無い製品は、前の版のアイコン（erp_icons.py）から取る。出どころは同ファイルの頭にある
MORE_ICONS = {"Java": "openjdk", "Amazon Redshift": "redshift", "AWS Entity Resolution": "entityresolution", "DuckDB": "duckdb",
              "Playwright": "playwright"}
# Claude だけは会社のロゴを使わず、自作の中立の絵（ロボットの顔）で示す。名前は字で書く（check が見る）。viewBox は 24 × 24
CLAUDE = ('<path d="M12 6.2V3.4M4.6 6.8H19.4Q21 6.8 21 8.4V18.4Q21 20 19.4 20H4.6Q3 20 3 18.4V8.4Q3 6.8 4.6 6.8Z'
          'M9 16.4H15" fill="none" stroke="#3b4754" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
          '<path d="M10.2 1.9a1.8 1.8 0 1 0 3.6 0a1.8 1.8 0 1 0-3.6 0ZM7 11.8a1.6 1.6 0 1 0 3.2 0a1.6 1.6 0 1 0-3.2 0Z'
          'M13.8 11.8a1.6 1.6 0 1 0 3.2 0a1.6 1.6 0 1 0-3.2 0Z" fill="#3b4754"/>')


def plate(name: str, x: float, y: float, size: float, vb: str, body: str, rule: str = "") -> str:
    """アイコンの絵を、白い板の上に置く。"""
    vx, vy, vw, vh = (float(v) for v in vb.split())
    pad = size * .14
    k = (size - 2 * pad) / max(vw, vh)
    return (f'<g><title>{escape(name)}</title><rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" rx="{size * .2:.1f}" '
            f'fill="#ffffff" stroke="{BD}" stroke-width="1"/>'
            f'<g transform="translate({x + pad:.2f},{y + pad:.2f}) scale({k:.5g}) translate({-vx:g},{-vy:g})"{rule}>{body}</g></g>')


def product_icon(name: str, x: float, y: float, size: float = 22):
    """製品のアイコン。どちらの一覧の絵も、同じ白い板の上に置く。無ければ None。"""
    if name == "Claude":
        return plate(name, x, y, size, "0 0 24 24", CLAUDE)
    got = next((i for i in DG.icons()["icons"] if i["name"] == name), None)
    if got:
        return DG.icon_svg(got, x, y, size)
    if name not in MORE_ICONS:
        return None
    ic = ICONS[MORE_ICONS[name]]
    rule = ' fill-rule="evenodd"' if ic["evenodd"] else ""
    body = "".join(f'<path d="{d}" fill="{c}"/>' for c, d in ic["paths"])
    return plate(name, x, y, size, ic["vb"], body, rule)


# 製品の名前 → 付けるアイコン。名前が箱にあるのにアイコンが無ければ、検査で止める。
# アイコンを持っていない製品（Google Drive・BigQuery・Microsoft 365 など）は入れていない
PRODUCTS = [(re.compile(p), n) for p, n in (
    (r"GitHub Actions|\bActions\b", "GitHub Actions"), (r"GitHub(?! Actions)", "GitHub"), (r"Claude", "Claude"),
    (r"Bedrock", "Amazon Bedrock"), (r"Lambda", "AWS Lambda"), (r"Step Functions", "AWS Step Functions"),
    (r"Cognito", "Amazon Cognito"), (r"OIDC|OpenID", "OpenID Connect"), (r"CloudFront", "Amazon CloudFront"),
    (r"API Gateway", "Amazon API Gateway"), (r"(?<![A-Za-z0-9])S3(?![A-Za-z0-9])", "Amazon S3"),
    (r"EventBridge", "Amazon EventBridge"), (r"SQS", "Amazon SQS"), (r"Aurora", "Amazon Aurora"),
    (r"PostgreSQL", "PostgreSQL"), (r"Redshift", "Amazon Redshift"), (r"Glue(?! ?Data)", "AWS Glue"), (r"Athena", "Amazon Athena"),
    (r"CloudWatch", "Amazon CloudWatch"), (r"(?<![A-Za-z])ECS(?![A-Za-z])", "Amazon ECS"), (r"(?<![A-Za-z])ECR(?![A-Za-z])", "Amazon ECR"),
    (r"Secrets Manager", "AWS Secrets Manager"), (r"AWS Transfer", "AWS Transfer Family"), (r"(?<![A-Za-z])AWS(?![A-Za-z]| (?:Lambda|Glue|WAF|KMS|IAM|Step|Secrets|Transfer|Backup|Fargate|CloudTrail|CloudFormation|Entity))", "AWS"),
    (r"Vercel", "Vercel"), (r"Docker", "Docker"), (r"Ubuntu", "Ubuntu"), (r"Python", "Python"), (r"Java(?!Script)", "Java"),
    (r"TypeScript", "TypeScript"), (r"Next\.js", "Next.js"), (r"FastAPI", "FastAPI"), (r"Terraform", "Terraform"),
    (r"CloudTrail", "AWS CloudTrail"), (r"CloudFormation", "AWS CloudFormation"), (r"(?<![A-Za-z])KMS(?![A-Za-z])", "AWS KMS"),
    (r"(?<![A-Za-z])IAM(?![A-Za-z])", "AWS IAM"), (r"(?<![A-Za-z])WAF(?![A-Za-z])", "AWS WAF"), (r"GuardDuty", "Amazon GuardDuty"),
    (r"AWS Backup", "AWS Backup"), (r"(?<![A-Za-z])ALB(?![A-Za-z])", "Elastic Load Balancing"), (r"DynamoDB", "Amazon DynamoDB"),
    (r"(?<!ECS )(?<!ECS on )Fargate", "AWS Fargate"),          # ECS と並ぶときは ECS の絵で足りる
    (r"Entity Resolution", "AWS Entity Resolution"), (r"MySQL", "MySQL"), (r"DuckDB", "DuckDB"), (r"Playwright", "Playwright"))]


def missing_icons(name: str, subs, icons) -> list:
    """箱の字に出る製品のうち、アイコンが付いていない物。"""
    t = "\n".join([re.sub(r"(?<=[A-Za-z])\n(?=[A-Za-z])", " ", name), *subs])     # 名前の改行は見た目だけの物
    return [n for p, n in PRODUCTS if p.search(t) and n not in icons]


def flat(svg: str, uid: str) -> str:
    """アイコンの入れ子の <svg> を <g> に直す（絵は同じ。頁を作る道具は最初の </svg> で図が終わったとみなす）。
    アイコンの ID は図ごとに振り直す（ほかの図を足しても変わらないように）。"""
    def g(m):
        a = {k: float(v) for k, v in re.findall(r'(x|y|width|height)="([\d.]+)"', m[1])}
        vx, vy, vw, vh = (float(v) for v in re.search(r'viewBox="([^"]+)"', m[1])[1].split())
        k = min(a["width"] / vw, a["height"] / vh)
        return f'<g transform="translate({a["x"]:g},{a["y"]:g}) scale({k:.5g}) translate({-vx:g},{-vy:g})">{m[2]}</g>'
    svg = re.sub(r"(?s)<svg( [^>]*)>(.*?)</svg>", g, svg)
    ids = {}
    return re.sub(r"\bic(\d+)(?=[A-Za-z])", lambda m: f"{uid}i{ids.setdefault(m[1], len(ids))}", svg)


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
    def __init__(self, uid: str, height: int, label: str, *, width: int = W, name: float = NAME, head: int = HEAD, tag_up: int = 3, fit: bool = True):
        """width: 図の中の幅。本文の幅（W）より広くすると、頁では W に縮めて表示する（全体を 1 画面で見せる図だけに使う。
        細かい字は頁の拡大で読む）。tag_up: 札を箱の上の辺からどれだけ上げるか（低い箱で名前に掛けない）。fit: 低い画面では、図の全体が入るまで頁の側で縮める（generate-erp-html.sh の svg.fit）。どの図も既定で付ける。name: 箱の名前の大きさ。縮めた後も 9px を下回らないことを検査で確かめる。"""
        self.uid, self.H, self.label = uid, height, label
        self.W, self.name, self.head, self.tag_up, self.fit = width, name, head, tag_up, fit
        self.back, self.lines, self.front = [], [], []
        self.boxes, self.segs, self.texts = [], [], []
        self.ends = []          # 線の端 (点, 1 つ手前の点, 線の番号)
        self.edges = []         # 線を付けてよい輪郭 (形, x, y, 幅, 高さ)
        self.tips = []          # 矢印の先の場所 (x, y, 縦か)
        self.rings = []         # 線の上の番号の場所
        self.marks = []         # 札・番号・小さな印の場所（重なりの検査に使う）
        self.used = []          # 凡例に出す記号（使った順）
        self.sub = SUB          # 補いの字の大きさ
        self.err = []
        self.sizes = [name]     # 箱の名前の大きさ（一番小さい物を、縮めた後の検査に使う）
        self.noicon = []        # アイコンを付けない箱と理由 (箱の名前, 製品, 理由)
        self.heads = []         # 太字（箱の外の見出しの検査に使う）

    # ── 字 ──
    def text(self, x, y, s, size=NAME, weight=400, col=T, anchor="start", bg=False, layer=None, line=None, cls=""):
        """line: この字が付いている線の番号（自分の線との重なりは見ない）。cls: 撮影の検査が読む印（箱の名前は nm）。"""
        if s[:1] in NO_HEAD:
            self.err.append(f"行の頭に置かない字で始まる: {s}")
        if size < SUB:
            self.err.append(f"字が {size}px: {s}")
        w = tw(s, size)
        x0 = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        if x0 < -1 or x0 + w > self.W + 1:
            self.err.append(f"字が図の外: {s}")
        self.texts.append((x0, y - size * .82, x0 + w, y + size * .18, s, line))
        if weight >= 700:
            self.heads.append(s)
        halo = f' paint-order="stroke" stroke="{BG3}" stroke-width="5" stroke-linejoin="round"' if bg else ""
        (self.front if layer is None else layer).append(
            f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size:g}" '
            f'font-weight="{weight}" fill="{col}"{halo}{f' class="{cls}"' if cls else ""}>{escape(s)}</text>')

    # ── 帯（段・レーン）。中に箱を置く地 ──
    def band(self, x, y, w, h, tone=BG4, stroke="none", dash=False):
        d = ' stroke-dasharray="6 4"' if dash else ""
        if stroke != "none":
            self.edge(x, y, w, h)
        self.back.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="4" '
                         f'fill="{tone}" stroke="{stroke}"{d}/>')

    def edge(self, x, y, w, h, kind="rect"):
        """線を付けてよい輪郭を覚える（部品を使わずに描いた枠は、これで知らせる）。"""
        self.edges.append((kind, x, y, w, h))

    def target(self, x, y, w, h, fill="none", stroke=M):
        """線の相手が箱 1 つでなく、中の箱の全部のときに、それを囲む細い枠。"""
        self.use("target")
        self.edge(x, y, w, h)
        self.back.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
        return Box(x, y, w, h, "枠")

    @staticmethod
    def _off(e, px, py, vert):
        """外接の四角の辺から、形の輪郭までの奥行き（円柱の丸みなど）。"""
        kind, x, y, w, h = e
        if kind == "db" and vert:
            v = min(7, h / 5)
            return v - v * max(0.0, 1 - ((px - x - w / 2) / (w / 2)) ** 2) ** .5
        if kind == "queue" and not vert:
            v = min(8, w / 6)
            return v - v * max(0.0, 1 - ((py - y - h / 2) / (h / 2)) ** 2) ** .5
        if kind == "storage" and vert and py < y + h / 2 and px > x + w * .36:
            return min(6, h / 5)
        if kind == "decision":
            return h * abs(px - x - w / 2) / w if vert else w * abs(py - y - h / 2) / h
        if kind == "circle":
            return w / 2 - ((w / 2) ** 2 - min(w / 2, abs(px - x - w / 2) if vert else abs(py - y - h / 2)) ** 2) ** .5
        return 0.0

    def _sides(self, px, py, vert):
        """(px, py) を通る縦（vert）か横の線が、輪郭に当たる点の並び。"""
        for e in self.edges:
            _, x, y, w, h = e
            if vert and x - .6 <= px <= x + w + .6:
                yield from ((py, y + self._off(e, px, y, True)), (py, y + h - self._off(e, px, y + h, True)))
            if not vert and y - .6 <= py <= y + h + .6:
                yield from ((px, x + self._off(e, x, py, False)), (px, x + w - self._off(e, x + w, py, False)))

    def _snap(self, p, q):
        """線の端 p を、丸みのある形の輪郭まで伸ばす（9px まで。q は 1 つ手前の点）。"""
        vert = abs(p[0] - q[0]) < .6
        got = [b for a, b in self._sides(*p, vert) if abs(a - b) <= 9]
        if not got:
            return p
        b = min(got, key=lambda v: abs(v - (p[1] if vert else p[0])))
        return (p[0], b) if vert else (b, p[1])

    def head_icon(self, x, y, name, icon, noicon):
        """枠・帯の見出しに付ける製品のアイコン（製品の名前があるのに無ければ止める）。付けたら True。"""
        lack = missing_icons(name, (), [icon])
        if lack and noicon:
            self.noicon += [(name.split("\n")[0], n, noicon) for n in lack]
        elif lack:
            self.err.append(f"製品の名前がある見出しにアイコンが無い: {name!r}（{'・'.join(lack)}）")
        elif noicon:
            self.err.append(f"要らない noicon: {name!r}")
        got = icon and product_icon(icon, x, y, 20)
        if icon and not got:
            self.err.append(f"アイコンが無い: {icon}")
        if got:
            self.back.append(got)
        return bool(got)

    def frame(self, x, y, w, h, title, *, icon=None, sub="", product="", noicon=""):
        """作る物の範囲の枠（汎用版の構成図のクラウドの枠と同じ色）。icon: AWS の囲みの印。product: 製品のアイコン。"""
        self.edge(x + 1, y, w - 2, h)
        self.back.append(f'<rect x="{x + 1:g}" y="{y:g}" width="{w - 2:g}" height="{h:g}" rx="12" '
                         f'fill="color-mix(in srgb,{AC} 5%,{BG3})" stroke="{AC}" stroke-width="1.8"/>')
        tx = x + 14
        if icon:
            self.back.append(DG.icon_svg({"name": "AWS Cloud", "file": DG.icons()["groups"][icon], "source": "aws"}, x + 10, y + 6, 22))
            tx += 26
        if self.head_icon(x + 10, y + 7, title, product or ("AWS" if icon else ""), noicon) and not icon:
            tx += 26
        self.text(tx, y + 22, title, NAME, 700, AC)
        # sub は 1 つの文か、線を避けて置くための (横の位置, 文) の並び
        for sx, t in ([(tx + tw(title, NAME) * 1.08 + 14, sub)] if isinstance(sub, str) and sub else sub or []):
            self.text(sx, y + 22, t, self.sub, 400, M)

    def chevron(self, x1, x2, y, h, name, sub="", alt=False):
        """上の区分。左から右へ続く矢羽根（汎用版の業務の帯と同じ形）。"""
        t, m = 9, y + h / 2
        self.back.append(f'<path d="M{x1:g} {y:g} H{x2 - t:g} L{x2:g} {m:g} L{x2 - t:g} {y + h:g} H{x1:g} L{x1 + t:g} {m:g} Z" '
                         f'fill="color-mix(in srgb,{AC} {9 if alt else 18}%,{BG3})" stroke="{AC}"/>')
        cx = (x1 + x2) / 2 + 2
        self.text(cx, m + (5 if not sub else -2), name, NAME, 700, T, "middle")
        if sub:
            self.text(cx, m + 14, sub, self.sub, 400, M, "middle")

    def lane(self, y, h, name, *, ext=False, head=94, alt=False, glyph=None, x=0, right=None):
        """業務フローの横の帯。見出しは人の印と名前。社外は「外」の印と薄い橙の地。right: 帯の右の端（省くと図の端まで）。"""
        right = self.W if right is None else right
        fill = f"color-mix(in srgb,{WARN} 7%,{BG3})" if ext else BG4 if alt else BG2
        self.back.append(f'<rect x="{x:g}" y="{y:g}" width="{right - x:g}" height="{h:g}" fill="{fill}" stroke="var(--border)"/>')
        self.back.append(f'<rect x="{x:g}" y="{y:g}" width="{head:g}" height="{h:g}" fill="{BG4}" stroke="var(--border)"/>')
        ns = name.split("\n")
        cy = y + h / 2
        if ext:
            self.use("ext")
        if glyph != "":
            self.back.append(DG.glyph(glyph or ("user_ext" if ext else "user"), x + 6, cy - 9, 17, T))
        for i, s in enumerate(ns):
            self.text(x + (31 if glyph != "" else 9), cy + 5 + (i - (len(ns) - 1) / 2) * 17, s, NAME, 700)

    def strip(self, y, h, s):
        """帯のまとまりの名前（左の縦の帯）。"""
        self.back.append(f'<rect x="0" y="{y:g}" width="22" height="{h:g}" fill="color-mix(in srgb,{T} 16%,{BG3})" stroke="var(--border)"/>')
        for i, c in enumerate(s):
            self.text(11, y + h / 2 + (i - (len(s) - 1) / 2) * 15 + 4.5, c, self.sub, 700, T, "middle")

    # ── 箱 ──
    def box(self, x, y, w, h, name, subs=(), *, main=False, num=None, tag=None, future=False,
            align="middle", size=None, shape=None, icon=(), tone=None, glyph=None, noicon=""):
        """shape: 形の名前（harness の shapes.yaml）。icon: 技術の名前（icons.yaml）。tone: sys（作る物）か ext（外）。
        noicon: 製品の名前があるのにアイコンを付けない理由（箱が小さい・隣に同じ製品が並ぶ、など）。"""
        size = size or self.name
        self.sizes.append(size)
        b = Box(x, y, w, h, name)
        self.boxes.append(b)
        self.edge(x, y, w, h, shape or "rect")
        names = name.split("\n")
        if main:
            self.use("main")
        if future:
            self.use("future")
        st = f'stroke="{AC}" stroke-width="2.4"' if main else f'stroke="{M}" stroke-width="1.2"'
        d = ' stroke-dasharray="6 4"' if future else ""
        fill = {None: BG2, "sys": DG.SYSF, "ext": DG.EXTF}[tone]
        il = it = ir = ib = 0
        if shape:
            self.use(f"shape:{shape}")
            line = AC if main or tone == "sys" else DG.INFO if tone == "ext" else M
            self.front.append(DG.shape_svg(shape, x, y, w, h, stroke=line, fill=fill, sw=2.4 if main else 1.3, dash=future)
                              + DG.shape_mark(shape, x, y, w, h))
            il, it, ir, ib = DG.shape_inset(shape)
            if shape == "db":                # 円柱の上のふちに、名前が掛からないようにする
                it, ib = 2 * min(7, h / 5), 1
        else:
            self.front.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="4" fill="{fill}" {st}{d}/>')
        icon = [icon] if isinstance(icon, str) else list(icon)
        lack = missing_icons(name, [subs] if isinstance(subs, str) else subs, icon)
        if lack and noicon:
            self.noicon += [(names[0], n, noicon) for n in lack]
        elif lack:
            self.err.append(f"製品の名前がある箱にアイコンが無い: {names[0]}（{'・'.join(lack)}）")
        elif noicon:
            self.err.append(f"要らない noicon: {names[0]}")
        rows = max(1, min(len(icon), int((h - it - ib + 3) // 25)))       # アイコンは左に縦に並べ、入らない分は次の列へ
        for k, nm in enumerate(icon):
            got = product_icon(nm, x + il + 6 + k // rows * 25, y + it + (h - it - ib - rows * 25 + 3) / 2 + k % rows * 25)
            if got is None:
                self.err.append(f"アイコンが無い: {nm}")
                continue
            self.front.append(got)
        if glyph:
            self.front.append(DG.glyph(glyph, x + il + 7, y + it + (h - it - ib - 20) / 2, 20, T))
        if icon or glyph:
            il += 28 + (max(len(icon), 1) - 1) // rows * 25
        x0, y0, w0, h0 = x, y, w, h
        x, y, w, h = x + il, y + it, w - il - ir, h - it - ib      # 字を置く所
        subs = [subs] if isinstance(subs, str) else list(subs)
        lh, ls = size + 4, self.sub + 5
        tot = lh * len(names) + ls * len(subs)
        yy = y + (h - tot) / 2 + size - (0.5 if self.W == W else 0)      # 縮めて出す図は、箱の上の線と字の間が狭いので少し下げる
        tx = x + w / 2 if align == "middle" else x + 10
        nh = len(self.heads)
        for s in names:
            if tw(s, size) > w - 4:
                self.err.append(f"箱から字がはみ出す: {s}（{tw(s, size):.0f} > {w - 4:g}）")
            self.text(tx, yy, s, size, 700, T, align, cls="nm")
            yy += lh
        yy -= 1
        self.heads = self.heads[:nh]         # 箱の名前は上の検査で見た（箱の外の見出しと 2 度見ない）
        for s in subs:
            if tw(s, self.sub) > w - 6:
                self.err.append(f"箱から字がはみ出す: {s}（{tw(s, self.sub):.0f} > {w - 6:g}）")
            self.text(tx, yy, s, self.sub, 400, M, align)
            yy += ls
        if tot > h - 2:
            self.err.append(f"箱の高さが足りない: {names[0]}（{tot} > {h - 2}）")
        x, y, w, h = x0, y0, w0, h0
        mark = bool(shape and DG.shape_mark(shape, x, y, w, h))
        if mark:                             # harness の shape_mark と同じ場所
            z = min(12, h - 6)
            self.marks.append((x + w - z - 4, y + 3, x + w - 4, y + 3 + z, f"{names[0]} の印"))
        if num is not None:
            self.use("badge")
            self.badge(x + 6, y - 4, str(num))
        if tag:
            self.tag(x + w - (24 if mark else 4), y - self.tag_up, tag)     # 印のある形では、札を印の左へ寄せる
        return b

    def mark(self, cx, cy, s, col):
        """線の上に置く番号。輪の色は種類（凡例に言葉でも出す）。"""
        self.rings.append((cx - 12, cy - 12, cx + 12, cy + 12, s))
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="11" fill="{BG2}" stroke="{col}" stroke-width="2.6"/>')
        self.text(cx, cy + 4.3, s, self.sub, 700, T, "middle", line=-1)      # 線の上に置く物なので、線との重なりは見ない

    def badge(self, cx, cy, s):
        self.marks.append((cx - 9, cy - 9, cx + 9, cy + 9, f"番号 {s}"))
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="9" fill="{T}"/>')
        self.front.append(f'<text x="{cx:g}" y="{cy + 4.3:g}" text-anchor="middle" font-size="12" '
                          f'font-weight="700" fill="{BG2}">{escape(s)}</text>')

    def tag(self, right, cy, s):
        """未決などの札。箱の右上の角に載せる。"""
        w = tw(s, self.sub) + 12
        self.use("tag")
        self.marks.append((right - w, cy - 9, right, cy + 9, f"札 {s}"))
        self.front.append(f'<rect x="{right - w:g}" y="{cy - 9:g}" width="{w:g}" height="18" rx="9" '
                          f'fill="{BG2}" stroke="{WARN}" stroke-width="1.4"/>')
        self.text(right - w / 2, cy + 4.3, s, self.sub, 700, WARN, "middle", line=-1)      # 地のある札なので、箱の辺と重なってよい

    # ── 業務フローの記号（始まり・終わり・分岐・結合子）──
    def start(self, cx, cy):
        self.use("start")
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="8" fill="{T}"/>')
        self.edge(cx - 8, cy - 8, 16, 16, "circle")
        return Box(cx - 8, cy - 8, 16, 16, "始まり")

    def end(self, cx, cy):
        self.use("end")
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="9" fill="{BG2}" stroke="{T}" stroke-width="1.6"/>'
                          f'<circle cx="{cx:g}" cy="{cy:g}" r="5" fill="{T}"/>')
        self.edge(cx - 9, cy - 9, 18, 18, "circle")
        return Box(cx - 9, cy - 9, 18, 18, "終わり")

    def diamond(self, cx, cy, w, h, s):
        self.use("diamond")
        b = Box(cx - w / 2, cy - h / 2, w, h, s)
        self.boxes.append(b)
        self.edge(b.x, b.y, w, h, "decision")
        self.front.append(f'<path d="M{cx:g} {b.y:g} L{b.r:g} {cy:g} L{cx:g} {b.b:g} L{b.x:g} {cy:g} Z" '
                          f'fill="{BG2}" stroke="{M}" stroke-width="1.2"/>')
        self.text(cx, cy + 4.5, s, 13, 700, T, "middle")
        return b

    def jump(self, cx, cy, s):
        """結合子。離れた工程へ飛ぶ所を番号で示す（長い線を引かない）。"""
        self.use("jump")
        self.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="11" fill="{BG2}" stroke="{T}" stroke-width="1.4"/>')
        self.text(cx, cy + 4.3, s, self.sub, 700, T, "middle")
        self.edge(cx - 11, cy - 11, 22, 22, "circle")
        return Box(cx - 11, cy - 11, 22, 22, s)

    # ── 線 ──
    def link(self, *pts, dash=False, label=None, at=None, anchor="middle", both=False, head=True, join=False):
        """pts は角の点。縦と横だけ。join=True は、別の線に合流する線（重なりの検査から外す）。"""
        pts = list(pts)
        pts[0], pts[-1] = self._snap(pts[0], pts[1]), self._snap(pts[-1], pts[-2])
        self.ends += [(pts[0], pts[1], len(self.lines)), (pts[-1], pts[-2], len(self.lines))]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if abs(x1 - x2) > .6 and abs(y1 - y2) > .6:
                self.err.append(f"斜めの線: {pts}")
            self.segs.append((x1, y1, x2, y2, len(self.lines), join))
        if head:
            self.tips.append((*pts[-1], abs(pts[-1][0] - pts[-2][0]) < .6))
        if both:
            self.tips.append((*pts[0], abs(pts[0][0] - pts[1][0]) < .6))
        self.use("dash" if dash else "solid")
        d = "M" + " L".join(f"{x:g} {y:g}" for x, y in pts)
        mk = (f' marker-end="url(#a{self.uid})"' if head else "") + (f' marker-start="url(#b{self.uid})"' if both else "")
        self.lines.append(f'<path d="{d}" fill="none" stroke="{M}" stroke-width="1.6"'
                          f'{" stroke-dasharray=" + chr(34) + "6 4" + chr(34) if dash else ""}{mk}/>')
        if label:
            self.text(at[0], at[1], label, self.sub, 400, T, anchor, bg=True, line=len(self.lines) - 1)

    def use(self, k):
        if k not in self.used:
            self.used.append(k)

    # ── 凡例。使った記号だけを、いつも同じ並びで出す ──
    ORDER = ["badge", "ext", "start", "end", "diamond", "jump", "main", "future", "tag", "target", "solid", "dash"]

    def legend(self, y, words: dict, x=10):
        self.text(x, y + 4, "凡例", self.sub, 700, M)
        x += 40
        kinds = [k for k in self.used if k.startswith("shape:") and k in words] + [k for k in self.ORDER if k in self.used]
        if "dash" not in self.used and "solid" not in words:
            kinds = [k for k in kinds if k != "solid"]
        if "claude" in words:                                          # Claude の絵の名前。箱の中や見出しに字を置けない図で使う
            kinds.insert(0, "claude")
        for k in kinds:
            if k == "badge" and k not in words:
                continue
            if k not in words:
                self.err.append(f"凡例の言葉が無い: {k}")
                continue
            g = self.front
            if x + 40 + tw(words[k], self.sub) > self.W:       # 幅を超えたら次の行へ
                x, y = 50, y + 24
            if k.startswith("shape:"):
                kd = k[6:]
                ext = kd == "external"
                g.append(DG.shape_svg(kd, x, y - 10, 26, 20, fill=DG.EXTF if ext else DG.SYSF, stroke=DG.INFO if ext else AC, sw=1.2)
                         + DG.shape_mark(kd, x, y - 10, 26, 20)); w = 32
            elif k == "badge":
                g.append(f'<circle cx="{x + 9}" cy="{y}" r="9.5" fill="{T}"/><text x="{x + 9}" y="{y + 4.3}" text-anchor="middle" '
                         f'font-size="12" font-weight="700" fill="{BG2}">1</text>'); w = 24
            elif k == "claude":
                g.append(product_icon("Claude", x, y - 10, 20)); w = 26
            elif k == "ext":
                g.append(DG.glyph("user_ext", x, y - 9, 17, T)); w = 26
            elif k == "start":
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
            elif k == "target":
                g.append(f'<rect x="{x + 18}" y="{y - 9}" width="22" height="18" rx="3" fill="none" stroke="{M}" stroke-width="1.2"/>'
                         f'<path d="M{x} {y} L{x + 18} {y}" stroke="{M}" stroke-width="1.6" fill="none" marker-end="url(#a{self.uid})"/>'); w = 46
            elif k == "tag":
                g.append(f'<rect x="{x}" y="{y - 9}" width="36" height="18" rx="9" fill="{BG2}" stroke="{WARN}" stroke-width="1.4"/>')
                g.append(f'<text x="{x + 18}" y="{y + 4.3}" text-anchor="middle" font-size="12" font-weight="700" fill="{WARN}">未決</text>'); w = 42
            else:
                dd = ' stroke-dasharray="6 4"' if k == "dash" else ""
                g.append(f'<path d="M{x} {y} L{x + 34} {y}" stroke="{M}" stroke-width="1.6" fill="none"{dd} marker-end="url(#a{self.uid})"/>'); w = 40
            self.text(x + w, y + 4, words[k], self.sub, 400, T)
            x += w + tw(words[k], self.sub) + 18

    def skip_icon(self, product, why):
        """箱の外の太字に製品の名前があるのに、図にそのアイコンを置かない理由を残す。"""
        self.noicon.append(("", product, why))

    # ── 検査 ──
    def check(self):
        bs = self.boxes
        shown = min(self.sizes) * min(1, W / self.W, LOW_H / (self.H + self.head))
        if shown < SMALL_OK.get(self.uid, (NAME_MIN,))[0]:
            self.err.append(f"縮めた後の箱の名前が {SMALL_OK.get(self.uid, (NAME_MIN,))[0]}px を下回る: {shown:.1f}px。横長に組み直す")
        if self.W > W and self.W / (self.H + self.head) < WIDE:
            self.err.append(f"低い画面で左右が空く: {self.W}×{self.H + self.head}。幅は高さの {WIDE} 倍以上にする")
        # 箱の外の太字に出る製品は、図のどこかにそのアイコンがあること
        have = set(re.findall(r"<title>([^<]*)</title>", "".join(self.back + self.lines + self.front)))
        have |= {"AWS"} if "AWS Cloud" in have else set()
        have |= {p for _, p, _ in self.noicon}
        for t in dict.fromkeys(self.heads):
            lack = [n for n in missing_icons(t, (), have)]
            if lack:
                self.err.append(f"製品の名前がある太字の、アイコンが図に無い: {t}（{'・'.join(lack)}）")
        for i, a in enumerate(bs):
            if a.x < 0 or a.r > self.W or a.b > self.H:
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
        # 線の端が、箱か枠の輪郭か、合流する別の線に触れているか
        for p, q, no in self.ends:
            vert = abs(p[0] - q[0]) < .6
            on = any(abs(a - b) <= .6 for a, b in self._sides(*p, vert))
            # 輪郭の角だけに触れる線も、横から当たっていなければ付いたとはみなさない
            meet = any(n != no and min(a, c) - .6 <= p[0] <= max(a, c) + .6 and min(b, d) - .6 <= p[1] <= max(b, d) + .6
                       for a, b, c, d, n, _ in self.segs)
            if not on and not meet:
                self.err.append(f"線の端がどこにも付いていない: ({p[0]:g},{p[1]:g})")
        # 枠の辺が字の上を通っていないか
        for e in self.edges:
            if e[0] == "rect":
                _, x, y, w, h = e
                for x0, y0, x1, y1, t, ln in self.texts:
                    if ln == -1:
                        continue
                    if (any(y0 + 1 < v < y1 - 1 for v in (y, y + h)) and x1 > x and x0 < x + w) \
                            or (any(x0 + 1 < v < x1 - 1 for v in (x, x + w)) and y1 > y and y0 < y + h):
                        self.err.append(f"枠の辺が字に重なる: {t}")
        # 字の上を通る線
        for x0, y0, x1, y1, t, own in self.texts:
            for a, b, c, d, no, _ in self.segs:
                if own not in (no, -1) and max(a, c) > x0 - 1 and min(a, c) < x1 + 1 and max(b, d) > y0 + 1 and min(b, d) < y1 - 1:
                    self.err.append(f"線が字の上を通る: {t} ({a:g},{b:g})-({c:g},{d:g})")
        # 札・番号・印どうし、字、線（矢印の先を含む。先は幅 9 なので 4 広げて見る）
        hit = lambda p, q, m=0.0: min(p[2], q[2]) - max(p[0], q[0]) > -m and min(p[3], q[3]) - max(p[1], q[1]) > -m
        for i, a in enumerate(self.rings):
            for b in self.rings[i + 1:]:
                if hit(a, b):
                    self.err.append(f"番号の輪が重なる: {a[4]} / {b[4]}")
            for t in self.texts:
                if t[5] != -1 and hit(a, t, -1):
                    self.err.append(f"番号の輪が字に重なる: {a[4]} / {t[4]}")
        for i, a in enumerate(self.marks):
            for b in self.marks[i + 1:]:
                if hit(a, b):
                    self.err.append(f"印と札が重なる: {a[4]} / {b[4]}")
            for t in self.texts:
                if hit(a, t, -2) and not a[4].endswith(" " + t[4]):
                    self.err.append(f"印か札が字に重なる: {a[4]} / {t[4]}")
            for x1, y1, x2, y2, no, _ in self.segs:
                if hit(a, (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)), 3):
                    self.err.append(f"線が印か札に近すぎる: {a[4]} ({x1:g},{y1:g})-({x2:g},{y2:g})")
            for x2, y2, vert in self.tips:
                tip = (x2 - 4.5, y2 - 9, x2 + 4.5, y2 + 9) if vert else (x2 - 9, y2 - 4.5, x2 + 9, y2 + 4.5)
                if hit(a, tip, 2):
                    self.err.append(f"矢印の先が印か札に隠れる: {a[4]} ({x2:g},{y2:g})")
        if ("dash" in self.used or "tag" in self.used or "future" in self.used or "diamond" in self.used or "target" in self.used
            or any(k.startswith("shape:") for k in self.used)) \
                and not any(t[4] == "凡例" for t in self.texts):
            self.err.append("凡例が無い")
        if any("<title>Claude</title>" in s for s in self.back + self.front) and not any("Claude" in t[4] for t in self.texts):
            self.err.append("Claude の絵があるのに、図の中に名前の字が無い（箱に Claude Code と書くか、凡例に claude を足す）")
        if self.err:
            raise SystemExit(f"図 {self.uid}: " + "\n  ".join(dict.fromkeys(self.err)))

    def svg(self) -> str:
        self.check()
        u = self.uid
        d = (f'<defs><marker id="a{u}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" '
             f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{M}"/></marker>'
             f'<marker id="b{u}" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" '
             f'markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="{M}"/></marker></defs>')
        body = flat("\n  ".join([d] + self.back + self.lines + self.front), u)
        # 社外の人の印に付く「外」は、読む字でなく記号。撮影の検査が小さい字と数えないように印を付ける
        body = re.sub(r'<text (?=[^>]*font-size="(?:\d|1[01])(?:\.\d+)?")([^>]*)>外</text>', r'<text \1 class="mk">外</text>', body)
        body = re.sub(r'(<text [^>]*)fill="#fff"([^>]*class="mk">)', r'\1fill="var(--bg2)"\2', body)      # 白のままだと、暗い表示で丸の色に沈む
        # 箱の部品を使わずに名前を書く図（ER 図など）にも、箱の名前の印を付ける
        if ' class="nm"' not in body:
            body = re.sub(rf'<text ((?=[^>]*font-size="{min(self.sizes):g}")(?=[^>]*font-weight="700")[^>]*)>', r'<text \1 class="nm">', body)
        fit = (' class="fit"' if self.fit else "") + f' data-name="{min(self.sizes):g}"'      # 撮影の検査（capture.mjs）が読む
        fit += f' data-small="{u}"' if u in SMALL_OK else ""
        return (f'<svg viewBox="0 {-self.head} {self.W} {self.H + self.head}"{fit} role="img" aria-label="{escape(self.label)}" '
                f'style="width:100%;height:auto;min-width:{W}px;max-width:{W}px;display:block;margin:0 auto;overflow:visible;'
                f'font-family:inherit">\n  {body}\n</svg>')


def switch(*figs) -> str:
    """1 つの図の置き場所に、並べ方の違う図を入れて、頁の中で切り替えられるようにする。figs は (ボタンの名前, svg) の並び。

    頁を作る道具（generate-erp-html.sh）が、この囲みをボタンの付いた枠に直す。初めに見えるのは 1 つ目で、
    JavaScript が動かないときと印刷のときも 1 つ目だけが出る。図の uid は 1 枚ごとに変える（id がぶつかるため）。"""
    ids = [set(re.findall(r'\bid="([^"]+)"', s)) for _, s in figs]
    if len(set().union(*ids)) < sum(map(len, ids)):
        raise SystemExit("切り替える図の id がぶつかる。Fig の uid を変える: " + "・".join(n for n, _ in figs))
    return "\n\n".join([f"<!-- fig-switch: {' | '.join(n for n, _ in figs)} -->", *(s for _, s in figs), "<!-- /fig-switch -->"])
