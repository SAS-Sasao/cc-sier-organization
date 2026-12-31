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


# ── 全体イメージ（図 A-20）──
def overview_v2() -> str:
    """事業の全体を 1 枚で見せる図。段は 6 つ。細目を表へ移さず、製品の名前・つながり・AI 駆動開発の輪・収益の出どころまで描く。"""
    f = Fig("OV", 2154, "GrowthNow の全体。上から、1 ユーザー企業、2 AX 化、3 GrowthNow 本体（入口・業務アプリ・サービス HUB・データ HUB・分析・横断）、"
                        "4 作り方（データモデルと AI 駆動開発の輪）、5 環境、6 請負・受託の 6 段。本体が AX 化を支え、ユーザー企業へ届く。"
                        "AI 駆動開発は、人の依頼から Claude Code、GitHub、GitHub Actions の検査、AWS への反映と進み、知識と記録が Claude Code へ戻る。"
                        "請負・受託・SES の業務の知識もここに入る。右の列は市場・目標・現状・比較・収益源の数字で、収益源には出どころの段の番号を付けた。")
    RX, RW, LW, CX, R, AX = 878, 206, 846, 132, 836, 160
    SOFT = f"color-mix(in srgb,{AC} 30%,{BG4})"          # 輪の下に敷く帯
    TX = f"color-mix(in srgb,{WARN} 14%,{BG2})"          # 共通トランザクション

    def row(no, y, h, name, sub, at=None):
        """at: 段の名前の高さ。何も書かなければ段の中ほど。"""
        f.target(1, y, LW - 1, h, BG4)
        c = at or y + h / 2
        f.badge(18, c - 6, str(no))
        f.text(34, c - 1, name, NAME, 700)
        f.text(34, c + 17, sub, SUB, 400, M)

    def cells(y, h, items, gap=10, x=CX, r=R):
        """items: (名前, 補い, 箱の引数)。同じ幅で横に並べる。"""
        w = (r - x - gap * (len(items) - 1)) / len(items)
        return [f.box(x + i * (w + gap), y, w, h, n, s, **k) for i, (n, s, k) in enumerate(items)]

    def inner(b, d):
        """部品の既定の四角の印（glyph="app_box"）の中に、自前の線を足す。"""
        f.front.append(f'<path transform="translate({b.x + 7:g},{b.cy - 10:g})" d="{d}" fill="none" stroke="{T}" stroke-width="1.8" stroke-linecap="round"/>')
    AI = "M10 1.7 V-1.6 M7 8.4 V10.4 M13 8.4 V10.4 M7 14 H13"          # 何の AI かが決まっていない所の印。製品のロゴは付けない
    BARS = "M6 14.6 V10.6 M10 14.6 V5.6 M14 14.6 V8.4"                   # 集計の画面

    # 1 ユーザー企業
    row(1, 0, 88, "ユーザー企業", "誰に・テナント")
    who = ["社員・現場", "管理部門"]
    co = dict(glyph="office")
    us = cells(12, 64, [("A 社", who, co), ("B 社", who, co), ("AI", ["企業の中の", "AI も利用者"], dict(glyph="app_box")),
                        ("C 社", who, co), ("D 社", who, co), ("E 社", who, co)])

    # 2 AX 化
    row(2, 120, 204, "AX 化", "業務を変える")
    cells(132, 90, [("AX コンサルティング", ["業務と AI 活用の支援", "→ AX コンサルフィー（収益源）"], dict(glyph="user")),
                    ("ユーザー固有アドオン環境", ["顧客改修機構（Lambda）", "顧客の項目（ext スキーマ）", "ノーコード設定。本体の外に置く"],
                     dict(icon="AWS Lambda", tag="未決 Q-01")),
                    ("公開 API・Webhook", ["サードパーティが作る入口", "外部向けの入口は未整理"], dict(glyph="net"))])
    ax = cells(232, 82, [("★ AI エージェント・\nAI フリー開発", ["Claude Code で実施", "製品の AI も Claude（D-11）"], dict(icon="Claude", main=True)),
                    ("★ BI ツール不要・\nコンサル不要", ["実体は本体の組み込み BI", "水準は未決（Q-06）"], dict(glyph="app_box", main=True)),
                    ("★ キントーン化", ["顧客がアプリを改修できる", "仕組み（D-02）。方式は未決"], dict(glyph="screen", main=True))])

    # 3 本体
    row(3, 360, 856, "GrowthNow", "本体", at=600)
    f.front.append(product_icon("AWS", CX, 367, 22))
    f.text(CX + 30, 383, "目指す構成: 全業務アプリと全データを保有する（★）。本番は AWS。詳細は図 A-01", NAME, 700)
    en = cells(402, 84, [("画面", ["TypeScript", "（枠組みは未決）", "S3 + CloudFront で配る"], dict(icon=("TypeScript", "Amazon S3", "Amazon CloudFront"))),
                         ("企業 SSO", ["Amazon Cognito", "SAML / OIDC", "自社の ID で入る"], dict(icon=("Amazon Cognito", "OpenID Connect"))),
                         ("API ゲートウェイ", ["ただ 1 つの入口（自作・仮）", "認証・テナント確定", "監査・課金計測"], dict(glyph="key", tag="未決 Q-03"))], gap=30)
    # 業務アプリ
    ap = f.target(CX, 518, R - CX, 214, BG3)
    x0, y1, y2 = CX + 8, 560, 650
    G = {}
    for key, x, w, name, g in [("erp", x0, 236, "ERP（請負の分で増える。解釈）", "app"), ("acc", x0 + 252, 110, "会計", "paper"),
                               ("hcm", x0 + 378, 180, "HCM・GW: 単体はほぼ完成", "user"), ("att", x0 + 574, 114, "勤怠・経費・明細", "clock")]:
        G[key] = (x, w)
        f.front.append(DG.glyph(g, x, 525, 14, M))
        f.text(x + 18, 537, name, SUB, 700, M)
        f.back.append(f'<line x1="{x:g}" y1="543" x2="{x + w:g}" y2="543" stroke="{M}" stroke-width="1.6"/>')
    ex, ew = G["erp"]
    cells(y1, 72, [("販売管理", ["ベータ版", "Python（仮）"], dict(icon="Python", tag="未決 Q-38")), ("生産管理", ["PoC", "Java（仮）"], dict(icon="Java", tag="未決 Q-38"))], 8, ex, ex + ew)
    cells(y2, 72, [("店舗管理", ["未確認"], dict(glyph="store", tag="未決 Q-31")), ("購買", ["対象か未決"], dict(glyph="goods", tag="未決 Q-31"))], 8, ex, ex + ew)
    ac = f.box(G["acc"][0], y1, 110, 162, "会計", ["仕訳の確定", "書けるのは", "仕訳ゲートウェイ", "だけ", "（状況は未確認）"], tag="未決 Q-39")
    hx, hw = G["hcm"]
    cells(y1, 72, [("人事・労務", (), {}), ("評価制度", (), {})], 8, hx, hx + hw)
    cells(y2, 72, [("給与計算", (), {}), ("タレント", ["マネジメント"], {})], 8, hx, hx + hw)
    tx, tw_ = G["att"]
    for i, n in enumerate(["勤怠管理", "経費管理", "明細発行"]):
        f.box(tx, y1 + i * 60, tw_, 42, n, tag="未決 Q-39" if i == 0 else None)
    # サービス HUB
    sh = f.target(CX, 772, R - CX, 118, BG3)
    f.text(CX + 10, 792, "サービス HUB: アプリどうしは直接つながず、ここを通す", NAME, 700)
    f.tag(R - 8, 772, "未決 N21")
    sv = cells(800, 84, [("同期 API", ["在庫の照会・採番", "REST + JSON"], dict(glyph="net")),
                         ("共通\nトランザクション", ["在庫・引当・ロット", "（案）"], dict(glyph="data")),
                         ("イベント", ["Outbox から送る", "EventBridge・SQS", "（仮。未決 Q-34）"], dict(icon=("Amazon EventBridge", "Amazon SQS"))),
                         ("仕訳ゲートウェイ", ["仕訳はここ 1 経路"], dict(glyph="gear"))], 10, CX + 8, R - 8)
    # データ HUB と分析
    dh = f.target(CX, 934, 356, 196, BG3)
    f.text(CX + 10, 954, "データ HUB: 唯一の正式データ", NAME, 700)
    f.tag(CX + 348, 934, "未決 N27")
    md = f.box(CX + 8, 974, 124, 140, "ハブサービス\n（MDM）", ["ゴールデン 23", "共通コード", "マスタを配る"], glyph="gear", tag="未決 N26")
    au = f.box(CX + 152, 968, 196, 146, "Amazon Aurora\nPostgreSQL", ["共通マスタ・確定した取引", "伝票の連結", "1 クラスタと仮置き", "RLS で会社を分ける（案）"],
               shape="db", icon=("Amazon Aurora", "PostgreSQL"), main=False, tone="sys")
    f.link(md.right, (au.x, md.cy))
    f.band(522, 934, 314, 196, BG3, M, dash=True)
    f.text(532, 954, "分析・活用（将来）", NAME, 700)
    AW = dict(future=True)
    a1, a2 = cells(966, 70, [("S3\nデータレイク", ["Iceberg（仮）"], dict(icon="Amazon S3", **AW)),
                             ("Redshift\nServerless", ["DWH の候補"], dict(icon="Amazon Redshift", tag="未決 Q-32", **AW))], 22, 530, 828)
    a3, a4 = cells(1054, 70, [("Glue Data\nCatalog", ["意味の目録"], dict(icon="AWS Glue", tag="未決 N7", **AW)),
                             ("組み込み BI", ["★ BI 不要の実体"], dict(glyph="app_box", **AW))], 22, 530, 828)
    f.link(a1.right, a2.left); f.link(a2.bottom, a4.top); f.link(a3.right, a4.left)
    f.link((dh.r, 1018), (522, 1018), dash=True)
    cells(1144, 60, [("横断 A 認証・テナント", ["利用者 → 入口 → DB（RLS 案）", "の 3 点で確かめる"], dict(icon="Amazon Cognito")),
                     ("横断 B 監査・記録・法令", ["操作と訂正の記録・インボイス", "電帳法（S3 Object Lock・仮）"], dict(icon="Amazon S3")),
                     ("横断 C 運用", ["ジョブ・監視（CloudWatch）", "課金計測・リリース（Actions）"], dict(icon=("Amazon CloudWatch", "GitHub Actions")))])
    # 本体の線
    f.link(en[0].right, en[1].left); f.link(en[1].right, en[2].left)
    f.link(en[2].bottom, (en[2].cx, ap.y), label="認証した要求だけを通す", at=(en[2].cx - 8, 507), anchor="end")
    f.link((250, ap.b), (250, sh.y), both=True, label="すぐに照会・更新", at=(258, 757), anchor="start")
    f.link(sv[3].top, (sv[3].cx, 752), (ac.cx, 752), (ac.cx, ac.b), label="仕訳を会計へ", at=(sv[3].cx - 8, 766), anchor="end")
    f.link((250, sh.b), (250, dh.y), label="確定した結果", at=(258, 917), anchor="start")
    f.link((CX, 664), (114, 664), (114, 1032), (CX, 1032), dash=True, label="取引を同期", at=(106, 916), anchor="end")

    # 4 作り方
    row(4, 1252, 568, "作り方", "何で作るか")
    f.text(CX, 1274, "データモデル（仮。範囲は未決 Q-40）: 縦 5 段 × 横 4 列で、マスタと取引の型をそろえる", NAME, 700)
    cw = (R - CX - 112) / 4
    for j, s in enumerate(["自社組織", "取引先", "品目", "横断"]):
        f.text(CX + 112 + cw * j + cw / 2, 1298, s, SUB, 700, M, "middle")
    for i, (h, cs) in enumerate([("リファレンス", ["役職・等級", "取引先の区分", "品目区分", "通貨・税区分"]),
                                 ("リソース", ["組織・従業員 ●", "取引先・拠点 ●", "品目 ●", "—"]),
                                 ("関係", ["所属 ●", "取引先の役割 ●", "品目 × 拠点（仮）●", "コード対応表 ●"]),
                                 ("ビジネスルール", ["承認経路", "取引条件 ●", "単位換算 ●", "採番の規則"]),
                                 ("取引・残高", ["勤怠・給与", "受注・請求", "在庫・残高 ◆", "伝票の連結 ◆"])]):
        y = 1306 + i * 28
        f.text(CX, y + 17, h, SUB, 700, M)
        for j, s in enumerate(cs):
            fill = DG.SYSF if "●" in s else TX if "◆" in s else BG2
            f.back.append(f'<rect x="{CX + 112 + cw * j + 2:g}" y="{y}" width="{cw - 4:g}" height="24" rx="3" fill="{fill}" stroke="var(--border2)"/>')
            f.text(CX + 112 + cw * j + cw / 2, y + 16.5, s, SUB, 400, T, "middle")
    f.text(CX, 1464, "● ゴールデンマスタ（23 件）　◆ 共通トランザクション（4 件）　無印は共通コードか個別。全 63 件の抜粋", SUB, 400, M)
    # AI 駆動開発の輪
    f.text(CX, 1502, "AI 駆動開発の輪（目指す構成）: 人が決め、Claude Code が作り、GitHub で確かめて AWS に反映する", NAME, 700)
    f.text(CX, 1522, "行き来する物: Issue・knowledge/ の YAML・台帳の差分・ER 図・DDL 案・構成案と ADR・検査の記録・Pages の文書", SUB, 400, M)
    yA, yB, bh = 1564, 1704, 84
    man = f.box(CX, yA, 104, yB + bh - yA, "人", ["依頼と承認", "PM・業務の担当", "スチュワード", "アーキ担当"])
    f.front.append(DG.glyph("user", man.cx - 11, yA + 30, 22, T))
    cc = f.box(280, yA, 160, bh, "Claude Code", ["知識を読み、", "データモデル・構成の", "案を作る"], icon="Claude")
    gh = f.box(484, yA, 132, bh, "GitHub", ["Issue・PR", "版と承認の記録"], icon="GitHub")
    ga = f.box(660, yA, 176, bh, "GitHub Actions", ["検査 V1〜V8", "別の AI の講評"], icon="GitHub Actions")
    aw = f.box(660, yB, 176, bh, "AWS へ反映", ["ECS の 1 回実行で", "Aurora に DDL を反映"], icon=("AWS", "Amazon ECS", "Amazon Aurora"), future=True)
    kn = f.box(280, yB, 336, bh, "知識と記録", ["knowledge/ とタグ（GitHub）・task-log・Memory", "将来は AWS Glue Data Catalog にも同期する"],
               icon=("GitHub", "AWS Glue"), tag="未決 N7")
    f.back.append(f'<rect x="{cc.cx:g}" y="{cc.cy:g}" width="{ga.cx - cc.cx:g}" height="{kn.cy - cc.cy:g}" rx="8" fill="none" stroke="{SOFT}" stroke-width="16"/>')
    gap = lambda a, b, y: dict(at=((a.r + b.x) / 2, y - 14))      # 輪の帯の上に字を掛けない
    f.link((man.r, cc.cy), cc.left, label="依頼", **gap(man, cc, cc.cy))
    f.link((man.r, kn.cy), kn.left, label="直す", **gap(man, kn, kn.cy))
    f.link(man.top, (man.cx, 1540), (gh.cx, 1540), gh.top, label="承認（main に入れるのは人）", at=(cc.cx, 1556))
    f.link(cc.right, gh.left, label="PR", **gap(cc, gh, cc.cy))
    f.link(gh.right, ga.left, label="起動", **gap(gh, ga, cc.cy))
    f.link(ga.bottom, aw.top, label="合格と承認の後", at=(ga.cx - 14, 1680), anchor="end")
    f.link(aw.left, kn.right, label="記録", **gap(kn, aw, kn.cy))
    f.text((kn.r + aw.x) / 2, gap(kn, aw, kn.cy)["at"][1] - 15, "反映の", SUB, 400, T, "middle")
    f.link((524, gh.b), (524, kn.y), label="承認した差分", at=(532, 1680), anchor="start")
    f.link((cc.cx, kn.y), cc.bottom, label="知識が戻る", at=(cc.cx - 14, 1680), anchor="end")

    # 5 環境
    row(5, 1834, 134, "環境", "開発・本番")
    def tools(y, items):
        x = CX
        for (n, s, ic), w in zip(items, (152, 148, 120, 116, 128)):
            f.box(x, y, w, 50, n, s, icon=ic)
            x += w + 10
    tools(1846, [("AWS", ["本番（東京を想定）"], "AWS"), ("Vercel", ["PoC 段階"], "Vercel"), ("GitHub", ["版の管理・公開"], "GitHub"),
                 ("Docker", ["開発環境"], "Docker"), ("Ubuntu", ["開発。本番は仮"], "Ubuntu")])
    tools(1908, [("Claude Code", ["AI 駆動開発の作業場"], "Claude"), ("PostgreSQL", ["本体の DB（想定）"], "PostgreSQL"), ("Python", ["販売・新規(仮)"], "Python"),
                 ("Java", ["生産（仮）"], "Java"), ("TypeScript", ["画面"], "TypeScript")])

    # 6 請負・受託
    row(6, 1994, 104, "請負・受託", "SES を含む")
    jb = cells(2006, 80, [("ERP\nカスタマイズ", ["→ アドオン環境", "（案）"], dict(glyph="gear")),
                          ("現行レガシーの\nAX 移行", ["→ 初期移行費用", "（収益源）"], dict(glyph="data")),
                          ("他新規開発", ["→ 受託追加開発", "（収益源）"], dict(glyph="app")),
                          ("SES", ["→ 業務の知識"], dict(glyph="user")),
                          ("AI 受託開発", ["→ ERP に加わる", "（解釈）"], dict(glyph="app_box"))])
    for b, d in [(us[2], AI), (jb[4], AI), (ax[1], BARS), (a4, BARS)]:
        inner(b, d)

    # 段の間の線
    f.link((AX, 120), (AX, 88), label="すべてのユーザー企業における様々な成長を GrowthNow と AX 化でフルサポート", at=(AX + 10, 109), anchor="start")
    f.link((AX, 360), (AX, 324), label="製品の上で AI が業務を回す", at=(AX + 10, 347), anchor="start")
    f.link((720, 324), (720, 402), label="アドオンも外部も入口を通る", at=(712, 347), anchor="end")
    f.link((AX, 1252), (AX, 1216), label="作って反映する", at=(AX + 10, 1239), anchor="start")
    f.link((LW, 2032), (857, 2032), (857, 1806), (474, 1806), (474, kn.b), label="請負・受託・SES の業務の知識（使える範囲は未決 N31）", at=(488, 1802), anchor="start")
    f.link((LW, 2060), (868, 2060), (868, 791), (LW, 791), dash=True, label="将来の移行（中身は未決）", at=(LW - 6, 1239), anchor="end")
    f.link((868, 791), (868, 215), (LW, 215), dash=True, join=True)

    # 事業の数字
    f.band(RX, 0, RW, 2098, BG4)
    f.text(RX + RW / 2, 22, "事業の数字", NAME, 700, M, "middle")
    bx, bw = RX + 10, RW - 20
    f.box(bx, 34, bw, 92, "市場", ["法人 233 万社", "企業 163 万社", "労働者 7,000 万人"])
    f.box(bx, 222, bw, 128, "比較", ["D365 BC", "@20,000 円/月", "SAS 初期 7,000 万円", "ランニング 1,000 万円", "（@16,000 円/月）"])
    goal = f.box(bx, 474, bw, 92, "目標", ["120 億 / 5 年以内", "@8,000 円（20 倍）", "社数・ライセンスは同じ"])
    now = f.box(bx, 614, bw, 110, "現状クラウドサービス", ["6 億（@400 円/月）", "830 社・18 万ライセンス", "勤怠・経費・明細の利用", "年額かは未確認"], num=3, tag="未決 Q-15")
    f.link((now.x + 40, now.y), (now.x + 40, goal.b), label="単価を 20 倍に", at=(now.x + 48, 588), anchor="start")
    f.target(RX + 4, 1252, RW - 8, 328, BG3)
    f.text(RX + RW / 2, 1274, "収益源", NAME, 700, T, "middle")
    f.text(RX + RW / 2, 1292, "番号は、出どころの段", SUB, 400, M, "middle")
    y = 1304
    for n, src in [("ライセンスフィー", [(3, "月額（単位は未決）")]), ("初期移行費用", [(3, "導入のとき"), (6, "レガシーの AX 移行")]),
                   ("受託追加開発", [(3, "導入後のアドオン"), (6, "他新規開発")]), ("AX コンサルフィー", [(2, "AX コンサルティング")])]:
        two = len(src) > 1
        b = f.box(bx, y, bw, 70 if two else 48, n, [s for _, s in src])
        for k, (no, _) in enumerate(src):
            f.badge(b.x + 14, b.cy + (k * 21 - 3 if two else 0), str(no))      # 出どころの行の頭にそろえる
        y += b.h + 10
    f.use("badge")
    f.legend(2120, {"shape:db": "DB", "badge": "段の番号", "main": "★ ブループリントの黄色の網掛け（1 月の主な対象）", "future": "将来作る", "tag": "未決。番号は台帳の番号",
                    "target": "枠の中の全部が相手", "solid": "支える・渡す", "dash": "後から写す・移す"})
    f.text(352, 2148, "この図は目指す構成。2 つの HUB・アプリどうしの連携・AI 駆動開発の輪は、まだ作っていない", SUB, 700, T)
    return f.svg()


