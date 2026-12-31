"""共通の部品（erp_parts.py）で描く図。1 つの関数が 1 枚。"""
from erp_parts import AC, BG2, BG3, BG4, DG, M, NAME, SUB, T, W, WARN, Fig, product_icon, tw


# ── 生産管理の業務フロー（26 工程を 1 枚で）──
def seisan_flow_all() -> str:
    f = Fig("SF", 712, "生産管理の業務フロー。9 つの立場の横の帯に、計画から月の締めまでの 26 工程を左から右へ並べた図。"
                       "完成品検査に合格すれば製品入庫へ、不合格なら製造指図の追加へ戻る。進捗が遅れたら現場への指示を見直す。")
    X0, STEP, BW, BH, TOP = 122, 77.5, 62, 46, 52
    lanes = [("顧客", 1), ("営業", 0), ("生産管理", 0), ("購買", 0), ("仕入先・\n外注先", 1),
             ("倉庫", 0), ("品質管理", 0), ("製造", 0), ("経理", 0)]
    LH = [62] * 8 + [108]
    ys = [TOP + sum(LH[:i]) for i in range(9)]
    for i, (a, ext) in enumerate(lanes):
        f.lane(ys[i], LH[i], a, ext=bool(ext), alt=i % 2 == 1)
    x = lambda c: X0 + (c - 1) * STEP
    # 上の区分（いつ）
    for i, (c1, c2, a, b) in enumerate([(1, 1, "計画", "月初"), (2, 3, "受注", "随時"), (4, 5, "手配", "毎週"),
                                        (6, 8, "製造", "毎日"), (9, 10, "出荷", "納期の日"), (11, 12, "締め", "月末〜月初")]):
        f.chevron(x(c1) - 10, x(c2) + BW + 9, 4, 42, a, b, alt=i % 2 == 1)
    f.text(6, 30, "いつ・誰が", SUB, 700, M)

    def n(no, col, lane, name):
        cy = ys[lane] + (LH[lane] / 2 if lane < 8 else 64)
        return f.box(x(col), cy - BH / 2, BW, BH, name, num=no)
    b1, b2 = n(1, 1, 1, "販売\n見込み"), n(2, 1, 2, "生産計画")
    b3, b4, b5 = n(3, 2, 0, "注文・\n内示"), n(4, 2, 1, "受注登録"), n(5, 2, 2, "納期見積")
    b6, b7 = n(6, 3, 1, "納期回答"), n(7, 4, 2, "所要量\n計算")
    b8, b9, b10 = n(8, 5, 2, "製造指図\n確定"), n(9, 5, 3, "購買・\n外注注文"), n(10, 5, 4, "納入")
    b11, b12 = n(11, 5, 5, "受入"), n(12, 5, 6, "受入検査")
    b13, b14, b15 = n(13, 6, 2, "現場への\n指示"), n(14, 6, 5, "材料出庫"), n(15, 6, 7, "製造・\n実績記録")
    b16, b17 = n(16, 7, 2, "進捗確認"), n(17, 7, 6, "完成品\n検査")
    b18 = n(18, 8, 5, "製品入庫")
    dm = f.diamond(x(8) + BW / 2, b17.cy, BW, 48, "合格か")
    b19, b20 = n(19, 9, 1, "出荷指示"), n(20, 10, 5, "出荷")
    b21, b22 = n(21, 10, 0, "検収"), n(22, 10, 8, "売上計上\nと請求")
    b23, b24 = n(23, 11, 5, "棚卸"), n(24, 11, 8, "支払")
    b25, b26 = n(25, 12, 8, "原価計算\nと月締め"), n(26, 12, 2, "振り返り")

    def g(a, b, dx=8):      # 列の間を通って、次の箱の左へ入る
        gx = b.x - dx
        return a.right, (gx, a.cy), (gx, b.cy), b.left
    s1, s3 = f.start(105, b1.cy), f.start(x(1) + 40, b3.cy)
    f.link(s1.right, b1.left); f.link(s3.right, b3.left)
    f.link(b1.bottom, b2.top); f.link(b3.bottom, b4.top); f.link(b4.bottom, b5.top)
    f.link(*g(b5, b6)); f.link(*g(b6, b7))
    yb = ys[3] - 4
    f.link(b2.bottom, (b2.cx, yb), (b7.cx, yb), b7.bottom)
    f.link(b7.right, b8.left); f.link(*g(b7, b9), join=True)
    f.link(b9.bottom, b10.top); f.link(b10.bottom, b11.top); f.link(b11.bottom, b12.top)
    f.link(b8.right, b13.left); f.link(*g(b12, b13), join=True)
    f.link(b13.bottom, b14.top); f.link(b14.bottom, b15.top)
    f.link(*g(b15, b17)); f.link(*g(b15, b16), join=True)
    yt = ys[2] - 9
    f.link(b16.top, (b16.cx, yt), (b13.cx + 8, yt), (b13.cx + 8, b13.y), label="遅れたら見直す",
           at=((b13.cx + b16.cx) / 2 + 4, yt - 6))
    f.link(b17.right, dm.left)
    f.link(dm.top, b18.bottom, label="はい", at=(dm.cx + 6, dm.y - 2), anchor="start")
    j8 = f.jump(dm.cx, b15.cy - 6, "8")
    f.link(dm.bottom, j8.top, label="いいえ（数が不足）", at=(dm.cx + 6, dm.b + 9), anchor="start")
    f.text(dm.cx, j8.b + 14, "追加の指図", SUB, 400, M, "middle")
    f.link(*g(b18, b19)); f.link(*g(b19, b20))
    f.link(b20.top, b21.bottom); f.link(b20.bottom, b22.top)
    f.link(*g(b23, b25))
    j11 = f.jump(b24.cx, ys[8] + 13, "11")
    f.link(j11.bottom, b24.top)
    f.link(b25.top, b26.bottom)
    yl = b25.b + 9
    f.link(b15.bottom, (b15.cx, yl), (b25.cx, yl), b25.bottom, label="作業の実績・材料の消費", at=((b15.cx + b22.x) / 2, yl - 6))
    f.text(x(11) - 6, b15.cy - 4, "作りかけは", SUB, 400, M); f.text(x(11) - 6, b15.cy + 13, "製造が数える", SUB, 400, M)
    e = f.end(b26.r + 18, b26.cy)
    f.link(b26.right, e.left)
    f.legend(692, {"badge": "§2.4 の表の番号", "ext": "社外", "start": "始まり", "end": "終わり（翌月の計画へ）", "diamond": "分かれ道",
                   "jump": "その番号の工程へ飛ぶ・その番号の工程から来る"})
    return f.svg()


