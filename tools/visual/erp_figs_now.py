#!/usr/bin/env python3
"""いまの汎用版の形（図 A-36）と、知識を AWS Glue へ渡す仕組み（図 A-37）。

どの頁に載せる絵も、元はここの 1 つだけ。頁の絵がずれると、試験が止める。
確かめ方: python3 tools/visual/test_now.py
"""
import math

from erp_figs_overview import N, SOFT, Overview
from erp_parts import AC, BG2, BG3, BG4, M, SUB, T, WARN, product_icon, tw

ON, HALF, NEXT = "使っている", "一部", "これから"


class Now(Overview):
    def state(self, b, s):
        w = tw(s, 13) + 14
        self._pill(b.r - 6 - w, b.y - 14, w, s)
        self.marks.append((b.r - 6 - w, b.y - 14, b.r - 6, b.y + 6, f"印 {s}"))

    def _pill(self, x, y, w, s):
        fill, line, col = {ON: (AC, AC, BG2), HALF: (BG2, WARN, WARN), NEXT: (BG2, M, M)}[s]
        d = ' stroke-dasharray="4 3"' if s == NEXT else ""
        self.front.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="20" rx="10" fill="{fill}" stroke="{line}" stroke-width="1.5"{d}/>'
                          f'<text x="{x + w / 2:g}" y="{y + 14.6:g}" text-anchor="middle" font-size="13" font-weight="700" fill="{col}">{s}</text>')

    def put(self, x, y, w, h, n, subs, s, **k):
        b = self.box(x, y, w, h, n, subs, tone="sys" if s == ON else None, future=s == NEXT, **k)
        self.state(b, s)
        return b

    def human(self, x, y, w, h, n, subs):
        """人の箱。輪の外に置く。"""
        return self.box(x, y, w, h, n, subs, glyph="user")

    def row(self, x, r, y, h, items, gap=10):
        w = (r - x - gap * (len(items) - 1)) / len(items)
        return [self.put(x + i * (w + gap), y, w, h, n, s, st, **k) for i, (n, s, st, k) in enumerate(items)]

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


