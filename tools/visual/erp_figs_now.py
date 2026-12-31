#!/usr/bin/env python3
"""いまの汎用版の形（図 A-36）・将来の形（図 A-38）・知識を AWS Glue へ渡す仕組み（図 A-37）。

どういう形かだけを描く。実績の数と進み具合の印は書かない（後から直す手間になる。試験が止める）。
どの頁に載せる絵も、元はここの 1 つだけ。頁の絵がずれると、試験が止める。
確かめ方: python3 tools/visual/test_now.py
"""
import math
import re

from erp_figs_overview import N, SOFT, Overview
from erp_parts import AC, BG2, BG3, BG4, DG, M, SUB, T, product_icon, tw

IN = "var(--info)"          # 将来の形で、変わる所の色
NM, SUB_L = 17, 13.6        # 3 つの輪の図の、箱の名前と補いの字の大きさ


class Now(Overview):
    """輪の道と、輪の向き。"""

    # ── 輪 ──
    def track(self, d, w):
        """輪の道。太さで、どの輪かを見分ける。"""
        self.back.append(f'<path d="{d}" fill="none" stroke="{SOFT}" stroke-width="{w:g}" stroke-linejoin="round"/>')

    def chev(self, x, y, deg, s):
        """輪の向き。道の上に置く三角。"""
        self.back.append(f'<path transform="translate({x:.1f},{y:.1f}) rotate({deg:g})" d="M{-s:g} {-s * .85:g} L{s * 1.15:g} 0 L{-s:g} {s * .85:g} L{-s * .45:g} 0 Z" fill="{AC}"/>')


def on(y, cx, cy, rx, ry, side):
    """高さ y の弧の場所と、左回り（下は右へ、上は左へ）の向き。side は -1 が左、+1 が右。"""
    sn = (cy - y) / ry
    cs = side * (1 - sn * sn) ** .5
    return cx + rx * cs, y, math.degrees(math.atan2(-ry * cs, -rx * sn))


class Form(Now):
    """3 つの輪の図の箱。new は、いまの形から変わる所。"""

    def __init__(self, uid, height, label):
        super().__init__(uid, height, label)
        self.sub, self.name, self.sizes = SUB_L, NM, [NM]

    def b(self, x, y, w, h, n, subs, new=False, **k):
        return self.box(x, y, w, h, n, subs, tone="sys" if new else None, size=k.pop("size", NM), **k)

    def line(self, x, r, y, h, items, gap=10):
        w = (r - x - gap * (len(items) - 1)) / len(items)
        return [self.b(x + i * (w + gap), y, w, h, n, s, new, **k) for i, (n, s, new, k) in enumerate(items)]