# ── 周期で見る 26 工程 ──
def seisan_cycles_v2() -> str:
    f = Fig("SC", 330, "26 工程を、月次・週次・日次・随時の 4 つの周期に分けた図。横は 1 か月の時間。")
    X0, CW = 150, (W - 150 - 10) / 4
    for i in range(4):
        f.band(X0 + i * CW + 2, 4, CW - 4, 28, BG2, "var(--border2)")
        f.text(X0 + (i + .5) * CW, 23, ["第 1 週（月初）", "第 2 週", "第 3 週", "第 4 週（月末）"][i], NAME, 700, T, "middle")
    rows = [("月次", "日程が決まっている"), ("週次", "変化をまとめて反映"), ("日次", "現場が毎日回す"), ("随時", "注文と納期しだい")]
    for i, (a, b) in enumerate(rows):
        y = 40 + i * 72
        f.band(0, y, W, 68, BG4 if i % 2 == 0 else BG2)
        f.text(10, y + 31, a, NAME, 700); f.text(10, y + 49, b, SUB, 400, M)
    f.box(X0 + 6, 45, CW - 12, 58, "計画", "1 販売見込み・2 生産計画")
    f.box(X0 + 3 * CW + 6, 45, CW - 12, 58, "締め", ["23 棚卸・24 支払・25 月締め", "26 振り返り（締めの後）"], size=13)
    for i in range(4):
        f.box(X0 + i * CW + 6, 117, CW - 12, 58, "手配", ["2 計画の見直し・7 所要量計算", "8 製造指図確定・9 注文"], size=13)
    f.box(X0 + 6, 192, 4 * CW - 12, 52, "製造（毎日くり返す）",
          "13 現場への指示 → 14 材料出庫 → 15 製造・実績記録 → 16 進捗確認 → 17 完成品検査 → 18 製品入庫")
    ws = [312, 252, 312]
    for i, (a, b) in enumerate([("注文が来たとき", "3 注文 → 4 受注登録 → 5 納期見積 → 6 納期回答"),
                                ("納入されたとき", "10 納入 → 11 受入 → 12 受入検査"),
                                ("出荷するとき", "19 出荷指示 → 20 出荷 → 21 検収 → 22 請求")]):
        f.box(X0 + 6 + sum(ws[:i]) + i * 12, 264, ws[i], 52, a, b)
    return f.svg()


