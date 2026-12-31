"""全体イメージ詳細（図 A-20）。横に並べる版と縦に並べる版の 2 枚を、同じ中身で描く。

どちらもノートパソコンの 1 画面に収める。中の幅 WW で描き、頁では本文の幅 1084 に縮めて表示する。
箱の名前は縮めても 9px 以上。補いの字は頁の拡大で読む。中身を直すときは両方を直す。
test_overview.py が、箱・枠・線・表の升を 1 つずつ比べて食い違いを止める（線に添えた言葉が、どの線の物かは見ない）。
"""
from erp_parts import AC, BG2, BG3, BG4, DG, M, SUB, T, WARN, Fig, product_icon, tw

WW, N = 1866, 15.5                                      # 図の中の幅と、箱の名前の大きさ
SOFT = f"color-mix(in srgb,{AC} 30%,{BG4})"             # 輪の下に敷く帯
TX = f"color-mix(in srgb,{WARN} 14%,{BG2})"             # 共通トランザクション
AI = "M10 1.7 V-1.6 M7 8.4 V10.4 M13 8.4 V10.4 M7 14 H13"          # 何の AI かが決まっていない所の印。製品のロゴは付けない
BARS = "M6 14.6 V10.6 M10 14.6 V5.6 M14 14.6 V8.4"                   # 集計の画面
GOAL = "目指す構成: 全業務アプリと全データを保有する（★）。本番は AWS。詳細は図 A-01"
MODEL = [("リファレンス", ["役職・等級", "取引先の区分", "品目区分", "通貨・税区分"]),
         ("リソース", ["組織・従業員 ●", "取引先・拠点 ●", "品目 ●", "—"]),
         ("関係", ["所属 ●", "取引先の役割 ●", "品目 × 拠点（仮）●", "コード対応表 ●"]),
         ("ビジネスルール", ["承認経路", "取引条件 ●", "単位換算 ●", "採番の規則"]),
         ("取引・残高", ["勤怠・給与", "受注・請求", "在庫・残高 ◆", "伝票の連結 ◆"])]
FLOW = ("AI 駆動開発は、人の依頼から Claude Code、GitHub、GitHub Actions の検査、AWS への反映と進み、知識と記録が Claude Code へ戻る。"
        "請負・受託・SES の業務の知識もここに入る。事業の数字は市場・比較・目標・現状・収益源で、収益源には出どころの段の番号を付けた。")


def real(t, size):
    """頁の書体での字の幅。細い字・記号・広い字・ほかの英字の 4 つに分けて見る。"""
    return sum(size * (1 if ord(c) > 0x2000 and c not in "・（）" else .37 if c in " ,.:;iIjl" else .5 if c in "-/()rft・（）" else .96 if c in "MWmw@" else .74) for c in t)