def _loops(next_: bool) -> str:
    """いまの形と将来の形。同じ関数から描くので、箱の配置と輪は必ず同じになる。変わるのは next_ で分けた所だけ。"""
    SUB = SUB_L
    HH = 874 if next_ else 772
    kind = "将来の形（案）。いまの形と同じ配置・同じ 3 つの輪のまま、知識の置き場所を AWS の知識ベース（Glue Data Catalog・S3・Aurora）へ寄せる。複数の案件が同じ知識を言葉の意味で探し、結果を返す。渡す前に自動の検査と、人の PR の承認を通す。版と承認は GitHub に残す。" if next_ else \
           "いまの汎用版の形。内の輪は、シナリオの赤、単体の赤、実装の緑、別の担当のレビューと進み、不合格なら指摘を試験にして戻る。中の輪は、機能を 1 つずつ main へ入れる。外の輪は、案件の教訓で汎用版を直し、案件へ同期する。知識は GitHub に置く。人は仕様の確定・承認・例外で、輪の外から関わる。"
    f = Form("AN" if next_ else "AL", HH, kind)
    icon = lambda n, x, y, s=20: f.back.append(product_icon(n, x, y, s))
    if next_:
        f.back.append(f'<rect x="1" y="5" width="30" height="20" rx="4" fill="{DG.SYSF}" stroke="{M}" stroke-width="1.2"/>')
        f.text(39, 21, "いまの形から変わる所", SUB, 700)
        f.text(1762, 21, "将来の形（案）", 17, 700, T, "end")
    else:
        f.text(1762, 21, "GrowthNow の製品そのもの（2 つの HUB・アプリの連携・検証環境）は、この図に入れていない", SUB, 400, M, "end")
    # ── 外の輪 ──
    yt, yb, lc, rc, rx = 92, 715, 233, 1633, 155
    cy, ry = (yt + yb) / 2, (yb - yt) / 2
    f.track(f"M{lc} {yt} A{rx} {ry} 0 0 0 {lc} {yb} H{rc} A{rx} {ry} 0 0 0 {rc} {yt} Z", 24)
    for y, side in [(205, -1), (590, -1), (590, 1), (205, 1)]:
        f.chev(*on(y, lc if side < 0 else rc, cy, rx, ry, side), 13)
    f.text(1, 62, "外の輪:", 18, 700, AC); f.text(1, 85, "工場を良くする周り", 18, 700, AC)
    s0 = f.target(236, 36, 1394, 106, BG4)
    icon("GitHub", 246, 42)
    f.text(272, 57, "設備 = 汎用版のリポジトリ", 18, 700); f.text(516, 57, "輪を回す道具を 1 か所で持ち、直し、案件へ配る", SUB, 400, M)
    f.line(244, 1622, 70, 64, [("Skill", ["要件・設計・実装の手順"], 0, dict(glyph="doc")), ("担当", ["役割ごとの Claude Code"], 0, dict(icon="Claude")),
        ("hooks", ["危ない操作を止める"], 0, dict(glyph="key")), ("機械の検査", ["ID・古さ・見た目・赤と緑"], 0, dict(glyph="gear")),
        ("文書の様式と道具", ["原本から文書を書き出す"], 0, dict(glyph="paper")), ("GitHub Actions", ["起動・検査・公開"], 0, dict(icon="GitHub Actions"))])
    # ── 案件 ──
    if next_:
        for d in (12, 6):
            f.edge(182 + d, 170 - d, 1502, 466, 'rect')
            f.back.append(f'<rect x="{182 + d}" y="{170 - d}" width="1502" height="466" rx="4" fill="{BG3}" stroke="{IN}" stroke-width="2"/>')
    F = f.target(182, 170, 1502, 466, BG3)
    icon("GitHub", 192, 176)
    f.text(218, 192, "案件のリポジトリ", 18, 700)
    f.text(376, 192, "複数の案件が、同じ知識を引き、結果を返す" if next_ else "案件ごとに 1 つ", SUB, 700 if next_ else 400, IN if next_ else M)
    mt, mb, ml, mrx = 300, 496, 652, 85
    mcy, mry = (mt + mb) / 2, (mb - mt) / 2
    px = 1418
    f.track(f"M{ml} {mt} A{mrx} {mry} 0 0 0 {ml} {mb} H{px} V{mcy} A{mrx} {mry} 0 0 0 {px - mrx} {mt} Z", 16)
    inp = f.b(196, 216, 132, 210, "入るもの", ["依頼", "RFP・議事録", "要件の問いへの", "回答"])
    req = f.b(354, 216, 124, 56, "要件", ["文書を作る"])
    des = f.b(354, 293, 124, 56, "設計", ["試験の仕様まで"])
    frz = f.b(354, 370, 124, 56, "仕様の確定", ["人が確定する"])
    f.link((inp.r, req.cy), req.left); f.link((req.x + 62, req.b), (req.x + 62, des.y)); f.link((des.x + 62, des.b), (des.x + 62, frz.y))
    tk = f.b(500, 340, 146, 116, "起動・機能を\n1 つ取る", ["人の起動か、", "Issue から始まる"])
    f.link(frz.right, tk.left)
    mn = f.b(1180, 264, 150, 72, "main に入る", ["1 機能ずつ"], icon="GitHub")
    ok = f.b(1344, 352, 148, 66, "人の承認", ["入れてよいかを決める"], size=NM)
    pr = f.b(1344, 450, 148, 92, "PR と自動の検査", ["内の輪の合格の後。", "証跡を付ける"], size=16.4)
    f.text(700, 262, "中の輪: 1 機能の周り", 18, 700, AC); f.text(898, 262, "機能を 1 つずつ main へ入れる", SUB, 400, M)
    f.text(700, 328, "次の機能へ", SUB, 700, T)
    for cx_ in (760, 1000): f.chev(cx_, mt, 180, 11)
    q = f.target(672, 346, 656, 280, BG2)
    f.text(686, 370, "内の輪: 実装のループ", 18, 700, AC); f.text(884, 370, "合格するまで回す", SUB, 400, M)
    it, ib, il, ir, irx = 406, 586, 846, 1150, 84
    icy, iry = (it + ib) / 2, (ib - it) / 2
    f.track(f"M{il} {it} A{irx} {iry} 0 0 0 {il} {ib} H{ir} A{irx} {iry} 0 0 0 {ir} {it} Z", 11)
    f.track(f"M{q.x} {mb} H700 M1300 {mb} H{q.r}", 16)
    f.b(688, 460, 148, 72, "シナリオの赤", ["受け入れの試験が先"])
    f.b(854, 552, 142, 66, "単体の赤", ["部品の試験も先"])
    f.b(1014, 552, 142, 66, "実装の緑", ["試験を通すコード"])
    f.b(1160, 460, 160, 72, "別の担当のレビュー", ["仕様・安全・保守性"], size=16.4)
    f.text((il + ir) / 2, it + 28, "不合格: 指摘を試験にして戻る", SUB, 700, T, "middle")
    f.chev(930, it, 180, 9); f.chev(1080, it, 180, 9); f.chev(1005, ib, 0, 8)
    f.chev(*on(546, il, icy, irx, iry, -1), 7); f.chev(*on(546, ir, icy, irx, iry, 1), 7)
    f.chev(*on(438, il, icy, irx, iry, -1), 8); f.chev(*on(438, ir, icy, irx, iry, 1), 8)
    f.chev(1334, mb, 0, 9); f.chev(px, 434, -90, 9)
    f.chev(*on(476, ml, mcy, mrx, mry, -1), 9); f.chev(*on(312, ml, mcy, mrx, mry, -1), 9)
    f.chev(*on(326, px - mrx, mcy, mrx, mry, 1), 9)
    out = f.target(1518, 256, 158, 250, BG4)
    f.text(out.cx, 279, "出るもの", NM, 700, T, "middle")
    for i, (n, s) in enumerate([("動くアプリ", "画面・API・DB"), ("設計書", "Web と Office の形"), ("証跡", "試験の結果")]):
        f.b(1526, 292 + i * 70, 142, 60, n, [s])
    f.link((mn.x + 30, mn.y), (mn.x + 30, 236), (out.cx, 236), (out.cx, out.y))
    h1 = f.b(196, 536, 282, 80, "人: 仕様と例外を決める", ["仕様の食い違いは、輪を止めて", "人に問い、答えを仕様へ戻す"], glyph="user")
    f.link((frz.cx, h1.y), frz.bottom, label="確定する", at=(frz.cx + 8, 486), anchor="start")
    f.link((q.x, 592), (h1.r, 592), dash=True, label="例外で止めて呼ぶ", at=(575, 583))
    h2 = f.b(1518, 544, 158, 68, "人: 承認", ["PR を見る"], glyph="user")
    f.link((h2.x, h2.cy), (1505, h2.cy), (1505, ok.cy), ok.right)
    # ── 外の輪の箱 ──
    f.b(3, 340, 150, 128, "案件へ同期", ["直した設備を、", "案件へ写す"])
    f.b(1713, 340, 150, 128, "汎用版を直す", ["教訓から、決まり・", "検査・Skill を直し、", "人が取り込む"])
    f.b(236, 676, 170, 78, "次の案件", ["たまった知識と、", "直した設備で始める"] if next_ else ["直した設備で始める"], next_)
    kb = f.target(440, 660, 1190, 108, BG4)
    f.link((930, s0.b), (930, F.y - (12 if next_ else 0)), label="輪を回す", at=(940, 154 if next_ else 161), anchor="start")
    f.chev(424, yb, 0, 12)
    if not next_:
        icon("GitHub", 450, 666)
        f.text(476, 682, "知識の置き場所 = GitHub", 18, 700); f.text(722, 682, "輪が読み、書き戻す", SUB, 400, M)
        f.line(448, 1622, 696, 64, [("案件の決定と記録", ["決めたことと、実行の記録"], 0, dict(glyph="doc")), ("気づき・要望", ["案件から汎用版へ返す物"], 0, dict(glyph="doc")),
            ("過去の指摘と教訓", ["知見集と、方法の台帳"], 0, dict(glyph="doc")), ("知見の索引", ["集めた知見を引く目次"], 0, dict(glyph="doc"))])
        f.link((800, kb.y), (800, F.b), label="読む", at=(810, 653), anchor="start")
        f.link((1100, F.b), (1100, kb.y), label="記録・気づき・教訓を残す", at=(1110, 653), anchor="start")
    else:
        f.back.append(f'<rect x="440" y="660" width="1190" height="108" rx="4" fill="none" stroke="{IN}" stroke-width="4"/>')
        icon("AWS", 450, 666)
        f.text(476, 682, "知識の置き場所 = AWS の知識ベース", 18, 700); f.text(806, 682, "どの案件からも引ける 1 つの場所", SUB, 400, M)
        f.line(448, 1622, 696, 64, [("Glue Data Catalog", ["意味で探せる目録"], 1, dict(icon="AWS Glue")), ("Amazon S3", ["過去の案件の資料と、", "AWS から引く知識の本文"], 1, dict(icon="Amazon S3", noicon="枠の頭に AWS の絵がある")),
            ("Amazon Aurora", ["表の構造と、決まった値"], 1, dict(icon="Amazon Aurora")), ("置く知識", ["決定・気づき・教訓・構成・用語"], 0, dict(glyph="doc"))])
        f.link((800, kb.y), (800, F.b)); f.text(810, 653, "担当が、言葉の意味で探す", SUB, 700, IN)
        f.back.append(f'<rect x="236" y="782" width="1450" height="90" rx="4" fill="{BG3}" stroke="{IN}" stroke-width="2"/>')
        icon("GitHub", 246, 786)
        f.text(272, 802, "知識を渡す流れ", 18, 700); f.text(484, 802, "右の 1 から左の 4 へ。版と承認は GitHub に残す", SUB, 400, M)
        items = [("記録・気づき・教訓を残す", ["どの案件も、同じ所へ返す"], dict(icon="GitHub")), ("自動の検査", ["形・用語・顧客名の残り"], dict(glyph="gear")),
                 ("人が PR で承認", ["ほかの案件へ渡してよいかも見る"], dict(glyph="user")), ("変換して登録", ["Actions。鍵は置かない"], dict(icon="GitHub Actions"))]
        ww = (1434 - 3 * 30) / 4
        bs = [f.b(244 + (3 - i) * (ww + 30), 816, ww, 50, n, s, 1, num=i + 1, **k) for i, (n, s, k) in enumerate(items)]
        for a, b in zip(bs, bs[1:]): f.link(a.left, b.right)
        f.link((1657, F.b), (1657, bs[0].y)); f.text(1649, 653, "残す", SUB, 700, IN, "end")
        f.link((467, bs[3].y), (467, kb.b))
    f.used = [k for k in f.used if k in ("badge", "solid")]
    s = f.svg()
    # 変わる所は青にする。部品の色（緑）は、ほかの図で「製品が作る所」に使っている
    return re.sub(r'(fill="' + re.escape(DG.SYSF) + r'" stroke=")[^"]+(" stroke-width=")[\d.]+', r'\g<1>' + IN + r'\g<2>2.2', s).replace(DG.SYSF, 'color-mix(in srgb,var(--info) 16%,var(--bg2))')