# ── システムアーキテクチャ全体図（図 A-01）──
def architecture_v2() -> str:
    f = Fig("AR", 790, "GrowthNow 本体の構成。利用者は画面と企業 SSO と API ゲートウェイを通って業務アプリを使う。アプリどうしは直接つながず、"
                        "すぐに要る処理はサービス HUB、確定した取引とマスタはデータ HUB を通す。右の列は、全部に効く横断の 3 帯と、将来の分析。本体は AWS の上に置く。"
                        "右の端の列は本図の外（ユーザー企業、AX 化、データモデル、AI 駆動開発、開発・インフラ環境、請負・受託）。", width=1680)
    CX, R = 150, 1058                         # 主な列の、箱の左の端と右の端
    SX, SR = 1084, 1390                       # 右の列（横断・分析）
    OX = 1420                                 # 本図の外の列

    def layer(y, h, key, name, whole=False):
        # whole: 線の相手が段の中の全部。枠を引いて、線をその辺に付ける
        (f.target if whole else f.band)(8, y, 1068, h, BG4)
        f.text(16, y + 20, key, SUB, 400, M)
        for i, s in enumerate(name.split("\n")):
            f.text(16, y + 40 + i * 18, s, NAME, 700)

    def side(y, h, key, name, whole=False):
        """右の列の段。見出しは上に置き、箱は下へ積む。"""
        (f.target if whole else f.band)(SX, y, SR - SX, h, BG4)
        f.text(SX + 10, y + 19, key, SUB, 400, M)
        x = SX + 10
        for s in name.split("\n"):
            f.text(x, y + 38, s, NAME, 700)
            x += tw(s, NAME) + 8

    def stack(y, h, pitch, items, **kw):
        return [f.box(SX + 8, y + i * pitch, SR - SX - 16, h, n, s, **{**kw, **k}) for i, (n, s, k) in enumerate(items)]

    def cells(y, h, items, gap=12, **kw):
        n = len(items); w = (R - CX - gap * (n - 1)) / n
        return [f.box(CX + i * (w + gap), y, w, h, it[0], it[1], **{**kw, **it[2]}) for i, it in enumerate(items)]
    # 利用者（枠の外）
    f.text(16, 20, "L1 利用者接点", SUB, 400, M); f.text(16, 40, "利用者", NAME, 700)
    us = cells(4, 48, [("社員・店舗スタッフ", "自社（作る側）の人。画面から使う", dict(glyph="user")), ("顧客企業の利用者", "契約した会社の ID で入る", dict(glyph="user")),
                       ("外部システム・取引先", "API で受け渡す", dict(shape="external", tone="ext"))], gap=30)
    f.frame(0, 78, SR + 10, 654, "GrowthNow 本体", icon="aws_cloud", sub=[(302, "全業務アプリと全データを持つ"), (616, "本番は AWS（D-12）・テナント方式")])
    layer(110, 78, "L1・入口バー", "入口")
    en = cells(118, 62, [("画面", "TypeScript（枠組みは未決）", dict(shape="screen", icon="TypeScript")),
                         ("企業 SSO", ["Amazon Cognito", "SAML / OIDC"], dict(shape="auth", icon=("Amazon Cognito", "OpenID Connect"))),
                         ("API ゲートウェイ", ["ただ 1 つの入口。認証・テナント", "確定・監査・課金計測（自作・仮）"], dict(shape="api", tag="未決 Q-03"))], gap=30, tone="sys")
    layer(218, 134, "L3 業務アプリ", "業務アプリ\n（取引の正本）", whole=True)
    ab = cells(262, 80, [("販売管理", ["Python"], dict(icon="Python")), ("生産管理", ["Java と仮置き"], dict(tag="未決 Q-38", icon="Java")),
                         ("店舗管理・購買", ["有無と中身は", "未確認"], dict(tag="未決 Q-31")), ("会計", ["仕訳を受ける側", "未確認"], dict(tag="未決 Q-39")),
                         ("人事・労務・評価\n給与・タレント", [], {}), ("勤怠・経費・明細", ["勤怠・経費は", "既存（D-27）"], dict(tag="未決 Q-39"))], shape="app", tone="sys")
    for i, j, g in [(0, 2, "ERP"), (3, 3, "会計"), (4, 4, "HCM"), (5, 5, "勤怠・経費・明細")]:
        f.text(ab[i].x + 2, 238, g, SUB, 700, M)
        f.back.append(f'<line x1="{ab[i].x:g}" y1="244" x2="{ab[j].r:g}" y2="244" stroke="{M}" stroke-width="1.6"/>')
    layer(412, 104, "L4 サービス HUB", "すぐに要る\n共通の処理")
    f.text(16, 494, "1 つで始める", SUB, 400, M); f.text(16, 510, "（D-22）", SUB, 400, M)
    sv = cells(424, 80, [("同期 API", ["REST + JSON・OpenAPI", "認証は Cognito の JWT"], dict(shape="api", icon="Amazon Cognito")),
                         ("共通トランザクション", ["採番・二重の防止・", "引当・与信の残り"], dict(shape="app")),
                         ("イベント", ["Outbox から送る", "EventBridge・SQS（仮）"], dict(shape="queue", icon=("Amazon EventBridge", "Amazon SQS"))),
                         ("仕訳ゲートウェイ", ["業務の結果を仕訳にする", "会計への道は 1 本だけ"], dict(shape="app"))], gap=26, tone="sys")
    layer(574, 150, "L5 データ基盤", "データ HUB\n（唯一の\n正式データ）")
    md = f.box(CX, 622, 136, 76, "ハブサービス\n（MDM）", "マスタを配る", shape="app", tone="sys", tag="未決 N26")
    # Aurora の円柱。中に置くデータを 3 つの箱で示す
    X, YY, DW, DH = 322, 580, 566, 138
    f.use("shape:db")
    f.edge(X, YY, DW, DH, "db")
    f.back.append(DG.shape_svg("db", X, YY, DW, DH, stroke=AC, fill=DG.SYSF, sw=2))
    for k, nm in enumerate(("Amazon Aurora", "PostgreSQL")):
        f.back.append(DG.icon_svg(next(i for i in DG.icons()["icons"] if i["name"] == nm), X + 12 + k * 26, YY + 17, 22))
    f.text(X + 70, YY + 33, "Amazon Aurora PostgreSQL", NAME, 700)
    f.text(X + 298, YY + 33, "1 クラスタと仮置き（Q-02）", SUB, 400, M)
    iw = (DW - 4 * 12) / 3
    da = [f.box(X + 12 + i * (iw + 12), YY + 46, iw, 78, n, s, tag=t) for i, (n, s, t) in enumerate([
        ("共通マスタ", "正本はここ（案）", None), ("「両方」で持つ記録", ["正本はここ", "在庫・引当（案）", "与信の残り（未決 N22）"], None),
        ("確定した取引", ["正本はアプリ。結果を", "ここに集める"], None)])]
    f.tag(X + DW - 12, YY + 28, "未決 N27")
    s3 = f.box(906, 632, R - 906, 76, "Amazon S3", ["原本（画像・", "動画・帳票）"], shape="storage", tone="sys", icon="Amazon S3")
    side(110, 224, "横断 3 帯", "全部に効く")
    stack(158, 50, 57, [("A 認証・認可・テナント", "Aurora の行の権限（RLS）", dict(shape="auth", tag="未決 Q-03", icon="Amazon Aurora")),
                        ("B 監査・記録・法令", "操作記録・電帳法・S3 Object Lock", dict(shape="app", icon="Amazon S3")),
                        ("C 運用", "締めと夜間のジョブ・監視・リリース", dict(shape="monitor"))], align="start")
    side(344, 380, "L6 分析・活用", "分析\n（将来）", whole=True)
    stack(395, 58, 66, [("データレイク", "S3・Iceberg", dict(shape="storage", icon="Amazon S3")),
                        ("DWH", "Redshift Serverless が候補", dict(shape="db", tag="未決 Q-32", icon="Amazon Redshift")),
                        ("意味の目録", ["Glue Data Catalog", "原本は GitHub"], dict(shape="app", icon=("AWS Glue", "GitHub"), tag="未決 N7")),
                        ("組み込み BI", "「BI 不要」の実体", dict(shape="screen")), ("非構造データ処理", "OCR・文字起こし", dict(shape="batch"))], future=True)
    # 本図の外（全体イメージ詳細の、本体ではない段）
    f.text(OX, 98, "本図の外", NAME, 700)
    f.text(OX + 72, 98, "図 A-20 の", SUB, 400, M)
    f.text(OX + 136, 98, "ほかの段", SUB, 400, M)
    for i, (n, s, kw) in enumerate([
            ("ユーザー企業", ["A〜E 社・AI・市場"], {}),
            ("AX 化", ["アドオン環境を含む", "AI は Claude Code"], dict(icon="Claude", tag="未決 Q-01")),
            ("データモデル", ["マスタと取引"], {}),
            ("AI 駆動開発", ["Claude Code →", "GitHub → AWS"], dict(icon=("Claude", "GitHub", "AWS"))),
            ("開発・\nインフラ環境", ["本番は AWS・PoC", "は Vercel（D-12）"], dict(icon=("AWS", "Vercel"))),
            ("請負・受託", ["将来は本体・", "AX 化へ"], {})]):
        f.box(OX, 110 + i * 104, f.W - OX, 94, n, s, **kw)
    # 線
    for u, e in zip(us, en):
        f.link(u.bottom, e.top)
    f.link(en[0].right, en[1].left); f.link(en[1].right, en[2].left)
    f.link(en[2].bottom, (en[2].cx, 218), label="認証した要求だけを通す", at=(en[2].cx + 8, 208), anchor="start")
    B3 = 352                                    # 業務アプリの段の下の端
    f.link((sv[0].cx, B3), sv[0].top, both=True, label="すぐに照会・更新", at=(sv[0].cx + 8, 386), anchor="start")
    f.link((sv[1].cx, B3), sv[1].top, both=True, label="引当・残の更新", at=(sv[1].cx + 8, 386), anchor="start")
    ev = sv[2].x + 34
    f.link((ev, sv[2].y), (ev, B3), label="変更の知らせ", at=(ev + 8, 386), anchor="start")
    f.link(sv[3].top, (sv[3].cx, 370), (ab[3].r - 24, 370), (ab[3].r - 24, ab[3].b), label="仕訳を会計へ", at=(sv[3].cx + 8, 386), anchor="start")
    for i in range(3):
        f.link(sv[i].right, sv[i + 1].left)
    f.link(sv[1].bottom, (sv[1].cx, 544), (da[1].cx, 544), (da[1].cx, YY), dash=True, label="確定した分を同期", at=(da[1].cx + 8, 564), anchor="start")
    f.link((1069, B3), (1069, 544), (da[2].cx, 544), (da[2].cx, YY), dash=True, label="アプリの確定した取引を同期", at=(da[2].cx + 8, 564), anchor="start")
    f.link((md.x + 40, md.y), (md.x + 40, 544), (140, 544), (140, B3), dash=True, label="マスタを配信", at=(md.x + 48, 564), anchor="start")
    f.link(md.right, (X, md.cy))
    f.link((X + DW, 612), (SX, 612), dash=True, label="写しを送る", at=(914, 605), anchor="start")
    f.legend(754, {"shape:screen": "画面", "shape:auth": "認証", "shape:api": "API", "shape:app": "アプリ・処理", "shape:queue": "イベント（キュー）",
                   "shape:db": "DB", "shape:storage": "ファイルの置き場", "shape:batch": "バッチ", "shape:monitor": "監視・運用", "shape:external": "外のシステム",
                   "future": "将来作る", "tag": "未決。番号は下の表", "target": "枠に着く線 = 枠の中の全部が相手", "solid": "すぐにやり取りする", "dash": "時間・日次で写す"})
    return f.svg()


