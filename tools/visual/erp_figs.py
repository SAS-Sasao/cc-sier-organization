"""共通の部品（erp_parts.py）で描く図。1 つの関数が 1 枚。"""
from erp_parts import AC, BG2, BG3, BG4, M, NAME, SUB, T, W, Fig


# ── 生産管理の業務フロー（26 工程を 1 枚で）──
def seisan_flow_all() -> str:
    f = Fig("SF", 712, "生産管理の業務フロー。9 つの立場の横の帯に、計画から月の締めまでの 26 工程を左から右へ並べた図。"
                       "完成品検査に合格すれば製品入庫へ、不合格なら製造指図の追加へ戻る。進捗が遅れたら現場への指示を見直す。")
    LX, X0, STEP, BW, BH, TOP = 78, 116, 78, 62, 46, 52
    lanes = [("顧客", "社外"), ("営業", ""), ("生産管理", ""), ("購買", ""), ("仕入先・", "外注先（社外）"),
             ("倉庫", ""), ("品質管理", ""), ("製造", ""), ("経理", "")]
    LH = [62] * 8 + [108]
    ys = [TOP + sum(LH[:i]) for i in range(9)]
    for i, (a, b) in enumerate(lanes):
        f.band(0, ys[i], W, LH[i] - 2, BG4 if i % 2 == 0 else BG2)
        cy = ys[i] + LH[i] / 2
        if a.startswith("仕入先"):
            f.text(6, cy - 8, a, NAME, 700); f.text(6, cy + 8, "外注先", NAME, 700); f.text(6, cy + 24, "社外", SUB, 400, M)
        else:
            f.text(6, cy + (0 if b else 5), a, NAME, 700)
            if b:
                f.text(6, cy + 16, b, SUB, 400, M)
    x = lambda c: X0 + (c - 1) * STEP
    # 上の区分（いつ）
    for c1, c2, a, b in [(1, 1, "計画", "月初"), (2, 3, "受注", "随時"), (4, 5, "手配", "毎週"),
                         (6, 8, "製造", "毎日"), (9, 10, "出荷", "納期の日"), (11, 12, "締め", "月末〜月初")]:
        x1, x2 = x(c1) - 7, x(c2) + BW + 7
        f.band(x1, 4, x2 - x1, 40, BG2, "var(--border2)")
        f.text((x1 + x2) / 2, 21, a, NAME, 700, T, "middle")
        f.text((x1 + x2) / 2, 37, b, SUB, 400, M, "middle")
    f.text(6, 30, "いつ", SUB, 700, M)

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
    b21, b22 = n(21, 10, 0, "検収"), n(22, 10, 8, "売上計上\n・請求")
    b23, b24 = n(23, 11, 5, "棚卸"), n(24, 11, 8, "支払")
    b25, b26 = n(25, 12, 8, "原価計算\n・月締め"), n(26, 12, 2, "振り返り")

    def g(a, b, dx=8):      # 列の間を通って、次の箱の左へ入る
        gx = b.x - dx
        return a.right, (gx, a.cy), (gx, b.cy), b.left
    s1, s3 = f.start(94, b1.cy), f.start(x(1) + 40, b3.cy)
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
    f.link(dm.bottom, j8.top, label="いいえ", at=(dm.cx + 6, dm.b + 9), anchor="start")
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
    f.legend(692, {"start": "始まり", "end": "終わり（翌月の計画へ）", "diamond": "分かれ道",
                   "jump": "その番号の工程へ飛ぶ・その番号の工程から来る"})
    f.text(1070, 696, "箱の番号は §2.4 の表の番号", SUB, 400, M, "end")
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


