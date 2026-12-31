"""ERP のアーキテクチャの頁（01〜03）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
from erp_parts import AC, BG2, BG3, BG4, DG, M, NAME, SUB, T, W, WARN, Fig, product_icon, tw

_BD = "var(--border)"


def _icon(f, name, x, y, size=22):
    f.front.append(DG.icon_svg(next(i for i in DG.icons()["icons"] if i["name"] == name), x, y, size))


def _area(f, x, y, w, h, title="", *, fill=BG4, stroke=M, dash=False):
    """名前つきの枠（線を付けない地）。題は左上。"""
    d = ' stroke-dasharray="6 4"' if dash else ""
    f.edge(x, y, w, h)
    f.back.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="8" fill="{fill}" stroke="{stroke}"{d}/>')
    if title:
        f.text(x + 10, y + 20, title, NAME, 700)


def _layers(f, y, on):
    """システム構成のレイヤー（図 A-19）のどこを描いた図か。太い枠がこの図の層。"""
    f.text(f.W - 6, y + 4, "システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層", SUB, 400, M, "end")
    chips = [("L1", "L1 利用者接点"), ("GW", "入口バー"), ("L2", "L2 拡張・自動化"), ("L3", "L3 業務アプリ"),
             ("L4", "L4 サービス HUB"), ("L5", "L5 データ基盤"), ("L6", "L6 分析・活用"), ("L7", "L7 実行基盤"),
             ("X", "横断 3 帯")]
    ws = [tw(t, SUB) + 16 for _, t in chips]
    x = f.W - 6 - sum(ws) - 4 * (len(ws) - 1)
    for (k, t), w in zip(chips, ws):
        hit = k in on
        st = f'fill="{DG.SYSF}" stroke="{AC}" stroke-width="2.4"' if hit else f'fill="{BG2}" stroke="{_BD}" stroke-width="1"'
        f.front.append(f'<rect x="{x:g}" y="{y + 13:g}" width="{w:g}" height="22" rx="11" {st}/>')
        f.text(x + w / 2, y + 28.3, t, SUB, 700 if hit else 400, T if hit else M, "middle")
        x += w + 4


# ── Y-01 目標 120 億への道筋 ──
def revenue_path_v2() -> str:
    f = Fig("Y01", 348, "目標 120 億への道筋。現状はブループリントの記載で 6 億、18 万ライセンス × 400 円 × 12 か月の計算では 8.64 億。"
                        "月額 8,000 円で既存 18 万ライセンスの 30% が移行すると 51.8 億、50% で 86.4 億、69%（12.5 万ライセンス）で 120 億、全数で 172.8 億。")
    X0, K, Y0, P = 320, 3.6, 34, 44
    rows = [("現状（ブループリントの記載）", "6 億", 6.0, "base", ""),
            ("現状（18 万 Lic × @400 円 × 12 か月）", "8.64 億", 8.64, "base", "記載と 1.44 倍ずれる（Q-15）"),
            ("@8,000 円で 30% が移行（5.4 万 Lic）", "51.8 億", 51.84, "", ""),
            ("@8,000 円で 50% が移行（9 万 Lic）", "86.4 億", 86.4, "", ""),
            ("@8,000 円で 69% が移行（12.5 万 Lic）", "120 億", 120.0, "hit", "ここで目標に届く"),
            ("@8,000 円で全数が移行（18 万 Lic）", "172.8 億", 172.8, "", "")]
    col = {"base": M, "": AC, "hit": DG.OK}
    tx = X0 + 120 * K
    for i, (lab, val, v, kind, note) in enumerate(rows):
        y = Y0 + i * P
        c = col[kind]
        if i % 2 == 0:
            f.back.append(f'<rect x="0" y="{y - 6}" width="{W}" height="{P}" fill="{BG4}"/>')
        f.text(10, y + 21, lab, NAME, 700 if kind == "hit" else 400)
        bw = v * K
        f.back.append(f'<rect x="{X0}" y="{y + 3}" width="{bw:.1f}" height="26" rx="3" '
                      f'fill="color-mix(in srgb,{c} {60 if kind == "hit" else 34}%,{BG2})" stroke="{c}" stroke-width="1.4"/>')
        f.text(X0 + bw + 8, y + 21, val, NAME, 700)
        if note:
            f.text(X0 + bw + 8 + (66 if kind == "hit" else 78), y + 21, note, SUB, 700, DG.OK if kind == "hit" else WARN)
    end = Y0 + len(rows) * P - 6
    f.front.append(f'<path d="M{tx:g} 22 V{end}" fill="none" stroke="{T}" stroke-width="2.4"/>')
    f.text(tx, 16, "目標 120 億", NAME, 700, T, "middle")
    f.text(10, end + 22, "ライセンス数 × 月額 × 12 か月。含めていないもの: 新規顧客の獲得・初期移行費用・受託追加開発・AX コンサルフィー", SUB, 400, M)
    f.text(10, end + 40, "確認できていないこと: 120 億が年額か 5 年累計か ／ 18 万 Lic が何を数えた数字か（Q-15）", SUB, 400, M)
    f.H = end + 48
    return f.svg()


# ── Y-07 DX レベルの判定と入口への振り分け（案）──
def dx_level_map_v2() -> str:
    f = Fig("Y07", 626, "DX レベルの判定と入口への振り分けの案。上は成熟度レベル 0〜5 の段で、レベル 3 以下が狙う範囲、"
                        "4 と 5 を入れるかは未決。下は判断の流れで、戦略・体制と IT システムの 2 群のレベルで 4 つの入口に分ける。")
    f.text(0, 16, "成熟度レベル（全設問に共通の考え方）と、狙う範囲", NAME, 700)
    lv = [("未着手", 0), ("一部の部門で散発的", 1), ("全社戦略・一部の部門", 2),
          ("全社戦略・各部門", 3), ("不断の見直し・部門横断", 4), ("社会価値を創出", 5)]
    BW, STEP, BASE = 172, 182.4, 134
    for i, (s, n) in enumerate(lv):
        h = 50 + i * 10
        f.box(i * STEP, BASE - h, BW, h, f"レベル {n}", s, main=i <= 3, future=i > 3)
    for a, b, tone, label, dash in [(0, 1, f"color-mix(in srgb,{WARN} 16%,{BG3})", "DX が進んでいない", False),
                                    (2, 3, f"color-mix(in srgb,{DG.OK} 16%,{BG3})", "既存システムの移行の対象（D-16）", False),
                                    (4, 5, BG4, "狙う範囲に入れるかは未決（N40）", True)]:
        x, w = a * STEP, (b - a) * STEP + BW
        f.back.append(f'<rect x="{x:g}" y="140" width="{w:g}" height="26" rx="4" fill="{tone}" stroke="{M}"'
                      f'{" stroke-dasharray=" + chr(34) + "6 4" + chr(34) if dash else ""}/>')
        f.text(x + w / 2, 158, label, NAME, 700, T, "middle")

    f.text(0, 204, "2 群のレベルで、入口へ振り分ける（群への当て方と振り分けは案）", NAME, 700)
    O_X, O_W, O_H = 748, W - 748, 62
    oy = [222, 296, 388, 462]
    outs = [("AX コンサル → AX マイグレーション", ["経営の DX が未着手で、システムも足かせ", "業務の見直しから入る"]),
            ("AX マイグレーション（道筋 1）", ["全社戦略はあるが、システムが足かせ", "移行先として GrowthNow"]),
            ("AX コンサルティング（道筋 2）", ["IT の方針はあるが、DX 戦略が不明確", "業務の見直しから GrowthNow へ"]),
            ("既存システムの移行", ["戦略もシステムもあるが部門ごとの寄せ集め", "GrowthNow へ移す（D-16）"])]
    o = [f.box(O_X, y, O_W, O_H, n, s, tone="sys") for y, (n, s) in zip(oy, outs)]
    cy = (oy[0] + oy[3] + O_H) / 2
    st = f.start(10, cy)
    ask = f.box(34, cy - 40, 176, 80, "2 群のレベルを\n聞き取る", ["戦略・体制: 4・10・17", "IT: 23・24・25"])
    d1 = f.diamond(308, cy, 150, 62, "2 群とも 3 以下")
    d2 = f.diamond(490, cy, 120, 56, "IT が 0〜1")
    ya, yb = (o[0].cy + o[1].cy) / 2, (o[2].cy + o[3].cy) / 2
    d3 = f.diamond(624, ya, 120, 56, "戦略が 0〜1")
    d4 = f.diamond(624, yb, 120, 56, "戦略が 0〜1")
    no = f.box(208, 462, 200, 62, "狙う範囲に\n入れるかは未決", "どちらかが 4 以上。N40", future=True)
    f.link(st.right, ask.left)
    f.link(ask.right, d1.left)
    f.link(d1.right, d2.left, label="はい", at=((d1.r + d2.x) / 2, cy - 7))
    f.link(d1.bottom, no.top, dash=True, label="いいえ", at=(d1.cx + 8, (d1.b + no.y) / 2 + 4), anchor="start")
    f.link(d2.top, (d2.cx, d3.cy), d3.left, label="はい", at=(d2.cx + 8, d3.cy - 7), anchor="start")
    f.link(d2.bottom, (d2.cx, d4.cy), d4.left, label="いいえ", at=(d2.cx + 8, d4.cy - 7), anchor="start")
    for d, a, b in ((d3, o[0], o[1]), (d4, o[2], o[3])):
        gx = d.r + 14
        f.link(d.right, (gx, d.cy), (gx, a.cy), a.left, label="はい", at=(gx + 8, a.cy - 7), anchor="start")
        f.link(d.right, (gx, d.cy), (gx, b.cy), b.left, label="いいえ", at=(gx + 8, b.cy + 16), anchor="start", join=True)
    f.legend(554, {"main": "狙う範囲（レベル 3 以下。D-16）", "future": "入れるかは未決", "start": "始まり",
                   "diamond": "分かれ道", "solid": "振り分けの流れ（案）", "dash": "未決の側"})
    f.text(0, 596, "レベルの定義は「DX推進指標」のガイダンス（経済産業省・IPA、2026 年 8 月）PDF の p.18。", SUB, 400, M)
    f.text(0, 614, "設問の絞り込み・群の分け方・振り分けは案で、未確認。群のレベルを決めるしきい値は未決（N40）。", SUB, 400, M)
    return f.svg()


# ── Y-08 最終的なターゲット ──
def target_map_v2() -> str:
    f = Fig("Y08", 508, "最終的なターゲット。左は条件を入れ子の枠で絞った図で、法人 233 万社・企業 163 万社、中小企業・年商 20 億円以上、"
                        "製造と販売が主、DX レベル 3 以下の順に内側へ。一番内側をレベル 0〜1 と 2〜3 に分ける。右はどこから当たるか。")
    frames = [(0, 0, 730, 462, "法人 233 万社・企業 163 万社", "ブループリントの数字（関係と国内かは未確認）"),
              (14, 40, 702, 410, "中小企業・年商 20 億円以上（目安）", "社数は未確認"),
              (28, 80, 674, 358, "製造（生産管理）・販売が主", "社数は未確認")]
    for i, (x, y, w, h, t, note) in enumerate(frames):
        _area(f, x, y, w, h, t, fill=BG4 if i % 2 == 0 else BG2)
        f.text(x + w - 12, y + 20, note, SUB, 400, M, "end")
    f.use("main")
    x, y, w, h = 42, 120, 646, 306
    f.edge(x, y, w, h)
    f.back.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{DG.SYSF}" stroke="{AC}" stroke-width="2.6"/>')
    f.text(x + 12, y + 24, "DX レベル 3 以下 — 狙う顧客（D-16）", NAME, 700)
    f.text(x + w - 12, y + 24, "レベル 4〜5 は未決（N40）", SUB, 400, M, "end")
    f.box(56, 160, 302, 252, "レベル 0〜1\nDX が進んでいない",
          ["入口: AX コンサルティング・", "AX マイグレーション（道筋 1・2）", "訴求: 守り。二重入力と突合を",
           "減らす（案）", "業務の見直しとシステムの", "入れ替えの両方が要る（案）"])
    f.box(372, 160, 302, 252, "レベル 2〜3\n既存システムの移行の対象",
          ["入口: AX マイグレーションか", "直接の導入（どちらかは未確認）", "訴求: 攻め。1 つに持った", "データで経営を決める（案）",
           "部門ごとのシステムの寄せ集めを", "1 つにまとめる（案）"])

    f.text(780, 14, "どこから当たるか", NAME, 700)
    kw = dict(shape="external", tone="ext")
    c1 = f.box(780, 26, 304, 140, "既存: 勤怠・経費・\n明細の利用企業",
               ["830 社・18 万 Lic と読める（Q-15）", "アップセル（道筋 3。D-16）", "勤怠・経費・明細 → HCM・会計",
                "→ ERP（案）。条件に合わない", "企業は HCM・会計まで（案）"], **kw)
    c2 = f.box(780, 178, 304, 138, "既存: 案件で取引の\nある企業",
               ["ERP カスタマイズ・AX は置き換え（案）", "SES・ERP と無関係の受託は", "クロスセルにもなる（見立て）",
                "数と内訳は未確認"], **kw)
    c3 = f.box(780, 328, 304, 108, "新規", ["入口の事業から（道筋 1・2。D-16）", "AX マイグレーション・AX コンサル",
                                          "届け方はマーケティング素案で", "決める（A-9）"], **kw)
    f.link(c1.left, (716, c1.cy))
    f.link(c2.left, (688, c2.cy), dash=True)
    f.link(c3.left, (688, c3.cy))
    f.legend(486, {"shape:external": "当たり始める先", "main": "狙う顧客", "solid": "決定（D-16）の当たり方",
                   "dash": "売り方が案・見立てで未決"})
    return f.svg()


# ── A-19 システム構成のレイヤー ──
def system_layers() -> str:
    """層の名前・並び・色・形は図 A-01（erp_figs.architecture_v2）とそろえる。言うのは層の決まりだけ。"""
    f = Fig("A19", 752, "システム構成のレイヤー。左の列は上から利用者、拡張・自動化、入口、業務アプリ、サービス HUB、"
                        "データ基盤の順。右の列は上から横断の 3 帯、実行基盤、分析。同期は入口を通り、業務アプリは自分のスキーマだけを読み書きし、"
                        "会計への書き込みは仕訳ゲートウェイの 1 経路。", width=1608)
    CX, R = 150, 1058                         # 左の列の、箱の左の端と右の端
    SX, SW = 1092, 500                        # 右の列の、箱の左の端と幅

    def layer(y, h, key, name, whole=False):
        (f.target if whole else f.band)(8, y, 1068, h, BG4)
        f.text(16, y + 20, key, SUB, 400, M)
        for i, s in enumerate(name.split("\n")):
            f.text(16, y + 40 + i * 18, s, NAME, 700)

    def side(y, h, key, name):
        """右の列の段。見出しは 1 行で上に置く。"""
        f.band(SX - 8, y, SW + 16, h, BG4)
        f.text(SX + 2, y + 20, key, SUB, 400, M)
        x = SX + 14 + tw(key, SUB)
        for s in name.split("\n"):
            f.text(x, y + 20, s, NAME, 700)
            x += tw(s, NAME) + 6

    w6 = (R - CX - 50) / 6
    col = lambda i: CX + i * (w6 + 10)

    # L1・L2・入口
    layer(0, 62, "L1 利用者接点", "利用者")
    u1 = f.box(150, 8, 280, 46, "社員・店舗スタッフ", "画面は TypeScript（枠組みは未決）", icon="TypeScript", num=1)
    u2 = f.box(454, 8, 280, 46, "顧客企業の利用者", "左とは別の人。企業 SSO で入る", icon="OpenID Connect")
    for u in (u1, u2):                   # 人の印は右に置く（左は製品のアイコン）
        f.front.append(DG.glyph("user", u.r - 28, u.cy - 10, 20, T))
    u3 = f.box(758, 8, 300, 46, "外部システム・取引先", "API・ファイル連携", shape="external", tone="ext")
    layer(68, 66, "L2 本体の外側", "拡張・自動化")
    x1 = f.box(230, 76, 236, 50, "顧客改修機構", "Lambda。線引きは未決（Q-01）", shape="app", tone="sys", icon="AWS Lambda")
    x2 = f.box(518, 76, 236, 50, "ノーコード設定", "顧客が足す項目（ext）", shape="app", tone="sys")
    x3 = f.box(806, 76, 252, 50, "AI エージェント", "Claude（D-11）。経路は未決", shape="app", tone="sys", icon="Claude")
    layer(146, 60, "層ではなくバー", "入口")
    gw = f.box(CX, 150, R - CX, 52, "API ゲートウェイ（同期の単一入口）",
               "認証・監査・課金計測を必ず通す自作の薄い層（仮置き）。前段は CloudFront・ALB、認証は Cognito",
               shape="api", tone="sys", num=2, icon=("Amazon CloudFront", "Elastic Load Balancing", "Amazon Cognito"))
    for u, x in ((u1, 190), (u2, 490), (u3, 780)):
        f.link((x, u.b), (x, gw.y))
    for b in (x1, x2, x3):
        f.link(b.bottom, (b.cx, gw.y))

    # L3
    layer(222, 100, "L3 業務アプリ", "業務アプリ\n（取引の正本）", whole=True)
    apps = [("販売管理", ["Python"], None), ("生産管理", ["Java と仮置き"], None),
            ("店舗管理・購買", ["有無と中身は", "未確認"], "未決 Q-31"), ("HCM", [], None),
            ("勤怠・経費・明細", ["勤怠・経費は", "既存（D-27）"], "未決 Q-39"), ("会計", ["群の分けは未決"], "未決 Q-39")]
    ic = {"販売管理": "Python", "生産管理": "Java"}
    ab = [f.box(col(i), 244, w6, 68, n, s, tag=t, shape="app", tone="sys", icon=ic.get(n, ())) for i, (n, s, t) in enumerate(apps)]
    f.link(gw.bottom, (gw.cx, 222))

    # L4
    layer(350, 96, "L4 サービス HUB", "すぐに要る\n共通の処理")
    f.text(16, 424, "1 つで始める", SUB, 400, M); f.text(16, 440, "（D-22）", SUB, 400, M)
    api = f.box(210, 366, 122, 66, "同期 API", ["照会・引当", "採番"], shape="api", tone="sys")
    ctx = f.box(356, 366, 214, 66, "共通トランザクション", ["在庫の照会・引当・移動・ロット", "採番。与信・承認は候補（N22・N3）"],
                shape="app", tone="sys")
    f.box(580, 366, 100, 66, "取込", ["ファイル・", "SFTP"], shape="app", tone="sys", icon="AWS Transfer Family")
    evt = f.box(698, 366, 182, 66, "イベント", ["Outbox 中継", "EventBridge・SQS"], shape="queue", tone="sys", tag="未決 Q-34",
                icon=("Amazon EventBridge", "Amazon SQS"))
    jgw = f.box(892, 366, 104, 66, "仕訳\nゲートウェイ", "仕訳の経路", shape="app", tone="sys")
    f.link((318, 322), (318, api.y), label="同期 API", at=(310, 340), anchor="end")
    f.link((740, 322), (740, evt.y), dash=True, label="確定した事実", at=(748, 340), anchor="start")
    f.link(api.right, ctx.left)
    f.link(evt.right, jgw.left)

    # L5
    layer(474, 222, "L5 データ基盤", "各アプリの DB\nとデータ HUB")
    f.front.append(product_icon("Amazon Aurora", 16, 552, 22) + product_icon("PostgreSQL", 42, 552, 22))
    for k, t in enumerate(["Aurora", "PostgreSQL の", "1 クラスタ", "（仮置き。N27）"]):
        f.text(16, 592 + k * 17, t, SUB, 400, M)
    f.badge(122, 490, "3")
    sc = {i: f.box(col(i), 490, w6, 56, n, s, shape="db", tone="sys")
          for i, n, s in ((0, "sales", "販売"), (1, "production", "生産"), (3, "hcm", "HCM"), (5, "accounting", "書くのは仕訳 GW"))}
    for i, s in enumerate(["店舗・購買・勤怠・", "経費・明細のスキーマは", "未割り当て"]):
        f.text(col(4) + w6 / 2, 506 + i * 16, s, SUB, 400, M, "middle")
    hub = f.box(150, 574, 280, 88, "hub = データ HUB（SoR）",
                ["唯一の正式データ。両方の正本（D-13）", "ゴールデンマスタ（登録の場所は N26）", "アプリの業務ロジックの結果（D-15）"], shape="db", tone="sys")
    itg = f.box(460, 574, 300, 88, "サービス HUB のデータ", ["integration（Outbox・ジョブ・取込）", "在庫のいまの値・採番の連番・冪等キー",
                                                        "置き場所は未決（N27）"], shape="db", tone="sys")
    f.box(784, 574, 274, 88, "ext", ["顧客が足した項目", "（拡張機構の持ち物）"], shape="db", tone="sys")
    # 自分のスキーマだけを読み書き
    for i, x in ((0, 196), (1, 346), (3, 690), (5, 1008)):
        f.link((x, ab[i].b), (x, sc[i].y), both=True)
    f.link(jgw.bottom, (jgw.cx, 460), (966, 460), (966, sc[5].y), label="仕訳はここだけ", at=(918, 456))
    f.link((540, ctx.b), (540, itg.y), label="すぐに更新", at=(548, 564), anchor="start")
    f.link((250, sc[0].b), (250, hub.y), dash=True, label="確定した分を同期（D-14。線は販売の例）", at=(258, 565), anchor="start")
    f.link(itg.left, hub.right, dash=True)
    f.link(hub.left, (138, hub.cy), (138, 322), dash=True)
    f.text(132, 336, "hub のマスタは", SUB, 400, T, "end")
    f.text(132, 350, "読むだけ", SUB, 400, T, "end")

    # L6・L7・横断
    side(474, 222, "L6 分析・活用", "分析\n（将来）")
    lake = f.box(SX, 508, 170, 154, "データレイク", ["分析用の写し", "S3・Iceberg"], shape="storage", tone="sys", future=True, icon="Amazon S3")
    f.box(SX + 182, 508, SW - 182, 70, "意味の目録", ["Glue Data Catalog", "原本は GitHub（N7）"], shape="app", tone="sys", future=True,
          icon=("AWS Glue", "GitHub"))
    f.box(SX + 182, 592, SW - 182, 70, "DWH・組み込み BI（C-7）", "Redshift Serverless が候補。集計して出す", shape="db", tone="sys", tag="未決 Q-32",
          future=True, icon="Amazon Redshift")
    f.link((236, hub.b), (236, 684), (lake.cx, 684), (lake.cx, lake.b), dash=True, label="分析へコピー", at=(244, 679), anchor="start")
    side(244, 220, "L7 実行基盤", "実行基盤")
    f.box(SX, 276, 296, 46, "本番は AWS（D-12）", "アプリ・拡張・イベント・保存と鍵を載せる", icon="AWS")
    f.box(SX + 306, 276, 194, 46, "PoC 段階は Vercel", "D-12", icon="Vercel")
    f.box(SX, 328, 296, 62, "ECS on Fargate", ["アプリとサービス HUB", "土台は Ubuntu（仮）"], icon=("Amazon ECS", "Ubuntu"))
    f.box(SX + 306, 328, 194, 62, "Lambda", "改修機構", icon="AWS Lambda")
    f.box(SX, 396, 218, 62, "EventBridge・SQS", "イベント（仮置き Q-34）", icon=("Amazon EventBridge", "Amazon SQS"))
    f.box(SX + 228, 396, 272, 62, "S3・Secrets Manager・KMS", "保存と鍵", icon=("Amazon S3", "AWS Secrets Manager", "AWS KMS"))
    side(0, 234, "横断 3 帯", "全部に効く")
    f.box(SX, 30, SW, 44, "A 認証・認可・テナント", "1 L1 で識別 → 2 入口で確定 → 3 L5 で行の権限（RLS）", align="start", shape="auth")
    f.box(SX, 79, SW, 72, "B 監査・記録・法令", ["操作の記録（CloudTrail・TR-73 は候補）", "訂正・削除の履歴（電帳法）", "保存は S3 Object Lock"],
          align="start", shape="app", icon=("AWS CloudTrail", "Amazon S3"))
    f.box(SX, 156, SW, 72, "C 運用", ["ジョブは PostgreSQL の表から", "監視は CloudWatch。課金も計測", "リリースは Actions"],
          align="start", shape="monitor", icon=("PostgreSQL", "Amazon CloudWatch", "GitHub Actions"))
    f.legend(718, {"badge": "テナントを効かせる 3 か所", "shape:external": "外のシステム", "shape:app": "アプリ・処理", "shape:api": "API",
                   "shape:queue": "イベント", "shape:db": "DB", "shape:storage": "ファイル", "shape:auth": "認証", "shape:monitor": "運用",
                   "future": "将来作る（中身は未決 Q-32）", "tag": "未決", "target": "枠に着く線 = 中の全部が相手",
                   "solid": "すぐに呼ぶ・読み書き", "dash": "イベント・同期・配信・コピー"})
    return f.svg()


# ── E-01 システム全体構成（仮案）──
_PLACE = {"pub": WARN, "pri": AC, "iso": DG.NG, "out": M}


def _dot(f, x, y, kind):
    f.marks.append((x - 5, y - 5, x + 5, y + 5, f"置き場所 {x:g},{y:g}"))
    f.front.append(f'<circle cx="{x:g}" cy="{y:g}" r="5" fill="{BG2 if kind == "out" else _PLACE[kind]}" '
                   f'stroke="{_PLACE[kind]}" stroke-width="1.6"/>')


def system_landscape_v2() -> str:
    f = Fig("E01", 800, "システム全体構成の仮案。左に利用者と外のシステム、AWS の中に入口、業務アプリ、サービス HUB、データ、ワーカー、"
                        "保存・横断・分析を置き、データの流れを 13 の番号で示す。右の端の列は開発とリリースの流れ。", width=1684)
    MX, HX, GX, RX = 352, 838, 1238, 1270     # 業務アプリの左の端、サービス HUB の左の端と右の端、保存・横断・分析の左の端
    f.frame(160, 0, 1324, 712, "AWS（本番。D-12）", icon="aws_cloud",
            sub="東京リージョンを想定・単一リージョン。PoC 段階の Vercel はこの図の外")

    def node(x, y, w, h, name, subs=(), place=None, **kw):
        b = f.box(x, y, w, h, name, subs, **{"tone": "sys", **kw})
        if place:
            _dot(f, x + 5, y + 1, place)
        return b
    ext = dict(shape="external", tone="ext")
    user = f.box(0, 40, 140, 56, "利用者", "ブラウザ", glyph="user")
    idp = f.box(0, 112, 140, 56, "顧客の\nID 基盤", "SAML / OIDC", icon="OpenID Connect", **ext)
    api_ex = f.box(0, 184, 140, 148, "API で\nつなぐ相手", ["決済代行", "電子インボイス", "（Peppol）", "行政の電子申請",
                                                       "（将来）", "銀行 API（将来）"], **ext)
    file_ex = f.box(0, 464, 140, 240, "ファイルで\nつなぐ相手", ["顧客の現行システム", "（移行）", "銀行（振込・", "入金明細）",
                                                          "行政（e-Tax・", "eLTAX・e-Gov）", "会計事務所（仕訳）", "取引先（EDI）"], **ext)
    # 入口（VPC の外。NAT だけ公開サブネット）
    cf = node(172, 40, 148, 56, "CloudFront\n+ AWS WAF", "画面の配信・防御", "out", icon=("Amazon CloudFront", "AWS WAF"), shape="api")
    cog = node(172, 112, 148, 56, "Amazon\nCognito", "認証・企業 SSO", "out", icon="Amazon Cognito")
    nat = node(172, 230, 148, 56, "NAT Gateway", ["出力ワーカーの", "外向きの出口"], "pub")
    tr = node(172, 484, 148, 62, "AWS Transfer\nFamily", "SFTP の受け口", "out", icon="AWS Transfer Family", shape="api")
    s3in = node(172, 566, 148, 62, "S3 取込\nバケット", "原本を置く", "out", icon="Amazon S3", shape="storage")
    s3out = node(172, 646, 148, 56, "S3 出力\nバケット", [], "out", icon="Amazon S3", shape="storage")
    alb = node(352, 40, 88, 56, "ALB", "負荷分散", "pub", icon="Elastic Load Balancing")
    agw = node(464, 40, GX - 464, 56, "API ゲートウェイ（自作の薄い層）", "認証の検証・テナント確定・監査・計測", "pri", shape="api")

    # 業務アプリ
    apps = f.target(MX, 122, 454, 200, BG4)
    f.text(362, 142, "業務アプリ（ECS on Fargate）", NAME, 700)
    f.text(362, 159, "コンテナの土台は Ubuntu（仮）", SUB, 400, M)
    _icon(f, "Amazon ECS", apps.r - 32, 128)
    ax = [MX + 10 + i * 148 for i in range(3)]
    node(ax[0], 170, 138, 64, "販売管理", "Python", "pri", shape="app", icon="Python")
    node(ax[1], 170, 138, 64, "生産管理", "Java と仮置き", "pri", shape="app", icon="Java")
    node(ax[2], 170, 138, 64, "HCM", "言語は未確認", "pri", shape="app")
    node(ax[0], 248, 138, 64, "店舗管理\n購買", "有無が未確認", "pri", shape="app", future=True, tag="未決 Q-31")
    extai = node(ax[1], 248, 138, 64, "拡張・AI", ["顧客改修・", "Claude"], "pri", shape="app", icon="Claude")
    acc = node(ax[2], 248, 138, 64, "会計・勤怠ほか", ["勤怠・経費は既存。", "置き場所は未決"], "pri", shape="app", future=True, tag="未決 Q-39")
    lam = node(extai.cx - 110, 344, 220, 60, "Lambda", ["拡張の実行。", "Claude は経路未決"], "out", icon=("AWS Lambda", "Claude"))

    # サービス HUB。左が業務アプリとやり取りする側、右がイベントの側
    _area(f, HX, 122, GX - HX, 200)
    f.text(HX + 10, 142, "サービス HUB（SoE）", NAME, 700)
    f.text(HX + 10, 159, "1 つにまとめて始める（D-22）", SUB, 400, M)
    mdm = node(HX + 8, 170, 176, 64, "ハブサービス（MDM）", ["動くのはここ。", "データはデータ HUB"], "pri", shape="app")
    jgw = node(HX + 8, 248, 176, 64, "仕訳ゲートウェイ", "仕訳の唯一の経路", "pri", shape="api")
    eb = node(HX + 216, 170, 176, 64, "EventBridge\n→SQS", "購読ごとのキュー", "out", shape="queue",
              icon=("Amazon EventBridge", "Amazon SQS"))
    obx = node(HX + 216, 260, 176, 52, "Outbox リレー", "未送信を取り出して送る", "pri", shape="app")

    # データ
    X, Y, DW, DH = MX, 424, GX - MX, 114
    f.use("shape:db")
    f.edge(X, Y, DW, DH, "db")
    f.back.append(DG.shape_svg("db", X, Y, DW, DH, stroke=AC, fill=DG.SYSF, sw=2))
    _icon(f, "Amazon Aurora", X + 14, Y + 14)
    _icon(f, "PostgreSQL", X + 40, Y + 14)
    f.text(X + 70, Y + 30, "Amazon Aurora PostgreSQL", NAME, 700)
    f.text(X + DW - 14, Y + 30, "隔離サブネット", SUB, 400, M, "end")
    f.text(X + 14, Y + 50, "書き込み 1 + 読み取り 1（複数 AZ）。行レベルセキュリティでテナントを分離", SUB, 400, M)
    f.text(X + 14, Y + 68, "hub = データ HUB（SoR）、ほかは各アプリなど（N27）。スキーマ 7 つ（仮）", SUB, 400, M)
    sw = (DW - 28 - 6 * 10) / 7
    for i, nm in enumerate(("hub", "sales", "production", "hcm", "accounting", "integration", "ext")):
        f.box(X + 14 + i * (sw + 10), Y + 77, sw, 26, nm)
    _dot(f, X + 5, Y + 1, "iso")

    # ワーカー
    f.text(MX, 654, "ワーカー（ECS on Fargate）", SUB, 700, M)
    _icon(f, "Amazon ECS", 522, 638, 18)
    imp = node(MX, 566, 270, 62, "取込ワーカー", ["件数・合計を", "照合して登録"], "pri", shape="app")
    job = node(650, 566, 270, 62, "ジョブワーカー", ["締め・集計などの", "非同期の処理"], "pri", shape="batch")
    outw = node(948, 566, GX - 948, 72, "出力・外部連携\nワーカー", ["ファイル生成と", "外部 API 呼び出し"], "pri", shape="app")

    # 保存・横断・分析
    s3ev = node(RX, 40, 200, 58, "S3 証憑・帳票", "バケット（Object Lock）", "out", icon="Amazon S3", shape="storage")
    _area(f, RX, 104, 200, 286, "横断（全体に効く）", fill=BG2)
    for i, (ic, n, t) in enumerate([("AWS CloudTrail", "CloudTrail", "操作の記録"), ("Amazon CloudWatch", "CloudWatch", "監視・ログ"),
                                    ("AWS KMS", "KMS", "暗号鍵"), ("AWS Secrets Manager", "Secrets Manager", "接続情報"),
                                    ("AWS Backup", "Backup", "復元は全テナント単位"), ("Amazon GuardDuty", "GuardDuty", "脅威の検知"),
                                    ("Amazon EventBridge", "EventBridge", "Scheduler: 定期ジョブ"), ("Amazon SES", "SES", "メール送信")]):
        y = 130 + i * 32
        _icon(f, ic, RX + 8, y + 4)
        f.text(RX + 36, y + 13, n, SUB, 700)
        f.text(RX + 36, y + 27, t, SUB, 400, M)
    _area(f, RX, 398, 200, 306, "分析基盤", fill=BG2, dash=True)
    f.text(RX + 190, 418, "未決 Q-32", SUB, 700, WARN, "end")
    lake = node(RX + 8, 440, 184, 66, "S3 データレイク", ["Iceberg + AWS Glue"], "out", shape="storage", future=True, icon=("Amazon S3", "AWS Glue"))
    red = node(RX + 8, 536, 184, 70, "Amazon Redshift\nServerless", "集計済みのデータ", "pri", shape="db", future=True, icon="Amazon Redshift")
    for i, s in enumerate(["組み込み分析の画面は", "API ゲートウェイ経由で", "照会する。BI ツールを", "別に持たない前提"]):
        f.text(RX + 100, 628 + i * 18, s, SUB, 400, T, "middle")

    # 流れ
    num = lambda x, y, n, c=AC: f.mark(x, y, str(n), c)
    f.link(user.right, cf.left); num(156, user.cy - 18, 1)
    f.link(idp.right, cog.left, both=True); num(156, cog.cy - 18, 2)
    f.link(cf.right, alb.left); num(336, cf.cy - 18, 3)
    f.link(alb.right, agw.left)
    f.link((620, agw.b), (620, apps.y))
    f.link((apps.r, mdm.cy), mdm.left, both=True); num(826, mdm.cy - 18, 4)
    f.link((400, apps.b), (400, Y)); num(400, 373, 5)
    f.link((obx.cx, Y), obx.bottom, dash=True); num(obx.cx, 373, 6)
    f.link(obx.top, eb.bottom, dash=True)
    gx = (mdm.r + eb.x) / 2
    f.link(eb.left, (gx, eb.cy), (gx, jgw.cy), jgw.right, dash=True)
    f.link(jgw.left, (acc.r, jgw.cy)); num(826, jgw.cy - 18, 7)
    f.link(extai.bottom, lam.top)
    f.link(file_ex.r and (file_ex.r, tr.cy), tr.left); num(156, tr.cy - 18, 8, WARN)
    f.link((200, tr.b), (200, s3in.y))
    f.link((s3in.r, imp.cy), imp.left); num(336, imp.cy - 18, 9, WARN)
    f.link((imp.cx, imp.y), (imp.cx, Y + DH))
    f.link((job.cx, job.y), (job.cx, Y + DH), both=True)
    f.link((outw.cx, Y + DH), outw.top)
    f.link(outw.bottom, (outw.cx, s3out.cy), s3out.right); num(640, s3out.cy, 10, WARN)
    f.link(s3out.left, (file_ex.r, s3out.cy)); num(156, s3out.cy - 18, 10, WARN)
    f.link((api_ex.r, nat.cy), nat.left, both=True); num(156, nat.cy - 18, 11)
    f.link((780, apps.y), (780, 109), (1254, 109), (1254, 78), (s3ev.x, 78)); num(1010, 109, 12)
    f.link((X + DW, lake.cy), lake.left, dash=True); num(1254, lake.cy - 18, 13)
    f.link(lake.bottom, red.top, dash=True)

    # 開発・リリース
    f.text(1504, 18, "開発・リリース", NAME, 700)
    f.text(1504, 36, "IaC は未決", SUB, 400, WARN)
    dev = [("Docker", "開発環境・Ubuntu", ("Docker", "Ubuntu")), ("GitHub", "原本", "GitHub"),
           ("GitHub Actions", "OIDC で AWS に入る", ("GitHub Actions", "OpenID Connect", "AWS")), ("Amazon ECR", "コンテナイメージ", "Amazon ECR"),
           ("ECS on Fargate", "へ配置", "Amazon ECS")]
    prev = None
    for i, (n, s, ic) in enumerate(dev):
        b = f.box(1504, 50 + i * 141, 180, 96, n, s, icon=ic)
        if prev:
            f.link(prev.bottom, b.top)
        prev = b

    # 凡例（記号は部品、置き場所の点と番号の輪の色はこの図だけ）
    f.legend(732, {"shape:api": "受け口・API", "shape:app": "アプリ・処理", "shape:queue": "イベント", "shape:db": "DB",
                   "shape:storage": "ファイル", "shape:batch": "バッチ", "shape:external": "外のシステム",
                   "future": "未確認・未決", "tag": "未決", "target": "枠に着く線 = 中の全部が相手",
                   "solid": "呼び出し・読み書き・ファイル", "dash": "非同期イベント・分析への抽出"})
    y = 762
    f.text(10, y + 4, "左上の点 = 置き場所", SUB, 700, M)
    x = 150
    for k, s in (("pub", "公開サブネット"), ("pri", "プライベートサブネット"), ("iso", "隔離サブネット"), ("out", "VPC の外")):
        _dot(f, x, y, k)
        f.text(x + 10, y + 4, s, SUB, 400, T)
        x += 30 + len(s) * 12
    x += 30
    f.text(x, y + 4, "番号 = §2 の表の流れ。輪の色:", SUB, 700, M)
    x += 190
    for c, s in ((AC, "ファイル以外"), (WARN, "ファイル")):
        f.front.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{BG2}" stroke="{c}" stroke-width="2.6"/>')
        f.text(x + 14, y + 4, s, SUB, 400, T)
        x += 34 + len(s) * 12
    _layers(f, 762, {"L1", "L2", "GW", "L3", "L4", "L5", "L6", "L7", "X"})
    return f.svg()


# ── A-13 Aurora と Glue への入口と経路 ──
def catalog_entry() -> str:
    f = Fig("A13", 640, "Aurora と Glue Data Catalog への入口は 5 つ。定義の 3 つは GitHub の PR と Actions を通り、"
                        "業務の値と初期移行は GitHub を通らずに製品の入口から Aurora に入る。")
    f.text(0, 16, "入口（何を入れるか）", NAME, 700)
    _area(f, 208, 0, 296, 332, "GitHub（定義の原本と承認）", fill=BG4)
    _icon(f, "GitHub", 414, 4)
    f.frame(520, 0, 564, 556, "AWS（環境ごとのアカウント: 開発・検証・本番）", icon="aws_cloud")
    s1 = f.box(0, 40, 184, 72, "① 構造", ["db/migrations/", "版番号つき SQL", "表・列・制約・RLS・権限"])
    s2 = f.box(0, 120, 184, 72, "② リファレンス値", ["db/reference/*.yaml", "区分・コード体系・税率"])
    s3 = f.box(0, 198, 184, 72, "③ 意味（カタログ）", ["catalog/*.yaml", "用語集・フォーム・参照リンク"])
    pr = f.box(216, 40, 160, 226, "Pull Request", ["①②③ を同じ PR で", "審査する", "Actions validate:", "使い捨ての",
                                                  "PostgreSQL に", "当てて検査", "V1〜V8・SQL の", "静的検査", "CODEOWNERS が", "承認"], icon=("GitHub Actions", "PostgreSQL"))
    dd = f.box(388, 60, 108, 66, "deploy-db", ["マージ後", "①②"])
    sc = f.box(388, 180, 108, 66, "sync-catalog", ["deploy-db の", "後。③"])
    iam = f.box(700, 34, 220, 66, "IAM ロール", ["GitHub の OIDC で引受", "環境ごとに別ロール"], tone="sys",
                icon=("AWS IAM", "GitHub", "OpenID Connect"))

    _area(f, 532, 150, 352, 324, fill=BG2, dash=True)
    f.text(544, 170, "VPC（環境ごと）", NAME, 700)
    f.text(544, 190, "プライベートサブネット", SUB, 700, M)
    f.text(722, 190, "隔離（外と通信しない）", SUB, 700, M)
    mig = f.box(544, 204, 154, 110, "マイグレーション\n用タスク", ["ECS Fargate・", "1 回だけ", "接続情報は", "Secrets Manager"],
                tone="sys", icon=("Amazon ECS", "AWS Secrets Manager"))
    app = f.box(544, 328, 154, 64, "業務アプリ・\nハブサービス", "ECS（図 E-01）", tone="sys", icon="Amazon ECS")
    ing = f.box(544, 404, 154, 62, "取込ワーカー", ["件数と合計を", "照合して登録"], tone="sys")
    aur = f.box(722, 204, 142, 262, "Amazon\nAurora", ["PostgreSQL", "hub / sales", "production", "hcm / ext", "accounting",
                                                    "integration", "ロール: 所有者・", "アプリ・読み取り"], shape="db", tone="sys",
                icon=("Amazon Aurora", "PostgreSQL"))
    glue = f.box(898, 204, 180, 236, "AWS Glue\nData Catalog", ["VPC の外（API で書く）", "技術メタ: 自動検出", "（取り込みはプレビュー）",
                                                            "業務文脈: 用語集・", "フォーム・参照リンク", "（③ で書く）",
                                                            "アカウント ×", "リージョンに 1 つ"], tone="sys", icon="AWS Glue")
    s3b = f.box(544, 484, 154, 66, "S3 取込バケット", ["VPC エンドポイント", "経由"], shape="storage", tone="sys", icon="Amazon S3")

    for i, t in enumerate(["検証・本番は GitHub Environments の", "承認後に動く。OIDC のトークンに", "環境名が入り、ロールを環境ごとに絞る"]):
        f.text(218, 290 + i * 17, t, SUB, 400, M)
    s4 = f.box(0, 325, 184, 70, "④ 業務の値", ["取引先・品目・従業員・伝票", "利用者・外部システム"], tone="ext")
    s5 = f.box(0, 486, 184, 60, "⑤ 初期移行", ["既存アプリ・顧客の旧システム", "一括のファイル"], tone="ext")
    f.text(216, 444, "④⑤ は GitHub を通さない。", NAME, 700, T)
    f.text(216, 463, "（インフラ構成 §6.2: 顧客の値を置かない）", SUB, 400, M)
    f.text(216, 482, "④ は流れ 3〜5、⑤ は流れ 9（インフラ構成 §2）", SUB, 400, M)

    for s in (s1, s2, s3):
        f.link(s.right, (pr.x, s.cy))
    f.link((pr.r, dd.cy), dd.left)
    f.link((pr.r, sc.cy), sc.left)
    f.link(dd.right, (508, dd.cy), (508, 50), (iam.x, 50), label="OIDC で引き受け", at=(604, 44))
    f.link(sc.right, (516, sc.cy), (516, 84), (iam.x, 84))
    f.link((750, iam.b), (750, 130), (680, 130), (680, mig.y), label="ecs:RunTask", at=(688, 145), anchor="start")
    f.link((iam.r, 74), (986, 74), (986, glue.y), label="③ API", at=(992, 150), anchor="start")
    f.link(mig.right, (aur.x, mig.cy))
    f.link((s4.r, app.cy), app.left, label="画面・API（CloudFront → ALB）", at=(360, app.cy - 8))
    f.link(app.right, (aur.x, app.cy))
    f.link(s5.right, (s3b.x, s5.cy), label="ファイル（一括）", at=(360, s5.cy - 8))
    f.link((570, s3b.y), (570, ing.b))
    f.link(ing.right, (aur.x, ing.cy))
    f.link((aur.r, app.cy), (glue.x, app.cy), dash=True)
    f.text(712, 500, "①② はこのタスクが Aurora に当てる: ①DDL → ②upsert", SUB, 400, M)
    f.text(712, 517, "破線 = Glue が Aurora から自動検出（プレビュー）", SUB, 400, M)
    f.legend(574, {"shape:db": "DB", "shape:storage": "ファイルの置き場", "solid": "流し込む経路", "dash": "自動検出（プレビュー・未確認）"})
    _layers(f, 598, {"L5", "L6"})
    return f.svg()


# ── A-14 スキーマ変更を反映する順番 ──
def schema_release() -> str:
    f = Fig("A14", 556, "スキーマ変更を反映する順番。同じ版を開発、検証、本番の順に当て、DB が成功してからカタログを同期する。"
                        "人は PR と環境ごとの承認を受け持つ。本番は全テナントに同時に効く。下は表の変え方の 3 回のリリース。")
    X0, SW = 158, 184
    for i, s in enumerate(["PR", "開発", "検証", "本番", "点検"]):
        f.chevron(X0 + i * SW, X0 + (i + 1) * SW + 4, 0, 30, s, alt=i % 2 == 1)
    lanes = [("人", 76, None), ("GitHub\nActions", 88, "GitHub Actions"), ("Aurora", 76, "Amazon Aurora"),
             ("Glue Data\nCatalog", 72, "AWS Glue")]
    y, top = 38, []
    for i, (n, h, ic) in enumerate(lanes):
        f.lane(y, h, n, head=150, alt=i % 2 == 1, glyph="" if ic else None)
        if ic == "GitHub Actions":       # 名前が 2 段なので、段ごとに置く
            _icon(f, "GitHub", 118, y + h / 2 - 24)
            _icon(f, ic, 118, y + h / 2 + 2)
        elif ic:
            _icon(f, ic, 118, y + h / 2 - 11)
        top.append((y, h))
        y += h
    bx = lambda c: X0 + c * SW + 12
    BW = 162

    def n(c, lane, name, subs=(), **kw):
        y0, h = top[lane]
        return f.box(bx(c), y0 + 7, BW, h - 14, name, subs, **kw)
    h0 = n(0, 0, "アーキ担当・\nスチュワード", "CODEOWNERS で承認")
    h2 = n(2, 0, "検証の承認者", "Environments で承認")
    h3 = n(3, 0, "本番の承認者", "作業の時間帯を決めて承認")
    h4 = n(4, 0, "スチュワード", "登録漏れを直す")
    a0 = n(0, 1, "validate", ["使い捨ての DB に", "全版を当て直す", "V1〜V8 も見る"], icon="PostgreSQL")
    a1 = n(1, 1, "deploy-db（開発）", "main へのマージで自動")
    a2 = n(2, 1, "deploy-db（検証）", "開発で成功した版だけ")
    a3 = n(3, 1, "deploy-db（本番）", "適用前にスナップショット")
    d1 = n(1, 2, "開発の DB", shape="db", tone="sys")
    d2 = n(2, 2, "検証の DB", shape="db", tone="sys")
    d3 = n(3, 2, "本番の DB", "全テナントに同時に効く", shape="db", tone="sys", main=True)
    k1 = n(1, 3, "sync（開発）")
    k2 = n(2, 3, "sync（検証）")
    k3 = n(3, 3, "sync（本番）")
    k4 = n(4, 3, "システムテーブル\nで点検", "フォームの無い表を抜く")
    for h, a in ((h0, a0), (h2, a2), (h3, a3)):
        f.link(h.bottom, (h.cx, a.y))
    for p, q in ((a0, a1), (a1, a2), (a2, a3)):
        f.link(p.right, q.left)
    for a, d, k in ((a1, d1, k1), (a2, d2, k2), (a3, d3, k3)):
        f.link(a.bottom, (a.cx, d.y))
        f.link((a.cx, d.b), (a.cx, k.y))
    f.link(k3.right, k4.left)
    f.link(k4.top, (k4.cx, h4.b), dash=True)

    y += 14
    f.band(0, y, W, 150, BG4)
    f.text(10, y + 22, "表の変え方", NAME, 700)
    f.text(106, y + 22, "1 回のリリースで列を消さない。どの環境でも同じ順で当てる", SUB, 400, M)
    xs = [f.box(10 + i * 268, y + 34, 236, 66, n, s) for i, (n, s) in enumerate([
        ("1 拡張", ["列・表を足す。古い列は残す", "アプリは新旧の両方に書く"]),
        ("2 移行", ["既存の行を小分けに埋め戻す", "読む先を新しい列へ切り替える"]),
        ("3 縮約", ["古い列を消す。全アプリが", "新しい列だけを使ってから"])])]
    for p, q in zip(xs, xs[1:]):
        f.link(p.right, q.left)
    f.text(820, y + 52, "本番で「戻す版」は流さない。", SUB, 400, T)
    f.text(820, y + 68, "誤りは次の版で直す", SUB, 400, T)
    f.text(820, y + 90, "RLS のポリシーは表を作る版に書く", SUB, 400, T)
    f.text(820, y + 112, "1 つの版に 1 つの目的", SUB, 400, T)
    f.H = y + 232
    f.legend(y + 170, {"main": "全テナントに効く所", "shape:db": "DB", "solid": "反映の順", "dash": "点検の結果を人へ返す"})
    _layers(f, y + 192, {"L5", "L6"})
    return f.svg()