# ── 成熟度（図 A-02）──
def maturity_v2() -> str:
    f = Fig("MT", 352, "業務アプリごとの出来上がりの段階と、ほかのアプリとの連携。連携はどのアプリでも未実装。")
    steps = ["未確認・未着手", "PoC", "ベータ版", "ほぼ完成"]
    X0, SW = 230, 150
    f.text(X0 + 2 * SW, 18, "アプリ単体の出来上がり", NAME, 700, T, "middle")
    f.text(960, 18, "ほかのアプリとの連携", NAME, 700, T, "middle")
    for i, s in enumerate(steps):
        f.text(X0 + (i + .5) * SW, 42, s, SUB, 700, M, "middle")
    rows = [("人事・労務・評価・給与・タレント", 3), ("販売管理", 2), ("生産管理", 1), ("店舗管理・購買", 0), ("会計", 0), ("勤怠・経費・明細", 0)]
    for r, (n, lv) in enumerate(rows):
        y = 52 + r * 44
        f.band(0, y, W, 40, BG4 if r % 2 == 0 else BG2)
        f.text(10, y + 25, n, NAME, 700)
        if n == "販売管理":                  # 使っている技術
            f.front.append(product_icon("Python", 78, y + 10, 20) + product_icon("PostgreSQL", 102, y + 10, 20))
            f.text(128, y + 25, "Python / PostgreSQL", SUB, 400, M)
        f.back.append(f'<line x1="{X0 + SW / 2}" y1="{y + 20}" x2="{X0 + 3.5 * SW}" y2="{y + 20}" stroke="{M}" stroke-width="1.6"/>')
        for i in range(4):
            cx = X0 + (i + .5) * SW
            on = i == lv
            f.back.append(f'<circle cx="{cx}" cy="{y + 20}" r="{9 if on else 4}" fill="{T if on else BG2}" stroke="{T if on else M}" stroke-width="1.6"/>')
        f.text(960, y + 25, "未実装", NAME, 700, T, "middle")
    f.text(10, 340, "大きい丸が、いまの段階。オーナーからの聞き取り（2026-12-09）", SUB, 400, M)
    return f.svg()