# ── システムアーキテクチャ全体図（図 A-01）──
def architecture_v2() -> str:
    f = Fig("AR", 1124, "GrowthNow 本体の構成。利用者は画面と企業 SSO と API ゲートウェイを通って業務アプリを使う。アプリどうしは直接つながず、"
                        "すぐに要る処理はサービス HUB、確定した取引とマスタはデータ HUB を通す。分析は将来。本体は AWS の上に置く。"
                        "下の段は本図の外（ユーザー企業、AX 化、データモデル、AI 駆動開発、開発・インフラ環境、請負・受託）。")
    CX, R = 150, 1058

    def layer(y, h, key, name, whole=False):
        # whole: 線の相手が段の中の全部。枠を引いて、線をその辺に付ける
        (f.target if whole else f.band)(8, y, W - 16, h, BG4)
        f.text(16, y + 20, key, SUB, 400, M)
        for i, s in enumerate(name.split("\n")):
            f.text(16, y + 40 + i * 18, s, NAME, 700)

    def cells(y, h, items, gap=12, **kw):
        n = len(items); w = (R - CX - gap * (n - 1)) / n
        return [f.box(CX + i * (w + gap), y, w, h, it[0], it[1], **{**kw, **it[2]}) for i, it in enumerate(items)]
    # 利用者（枠の外）
    f.text(16, 20, "L1 利用者接点", SUB, 400, M); f.text(16, 40, "利用者", NAME, 700)
    us = cells(4, 48, [("社員・店舗スタッフ", "画面から使う", dict(glyph="user")), ("顧客企業の利用者", "自社の ID で入る", dict(glyph="user")),
                       ("外部システム・取引先", "API で受け渡す", dict(shape="external", tone="ext"))], gap=30)
    f.frame(0, 84, W, 888, "GrowthNow 本体", icon="aws_cloud", sub=[(302, "全業務アプリと全データを持つ"), (616, "本番は AWS（D-12）・テナント方式")])
    layer(120, 82, "L1・入口バー", "入口")
    en = cells(130, 62, [("画面", "TypeScript（枠組みは未決）", dict(shape="screen", icon="TypeScript")),
                         ("企業 SSO", ["Amazon Cognito", "SAML / OIDC"], dict(shape="auth", icon=("Amazon Cognito", "OpenID Connect"))),
                         ("API ゲートウェイ", ["ただ 1 つの入口。認証・テナント", "確定・監査・課金計測（自作・仮）"], dict(shape="api", tag="未決 Q-03"))], gap=30, tone="sys")
    layer(236, 134, "L3 業務アプリ", "業務アプリ\n（取引の正本）", whole=True)
    ab = cells(280, 80, [("販売管理", ["ベータ版", "Python（仮）"], dict(icon="Python", tag="未決 Q-38")), ("生産管理", ["PoC", "Java と仮置き"], dict(tag="未決 Q-38", icon="Java")),
                         ("店舗管理・購買", ["有無と中身は", "未確認"], dict(tag="未決 Q-31")), ("会計", ["仕訳を受ける側", "未確認"], dict(tag="未決 Q-39")),
                         ("人事・労務・評価\n給与・タレント", ["ほぼ完成"], {}), ("勤怠・経費・明細", ["未確認"], dict(tag="未決 Q-39"))], shape="app", tone="sys")
    for i, j, g in [(0, 2, "ERP"), (3, 3, "会計"), (4, 4, "HCM"), (5, 5, "勤怠・経費・明細")]:
        f.text(ab[i].x + 2, 256, g, SUB, 700, M)
        f.back.append(f'<line x1="{ab[i].x:g}" y1="262" x2="{ab[j].r:g}" y2="262" stroke="{M}" stroke-width="1.6"/>')
    layer(430, 112, "L4 サービス HUB", "すぐに要る\n共通の処理")
    f.tag(96, 516, "未決 N21")
    sv = cells(446, 80, [("同期 API", ["REST + JSON・OpenAPI", "認証は Cognito の JWT"], dict(shape="api", icon="Amazon Cognito")),
                         ("共通トランザクション", ["採番・二重の防止・", "引当・与信の残り"], dict(shape="app")),
                         ("イベント", ["Outbox から送る", "EventBridge・SQS（仮）"], dict(shape="queue", icon=("Amazon EventBridge", "Amazon SQS"))),
                         ("仕訳ゲートウェイ", ["業務の結果を仕訳にする", "会計への道は 1 本だけ"], dict(shape="app"))], gap=26, tone="sys")
    layer(602, 150, "L5 データ基盤", "データ HUB\n（唯一の\n正式データ）")
    md = f.box(CX, 650, 136, 76, "ハブサービス\n（MDM）", "マスタを配る", shape="app", tone="sys", tag="未決 N26")
    # Aurora の円柱。中に置くデータを 3 つの箱で示す
    X, YY, DW, DH = 322, 608, 566, 138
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
    s3 = f.box(906, 650, R - 906, 76, "Amazon S3", ["原本（画像・", "動画・帳票）"], shape="storage", tone="sys", icon="Amazon S3")
    layer(796, 100, "L6 分析・活用", "分析\n（将来）", whole=True)
    an = cells(808, 78, [("データレイク", ["S3・Iceberg"], dict(shape="storage", icon="Amazon S3")), ("DWH", ["Redshift", "Serverless が候補"], dict(shape="db", tag="未決 Q-32", icon="Amazon Redshift")),
                         ("意味の目録", ["Glue Data Catalog", "原本は GitHub"], dict(shape="app", icon=("AWS Glue", "GitHub"), tag="未決 N7")),
                         ("組み込み BI", ["「BI 不要」の実体"], dict(shape="screen")), ("非構造データ処理", ["OCR・文字起こし"], dict(shape="batch"))], future=True)
    layer(908, 56, "横断 3 帯", "全部に効く")
    cells(915, 42, [("A 認証・認可・テナント", "Aurora の行の権限（RLS）", dict(shape="auth", tag="未決 Q-03", icon="Amazon Aurora")),
                    ("B 監査・記録・法令", "操作記録・電帳法・S3 Object Lock", dict(shape="app", icon="Amazon S3")), ("C 運用", "締めと夜間のジョブ・監視・リリース", dict(shape="monitor"))], align="start")
    # 本図の外（全体イメージ詳細の、本体ではない段）
    f.text(8, 1008, "本図の外", NAME, 700)
    f.text(8, 1027, "図 A-20 の", SUB, 400, M)
    f.text(8, 1044, "ほかの段", SUB, 400, M)
    ow = (1076 - 110 - 5 * 8) / 6
    for i, (n, s, kw) in enumerate([
            ("ユーザー企業", ["A〜E 社・AI・市場"], {}),
            ("AX 化", ["アドオン環境を含む", "AI は Claude Code"], dict(icon="Claude", tag="未決 Q-01")),
            ("データモデル", ["マスタと取引"], {}),
            ("AI 駆動開発", ["Claude Code →", "GitHub → AWS"], dict(icon=("Claude", "GitHub", "AWS"))),
            ("開発・\nインフラ環境", ["本番は AWS・PoC", "は Vercel（D-12）"], dict(icon=("AWS", "Vercel"))),
            ("請負・受託", ["将来は本体・", "AX 化へ"], {})]):
        f.box(110 + i * (ow + 8), 984, ow, 82, n, s, **kw)
    # 線
    for u, e in zip(us, en):
        f.link(u.bottom, e.top)
    f.link(en[0].right, en[1].left); f.link(en[1].right, en[2].left)
    f.link(en[2].bottom, (en[2].cx, 236), label="認証した要求だけを通す", at=(en[2].cx + 8, 222), anchor="start")
    B3 = 370                                    # 業務アプリの段の下の端
    f.link((sv[0].cx, B3), sv[0].top, both=True, label="すぐに照会・更新", at=(sv[0].cx + 8, 404), anchor="start")
    f.link((sv[1].cx, B3), sv[1].top, both=True, label="引当・残の更新", at=(sv[1].cx + 8, 404), anchor="start")
    ev = sv[2].x + 34
    f.link((ev, sv[2].y), (ev, B3), label="変更の知らせ", at=(ev + 8, 404), anchor="start")
    f.link(sv[3].top, (sv[3].cx, 388), (ab[3].r - 24, 388), (ab[3].r - 24, ab[3].b), label="仕訳を会計へ", at=(sv[3].cx + 8, 404), anchor="start")
    for i in range(3):
        f.link(sv[i].right, sv[i + 1].left)
    f.link(sv[1].bottom, (sv[1].cx, 572), (da[1].cx, 572), (da[1].cx, YY), dash=True, label="確定した分を同期", at=(da[1].cx + 8, 592), anchor="start")
    f.link((1069, B3), (1069, 572), (da[2].cx, 572), (da[2].cx, YY), dash=True, label="アプリの確定した取引を同期", at=(da[2].cx + 8, 592), anchor="start")
    f.link((md.x + 40, md.y), (md.x + 40, 572), (140, 572), (140, B3), dash=True, label="マスタを配信", at=(md.x + 48, 592), anchor="start")
    f.link(md.right, (X, md.cy))
    f.link((da[1].cx, YY + DH), (da[1].cx, 796), dash=True, label="写しを送る", at=(da[1].cx + 8, 778), anchor="start")
    f.legend(1088, {"shape:screen": "画面", "shape:auth": "認証", "shape:api": "API", "shape:app": "アプリ・処理", "shape:queue": "イベント（キュー）",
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
            f.text(128, y + 25, "Python（仮）/ PostgreSQL", SUB, 400, M)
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
# 型・意味・変わること・[番号, いま（想定）, GrowthNow を入れた後]。「いま」と「入れた後」の文は、頁の表には無く、この図だけにある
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
    ("未確認", "いまの姿を確認できていない", ["未確認"], [
        (7, "勤怠から給与への連携の実装状況が未確認", "確認してから書く")]),
]
HO_KIND = {no: k for k, _, _, items in HO_ROWS for no, _, _ in items}


def _ho_flow(f, y0, mark):
    """受注から締め、入社から人件費、締めから判断までの流れ。mark(f, x, y, 番号) が線の上の印を置く。戻り値は下の端。"""
    X0, STEP, BW, BH = 138, 118, 90, 40
    rows = [("経営", 46), ("経営企画", 50), ("販売管理", 50), ("生産管理", 50), ("会計", 96), ("給与管理", 50), ("労務管理", 46), ("人事", 46)]
    y, mid, top = y0, {}, {}
    for i, (n, h) in enumerate(rows):
        f.lane(y, h, n, x=22, head=80, alt=i % 2 == 1, glyph="")
        mid[n], top[n] = y + h / 2, y
        y += h
    f.strip(y0, top["販売管理"] - y0, "経営"); f.strip(top["販売管理"], top["給与管理"] - top["販売管理"], "モノとカネ"); f.strip(top["給与管理"], y - top["給与管理"], "ヒト")
    n = lambda c, lane, name, dy=0: f.box(X0 + (c - 1) * STEP, mid[lane] + dy - BH / 2, BW, BH, name)
    a = [n(1, "販売管理", "見積・受注"), n(2, "生産管理", "製造指示・\n在庫引当"), n(3, "販売管理", "出荷"), n(4, "販売管理", "請求・\n入金消込"),
         n(5, "会計", "仕訳計上", -24), n(6, "会計", "月次締め", -24), n(7, "経営企画", "経営レポート\n作成"), n(8, "経営", "意思決定")]
    h = [n(2, "人事", "入社・異動"), n(3, "労務管理", "勤怠"), n(4, "給与管理", "給与計算"), n(5, "会計", "仕訳計上\n（人件費）", 24)]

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
    f.link(f.start(118, a[0].cy).right, a[0].left); f.link(f.start(h[0].x - 22, h[0].cy).right, h[0].left)
    f.link(a[7].right, f.end(1072, a[7].cy).left); f.link(h[3].right, f.end(h[3].r + 26, h[3].cy).left)
    return y


def handoff_v2() -> str:
    """上に業務の流れ、下に人手の型ごとの「いま → GrowthNow を入れた後 → 変わること」。"""
    f = Fig("HO", 830, "業務の流れと、工程の間の 10 箇所の人手が GrowthNow でどう変わるか。上は業務の流れで、線の番号が受け渡しの箇所。"
                       "下は人手の型ごとに、いまと、GrowthNow を入れた後と、変わること。いまは想定で、7 番は未確認。連携はまだ作っていない。")
    y = _ho_flow(f, 0, lambda f, x, y, no: f.mark(x, y, str(no), HO_COL[HO_KIND[no]]))
    f.legend(y + 18, {"start": "始まり", "end": "終わり"})
    f.text(210, y + 22, "番号は人の手でつないでいると想定した箇所（7 は未確認）。下の帯の番号と対になる", SUB, 400, T)
    X = [0, 226, 548, 860, W]                 # 型 / いま / 後 / 変わること
    y += 40
    f.band(X[1], y, X[2] - X[1] - 26, 26, BG4); f.band(X[2], y, W - X[2], 26, f"color-mix(in srgb,{AC} 16%,{BG3})")
    f.text(X[0] + 10, y + 18, "人手の型", NAME, 700)
    f.text(X[1] + 10, y + 18, "いま（想定）", NAME, 700)
    f.text(X[2] + 10, y + 18, "GrowthNow を入れた後（連携は未実装）", NAME, 700, AC)
    f.text(X[3] + 10, y + 18, "変わること", NAME, 700, AC)
    y += 32
    for k, mean, change, items in HO_ROWS:
        c, h = HO_COL[k], max(len(items) * 28 + 8, 46)
        un = k == "未確認"
        f.band(0, y, X[2] - 26, h, BG2, "var(--border)")
        f.band(X[2], y, W - X[2], h, BG2 if un else f"color-mix(in srgb,{AC} 7%,{BG2})", M if un else AC, dash=un)
        f.band(0, y, 5, h, c)
        f.text(X[0] + 14, y + h / 2 - 3, k, NAME, 700)
        f.text(X[0] + 14, y + h / 2 + 14, mean, SUB, 400, M)
        if not un:
            f.link((X[2] - 24, y + h / 2), (X[2] - 2, y + h / 2))
        for i, (no, now, then) in enumerate(items):
            cy = y + h / 2 + (i - (len(items) - 1) / 2) * 28
            f.mark(X[1] + 12, cy, str(no), c)
            f.text(X[1] + 30, cy + 4.5, now, 13, 400)
            f.text(X[2] + 14, cy + 4.5, then, 13, 400, M if un else T)
        for i, s in enumerate(change):
            f.text(X[3] + 10, y + h / 2 + 5 + (i - (len(change) - 1) / 2) * 18, s, 13, 700, M if un else AC)
        y += h + 6
    f.H = y + 2
    return f.svg()