# ── この文書の位置づけ（全部の頁で同じ絵。現在地だけが変わる）──
def positioning_v2(current: str) -> str:
    f = Fig("PO", 372, "ERP の文書の関係。左から、入力・計画・基準・状態・成果の順に読む。緑の太い枠が、いま開いている文書。")
    cols = [(0, 176, "入力"), (222, 190, "計画"), (458, 222, "基準"), (726, 150, "状態"), (922, 162, "成果")]
    for x, w, s in cols:
        f.band(x, 0, w, 326, BG4)
        f.text(x + w / 2, 21, s, NAME, 700, M, "middle")
    mid = 180
    a = f.box(10, mid - 28, 156, 56, "GrowthNow\nブループリント")
    p1 = f.box(232, 70, 170, 56, "プログラム計画")
    p2 = f.box(232, mid - 28, 170, 56, "事前整理の計画", "PM-02 2027-01-31 まで", main=current == "pre-project-plan")
    docs = [("PJ 運営ガイド", "PM-01 どう進めるか", "pj-operation-guide"), ("アーキテクチャ", "どう作るか: 製品の構造", "architecture"),
            ("システムインプリメント設計", "どう作るか: 開発の仕組み", "system-implementation-design"),
            ("成果物一覧", "PM-03 何を出すか", "requirements-deliverables"), ("図の棚卸し", "PM-05 どんな図があるか", "diagram-inventory")]
    ds = [f.box(468, 34 + i * 58, 202, 48, n, s, main=current == k) for i, (n, s, k) in enumerate(docs)]
    q = f.box(731, mid - 34, 140, 68, "未決事項台帳", ["PM-04 決まったことと", "決まっていないこと"], main=current == "open-questions")
    r1 = f.box(932, 88, 142, 68, "要件定義書", ["2 月の PJ 開始後", "に書く"])
    r2 = f.box(932, 204, 142, 68, "概要設計書", ["要件が固まった", "章から書く"])
    f.link(a.right, (199, a.cy), (199, p1.cy), p1.left)
    f.link(p1.bottom, p2.top)
    gx = 435
    f.link(p2.right, (ds[2].x, p2.cy))
    for d in (ds[0], ds[1], ds[3], ds[4]):
        f.link((gx, p2.cy), (gx, d.cy), d.left, join=True)
    for d in ds:
        f.link(d.right, (703, d.cy), (703, q.cy), q.left, join=True)
    f.link(q.right, (899, q.cy), (899, r1.cy), r1.left)
    f.link(r1.bottom, r2.top)
    f.legend(350, {"main": "いま開いている文書（シリーズの 1 本を含む）"})
    f.text(W - 10, 354, "台帳に載っていない未決は「決まった」ものとして扱われる", SUB, 400, T, "end")
    return f.svg()


# ── 全体イメージ（図 A-20）──
def overview_v2() -> str:
    f = Fig("OV", 868, "GrowthNow の全体。下から、請負・受託・SES と開発の環境が GrowthNow 本体を支え、本体が AX 化を支え、ユーザー企業へ届く。右の列は事業の数字。")
    RX, RW, LW, CX, AX = 878, 206, 846, 132, 160

    def row(no, y, h, name, sub):
        f.band(0, y, LW, h, BG4)
        f.badge(18, y + h / 2 - 6 if sub else y + h / 2, str(no))
        f.text(34, y + h / 2 - (1 if sub else -5), name, NAME, 700)
        if sub:
            f.text(34, y + h / 2 + 17, sub, SUB, 400, M)

    def cells(y, h, items, gap=10, size=NAME):
        n = len(items); w = (LW - 10 - CX - gap * (n - 1)) / n
        return [f.box(CX + i * (w + gap), y, w, h, it[0], it[1] if len(it) > 1 else (), main=len(it) > 2, size=size)
                for i, it in enumerate(items)]
    row(1, 0, 72, "ユーザー企業", "企業ごとに分離")
    cells(12, 48, [("A 社",), ("B 社",), ("AI", "利用者に数える"), ("C 社",), ("D 社",), ("E 社",)])
    row(2, 104, 132, "AX 化", "業務を変える")
    cells(116, 50, [("AX コンサルティング",), ("ユーザー固有アドオン環境", "顧客ごとの改修を本体の外に置く"), ("公開 API・Webhook", "外部の開発者の入口")])
    cells(176, 50, [("★ AI エージェント・AI フリー開発", "Claude Code で実施", 1), ("★ BI ツール不要・コンサル不要", "実体は組み込み BI", 1), ("★ キントーン化", "顧客がアプリを改修できる", 1)], size=13)
    row(3, 268, 296, "GrowthNow", "本体")
    f.text(CX, 288, "全業務アプリと全データを保有する（★）。中の構成は図 A-01", NAME, 700, T)
    app = cells(300, 50, [("ERP", "販売・生産・店舗・購買"), ("会計", "仕訳の確定"), ("HCM・GW", "人事・給与・評価"), ("勤怠・経費・明細", "群の分け方は仮")])
    sh = f.box(CX, 384, LW - 10 - CX, 46, "サービス HUB", "複数のアプリがすぐに使う共通の処理。アプリどうしは直接つながない")
    dh = f.box(CX, 462, 470, 46, "★ データ HUB", "全社で唯一の正式なデータ", main=True)
    an = f.box(CX + 510, 462, LW - 10 - CX - 510, 46, "分析・活用", "データレイク・組み込み BI", future=True)
    f.box(CX, 520, LW - 10 - CX, 34, "横断: 認証・テナント ／ 監査・記録・法令 ／ 運用", size=NAME)
    for a in app:
        f.link(a.bottom, (a.cx, sh.y), both=True)
    f.link((dh.cx, sh.b), dh.top, label="確定した結果", at=(dh.cx + 8, 450), anchor="start")
    f.link(dh.right, an.left)
    row(4, 596, 70, "作り方", "")
    cells(606, 50, [("データモデル", "マスタと取引の型をそろえる"), ("AI 駆動開発", "人が決め、Claude Code が作り、GitHub で確かめる")])
    row(5, 680, 70, "環境", "開発・本番")
    cells(690, 50, [("AWS", "本番"), ("Vercel", "PoC 段階"), ("GitHub", "原本"), ("Docker", "開発環境"), ("Claude Code", "AI の作業場")])
    row(6, 764, 70, "請負・受託", "SES を含む")
    cells(774, 50, [("ERP\nカスタマイズ",), ("現行レガシーの\nAX 移行",), ("他新規開発",), ("SES",), ("AI 受託開発",)])
    f.link((AX, 104), (AX, 72), label="すべてのユーザー企業における様々な成長を GrowthNow と AX 化でフルサポート", at=(AX + 10, 93), anchor="start")
    f.link((AX, 268), (AX, 236), label="製品の上で AI が業務を回す", at=(AX + 10, 257), anchor="start")
    f.link((AX, 596), (AX, 564), label="作って反映する", at=(AX + 10, 585), anchor="start")
    f.link((LW, 790), (856, 790), (856, 631), (LW, 631), label="業務の知識を渡す", at=(LW - 6, 761), anchor="end")
    f.link((LW, 808), (868, 808), (868, 407), (LW, 407), dash=True, label="将来の移行（中身は未決）", at=(LW - 6, 585), anchor="end")
    f.link((868, 407), (868, 170), (LW, 170), dash=True, join=True)
    f.band(RX, 0, RW, 834, BG4)
    f.text(RX + RW / 2, 22, "事業の数字", NAME, 700, M, "middle")
    for y, h, n, ls in [(34, 92, "市場", ["法人 233 万社", "企業 163 万社", "労働者 7,000 万人"]),
                        (170, 92, "目標", ["120 億 / 5 年以内", "@8,000 円（20 倍）", "社数・ライセンスは同じ"]),
                        (306, 92, "現状クラウドサービス", ["6 億（@400 円/月）", "830 社・18 万ライセンス", "年額かは未確認"]),
                        (442, 128, "比較", ["D365 BC", "@20,000 円/月", "SAS 初期 7,000 万円", "ランニング 1,000 万円", "（@16,000 円/月）"]),
                        (614, 110, "収益源", ["ライセンスフィー", "初期移行費用", "受託追加開発", "AX コンサルフィー"])]:
        f.box(RX + 10, y, RW - 20, h, n, ls)
    f.legend(852, {"main": "★ ブループリントの黄色の網掛け（1 月の主な対象）", "future": "将来作る", "solid": "支える・渡す", "dash": "将来の移行"})
    return f.svg()