# ── 事業の全体と、GrowthNow へつなげる道筋（図 Y-06）──
def business_v2() -> str:
    f = Fig("BZ", 540, "事業の全体。左に顧客が 3 つ、右の枠の中に自社の事業。顧客は入口の 4 つの事業か、既存顧客なら直接、GrowthNow へつながる。")
    f.frame(296, 44, 788, 448, "自社の事業", sub="左の 4 つは一回・人月の収益、右は月額で積み上がる収益")
    f.text(18, 66, "顧客", NAME, 700, DG.INFO)
    kw = dict(shape="external", tone="ext", glyph="user_ext")
    c1 = f.box(18, 80, 234, 88, "既存: 勤怠・経費・\n明細の利用企業", ["830 社・18 万 Lic と読める", "（Q-15）"], **kw)
    c2 = f.box(18, 184, 234, 88, "既存: 案件で取引の\nある企業", ["AX・受託・SES・ERP", "カスタマイズの取引先"], **kw)
    c3 = f.box(18, 288, 234, 122, "新規: DX レベル 3 以下\nの中小企業", ["製造（生産管理）・販売", "年商 20 億円以上（目安）", "国内（当面）。D-16"], **kw)
    en = [f.box(344, y, 236, 62, n, s, tone="sys", shape="task") for y, n, s in [
        (88, "AX コンサルティング", "業務と AI 活用の支援 / 一回"), (172, "AX マイグレーション", "現行レガシーの移行 / 請負"),
        (256, "受託開発・\nERP カスタマイズ", "他新規開発・AI 受託 / 請負"), (340, "SES", "要員の提供 / 人月")]]
    gx, gy, gw, gh = 756, 80, 312, 330
    f.edge(gx, gy, gw, gh)
    f.back.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="8" fill="{DG.SYSF}" stroke="{AC}" stroke-width="2.6"/>')
    f.text(gx + 14, gy + 24, "GrowthNow", 16, 700)
    f.text(gx + gw - 14, gy + 23, "全業務アプリ + 全データ", SUB, 400, M, "end")
    for i, (n, s) in enumerate([("ライセンスフィー（月額・継続）", "@8,000 円 / 月の想定。単位は Q-41"), ("初期移行費用（一回）", "既存データの取り込み・名寄せ"),
                                ("受託追加開発・アドオン（一回）", "ユーザー固有のアドオン環境"), ("導入・活用の AX コンサル（一回）", "製品の「コンサル不要」と逆向き §1.3")]):
        f.box(gx + 14, gy + 38 + i * 72, gw - 28, 60, n, s)
    # 入口へ。2 つの顧客から 4 つの事業へ（束ねた線）
    B = 322
    f.link(c2.right, (B, c2.cy), head=False); f.link(c3.right, (B, c3.cy), head=False)
    f.link((B, en[0].cy), (B, en[3].cy), head=False, join=True)
    for e in en:
        f.link((B, e.cy), e.left)
    # GrowthNow へ
    f.link(en[0].right, (gx, en[0].cy), label="道筋 2 導入へつなぐ", at=((en[0].r + gx) / 2, en[0].cy - 8))
    f.link(en[1].right, (gx, en[1].cy), label="道筋 1 移行先に提案", at=((en[1].r + gx) / 2, en[1].cy - 8))
    f.link(en[2].right, (gx, en[2].cy), dash=True, label="将来の移行（素案）", at=((en[2].r + gx) / 2, en[2].cy - 8))
    # 既存顧客は直接
    f.link(c2.left, (6, c2.cy), (6, 22), (gx + gw / 2, 22), (gx + gw / 2, gy), label="道筋 3 既存顧客は GrowthNow へ広げる（アップセルなど。§1.2）", at=(520, 17))
    f.link(c1.left, (6, c1.cy), head=False, join=True)
    f.box(312, 430, 756, 48, "AI 駆動開発（Claude Code）", "自社の開発力。受託・移行・GrowthNow の開発の原価を下げる（置き場所は案）", icon="Claude")
    f.legend(516, {"shape:external": "社外（顧客）", "shape:task": "入口の事業", "solid": "つながり。道筋 1〜3 は決定（D-16）", "dash": "素案"})
    return f.svg()