def now_loops() -> str:
    """図 A-36。いまの汎用版の形。数と状態は 2027-01-01 に、汎用版とお試し案件の main と Actions の記録で確かめた物。"""
    HH = 918
    f = Now("AL", HH, "いまの汎用版の形。3 つの輪が回る。内の輪は実装のループで、シナリオの赤、単体の赤、実装の緑、別の担当のレビューと進み、不合格なら指摘を試験にして戻る。"
                      "中の輪は 1 機能の周りで、機能を 1 つ取り、内の輪を回し、証跡を付けて PR を出し、人が承認して main に入れ、次の機能へ戻る。今は人が手元で起動する。"
                      "外の輪は工場を良くする周りで、案件の気づきと教訓が知識に残り、汎用版を直し、案件へ同期する。"
                      "人は仕様の確定・承認・例外で、輪の外から関わる。知識はいま GitHub にあり、将来は AWS Glue へ渡す予定。箱ごとに、使っている・一部・これからの印を付けた。")
    icon = lambda n, x, y, s=20: f.back.append(product_icon(n, x, y, s))
    # ── 上の帯 ──
    f.text(1, 20, "印", SUB, 700, M)
    x = 23
    for s, t in [(ON, "動かして、結果が main に入った"), (HALF, "仕組みはあるが、動かしていないか途中"), (NEXT, "まだ無い。予定")]:
        w = tw(s, 13) + 14
        f._pill(x, 6, w, s); f.text(x + w + 6, 20, t, SUB); x += w + 6 + tw(t, SUB) + 20
    f.text(1762, 20, "GrowthNow の製品そのもの（2 つの HUB・アプリの連携・検証環境）は、この図に入れていない。まだ作っていない", SUB, 700, T, "end")

    # ── 外の輪の道（先に敷く）──
    yt, yb, lc, rc, rx = 92, 715, 233, 1633, 155
    cy, ry = (yt + yb) / 2, (yb - yt) / 2
    f.track(f"M{lc} {yt} A{rx} {ry} 0 0 0 {lc} {yb} H{rc} A{rx} {ry} 0 0 0 {rc} {yt} Z", 24)
    for y, side in [(205, -1), (590, -1), (590, 1), (205, 1)]:
        f.chev(*on(y, lc if side < 0 else rc, cy, rx, ry, side), 13)

    f.text(1, 62, "外の輪:", 17, 700, AC); f.text(1, 84, "工場を良くする周り", 17, 700, AC)
    # ── 設備 ──
    s0 = f.target(236, 40, 1394, 102, BG4)
    icon("GitHub", 246, 45)
    f.text(272, 58, "設備 = 汎用版のリポジトリ", 17, 700); f.text(498, 59, "輪を回す道具を 1 か所で持ち、直し、案件へ配る（growthnow-harness）", SUB, 400, M)
    f.row(244, 1622, 79, 57, [("Skill 24", ["要件・設計・実装で使う"], ON, dict(glyph="doc")), ("担当 35", ["役割ごとのエージェント"], ON, dict(icon="Claude")),
                              ("hooks", ["危ない操作を止める"], ON, dict(glyph="key")), ("機械の検査", ["ID・古さ・見た目・赤と緑"], ON, dict(glyph="gear")),
                              ("文書の様式と道具", ["原本から HTML・Excel ほか"], ON, dict(glyph="paper")),
                              ("GitHub Actions", ["10 本のうち 6 本が起動した"], HALF, dict(icon="GitHub Actions"))])

    # ── 案件（輪の中）──
    F = f.target(182, 170, 1502, 466, BG3)
    icon("GitHub", 192, 176)
    f.text(218, 192, "案件のリポジトリ", 17, 700); f.text(366, 191, "お試し案件 growthnow-trial-app（架空の会社の販売管理）", SUB, 400, M)

    # 中の輪の道
    mt, mb, ml, mrx = 300, 496, 652, 85
    mcy, mry = (mt + mb) / 2, (mb - mt) / 2
    px = 1418                                                         # PR と承認の縦の線
    f.track(f"M{ml} {mt} A{mrx} {mry} 0 0 0 {ml} {mb} H{px} V{mcy} A{mrx} {mry} 0 0 0 {px - mrx} {mt} Z", 16)
    # 入口
    inp = f.box(196, 220, 128, 204, "入るもの", ["依頼", "RFP・議事録", "要件の問いへの", "回答"], glyph=None)
    req = f.put(354, 220, 116, 52, "要件", ["文書を作る"], ON)
    des = f.put(354, 296, 116, 52, "設計", ["試験の仕様まで"], ON)
    frz = f.put(354, 372, 116, 52, "仕様の確定", ["確定は 3 回"], ON)
    f.link((inp.r, req.cy), req.left); f.link((req.x + 14, req.b), (req.x + 14, des.y)); f.link((des.x + 14, des.b), (des.x + 14, frz.y))
    # 中の輪の箱
    tk = f.put(496, 336, 142, 124, "起動・機能を\n1 つ取る", ["今は人が手元で", "起動。Issue からの", "自動は 0 回"], HALF)
    f.link(frz.right, tk.left)
    mn = f.put(1180, 268, 150, 64, "main に入る", ["これまで 3 周"], ON, icon="GitHub")
    ok = f.put(1348, 352, 140, 66, "人の承認", ["記録の必須化は", "まだ"], HALF)
    pr = f.put(1348, 454, 140, 84, "PR と自動の検査", ["内の輪の合格の後。", "証跡を付ける"], ON, size=15.5)
    f.text(700, 262, "中の輪: 1 機能の周り", 17, 700, AC); f.text(890, 261, "機能を 1 つずつ main へ入れる", SUB, 400, M)
    f.text(700, 326, "次の機能へ（共通部品 → ログイン → マスタを済ませた）", SUB, 400, T)
    for cx_ in (760, 1000):
        f.chev(cx_, mt, 180, 11)
    # 内の輪
    q = f.target(672, 346, 656, 280, BG2)
    f.text(686, 368, "内の輪: 実装のループ", 17, 700, AC); f.text(872, 367, "合格（3 つの観点で 0.85 以上）まで回す", SUB, 400, M)
    it, ib, il, ir, irx = 406, 586, 846, 1150, 84
    icy, iry = (it + ib) / 2, (ib - it) / 2
    f.track(f"M{il} {it} A{irx} {iry} 0 0 0 {il} {ib} H{ir} A{irx} {iry} 0 0 0 {ir} {it} Z", 11)
    f.track(f"M{q.x} {mb} H700 M1300 {mb} H{q.r}", 16)
    r1 = f.put(690, 464, 142, 64, "シナリオの赤", ["受け入れの試験が先"], ON)
    r2 = f.put(858, 556, 136, 60, "単体の赤", ["部品の試験も先"], ON)
    gr = f.put(1012, 556, 136, 60, "実装の緑", ["試験を通すコード"], ON)
    rv = f.put(1156, 464, 156, 64, "別の担当のレビュー", ["仕様・安全・保守性"], ON, size=15.5)
    f.text((il + ir) / 2, it + 26, "不合格: 指摘を試験にして戻る", SUB, 700, T, "middle")
    f.chev(930, it, 180, 9); f.chev(1080, it, 180, 9)
    f.chev(1003, ib, 0, 8)
    f.chev(*on(548, il, icy, irx, iry, -1), 8); f.chev(*on(546, ir, icy, irx, iry, 1), 8)
    f.chev(*on(440, il, icy, irx, iry, -1), 8); f.chev(*on(440, ir, icy, irx, iry, 1), 8)
    f.chev(1336, mb, 0, 9); f.chev(px, 429, -90, 8)
    f.chev(*on(476, ml, mcy, mrx, mry, -1), 9); f.chev(*on(306, ml, mcy, mrx, mry, -1), 9)
    f.chev(*on(326, px - mrx, mcy, mrx, mry, 1), 9)
    # 出口
    out = f.target(1522, 256, 152, 246, BG4)
    f.text(out.cx, 276, "出るもの", N, 700, T, "middle")
    f.put(1530, 302, 136, 50, "動くアプリ", ["外へは出していない"], HALF)
    f.put(1530, 372, 136, 50, "設計書", ["Web で読める"], ON)
    f.put(1530, 442, 136, 50, "証跡", ["試験の結果"], ON)
    f.link((mn.x + 30, mn.y), (mn.x + 30, 236), (out.cx, 236), (out.cx, out.y))
    # 人（輪の外）
    h1 = f.human(196, 540, 274, 72, "人: 仕様と例外を決める", ["仕様の食い違いは、輪を止めて", "人に問い、答えを仕様へ戻す"])
    f.link((frz.cx, h1.y), frz.bottom, label="確定する", at=(frz.cx + 8, 490), anchor="start")
    f.link((q.x, 592), (h1.r, 592), dash=True, label="例外で止めて呼ぶ", at=(571, 584))
    h2 = f.human(1522, 548, 152, 64, "人: 承認", ["PR を見る"])
    f.link((h2.x, h2.cy), (1505, h2.cy), (1505, ok.cy), ok.right)

    # ── 外の輪の箱 ──
    sy = f.put(3, 340, 150, 128, "案件へ同期", ["直した設備を写す。", "お試し案件へ", "10 回"], ON)
    fx = f.put(1713, 340, 150, 128, "汎用版を直す", ["教訓から、決まり・", "検査・Skill を直し、", "人が取り込む"], ON)
    nx = f.put(236, 682, 166, 66, "次の案件", ["直した設備で始める。", "まだ 1 件目"], NEXT)
    kb = f.target(440, 664, 1190, 102, BG4)
    icon("GitHub", 450, 669)
    f.text(476, 682, "知識の置き場所（いまは GitHub）", 17, 700); f.text(752, 683, "輪が読み、書き戻す", SUB, 400, M)
    f.row(448, 1622, 703, 57, [("案件の決定と記録", ["決定 201 件・実行の記録"], ON, {}), ("気づき・要望", ["34 件。対応済みの印は 1 件"], HALF, {}),
                               ("過去の指摘と教訓", ["知見集 44 件・方法 119 件"], ON, {}), ("知見の索引", ["約 2 万件。案件での設定はまだ"], HALF, {})])
    f.chev(421, yb, 0, 13)
    # 設備 → 案件、案件 ⇔ 知識
    f.link((930, s0.b), (930, F.y), label="輪を回す", at=(940, 161), anchor="start")
    f.link((800, kb.y), (800, F.b), label="読む", at=(810, 655), anchor="start")
    f.link((1100, F.b), (1100, kb.y), label="記録・気づき・教訓を残す", at=(1110, 655), anchor="start")

    # ── 将来: AWS Glue へ ──
    f.band(236, 794, 1394, 122, BG3, M, dash=True)
    f._pill(430, 802, 66, NEXT)
    f.text(504, 817, "将来像: 知識を AWS Glue へ渡す流れ", 17, 700); f.text(834, 816, "1 から 6 へ、右から左に読む。予定で、まだ作っていない。仕組みと技術は図 A-37", SUB, 400, M)
    items = [("渡す知識", ["過去の案件の知見・構成・", "用語・データの定義"], dict(icon="GitHub")), ("自動の検査", ["形・用語・顧客名の残り"], dict(glyph="gear")),
             ("人が PR で承認", ["渡してよいかも見る"], dict(glyph="user")), ("変換して登録", ["Actions。鍵は置かない"], dict(icon="GitHub Actions")),
             ("AWS Glue", ["意味で探せる目録"], dict(icon="AWS Glue")), ("次の案件が引く", ["Claude Code と担当"], dict(icon="Claude"))]
    w = (1378 - 5 * 26) / 6
    bs = [f.box(244 + (5 - i) * (w + 26), 832, w, 74, n, s, future=True, num=i + 1, **k) for i, (n, s, k) in enumerate(items)]
    for a, b in zip(bs, bs[1:]):
        f.link(a.left, b.right, dash=True)
    f.link((1500, kb.b), (1500, 794), dash=True)
    f.link((319, bs[-1].y), (319, nx.b), dash=True)
    # 外の輪の名前
    f.used = [k for k in f.used if k in ("badge", "solid")]
    return f.svg()