def now_loops() -> str:
    """図 A-36。いまの汎用版の形。"""
    return _loops(False)


def future_loops() -> str:
    """図 A-38。将来の形（案）。知識の置き場所を AWS の知識ベースへ寄せる。"""
    return _loops(True)


def glue_future() -> str:
    """図 A-37。知識を AWS Glue へ渡す仕組み。将来の形で、案。"""
    HH = 854
    f = Now("AM", HH, "知識を AWS Glue へ渡す仕組みの将来の形で、案。案件のリポジトリの知識を、自動の検査を通し、人が PR で承認し、GitHub Actions が鍵を置かずに AWS へ入り、変換して Glue Data Catalog に登録する。"
                      "原本は GitHub に残し、AWS から引く本文は S3 に置き、カタログには名前・説明・用語・参照リンクを載せる。次の案件の Claude Code と担当が意味で検索し、参照リンクから本文を読む。使った結果は知識を直す PR として戻る。")
    icon = lambda n, x, y, s=20: f.back.append(product_icon(n, x, y, s))
    box = lambda *a, **k: f.box(*a, future=True, **k)
    def frame(x, y, w, h, ic, name, sub):
        f.target(x, y, w, h, BG3)
        icon(ic, x + 10, y + 8)
        f.text(x + 36, y + 24, name, 17, 700); f.text(x + 10, y + 46, sub, SUB, 400, M)
    f.text(1, 22, "将来の形（案）", 17, 700)
    f.text(150, 21, "決まっているのは「将来は AWS Glue へ寄せる予定」だけ。ほかは案で、原本は GitHub、Glue は反映先の形で描いた（原本の置き場所は未決。定義の分は N7）", SUB, 700, T)

    # 1 GitHub
    G = (1, 44, 700, 640)
    frame(*G, "GitHub", "1 GitHub: 知識の原本", "版と承認の記録ごと、ここに残す")
    f.text(16, 126, "渡す知識", N, 700)
    ks = [box(16, 138 + i * 132, 236, 112, n, s, glyph=g) for i, (n, s, g) in enumerate([
        ("過去の案件の知見", ["うまくいった型、", "失敗と打った対策"], "doc"),
        ("アーキテクチャ", ["構成と、選んだ理由・", "採らなかった案"], "gear"),
        ("用語", ["業務の言葉と意味。", "使ってよい言い換え"], "doc"),
        ("データの定義", ["表と列の意味・決める人・", "正本・履歴の持ち方"], "paper")])]
    pr = box(330, 270, 340, 96, "人が PR で承認", ["中身が正しいか、ほかの案件へ", "渡してよいかを見る"], glyph="user")
    ck = box(330, 138, 340, 96, "自動の検査", ["決めた形か・用語が重なっていないか・", "顧客名が残っていないか"], glyph="gear")
    ac = box(330, 402, 340, 96, "カタログの形へ変換（GitHub Actions）", ["main に入ったら動く。YAML と Markdown", "から、載せる項目を作る"], icon="GitHub Actions")
    oi = box(330, 534, 340, 96, "鍵を置かずに入る（OIDC）", ["実行ごとの身分証を見せて、", "短い時間だけ使える権限をもらう"], icon="OpenID Connect")
    f.target(8, 106, 252, 552, "none")
    f.link((260, ck.cy), ck.left, dash=True)
    f.link(ck.bottom, pr.top, dash=True); f.link(pr.bottom, ac.top, dash=True); f.link(ac.bottom, oi.top, dash=True)

    # 2 AWS
    A = (745, 44, 640, 640)
    frame(*A, "AWS", "2 AWS（東京）: 意味で探せる目録", "カタログに載せるのは、名前・短い説明・用語・決めた項目・本文の場所まで")
    im = box(760, 552, 180, 78, "登録用のロール", ["IAM。登録だけに許す"], icon="AWS IAM")
    f.link(oi.right, (im.x, oi.cy), dash=True)
    c = f.target(760, 106, 610, 262, BG4)
    icon("AWS Glue", 770, 114)
    f.text(796, 130, "Glue Data Catalog", 17, 700); f.text(984, 129, "業務の文脈を持てる目録", SUB, 400, M)
    cat = [("資産", ["知識 1 件を 1 件として載せる。", "名前と短い説明"]), ("用語集", ["用語と意味。", "資産や列に結ぶ"]),
           ("フォーム", ["決めた項目。業種・工程・", "決める人・見直す日など"]), ("参照リンク", ["本文の場所。", "GitHub か S3 を指す"])]
    cs = []
    for i, (n, s) in enumerate(cat):
        cs.append(box(772 + (i % 2) * 298, 146 + (i // 2) * 108, 288, 96, n, s, noicon="枠の頭に同じ製品の絵がある" if n == "参照リンク" else ""))
    f.link((im.x + 60, im.y), (im.x + 60, c.b), dash=True, label="目録に書き込む", at=(im.x + 70, 420), anchor="start")
    f.text(960, 402, "目録のほかに使う物", N, 700)
    f.target(950, 384, 420, 288, "none")
    s3 = box(962, 410, 396, 80, "Amazon S3", ["過去の案件の資料と、AWS から引く知識の本文", "（原本は、置き場所が決まるまで GitHub）"], icon="Amazon S3", noicon="左と上の枠の頭に GitHub と AWS の絵がある")
    f.link((im.x + 162, im.y), (im.x + 162, s3.cy), s3.left, dash=True, label="本文を置く", at=(im.x + 154, 500), anchor="end")
    ib = box(962, 497, 396, 80, "Iceberg の表と Athena", ["知見を数えて、傾向を見るとき"], icon="Amazon Athena")
    au = box(962, 584, 396, 80, "Amazon Aurora", ["表の構造と、決まった値。", "構造は Glue が自分で見つける（試用版）"], icon=("Amazon Aurora", "AWS Glue"))

    # 3 次の案件
    P = (1429, 44, 436, 640)
    frame(*P, "Claude", "3 次の案件: 検索して読む", "探す・読む・使う")
    q1 = box(1445, 138, 404, 96, "意味で探す", ["Skill から、Glue の検索の API を呼ぶ。", "言葉が違っても近い物が出る"], icon="AWS Glue")
    q2 = box(1445, 270, 404, 96, "本文を読む", ["参照リンクの先を開く。", "読む権限は案件ごとに渡す"], icon="GitHub")
    q3 = box(1445, 402, 404, 96, "Claude Code と担当が使う", ["要件・設計・実装の手がかりにする。", "読んだ知識の版を残す"], icon="Claude")
    q4 = box(1445, 534, 404, 96, "人が確かめる", ["その案件に当てはまるかを決める"], glyph="user")
    f.link((c.r, q1.cy), q1.left, dash=True)
    f.link(q1.bottom, q2.top, dash=True); f.link(q2.bottom, q3.top, dash=True); f.link(q3.bottom, q4.top, dash=True)

    # 戻り
    y = 768
    f.track(f"M{q4.cx} {684} V{y - 40} A40 40 0 0 1 {q4.cx - 40} {y} H174 A40 40 0 0 1 134 {y - 40} V684", 20)
    ret = [box(1090, 722, 330, 92, "使った結果を残す", ["役に立ったか・古くなかったか・", "足りなかったこと"], glyph="doc"),
           box(660, 722, 330, 92, "直す案を PR で出す", ["Claude Code が案を作り、", "人が見る"], icon="Claude"),
           box(230, 722, 330, 92, "原本を直す", ["直すのは GitHub の側だけ。", "カタログは次の登録で変わる"], icon="GitHub")]
    for x in (1500, 1040, 610, 196):
        f.chev(x, y, 180, 12)
    f.chev(q4.cx, 706, 90, 11); f.chev(134, 712, -90, 11)
    f.text(1, 842, "戻りの流れ:", 17, 700, AC); f.text(110, 841, "使うほど知識が良くなる周り。図 A-36 の外の輪とつながる", SUB, 400, M)
    f.used = [k for k in f.used if k in ("badge", "solid")]
    return f.svg()