class Overview(Fig):
    """2 つの版で同じ部品。段の枠・横に並べる箱・データモデルの表・事業の数字・上の帯。"""

    def __init__(self, uid, height, label):
        super().__init__(uid, height, label, width=WW, name=N, head=0, tag_up=9, fit=True)

    @staticmethod
    def bold(t, size):
        """太字の幅。英字は部品の見積もり（0.58）より広いので、名前の幅はこちらで取る。"""
        return sum(size * (.64 if ord(c) < 0x2000 else 1.0) for c in t)

    def stage(self, no, x, y, w, h, name, sub, side=False):
        """段の枠と、番号・名前・補い。side: 補いを名前の下に置く（段の名前を左の列にまとめる縦の版）。"""
        b = self.target(x, y, w, h, BG4)
        nx = x + (27 if side else 32)
        self.badge(nx - 15, y + 17, str(no))
        self.text(nx, y + 23, name, 17, 700)
        self.text(*((nx, y + 41) if side else (x + 32 + self.bold(name, 18.5) + 10, y + 22)), sub, SUB, 400, M)
        return b

    def need(self, n, s, k):
        """箱の中の字とアイコンに要る幅。cols はアイコンの列の数（部品には渡さない）。

        右の線との間を表示で 2px 空けるため、英字の幅は字ごとに見る（Python のように広い字が続く名前がある）。"""
        w = max([max(real(t, N) + 7, tw(t, N) + 4) for t in n.split("\n")] + [max(real(t, SUB) + 7, tw(t, SUB) + 6) for t in s])
        return w + (28 + 25 * (k.get("cols", 1) - 1) if k.get("icon") or k.get("glyph") else 0)

    def cells(self, y, h, items, gap, x, r):
        """items: (名前, 補い, 箱の引数)。中の字に要る幅を先に取り、余りを同じだけ足して横に並べる。"""
        ns = [self.need(*i) for i in items]
        rest = (r - x - gap * (len(items) - 1) - sum(ns)) / len(items)
        if rest < 0:
            self.err.append(f"横に入らない: {items[0][0]} の行（{-rest * len(items):.0f} 足りない）")
        out = []
        for (n, s, k), w in zip(items, ns):
            out.append(self.box(round(x, 1), y, round(w + rest, 1), h, n, s, **{a: b for a, b in k.items() if a != "cols"}))
            x += w + rest + gap
        return out

    def inner(self, b, d):
        """部品の既定の四角の印（glyph="app_box"）の中に、自前の線を足す。"""
        self.front.append(f'<path transform="translate({b.x + 7:g},{b.cy - 10:g})" d="{d}" fill="none" stroke="{T}" stroke-width="1.8" stroke-linecap="round"/>')

    def group(self, x, w, y, name, g):
        """業務アプリのまとまりの見出しと下線。"""
        self.front.append(DG.glyph(g, x, y, 14, M))
        self.text(x + 18, y + 12, name, SUB, 700, M)
        self.back.append(f'<line x1="{x:g}" y1="{y + 18:g}" x2="{x + w:g}" y2="{y + 18:g}" stroke="{M}" stroke-width="1.6"/>')

    def model(self, x, r, y, step, h):
        """データモデルの表。y は列の名前の高さ、step は行の間、h は升の高さ。"""
        lab = 96
        cw = (r - x - lab) / 4
        for j, s in enumerate(["自社組織", "取引先", "品目", "横断"]):
            self.text(x + lab + cw * j + cw / 2, y, s, SUB, 700, M, "middle")
        for i, (name, cs) in enumerate(MODEL):
            yy = y + 6 + i * step
            self.text(x, yy + h / 2 + 4.5, name, SUB, 700, M)
            for j, s in enumerate(cs):
                fill = DG.SYSF if "●" in s else TX if "◆" in s else BG2
                self.back.append(f'<rect x="{x + lab + cw * j + 2:g}" y="{yy:g}" width="{cw - 4:g}" height="{h:g}" rx="3" fill="{fill}" stroke="var(--border2)"/>')
                self.text(x + lab + cw * j + cw / 2, yy + h / 2 + 4.3, s, SUB, 400, T, "middle")

    def ring(self, a, c):
        """AI 駆動開発の輪の下に敷く帯。a と c は、輪の左上と右下の箱。"""
        self.back.append(f'<rect x="{a.cx:g}" y="{a.cy:g}" width="{c.cx - a.cx:g}" height="{c.cy - a.cy:g}" rx="8" fill="none" stroke="{SOFT}" stroke-width="16"/>')

    def numbers(self, D, DW, Y0, YE, air=0):
        """右の列: 事業の数字。air は箱の間に足す余り。"""
        self.band(D, Y0, DW, YE - Y0, BG4)
        self.text(D + DW / 2, Y0 + 24, "事業の数字", 17, 700, M, "middle")
        bx, bw = D + 7, DW - 14
        y = Y0 + 38
        self.box(bx, y, bw, 84, "市場", ["法人 233 万社", "企業 163 万社", "労働者 7,000 万人"]); y += 96 + air
        self.box(bx, y, bw, 118, "比較", ["D365 BC", "@20,000 円/月", "SAS 初期 7,000 万円", "ランニング 1,000 万円", "（@16,000 円/月）"]); y += 130 + air
        goal = self.box(bx, y, bw, 84, "目標", ["120 億 / 5 年以内", "@8,000 円（20 倍）", "社数・ライセンスは同じ"]); y += 84 + 39
        now = self.box(bx, y, bw, 104, "現状クラウドサービス", ["6 億（@400 円/月）", "830 社・18 万ライセンス", "勤怠・経費・明細の利用", "年額かは未確認"], num=3, tag="未決 Q-15"); y += 104 + 14
        self.link((now.x + 24, now.y), (now.x + 24, goal.b), label="単価を 20 倍に", at=(now.x + 34, goal.b + 14), anchor="start")
        self.target(D + 4, y, DW - 8, YE - 6 - y, BG3)
        self.text(D + DW / 2, y + 21, "収益源", 17, 700, T, "middle")
        self.text(D + DW / 2, y + 38, "番号は、出どころの段", SUB, 400, M, "middle")
        y += 50
        items = [("ライセンスフィー", [(3, "月額（単位は未決）")]), ("初期移行費用", [(3, "導入のとき"), (6, "レガシーの AX 移行")]),
                 ("受託追加開発", [(3, "導入後のアドオン"), (6, "他新規開発")]), ("AX コンサルフィー", [(2, "AX コンサルティング")])]
        for n, src in items:
            two = len(src) > 1
            b = self.box(bx, y, bw, 72 if two else 52, n, [s for _, s in src])
            for k, (no, _) in enumerate(src):
                self.badge(b.x + 13, b.cy + (k * 19 - 2 if two else 11), str(no))      # 出どころの行の頭にそろえる
            y += b.h + 15 + air / 2
        self.use("badge")

    def top(self):
        """上の帯: 凡例と断り。頁の「拡大」のボタンは、図の外（切り替えのボタンの段の右端）に出る。"""
        self.legend(16, {"shape:db": "DB", "badge": "段の番号", "main": "★ ブループリントの黄色の網掛け（1 月の主な対象）", "future": "将来作る", "tag": "未決。番号は台帳の番号",
                         "target": "枠の中の全部が相手", "solid": "支える・渡す", "dash": "後から写す・移す"}, x=1)
        self.text(1330, 13, "この図は目指す構成。2 つの HUB とアプリどうしの連携は", SUB, 700, T)
        self.text(1330, 29, "まだ作っていない。AI 駆動開発の輪は、一部が動いている", SUB, 700, T)