def glue_future() -> str:
    """図 A-37。知識を AWS Glue へ渡す仕組み。将来像で、まだ作っていない。"""
    HH = 854
    f = Now("AM", HH, "知識を AWS Glue へ渡す仕組みの将来像。まだ作っていない。案件のリポジトリの知識を、自動の検査を通し、人が PR で承認し、GitHub Actions が鍵を置かずに AWS へ入り、変換して Glue Data Catalog に登録する。"
                      "本文は GitHub に残し、カタログには名前・説明・用語・参照リンクを載せる。次の案件の Claude Code と担当が意味で検索し、参照リンクから本文を読む。使った結果は知識を直す PR として戻る。")
    icon = lambda n, x, y, s=20: f.back.append(product_icon(n, x, y, s))
    box = lambda *a, **k: f.box(*a, future=True, **k)
    def frame(x, y, w, h, ic, name, sub):
        f.target(x, y, w, h, BG3)
        icon(ic, x + 10, y + 8)
        f.text(x + 36, y + 24, name, 17, 700); f.text(x + 10, y + 46, sub, SUB, 400, M)
    f._pill(1, 6, 66, NEXT)
    f.text(76, 22, "将来像。まだ作っていない", 17, 700)
    f.text(300, 21, "決まっているのは「将来は AWS Glue へ寄せる予定」だけ。ほかは案で、原本は GitHub、Glue は反映先の形で描いた（原本の置き場所は未決。定義の分は N7）", SUB, 700, T)

    # 1 GitHub
    G = (1, 44, 700, 640)
    frame(*G, "GitHub", "1 GitHub: 知識の原本", "本文は、版と承認の記録ごと、ここに残す")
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
    f.link((im.x + 60, im.y), (im.x + 60, c.b), dash=True, label="書き込む", at=(im.x + 70, 466), anchor="start")
    f.text(960, 402, "要るときに足す", N, 700)
    f.target(950, 384, 420, 288, "none")
    s3 = box(962, 414, 396, 72, "Amazon S3", ["本文の写し。原本を読めない相手に渡すとき"], icon="Amazon S3")
    ib = box(962, 500, 396, 72, "Iceberg の表と Athena", ["知見を数えて、傾向を見るとき"], icon="Amazon Athena")
    au = box(962, 586, 396, 72, "Amazon Aurora", ["製品の表。構造は Glue が自分で見つける（試用版）"], icon=("Amazon Aurora", "AWS Glue"))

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