# ── システムアーキテクチャ全体図（図 A-01。製品構成の図 A-03 の中身を含む）──
def architecture_v2() -> str:
    f = Fig("AR", 878, "GrowthNow 本体の構成。利用者は入口を通って業務アプリを使う。アプリどうしは直接つながず、すぐに要る処理はサービス HUB、"
                       "確定した取引とマスタはデータ HUB を通す。")
    CX, R = 150, 1062

    def layer(y, h, key, name):
        f.band(0, y, W, h, BG4)
        f.text(10, y + 20, key, SUB, 400, M)
        for i, s in enumerate(name.split("\n")):
            f.text(10, y + 40 + i * 18, s, NAME, 700)

    def cells(y, h, items, gap=12, **kw):
        n = len(items); w = (R - CX - gap * (n - 1)) / n
        return [f.box(CX + i * (w + gap), y, w, h, it[0], it[1], tag=it[2] if len(it) > 2 else None, **kw)
                for i, it in enumerate(items)]
    layer(0, 66, "L1 利用者接点", "利用者")
    us = cells(9, 48, [("社員・店舗スタッフ", "画面"), ("顧客企業の利用者", "企業 SSO"), ("外部システム・取引先", "API")])
    layer(98, 66, "入口バー", "入口")
    gw = f.box(CX, 107, R - CX, 48, "API ゲートウェイ", "すぐに返す処理の、ただ 1 つの入口（認証・テナント確定・監査・課金計測）", tag="未決 Q-03")
    layer(196, 128, "L3 業務アプリ", "業務アプリ\n（取引の正本）")
    ab = cells(240, 68, [("販売管理", "ベータ版"), ("生産管理", "PoC", "未決 Q-38"), ("店舗管理・購買", "未確認", "未決 Q-31"),
                         ("会計", "未確認", "未決 Q-39"), ("人事・労務・評価\n給与・タレント", "ほぼ完成"), ("勤怠・経費・明細", "未確認", "未決 Q-39")])
    for i, j, g in [(0, 2, "ERP"), (3, 3, "会計"), (4, 4, "HCM"), (5, 5, "勤怠・経費・明細")]:
        f.text(ab[i].x + 2, 216, g, SUB, 700, M)
        f.back.append(f'<line x1="{ab[i].x:g}" y1="222" x2="{ab[j].r:g}" y2="222" stroke="{M}" stroke-width="1.6"/>')
    layer(384, 112, "L4 サービス HUB", "すぐに要る\n共通の処理")
    f.tag(92, 470, "未決 N21")
    sv = cells(400, 80, [("同期 API", ["アプリから", "すぐに読み書きする"]), ("共通トランザクション", ["在庫の照会・引当", "与信・承認は候補"]),
                         ("仕訳ゲートウェイ", ["業務の結果を仕訳にして", "会計へ渡す 1 本の道"]), ("イベント", ["変更をアプリへ", "知らせる"])], gap=30)
    layer(556, 112, "L5 データ基盤", "データ HUB\n（唯一の\n正式データ）")
    da = cells(572, 80, [("共通マスタ（ハブサービス〈MDM〉）", ["会社・所属部署・社員番号・取引先", "品目・共通コード・コード対応表"], "未決 N26"),
                         ("「両方」で持つデータの正式な記録", ["在庫の数・引当・与信の残りなど（案）", "食い違えばここが正本"]),
                         ("確定した取引", ["受注・出荷・請求・仕訳・給与・勤怠", "正本はアプリ。結果を同期する"], "未決 N27")], main=True)
    layer(700, 60, "L6 分析・活用", "分析（将来）")
    an = f.box(CX, 709, R - CX, 42, "データレイク・DWH・組み込み BI・意味の目録", future=True, tag="未決 Q-32")
    layer(774, 60, "横断 3 帯", "全部の層に効く")
    cells(783, 42, [("A 認証・認可・テナント", ()), ("B 監査・記録・法令", ()), ("C 運用", ())])
    for u in us:
        f.link(u.bottom, (u.cx, gw.y))
    f.link((us[1].cx, gw.b), (us[1].cx, 196), label="認証した要求だけを通す", at=(us[1].cx + 8, 184), anchor="start")
    L3B = 324                                   # 業務アプリの段の下の端。どのアプリからも同じ線
    f.link((sv[0].cx, L3B), sv[0].top, both=True, label="すぐに照会・更新", at=(sv[0].cx + 8, 358), anchor="start")
    f.link((sv[1].cx, L3B), sv[1].top, both=True, label="引当・残の更新", at=(sv[1].cx + 8, 358), anchor="start")
    f.link(sv[3].top, (sv[3].cx, L3B), label="変更の知らせ", at=(sv[3].cx + 8, 358), anchor="start")
    f.link(sv[2].top, (sv[2].cx, 340), (ab[3].cx, 340), ab[3].bottom, label="仕訳を会計へ", at=(sv[2].cx + 8, 358), anchor="start")
    f.link(sv[3].left, sv[2].right)
    f.link(sv[1].bottom, (sv[1].cx, 526), (da[1].cx, 526), da[1].top, dash=True, label="確定した分を同期", at=(da[1].cx + 8, 545), anchor="start")
    f.link((1073, L3B), (1073, 526), (da[2].cx, 526), da[2].top, dash=True, label="各アプリの確定した取引を同期", at=(da[2].cx - 8, 545), anchor="end")
    f.link((da[0].cx, da[0].y), (da[0].cx, 526), (140, 526), (140, L3B), dash=True, label="マスタを配信", at=(da[0].cx + 8, 545), anchor="start")
    f.link((da[1].cx, 652), (da[1].cx, an.y), dash=True, label="写しを送る", at=(da[1].cx + 8, 690), anchor="start")
    f.legend(854, {"main": "正式なデータを置く所", "future": "将来作る", "tag": "未決。番号は下の表", "solid": "すぐにやり取りする", "dash": "時間・日次で写す"})
    f.text(1074, 858, "L2・L7 は図 A-19", SUB, 400, M, "end")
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
        f.back.append(f'<line x1="{X0 + SW / 2}" y1="{y + 20}" x2="{X0 + 3.5 * SW}" y2="{y + 20}" stroke="{M}" stroke-width="1.6"/>')
        for i in range(4):
            cx = X0 + (i + .5) * SW
            on = i == lv
            f.back.append(f'<circle cx="{cx}" cy="{y + 20}" r="{9 if on else 4}" fill="{T if on else BG2}" stroke="{T if on else M}" stroke-width="1.6"/>')
        f.text(960, y + 25, "未実装", NAME, 700, T, "middle")
    f.text(10, 340, "大きい丸が、いまの段階。オーナーからの聞き取り（2026-12-09）", SUB, 400, M)
    return f.svg()