# ── 横に並べる版 ──
def overview_yoko() -> str:
    """左から、誰に・何で変えるか → 本体 → どう作り運ぶか → 事業の数字の 4 列。"""
    HH = 950
    f = Overview("OV", HH, "GrowthNow の全体。左から右へ 4 列。1 列目は 1 ユーザー企業と 2 AX 化、2 列目は 3 GrowthNow 本体（入口・業務アプリ・サービス HUB・データ HUB・分析・横断）、"
                           "3 列目は 4 作り方（データモデルと AI 駆動開発の輪）・5 環境・6 請負・受託、4 列目は事業の数字。本体が AX 化を支え、ユーザー企業へ届く。" + FLOW)
    Y0, YE = 40, HH - 2                                    # 列の上と下
    A, AW_, B, BW, C, CW, D, DW = 1, 240, 305, 656, 1013, 652, 1687, 178

    # ── 1 列目: 1 ユーザー企業・2 AX 化 ──
    s1 = f.stage(1, A, Y0, AW_, 233, "ユーザー企業", "誰に・テナント")
    who, co = ["社員・現場", "管理部門"], dict(glyph="office")
    us = []
    for i, pair in enumerate([[("A 社", who, co), ("B 社", who, co)], [("AI", ["企業の中の", "AI も利用者"], dict(glyph="app_box")), ("C 社", who, co)],
                              [("D 社", who, co), ("E 社", who, co)]]):
        us += [f.box(A + 9 + j * 114, Y0 + 35 + i * 65, 108, 59, n, s, **k) for j, (n, s, k) in enumerate(pair)]
    y2 = Y0 + 233 + 58
    s2 = f.stage(2, A, y2, AW_, YE - 34 - y2, "AX 化", "業務を変える")
    ax, y = [], y2 + 35
    for n, s, k, h in [("AX コンサルティング", ["業務と AI 活用の支援", "→ AX コンサルフィー（収益源）"], dict(glyph="user"), 60),
                       ("ユーザー固有アドオン環境", ["顧客改修機構（Lambda）", "顧客の項目（ext スキーマ）", "ノーコード設定。", "本体の外に置く"],
                        dict(icon="AWS Lambda", tag="未決 Q-01"), 93),
                       ("公開 API・Webhook", ["サードパーティが作る入口", "外部向けの入口は未整理"], dict(glyph="net"), 60),
                       ("★ AI エージェント・\nAI フリー開発", ["Claude Code で実施", "製品の AI も Claude（D-11）"], dict(icon="Claude", main=True), 82),
                       ("★ BI ツール不要・\nコンサル不要", ["実体は本体の組み込み BI", "水準は未決（Q-06）"], dict(glyph="app_box", main=True), 82),
                       ("★ キントーン化", ["顧客がアプリを改修できる", "仕組み（D-02）。方式は未決"], dict(glyph="screen", main=True), 60)]:
        ax.append(f.box(A + 9, y, AW_ - 18, h, n, s, **k))
        y += h + (22 if len(ax) == 1 else 15)          # 次の箱に札が付く所だけ広く空ける

    # ── 2 列目: 3 GrowthNow 本体 ──
    s3 = f.stage(3, B, Y0, BW, YE - 34 - Y0, "GrowthNow", "本体")
    X, R = B + 22, B + BW - 8
    f.front.append(product_icon("AWS", B + 177, Y0 + 7, 20))
    f.text(B + BW - 8, Y0 + 22, GOAL, SUB, 700, T, "end")
    ye = Y0 + 52
    en = f.cells(ye, 77, [("画面", ["TypeScript", "（枠組みは未決）", "S3 + CloudFront で配る"], dict(icon=("TypeScript", "Amazon S3", "Amazon CloudFront"))),
                        ("企業 SSO", ["Amazon Cognito", "SAML / OIDC", "自社の ID で入る"], dict(icon=("Amazon Cognito", "OpenID Connect"))),
                        ("API ゲートウェイ", ["ただ 1 つの入口（自作・仮）", "認証・テナント確定", "監査・課金計測"], dict(glyph="key", tag="未決 Q-03"))], 30, X, R)
    # 業務アプリ。会計は右の端に置き、仕訳ゲートウェイから真上に線を引く
    ya = ye + 77 + 26
    ap = f.target(X, ya, R - X, 246, BG3)
    ax0, acw = X + 8, 116
    ar = R - 8 - acw - 16                                   # ERP と HCM・勤怠の右の端

    f.group(ax0, ar - ax0, ya + 7, "ERP（請負の分で増える。解釈）", "app")
    f.cells(ya + 45, 59, [("販売管理", ["ベータ版", "Python（仮）"], dict(icon="Python", tag="未決 Q-38")), ("生産管理", ["PoC", "Java（仮）"], dict(icon="Java", tag="未決 Q-38")),
                        ("店舗管理", ["未確認"], dict(glyph="store", tag="未決 Q-31")), ("購買", ["対象か未決"], dict(glyph="goods", tag="未決 Q-31"))], 8, ax0, ar)
    f.group(R - 8 - acw, acw, ya + 7, "会計", "paper")
    ac = f.box(R - 8 - acw, ya + 45, acw, 196, "会計", ["仕訳の確定", "書けるのは", "仕訳ゲートウェイ", "だけ", "（状況は未確認）"], tag="未決 Q-39")
    tw_ = 118
    hr, yh = ar - tw_ - 16, ya + 113
    f.group(ax0, hr - ax0, yh, "HCM・GW: 単体はほぼ完成", "user")
    hw = (hr - ax0 - 8) / 2
    for i, (n, s) in enumerate([("人事・労務", ()), ("評価制度", ()), ("給与計算", ()), ("タレント", ["マネジメント"])]):
        f.box(ax0 + i % 2 * (hw + 8), yh + 39 + i // 2 * 47, hw, 42, n, s)
    f.group(ar - tw_, tw_, yh, "勤怠・経費・明細", "clock")
    for i, n in enumerate(["勤怠管理", "経費管理", "明細発行"]):
        f.box(ar - tw_, yh + 39 + i * 32, tw_, 25, n, tag="未決 Q-39" if i == 0 else None)
    # サービス HUB
    ys = ap.b + 28
    sh = f.target(X, ys, R - X, 108, BG3)
    f.text(X + 10, ys + 19, "サービス HUB: アプリどうしは直接つながず、ここを通す", N, 700)
    f.tag(R - 130, ys, "未決 N21")
    sv = f.cells(ys + 26, 78, [("同期 API", ["在庫の照会・採番", "REST + JSON"], dict(glyph="net")),
                             ("共通\nトランザクション", ["在庫・引当・ロット", "（案）"], dict(glyph="data")),
                             ("イベント", ["Outbox から送る", "EventBridge・SQS", "（仮。未決 Q-34）"], dict(icon=("Amazon EventBridge", "Amazon SQS"))),
                             ("仕訳\nゲートウェイ", ["仕訳はここ", "1 経路"], dict(glyph="gear"))], 6, X + 6, R - 6)
    # データ HUB と分析
    yd, hd = sh.b + 28, 194
    dw = 322
    dh = f.target(X, yd, dw, hd, BG3)
    f.text(X + 10, yd + 19, "データ HUB: 唯一の正式データ", N, 700)
    f.tag(X + dw - 6, yd, "未決 N27")
    md = f.box(X + 6, yd + 44, 127, 126, "ハブサービス\n（MDM）", ["ゴールデン 23", "共通コード", "マスタを配る"], glyph="gear", tag="未決 N26")
    au = f.box(X + 145, yd + 28, dw - 151, 161, "Amazon Aurora\nPostgreSQL", ["共通マスタ・", "確定した取引", "伝票の連結", "1 クラスタと仮置き", "RLS で会社を", "分ける（案）"],
               shape="db", icon=("Amazon Aurora", "PostgreSQL"), tone="sys")
    f.link(md.right, (au.x, md.cy))
    fx = X + dw + 16
    f.band(fx, yd, R - fx, hd, BG3, M, dash=True)
    f.text(fx + 10, yd + 19, "分析・活用（将来）", N, 700)
    FU = dict(future=True)
    a1, a2 = f.cells(yd + 31, 62, [("S3\nデータレイク", ["Iceberg（仮）"], dict(icon="Amazon S3", **FU)),
                                 ("Redshift\nServerless", ["DWH の候補"], dict(icon="Amazon Redshift", tag="未決 Q-32", **FU))], 11, fx + 6, R - 6)
    a3, a4 = f.cells(yd + 116, 62, [("Glue Data\nCatalog", ["意味の目録"], dict(icon="AWS Glue", tag="未決 N7", **FU)),
                                  ("組み込み BI", ["★ BI 不要の実体"], dict(glyph="app_box", **FU))], 11, fx + 6, R - 6)
    f.link(a1.right, a2.left); f.link((a2.cx, a2.b), (a2.cx, a4.y)); f.link(a3.right, a4.left)
    f.link((dh.r, yd + 105), (fx, yd + 105), dash=True)
    yx = dh.b + 8
    f.cells(yx, s3.b - 8 - yx, [("横断 A 認証・テナント", ["利用者 → 入口 → DB", "（RLS 案）", "の 3 点で確かめる"], dict(icon="Amazon Cognito")),
                              ("横断 B 監査・記録・法令", ["操作と訂正の記録・", "インボイス・電帳法", "（S3 Object Lock・仮）"], dict(icon="Amazon S3")),
                              ("横断 C 運用", ["ジョブ・監視", "（CloudWatch）", "課金計測・", "リリース（Actions）"], dict(icon=("Amazon CloudWatch", "GitHub Actions")))], 8, X, R)
    # 本体の線
    f.link(en[0].right, en[1].left); f.link(en[1].right, en[2].left)
    f.link(en[2].bottom, (en[2].cx, ap.y), label="認証した要求だけを通す", at=(en[2].cx - 8, ya - 11), anchor="end")
    f.link((X + 120, ap.b), (X + 120, sh.y), both=True, label="すぐに照会・更新", at=(X + 130, ys - 10), anchor="start")
    f.link((ac.cx, sv[3].y), (ac.cx, ac.b), label="仕訳を会計へ", at=(ac.cx - 8, ys - 15), anchor="end")
    f.link((X + 120, sh.b), (X + 120, dh.y), label="確定した結果", at=(X + 130, yd - 10), anchor="start")
    f.link((X, ap.cy), (B + 10, ap.cy), (B + 10, dh.cy), (X, dh.cy), dash=True, label="取引を同期", at=(B + 20, yd - 10), anchor="start")

    # ── 3 列目: 4 作り方 ──
    P, Q = C + 9, C + CW - 9
    s4 = f.stage(4, C, Y0, CW, 522, "作り方", "何で作るか")
    y = Y0 + 46
    f.text(P, y, "データモデル（仮。範囲は未決 Q-40）:", N, 700)
    f.text(Q, y, "縦 5 段 × 横 4 列で、マスタと取引の型をそろえる", SUB, 700, T, "end")
    f.model(P, Q, y + 18, 22, 19)
    y += 24 + 110 + 14
    f.text(P, y, "● ゴールデンマスタ（23 件）　◆ 共通トランザクション（4 件）　無印は共通コードか個別。全 63 件の抜粋", SUB, 400, M)
    # AI 駆動開発の輪
    y += 25
    f.text(P, y, "AI 駆動開発の輪（目指す構成）:", N, 700)
    f.text(Q, y, "人が決め、Claude Code が作り、GitHub で確かめて AWS に反映する", SUB, 700, T, "end")
    f.text(P, y + 18, "行き来する物: Issue・knowledge/ の YAML・台帳の差分・ER 図・DDL 案・", SUB, 400, M)
    f.text(P, y + 34, "構成案と ADR・検査の記録・Pages の文書", SUB, 400, M)
    bh, yA = 93, y + 69
    yB = yA + bh + 40
    man = f.box(P, yA, 96, yB + bh - yA, "人", ["依頼と承認", "PM・業務の担当", "スチュワード", "アーキ担当"])
    f.front.append(DG.glyph("user", man.cx - 11, yA + 30, 22, T))
    ws = [150, 124, 172]
    G = (Q - man.r - sum(ws)) / 3
    x1 = man.r + G; x2 = x1 + ws[0] + G; x3 = x2 + ws[1] + G
    cc = f.box(x1, yA, ws[0], bh, "Claude Code", ["知識を読み、", "データモデル・", "構成の案を作る"], icon="Claude")
    gh = f.box(x2, yA, ws[1], bh, "GitHub", ["Issue・PR", "版と承認の記録"], icon="GitHub")
    ga = f.box(x3, yA, ws[2], bh, "GitHub Actions", ["検査 V1〜V8", "別の AI の講評"], icon="GitHub Actions")
    aw = f.box(x3, yB, ws[2], bh, "AWS へ反映", ["ECS の 1 回実行で", "Aurora に DDL を反映"], icon=("AWS", "Amazon ECS", "Amazon Aurora"), future=True)
    kn = f.box(x1, yB, gh.r - 12 - x1, bh, "知識と記録", ["knowledge/ とタグ（GitHub）・", "task-log・Memory", "将来は AWS Glue Data Catalog", "にも同期する"],
               icon=("GitHub", "AWS Glue"), tag="未決 N7")
    f.ring(cc, aw)
    gap = lambda a, b, y: dict(at=((a.r + b.x) / 2, y - 14))      # 輪の帯の上に字を掛けない
    f.link((man.r, cc.cy), cc.left, label="依頼", **gap(man, cc, cc.cy))
    f.link((man.r, kn.cy), kn.left, label="直す", **gap(man, kn, kn.cy))
    f.link(man.top, (man.cx, yA - 22), (gh.cx, yA - 22), gh.top, label="承認（main に入れるのは人）", at=(cc.cx, yA - 7))
    f.link(cc.right, gh.left, label="PR", **gap(cc, gh, cc.cy))
    f.link(gh.right, ga.left, label="起動", **gap(gh, ga, cc.cy))
    ym = (cc.b + kn.y) / 2 - 5
    f.link(ga.bottom, aw.top, label="合格と承認の後", at=(ga.cx - 14, ym), anchor="end")
    f.link(aw.left, kn.right, label="記録", **gap(kn, aw, kn.cy))
    f.text((kn.r + aw.x) / 2, gap(kn, aw, kn.cy)["at"][1] - 15, "反映の", SUB, 400, T, "middle")
    f.link((gh.x + 30, gh.b), (gh.x + 30, kn.y), label="承認した差分", at=(gh.x + 38, ym), anchor="start")
    f.link((cc.cx, kn.y), cc.bottom, label="知識が戻る", at=(cc.cx - 14, ym), anchor="end")

    # ── 3 列目: 5 環境・6 請負・受託 ──
    y5 = s4.b + 28
    s5 = f.stage(5, C, y5, CW, 145, "環境", "開発・本番")
    f.cells(y5 + 31, 42, [("AWS", ["本番（東京を想定）"], dict(icon="AWS")), ("Vercel", ["PoC 段階"], dict(icon="Vercel")), ("GitHub", ["版の管理・公開"], dict(icon="GitHub")),
                        ("Docker", ["開発環境"], dict(icon="Docker")), ("Ubuntu", ["開発。本番は仮"], dict(icon="Ubuntu"))], 6, P, Q)
    f.cells(y5 + 79, 59, [("Claude Code", ["AI 駆動開発の", "作業場"], dict(icon="Claude")), ("PostgreSQL", ["本体の DB", "（想定）"], dict(icon="PostgreSQL")),
                        ("Python", ["販売・", "新規(仮)"], dict(icon="Python")), ("Java", ["生産", "（仮）"], dict(icon="Java")), ("TypeScript", ["画面"], dict(icon="TypeScript"))], 6, P, Q)
    y6 = s5.b + 10
    s6 = f.stage(6, C, y6, CW, YE - y6, "請負・受託", "SES を含む")
    h6 = 78
    j1 = f.cells(y6 + 32, h6, [("ERP\nカスタマイズ", ["→ アドオン環境", "（案）"], dict(glyph="gear")),
                             ("現行レガシーの\nAX 移行", ["→ 初期移行費用", "（収益源）"], dict(glyph="data")),
                             ("他新規開発", ["→ 受託追加開発", "（収益源）"], dict(glyph="app"))], 8, P, Q)
    j2 = f.cells(y6 + 39 + h6, s6.b - 8 - (y6 + 39 + h6), [("SES", ["→ 業務の知識"], dict(glyph="user")),
                                  ("AI 受託開発", ["→ ERP に加わる", "（解釈）"], dict(glyph="app_box"))], 8, P, Q)
    for b, d in [(us[2], AI), (j2[1], AI), (ax[4], BARS), (a4, BARS)]:
        f.inner(b, d)

    # ── 段の間の線 ──
    f.link((A + 24, s2.y), (A + 24, s1.b), label="すべてのユーザー企業における", at=(A + 36, s1.b + 19), anchor="start")
    f.text(A + 36, s1.b + 35, "様々な成長を GrowthNow と", SUB)
    f.text(A + 36, s1.b + 51, "AX 化でフルサポート", SUB)
    ab = (s2.r + s3.x) / 2
    ysup = s2.y + 250

    def gaplabel(cx, y, lines):
        """列の間の線の言葉。細いすき間に入るように、行を分けて置く。"""
        for i, t in enumerate(lines):
            f.text(cx, y + i * 16, t, SUB, 400, T, "middle")
    f.link((s3.x, ysup), (s2.r, ysup))
    gaplabel(ab, ysup - 56, ["製品の上で", "AI が", "業務を", "回す"])
    yin = s2.y + 60
    gaplabel(ab, yin + 17, ["アドオンも", "外部も", "入口を通る"])
    f.link((s2.r, yin), (ab, yin), (ab, ye - 14), (en[2].cx, ye - 14), en[2].top)
    f.link((s4.x, 300), (s3.r, 300))
    gaplabel((s4.x + s3.r) / 2, 277, ["作って", "反映する"])
    kx = s4.r + 12
    f.link((s6.r, s6.y + 60), (kx, s6.y + 60), (kx, s4.b + 19), (kn.x + 60, s4.b + 19), (kn.x + 60, kn.b),
           label="請負・受託・SES の業務の知識（使える範囲は未決 N31）", at=(kn.x + 74, s4.b + 14), anchor="start")
    yl = YE - 14
    f.link((s6.x, yl), (A + 120, yl), (A + 120, s2.b), dash=True, label="将来の移行（中身は未決）", at=(B - 10, yl - 5), anchor="end")
    f.link((B + 320, yl), (B + 320, s3.b), dash=True, join=True)
    f.numbers(D, DW, Y0, YE)
    f.top()
    return f.svg()


# ── 縦に並べる版 ──
def overview_tate() -> str:
    """6 つの段を、番号の順に上から下へ積む。段の名前は左の列、事業の数字は右の列。"""
    HH = 1000
    f = Overview("OT", HH, "GrowthNow の全体。上から下へ 6 段。1 ユーザー企業、2 AX 化、3 GrowthNow 本体（入口・業務アプリ・サービス HUB・データ HUB・分析・横断）、"
                           "4 作り方（データモデルと AI 駆動開発の輪）、5 環境、6 請負・受託。右の列は事業の数字。本体が AX 化を支え、ユーザー企業へ届く。" + FLOW)
    Y0, YE, S, X, R, D, DW = 38, HH - 2, 1656, 146, 1649, 1687, 178      # S は段の右の端、X と R は箱を置く左右の端
    AX = 170                                                             # 段の間の線の横の位置

    # 1 ユーザー企業
    s1 = f.stage(1, 1, Y0, S - 1, 54, "ユーザー企業", "誰に・テナント", side=True)
    who, co = ["社員・現場　管理部門"], dict(glyph="office")
    us = f.cells(Y0 + 6, 42, [("A 社", who, co), ("B 社", who, co), ("AI", ["企業の中の AI も利用者"], dict(glyph="app_box")),
                              ("C 社", who, co), ("D 社", who, co), ("E 社", who, co)], 10, X, R)
    # 2 AX 化
    s2 = f.stage(2, 1, s1.b + 21, S - 1, 102, "AX 化", "業務を変える", side=True)
    ax = f.cells(s2.y + 20, 76, [("AX コンサルティング", ["業務と AI 活用の支援", "→ AX コンサルフィー（収益源）"], dict(glyph="user")),
                                 ("ユーザー固有アドオン環境", ["顧客改修機構（Lambda）", "顧客の項目（ext スキーマ）", "ノーコード設定。本体の外に置く"], dict(icon="AWS Lambda", tag="未決 Q-01")),
                                 ("公開 API・Webhook", ["サードパーティが作る入口", "外部向けの入口は未整理"], dict(glyph="net")),
                                 ("★ AI エージェント・AI フリー開発", ["Claude Code で実施", "製品の AI も Claude（D-11）"], dict(icon="Claude", main=True)),
                                 ("★ BI ツール不要・コンサル不要", ["実体は本体の組み込み BI", "水準は未決（Q-06）"], dict(glyph="app_box", main=True)),
                                 ("★ キントーン化", ["顧客がアプリを改修できる", "仕組み（D-02）。方式は未決"], dict(glyph="screen", main=True))], 6, X, R)
    # 3 本体
    y3 = s2.b + 21
    ya = y3 + 20 + 59 + 23                                               # 業務アプリの枠の上
    yc = ya + 111 + 23                                                   # 2 つの HUB と分析の上
    hc = 144
    s3 = f.stage(3, 1, y3, S - 1, yc + hc + 8 - y3, "GrowthNow", "本体", side=True)
    f.front.append(product_icon("AWS", 28, y3 + 62, 22))
    for i, t in enumerate(["目指す構成:", "全業務アプリと", "全データを", "保有する（★）。", "本番は AWS。", "詳細は図 A-01"]):
        f.text(28, y3 + 102 + i * 18, t, SUB, 700)
    # 入口と横断を同じ行に置く
    en = f.cells(y3 + 20, 59, [("画面", ["TypeScript（枠組みは未決）", "S3 + CloudFront で配る"], dict(icon=("TypeScript", "Amazon S3", "Amazon CloudFront"), cols=2)),
                               ("企業 SSO", ["Amazon Cognito・SAML / OIDC", "自社の ID で入る"], dict(icon=("Amazon Cognito", "OpenID Connect"))),
                               ("API ゲートウェイ", ["ただ 1 つの入口（自作・仮）", "認証・テナント確定・監査・課金計測"], dict(glyph="key", tag="未決 Q-03"))], 30, X, X + 790)
    f.cells(y3 + 20, 59, [("横断 A 認証・テナント", ["利用者 → 入口 → DB（RLS 案）", "の 3 点で確かめる"], dict(icon="Amazon Cognito")),
                          ("横断 B 監査・記録・法令", ["操作と訂正の記録・インボイス", "電帳法（S3 Object Lock・仮）"], dict(icon="Amazon S3")),
                          ("横断 C 運用", ["ジョブ・監視（CloudWatch）", "課金計測・リリース（Actions）"], dict(icon=("Amazon CloudWatch", "GitHub Actions")))], 8, X + 814, R)
    # 業務アプリ
    ap = f.target(X, ya, R - X, 111, BG3)
    x, yb = X + 8, ya + 45
    G = {}
    for key, w, name, g in [("erp", 466, "ERP（請負の分で増える。解釈）", "app"), ("acc", 346, "会計", "paper"),
                            ("hcm", 388, "HCM・GW: 単体はほぼ完成", "user"), ("att", 235, "勤怠・経費・明細", "clock")]:
        G[key] = (x, x + w)
        f.group(x, w, ya + 7, name, g)
        x += w + 16
    f.cells(yb, 59, [("販売管理", ["ベータ版", "Python（仮）"], dict(icon="Python", tag="未決 Q-38")), ("生産管理", ["PoC", "Java（仮）"], dict(icon="Java", tag="未決 Q-38")),
                     ("店舗管理", ["未確認"], dict(glyph="store", tag="未決 Q-31")), ("購買", ["対象か未決"], dict(glyph="goods", tag="未決 Q-31"))], 8, *G["erp"])
    ac = f.box(G["acc"][0], yb, 346, 59, "会計", ["仕訳の確定・書けるのは仕訳ゲートウェイだけ", "（状況は未確認）"], tag="未決 Q-39")
    f.cells(yb, 59, [("人事・労務", (), {}), ("評価制度", (), {}), ("給与計算", (), {}), ("タレント", ["マネジメント"], {})], 8, *G["hcm"])
    f.cells(yb, 59, [("勤怠管理", (), dict(tag="未決 Q-39")), ("経費管理", (), {}), ("明細発行", (), {})], 8, *G["att"])
    # サービス HUB
    sh = f.target(X, yc, 603, hc, BG3)
    f.text(X + 10, yc + 19, "サービス HUB: アプリどうしは直接つながず、ここを通す", N, 700)
    f.tag(X + 501, yc, "未決 N21")
    sv = f.cells(yc + 34, hc - 42, [("同期 API", ["在庫の照会・採番", "REST + JSON"], dict(glyph="net")),
                                    ("共通\nトランザクション", ["在庫・引当・ロット", "（案）"], dict(glyph="data")),
                                    ("イベント", ["Outbox から送る", "EventBridge・SQS", "（仮。未決 Q-34）"], dict(icon=("Amazon EventBridge", "Amazon SQS"))),
                                    ("仕訳\nゲートウェイ", ["仕訳はここ", "1 経路"], dict(glyph="gear"))], 6, X + 6, sh.r - 6)
    # データ HUB
    dh = f.target(sh.r + 78, yc, 381, hc, BG3)
    f.text(dh.x + 10, yc + 19, "データ HUB: 唯一の正式データ", N, 700)
    f.tag(dh.r - 6, yc, "未決 N27")
    md = f.box(dh.x + 8, yc + 44, 127, 95, "ハブサービス\n（MDM）", ["ゴールデン 23", "共通コード", "マスタを配る"], glyph="gear", tag="未決 N26")
    au = f.box(md.r + 22, yc + 27, dh.r - 8 - md.r - 22, hc - 33, "Amazon Aurora\nPostgreSQL",
               ["共通マスタ・確定した取引", "伝票の連結・1 クラスタと仮置き", "RLS で会社を分ける（案）"], shape="db", icon=("Amazon Aurora", "PostgreSQL"), tone="sys")
    f.link(md.right, (au.x, md.cy))
    # 分析
    fx = dh.r + 15
    f.band(fx, yc, R - fx, hc, BG3, M, dash=True)
    f.text(fx + 10, yc + 19, "分析・活用（将来）", N, 700)
    FU = dict(future=True)
    fm = fx + 6 + 197
    a1, a3 = [f.box(fx + 6, y, 197, 44, n, s, future=True, **k) for y, n, s, k in
              [(yc + 30, "S3 データレイク", ["Iceberg（仮）"], dict(icon="Amazon S3")), (yc + 92, "Glue Data Catalog", ["意味の目録"], dict(icon="AWS Glue", tag="未決 N7"))]]
    a2, a4 = [f.box(fm + 10, y, R - 6 - fm - 10, 44, n, s, **k, **FU) for y, n, s, k in
              [(yc + 30, "Redshift Serverless", ["DWH の候補"], dict(icon="Amazon Redshift", tag="未決 Q-32")), (yc + 92, "組み込み BI", ["★ BI 不要の実体"], dict(glyph="app_box"))]]
    f.link(a1.right, a2.left); f.link(a2.bottom, a4.top); f.link(a3.right, a4.left)
    f.link((dh.r, yc + 83), (fx, yc + 83), dash=True)
    # 本体の線
    f.link(en[0].right, en[1].left); f.link(en[1].right, en[2].left)
    f.link(en[2].bottom, (en[2].cx, ap.y), label="認証した要求だけを通す", at=(en[2].cx - 8, ya - 9), anchor="end")
    f.link((X + 60, ap.b), (X + 60, sh.y), both=True, label="すぐに照会・更新", at=(X + 70, yc - 9), anchor="start")
    f.link(sv[3].top, (sv[3].cx, ac.b), label="仕訳を会計へ", at=(sv[3].cx + 9, yc - 9), anchor="start")
    f.link((sh.r, dh.cy), dh.left, label="確定した結果", at=((sh.r + dh.x) / 2, dh.cy - 9))
    f.link((dh.x + 60, ap.b), (dh.x + 60, dh.y), dash=True, label="取引を同期", at=(dh.x + 70, yc - 9), anchor="start")

    # 4 作り方。左にデータモデル、右に AI 駆動開発の輪
    y4 = s3.b + 20
    s4 = f.stage(4, 1, y4, S - 1, 216, "作り方", "何で作るか", side=True)
    P, Q = X, 740
    f.text(P, y4 + 21, "データモデル（仮。範囲は未決 Q-40）:", N, 700)
    f.text(Q, y4 + 21, "縦 5 段 × 横 4 列で、マスタと取引の型をそろえる", SUB, 700, T, "end")
    f.model(P, Q, y4 + 42, 28, 24)
    f.text(P, y4 + 205, "● ゴールデンマスタ（23 件）　◆ 共通トランザクション（4 件）　無印は共通コードか個別。全 63 件の抜粋", SUB, 400, M)
    P = 768
    t = "AI 駆動開発の輪（目指す構成）:"
    f.text(P, y4 + 21, t, N, 700)
    f.text(P + f.bold(t, N) + 12, y4 + 21, "人が決め、Claude Code が作り、GitHub で確かめて AWS に反映する", SUB, 700)
    f.text(P, y4 + 38, "行き来する物: Issue・knowledge/ の YAML・台帳の差分・ER 図・DDL 案・構成案と ADR・検査の記録・Pages の文書", SUB, 400, M)
    bh, yA = 59, y4 + 66
    yB = yA + bh + 27
    man = f.box(P, yA, 120, yB + bh - yA, "人", ["依頼と承認", "PM・業務の担当", "スチュワード", "アーキ担当"])
    f.front.append(DG.glyph("user", man.cx - 11, yA + 5, 22, T))
    cc = f.box(man.r + 48, yA, 205, bh, "Claude Code", ["知識を読み、データモデル・", "構成の案を作る"], icon="Claude")
    gh = f.box(cc.r + 48, yA, 190, bh, "GitHub", ["Issue・PR", "版と承認の記録"], icon="GitHub")
    ga = f.box(gh.r + 48, yA, R - gh.r - 48, bh, "GitHub Actions", ["検査 V1〜V8", "別の AI の講評"], icon="GitHub Actions")
    aw = f.box(ga.x, yB, ga.w, bh, "AWS へ反映", ["ECS の 1 回実行で", "Aurora に DDL を反映"], icon=("AWS", "Amazon ECS", "Amazon Aurora"), future=True)
    kn = f.box(cc.x, yB, gh.r - cc.x, bh, "知識と記録", ["knowledge/ とタグ（GitHub）・task-log・Memory", "将来は AWS Glue Data Catalog にも同期する"],
               icon=("GitHub", "AWS Glue"), tag="未決 N7")
    f.ring(cc, aw)
    gap = lambda a, b, y: dict(at=((a.r + b.x) / 2, y - 13))
    f.link((man.r, cc.cy), cc.left, label="依頼", **gap(man, cc, cc.cy))
    f.link((man.r, kn.cy), kn.left, label="直す", **gap(man, kn, kn.cy))
    f.link(man.top, (man.cx, yA - 21), (gh.cx, yA - 21), gh.top, label="承認（main に入れるのは人）", at=(cc.cx, yA - 7))
    f.link(cc.right, gh.left, label="PR", **gap(cc, gh, cc.cy))
    f.link(gh.right, ga.left, label="起動", **gap(gh, ga, cc.cy))
    ym = (cc.b + kn.y) / 2 + 3
    f.link(ga.bottom, aw.top, label="合格と承認の後", at=(ga.cx - 14, ym), anchor="end")
    f.link(aw.left, kn.right, label="記録", **gap(kn, aw, kn.cy))
    f.text((kn.r + aw.x) / 2, kn.cy - 28, "反映の", SUB, 400, T, "middle")
    f.link((gh.x + 30, gh.b), (gh.x + 30, kn.y), label="承認した差分", at=(gh.x + 38, ym), anchor="start")
    f.link((cc.cx, kn.y), cc.bottom, label="知識が戻る", at=(cc.cx - 14, ym), anchor="end")

    # 5 環境・6 請負・受託
    s5 = f.stage(5, 1, s4.b + 22, S - 1, 54, "環境", "開発・本番", side=True)
    f.cells(s5.y + 6, 42, [("AWS", ["本番（東京を想定）"], dict(icon="AWS")), ("Vercel", ["PoC 段階"], dict(icon="Vercel")), ("GitHub", ["版の管理・公開"], dict(icon="GitHub")),
                           ("Docker", ["開発環境"], dict(icon="Docker")), ("Ubuntu", ["開発。本番は仮"], dict(icon="Ubuntu")), ("Claude Code", ["AI 駆動開発の作業場"], dict(icon="Claude")),
                           ("PostgreSQL", ["本体の DB（想定）"], dict(icon="PostgreSQL")), ("Python", ["販売・新規(仮)"], dict(icon="Python")), ("Java", ["生産（仮）"], dict(icon="Java")),
                           ("TypeScript", ["画面"], dict(icon="TypeScript"))], 7, X, R)
    s6 = f.stage(6, 1, s5.b + 8, S - 1, 54, "請負・受託", "SES を含む", side=True)
    jb = f.cells(s6.y + 6, 42, [("ERP カスタマイズ", ["→ アドオン環境（案）"], dict(glyph="gear")), ("現行レガシーの AX 移行", ["→ 初期移行費用（収益源）"], dict(glyph="data")),
                                ("他新規開発", ["→ 受託追加開発（収益源）"], dict(glyph="app")), ("SES", ["→ 業務の知識"], dict(glyph="user")),
                                ("AI 受託開発", ["→ ERP に加わる（解釈）"], dict(glyph="app_box"))], 10, X, R)
    for b, d in [(us[2], AI), (jb[4], AI), (ax[4], BARS), (a4, BARS)]:
        f.inner(b, d)

    # 段の間の線
    f.link((AX, s2.y), (AX, s1.b), label="すべてのユーザー企業における様々な成長を GrowthNow と AX 化でフルサポート", at=(AX + 10, s2.y - 8), anchor="start")
    f.link((AX, s3.y), (AX, s2.b), label="製品の上で AI が業務を回す", at=(AX + 10, s3.y - 8), anchor="start")
    f.link((en[2].cx, s2.b), en[2].top, label="アドオンも外部も入口を通る", at=(en[2].cx - 8, s3.y - 8), anchor="end")
    f.link((AX, s4.y), (AX, s3.b), label="作って反映する", at=(AX + 10, s4.y - 7), anchor="start")
    k1, k2 = S + 10, S + 21
    f.link((s6.r, s6.y + 16), (k1, s6.y + 16), (k1, s4.b + 17), (kn.x + 60, s4.b + 17), (kn.x + 60, kn.b),
           label="請負・受託・SES の業務の知識（使える範囲は未決 N31）", at=(kn.x + 74, s4.b + 12), anchor="start")
    f.link((s6.r, s6.y + 36), (k2, s6.y + 36), (k2, ap.cy), (s3.r, ap.cy), dash=True, label="将来の移行（中身は未決）", at=(S - 6, s4.y - 7), anchor="end")
    f.link((k2, ap.cy), (k2, s2.cy), (s2.r, s2.cy), dash=True, join=True)
    f.numbers(D, DW, Y0, YE, air=4)
    f.top()
    return f.svg()