# ── 業務の流れと、人が受け渡す 10 箇所（図 Y-05）──
# Y-05 の人手の型。色は番号の輪と下の帯で同じ（言葉でも必ず書く）
HO_COL = {"二重入力": "var(--ng)", "突合・確認": WARN, "集計・待ち": "var(--accent2)", "マスタ個別保守": AC, "未確認": M}
# 型・意味・変わること・[番号, 入れる前（想定）, GrowthNow を入れた後]。「入れる前」と「入れた後」の文は、頁の表には無く、この図だけにある
HO_ROWS = [
    ("二重入力", "同じ内容を別のシステムへ打ち直す", ["打ち直しと転記が、", "自動の連携に変わる"], [
        (1, "受注の内容を生産側へ打ち直す", "受注の確定で、製造指示へ自動で連携"),
        (3, "出荷の実績を請求へ転記。分納は手で按分", "出荷明細の ID で、請求へそのまま連結"),
        (4, "売上・入金を会計へ CSV 取込か手入力", "仕訳ゲートウェイが自動で起票"),
        (8, "給与の結果を部門別に集計して会計へ入力", "人件費の仕訳を自動で起票（最初の連携候補）")]),
    ("突合・確認", "システムの間で数字や状況を合わせる", ["電話や突き合わせでなく、", "データを直接見て確かめる"], [
        (2, "在庫と製造の進みを電話・Excel で確認", "在庫を共通基盤に 1 つ持ち、販売からも直接見る"),
        (5, "販売と会計の数字を月末に突き合わせる", "仕訳から元の伝票まで ID でたどれる")]),
    ("集計・待ち", "集めて揃えるまで見えない", ["集めて待つのでなく、", "揃ったデータから見る"], [
        (9, "各システムから抽出し、Excel で集計", "データが 1 箇所に揃い、組み込みの分析で出る"),
        (10, "指標の定義が人で違い、数字の説明に時間", "指標の定義を製品が持つ（水準は未決。Q-06）")]),
    ("マスタ個別保守", "同じマスタを複数の箇所で持つ", ["システムごとの登録が、", "ハブからの配信に変わる"], [
        (6, "社員・所属をシステムごとに登録", "組織・従業員マスタをハブが全体へ配信")]),
    ("未確認", "受け渡しの形を確認できていない", ["型は聞き取りの後に書く"], [
        (7, "勤怠から給与への連携は未確認", "勤怠を置く群は未決（Q-39）")]),
]
HO_KIND = {no: k for k, _, _, items in HO_ROWS for no, _, _ in items}


FLOW_R = 1058                # 業務の流れの帯の右の端


def _ho_flow(f, y0, mark):
    """受注から締め、入社から人件費、締めから判断までの流れ。mark(f, x, y, 番号) が線の上の印を置く。戻り値は下の端。"""
    X0, STEP, BW, BH = 132, 115, 90, 40
    rows = [("経営", 58), ("経営企画", 62), ("販売管理", 62), ("生産管理", 62), ("会計", 120), ("給与管理", 62), ("労務管理", 58), ("人事", 58)]
    y, mid, top = y0, {}, {}
    for i, (n, h) in enumerate(rows):
        f.lane(y, h, n, x=22, head=80, alt=i % 2 == 1, glyph="", right=FLOW_R)
        mid[n], top[n] = y + h / 2, y
        y += h
    f.strip(y0, top["販売管理"] - y0, "経営"); f.strip(top["販売管理"], top["給与管理"] - top["販売管理"], "モノとカネ"); f.strip(top["給与管理"], y - top["給与管理"], "ヒト")
    n = lambda c, lane, name, dy=0: f.box(X0 + (c - 1) * STEP, mid[lane] + dy - BH / 2, BW, BH, name)
    a = [n(1, "販売管理", "見積・受注"), n(2, "生産管理", "製造指示・\n在庫引当"), n(3, "販売管理", "出荷"), n(4, "販売管理", "請求・\n入金消込"),
         n(5, "会計", "仕訳計上", -30), n(6, "会計", "月次締め", -30), n(7, "経営企画", "経営レポート\n作成"), n(8, "経営", "意思決定")]
    h = [n(2, "人事", "入社・異動"), n(3, "労務管理", "勤怠"), n(4, "給与管理", "給与計算"), n(5, "会計", "仕訳計上\n（人件費）", 30)]

    def go(p, q, no):
        gx = (p.r + q.x) / 2 - 2
        if abs(p.cy - q.cy) < 1:
            f.link(p.right, q.left); mark(f, gx + 1, p.cy - 16, no)
        else:
            f.link(p.right, (gx, p.cy), (gx, q.cy), q.left); mark(f, gx, (p.cy + q.cy) / 2, no)
    for i in range(5):
        go(a[i], a[i + 1], i + 1)
    for i in range(3):
        go(h[i], h[i + 1], i + 6)
    go(a[5], a[6], 9); go(a[6], a[7], 10)
    f.link(f.start(113, a[0].cy).right, a[0].left); f.link(f.start(h[0].x - 22, h[0].cy).right, h[0].left)
    f.link(a[7].right, f.end(1049, a[7].cy).left); f.link(h[3].right, f.end(h[3].r + 26, h[3].cy).left)
    return y


def handoff_v2() -> str:
    """左に業務の流れ、右に人手の型ごとの「入れる前 → GrowthNow を入れた後」。"""
    f = Fig("HO", 600, "業務の流れと、工程の間の 10 箇所の人手が GrowthNow でどう変わるか。左は業務の流れで、線の番号が受け渡しの箇所。"
                       "右は人手の型ごとに、入れる前と、入れた後と、変わること。入れる前は想定で、7 番は未確認で、勤怠を置く群も未決（Q-39）。", width=1684)
    y = _ho_flow(f, 0, lambda f, x, y, no: f.mark(x, y, str(no), HO_COL[HO_KIND[no]]))
    f.legend(y + 24, {"start": "始まり", "end": "終わり"})
    f.text(210, y + 28, "番号は人の手でつないでいると想定した箇所（7 は未確認）。右の表の番号と対になる", SUB, 400, T)
    # 右の表。左の枠に型と「入れる前」、右の枠に変わることと「入れた後」。どちらも 1・2 行目が型と変わること、その下が箇所ごとの行
    L, LW, R = 1066, 288, 1376
    RW = f.W - R
    f.band(L, 0, LW, 44, BG4); f.band(R, 0, RW, 44, f"color-mix(in srgb,{AC} 16%,{BG3})")
    f.text(L + 14, 18, "人手の型", NAME, 700)
    f.text(L + 14, 36, "入れる前（想定）", NAME, 700)
    f.text(R + 8, 18, "変わること", NAME, 700, AC)
    f.text(R + 8, 36, "GrowthNow を入れた後", NAME, 700, AC)
    y = 50
    for k, mean, change, items in HO_ROWS:
        c, h = HO_COL[k], 44 + len(items) * 28 + 4
        un = k == "未確認"
        f.band(L, y, LW, h, BG2, "var(--border)")
        f.band(R, y, RW, h, BG2 if un else f"color-mix(in srgb,{AC} 7%,{BG2})", M if un else AC, dash=un)
        f.band(L, y, 5, h, c)
        f.text(L + 14, y + 19, k, NAME, 700)
        f.text(L + 14, y + 36, mean, SUB, 400, M)
        for i, s in enumerate(change):
            f.text(R + 8, y + 19 + i * 18, s, 13, 700, M if un else AC)
        if not un:
            f.link((L + LW, y + h / 2), (R, y + h / 2))
        for i, (no, now, then) in enumerate(items):
            cy = y + 58 + i * 28
            f.mark(L + 19, cy, str(no), c)
            f.text(L + 34, cy + 4.5, now, 13, 400)
            f.text(R + 8, cy + 4.5, then, 13, 400, M if un else T)
        y += h + 6
    f.H = max(f.H, y)
    return f.svg()