"""ERP 入門（生産管理・メタデータハブ）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
from erp_figs_arch_c import old_icon
from erp_parts import AC, BG2, BG3, BG4, M, NAME, SUB, T, W, WARN, Fig, product_icon

_BD = "var(--border)"


def _line(f, x1, y1, x2, y2, col=M, *, dash=False, sw=1.6):
    """時間の軸の区切りや括弧の線（箱どうしをつながない線）。"""
    d = ' stroke-dasharray="6 4"' if dash else ""
    f.back.append(f'<path d="M{x1:g} {y1:g} L{x2:g} {y2:g}" fill="none" stroke="{col}" stroke-width="{sw}"{d}/>')


# ── B-04 生産管理の業務の流れ（8 工程の全体）──
def seisan_overview() -> str:
    f = Fig("B04", 562, "生産管理の業務の流れ。営業が需要を掴み、生産管理が生産計画と所要量計算を行い、購買・外注の手配と製造指示に分かれ、"
                        "製造が作って実績を記録し、品質・倉庫が検査して入庫し、出荷する。製造の実績は経理の原価計算へ流れる。"
                        "製造の途中でずれが出たら、生産管理の計画へ戻る。")
    lanes = [("営業", 80), ("生産管理", 110), ("購買", 80), ("製造", 80), ("品質・倉庫", 80), ("経理", 80)]
    y, mid = 8, []
    for i, (n, h) in enumerate(lanes):
        f.lane(y, h, n, head=118, alt=i % 2 == 1)
        mid.append(y + h / 2)
        y += h
    mid[1] += 15                                    # 上に戻りの線を通す
    BW, BH = 112, 60

    def n(no, x, lane, name, subs, own=False):
        return f.box(x, mid[lane] - BH / 2, BW, BH, name, subs, num=no, main=own)
    b1 = n(1, 160, 0, "需要を掴む", "受注・内示・予測")
    b2 = n(2, 240, 1, "生産計画", ["いつ・いくつ", "作るか"], True)
    b3 = n(3, 372, 1, "所要量計算", ["何がいくつ", "足りないか"], True)
    b4a = n(4, 504, 2, "購買・外注\nの手配", "買う・外に出す")
    b4b = n(4, 504, 1, "製造指示", "社内で作る", True)
    b5 = n(5, 638, 3, "製造と記録", ["着手・完了・", "不良を記録"], True)
    b6 = n(6, 772, 4, "検査・入庫", "合否と保管", True)
    b7 = n(7, 870, 0, "出荷", ["倉庫・営業", "以後は販売管理"])
    b8 = n(8, 930, 5, "原価計算", "会計の仕訳へ")

    s = f.start(138, b1.cy)
    f.link(s.right, b1.left)
    f.link(b1.bottom, (b1.cx, b2.cy), b2.left)
    f.link(b2.right, b3.left)
    f.link(b3.right, b4b.left)
    f.link(b3.right, (b4a.x - 10, b3.cy), (b4a.x - 10, b4a.cy), b4a.left, join=True)
    gx = b5.x - 11
    f.link(b4b.right, (gx, b4b.cy), (gx, b5.cy), b5.left)
    f.link(b4a.right, (gx, b4a.cy), (gx, b5.cy), b5.left, join=True)
    f.link(b5.right, (b6.x - 11, b5.cy), (b6.x - 11, b6.cy), b6.left)
    f.link(b6.right, (b7.cx, b6.cy), b7.bottom)
    f.link(b7.right, f.end(b7.r + 30, b7.cy).left)
    f.link(b5.bottom, (b5.cx, b8.cy), b8.left, label="実績（材料・時間・完成数）", at=((b5.cx + b8.x) / 2, b8.cy - 7))
    f.link(b8.right, f.end(1070, b8.cy).left)
    yb = 106
    f.link(b5.top, (b5.cx, yb), (b2.cx, yb), b2.top, dash=True,
           label="ずれを見つけて計画へ戻す（生産統制）", at=((b2.cx + b5.cx) / 2, yb - 6))
    f.legend(540, {"badge": "下の表の番号", "start": "始まり", "end": "終わり",
                   "main": "太い枠 = 生産管理の仕事（ほかは隣の業務）", "solid": "仕事の流れ", "dash": "戻り"})
    return f.svg()


# ── B-05 生産形態と、注文を受ける位置 ──
def seisan_types_v2() -> str:
    f = Fig("B05", 336, "生産形態の比較。設計、材料の調達、部品の加工、組立、出荷の 5 段階のうち、見込生産は組立までを注文の前に済ませ、"
                        "受注生産は材料の調達まで、受注仕様組立は部品の加工までを先に済ませる。個別受注設計は注文を受けてから設計を始める。"
                        "注文の位置が右にあるほど、顧客が待つ時間は短く、売れ残る危険は大きい。")
    X0, SW, RH = 172, 146, 58
    f.text(8, 25, "生産形態", NAME, 700)
    for i, s in enumerate(["設計", "材料の調達", "部品の加工", "組立", "出荷"]):
        f.chevron(X0 + i * SW, X0 + (i + 1) * SW + 5, 4, 34, s, alt=i % 2 == 1)
    f.text(918, 25, "先に持っておくもの", NAME, 700)
    rows = [("見込生産", "MTS", 4, "製品の在庫"), ("受注生産", "MTO", 2, "材料の在庫"),
            ("受注仕様組立", "CTO", 3, "部品・ユニットの在庫"), ("個別受注設計", "ETO", 0, "持たない")]
    for r, (name, en, pre, stock) in enumerate(rows):
        y = 50 + r * RH
        f.band(0, y - 4, W, RH - 4, BG4 if r % 2 == 0 else BG2)
        f.text(8, y + 20, name, NAME, 700)
        f.text(8, y + 38, en, SUB, 400, M)
        ox = X0 + pre * SW
        if pre:
            f.box(X0 + 4, y + 2, ox - 24 - X0 - 4, 42, "見込みで先に済ませる")
        x1 = ox + 24
        f.box(x1, y + 2, X0 + 5 * SW - x1, 42, "注文を受けてから", tone="sys", main=True)
        f.front.append(f'<rect x="{ox - 21:g}" y="{y + 13:g}" width="42" height="20" rx="10" fill="{BG2}" '
                       f'stroke="{WARN}" stroke-width="1.8"/>')
        f.marks.append((ox - 21, y + 13, ox + 21, y + 33, "札 注文"))
        f.text(ox, y + 27.5, "注文", SUB, 700, T, "middle")
        f.text(918, y + 28, stock, NAME, 400)
    f.text(8, 304, "← 注文が左にあるほど: 顧客が待つ時間は長いが、売れ残る危険は小さい", NAME, 700, M)
    f.text(W - 8, 304, "右にあるほど: 待つ時間は短いが、売れ残る危険は大きい →", NAME, 700, M, "end")
    return f.svg()


# ── B-06 生産管理システムの機能の全体図 ──
def seisan_functions_v2() -> str:
    f = Fig("B06", 560, "生産管理システムの機能の全体図。定義する段に品目、部品表、工順、設備とカレンダー。計画する段に需要と生産計画、"
                        "所要量計算、負荷と日程計画。指示して記録する段に製造指図、購買・外注の手配、実績の収集、在庫・現品、品質検査。"
                        "評価する段に原価と進捗・予実の表示。中核は部品表、所要量計算、製造指図、実績の収集、原価の 5 つ。"
                        "記録した実績と在庫は、次の計画の入力になる。")
    BX, BR = 168, 832                       # 機能を置く左右の端
    RB, NX = 840, 872                       # 段の右端と、つながる相手の左端
    bands = [("定義する", "何を、どう作るか", 30, 80, 150,
              [(1, "品目", 0), (2, "部品表（BOM）", 1), (3, "工順", 0), (4, "設備・カレンダー", 0)],
              [("共有する層", "品目の番号・名称")]),
             ("計画する", "いつ・何を・いくつ", 140, 80, 150,
              [(5, "需要と生産計画", 0), (6, "所要量計算（MRP）", 1), (7, "負荷・日程計画", 0)],
              [("販売管理", "受注・内示")]),
             ("指示して記録する", "確定と、起きた事実", 256, 136, 121,
              [(8, "製造指図", 1), (9, "購買・外注の手配", 0), (10, "実績の収集", 1), (11, "在庫・現品", 0), (12, "品質検査", 0)],
              [("仕入先・外注先", "注文・納入"), ("現場の端末・MES", "作業の実績"), ("共有する層", "在庫")]),
             ("評価する", "いくら・予定との差", 422, 80, 150,
              [(13, "原価", 1), (14, "進捗・予実の表示", 0)],
              [("会計", "原価の仕訳")])]
    f.text(NX, 18, "つながる相手", NAME, 700)
    for k, (title, cap, y, h, bw, funcs, near) in enumerate(bands):
        f.band(1, y, RB - 1, h, BG4, _BD)
        cy = y + h / 2
        f.text(16, cy - 3, title, NAME, 700)
        f.text(16, cy + 15, cap, SUB, 400, M)
        gap = (BR - BX - len(funcs) * bw) / (len(funcs) + 1)
        for i, (no, name, core) in enumerate(funcs):
            f.box(BX + gap * (i + 1) + bw * i, cy - 21, bw, 46, name, num=no, main=bool(core))
        nh = 40
        top = cy - (len(near) * nh + (len(near) - 1) * 4) / 2
        for j, (who, what) in enumerate(near):
            b = f.box(NX, top + j * (nh + 4), 210, nh, who, what)
            f.link((RB, b.cy), b.left, head=False)
    for a, b in zip(bands, bands[1:]):
        f.link((64, a[2] + a[3]), (64, b[2]))
    f.link((372, 256), (372, 220), dash=True)
    f.text(384, 242, "記録した実績と在庫が、次の計画の入力になる（記録が違えば、計画も違う）", SUB, 700, T)
    f.legend(538, {"badge": "§2.2 の表の番号", "main": "太い枠 = 中核の 5 機能", "solid": "段の順（矢印なしはつながり）",
                   "dash": "次の計画への戻り"})
    return f.svg()


# ── B-07 所要量計算: 出荷日からさかのぼる ──
def mrp_backward_v2() -> str:
    f = Fig("B07", 244, "所要量計算の例。製品 A を第 5 週に 100 個出荷するには、組立に 1 週かかるので第 4 週に着手する。"
                        "部品 B と部品 C は第 4 週に揃っている必要があり、納入に 2 週かかる B は第 2 週に 150 個、"
                        "1 週かかる C は第 3 週に 100 個を発注する。")
    X0, WK = 326, 148
    w4, w5 = X0 + 3 * WK, X0 + 4 * WK
    for i in range(5):
        f.band(X0 + i * WK, 2, WK, 238, BG4 if i % 2 == 0 else BG2)
        f.text(X0 + (i + .5) * WK, 22, f"第 {i + 1} 週", NAME, 700, T, "middle")
    f.text(8, 22, "部品表（親と子の数）", NAME, 700)
    f.text(X0 + 2 * WK, 48, "← 出荷日からさかのぼって決める", SUB, 700, M, "middle")
    a = f.box(8, 58, 186, 42, "製品 A", "100 個を出荷", main=True)
    b = f.box(44, 112, 150, 42, "部品 B　× 2", "手持 50")
    c = f.box(44, 166, 150, 42, "部品 C　× 1", "手持 20・発注残 30")
    f.link((24, a.b), (24, b.cy), b.left, head=False)
    f.link((24, a.b), (24, c.cy), c.left, head=False, join=True)
    f.box(w4 + 3, a.y + 4, WK - 6, 34, "組立に 1 週", tone="sys")
    f.box(X0 + WK + 3, b.y + 4, 2 * WK - 6, 34, "納入まで 2 週", tone="sys")
    f.box(X0 + 2 * WK + 3, c.y + 4, WK - 6, 34, "納入まで 1 週", tone="sys")
    for x, cy, s in [(X0 + WK, b.cy, "150 個発注"), (X0 + 2 * WK, c.cy, "100 個発注")]:
        f.front.append(f'<circle cx="{x:g}" cy="{cy:g}" r="5" fill="{AC}"/>')
        f.text(x - 10, cy + 5, s, NAME, 700, AC, "end")
    _line(f, w5, 34, w5, 232, T, sw=2)
    f.text(w5 + 8, a.cy + 5, "出荷日", NAME, 700)
    _line(f, w4, 58, w4, 232, WARN, dash=True, sw=2)
    f.text(w4 - 8, 230, "A の着手日 ＝ B と C が揃っているべき日", NAME, 700, T, "end")
    return f.svg()


# ── B-08 製造指図の状態遷移 ──
def order_states_v2() -> str:
    f = Fig("B08", 344, "製造指図の状態遷移。作成、見積、日程確定までは現場に出す前で、人が見直せる。リリース、着手、完了報告は現場で進行中で、"
                        "実績を積み、原則見直さない。終了で実際原価が確定し、以後は原価を計上できない。")
    BW, BH = 196, 60
    XS = [262, 534, 806]
    for i, (a, b, y) in enumerate([("現場に出す前", "人が見直せる", 0), ("現場で進行中", "実績を積む。原則見直さない", 116),
                                   ("締め", "原価が確定する", 232)]):
        f.band(0, y, W, 80, BG4 if i % 2 == 0 else BG2)
        f.text(12, y + 37, a, NAME, 700)
        f.text(12, y + 56, b, SUB, 400, M)

    def st(col, row, name, subs):
        return f.box(XS[col], 10 + row * 116, BW, BH, name, subs)
    s1 = st(0, 0, "作成", ["手で作る／", "計算の案を確定"])
    s2 = st(1, 0, "見積", ["材料の予定が立つ", "見積原価を計算"])
    s3 = st(2, 0, "日程確定", ["着手日・完了日を", "決める"])
    s4 = st(0, 1, "リリース", ["現場へ出す", "作業票を印刷"])
    s5 = st(1, 1, "着手", ["材料・時間の", "消費を計上できる"])
    s6 = st(2, 1, "完了報告", ["完成品の在庫が", "増える"])
    s7 = st(0, 2, "終了", ["実際原価が確定", "以後は計上不可"])

    def go(p, q, label):
        f.link(p.right, q.left, label=label, at=((p.r + q.x) / 2 - 3, p.cy - 8))
    f.link(f.start(236, s1.cy).right, s1.left)
    go(s1, s2, "見積もる")
    go(s2, s3, "日程決め")
    go(s4, s5, "着手する")
    go(s5, s6, "完成を報告")
    for p, q, label in [(s3, s4, "区切り 1: 指図をリリースして現場に出す"), (s6, s7, "区切り 2: 指図を終了して原価を確定する")]:
        ym = q.y - 14
        f.link(p.bottom, (p.cx, ym), (q.cx, ym), q.top, label=label, at=((p.cx + q.cx) / 2, ym - 6))
    f.link(s7.right, f.end(s7.r + 44, s7.cy).left)
    f.legend(330, {"start": "始まり", "end": "終わり", "solid": "次の状態へ（線の上はきっかけ）"})
    return f.svg()


# ── B-09 原価の流れ ──
def cost_flow_v2() -> str:
    f = Fig("B09", 218, "原価の流れ。材料費、労務費、間接費が仕掛品に集まり、完了報告で製品になり、出荷で売上原価になる。"
                        "仕掛品と製品はまだ売れていない在庫で会社の資産、売上原価は売れた分の費用。月末に完成していない分は仕掛品の金額として残る。")
    src = [f.box(4, 26 + i * 58, 262, 48, n, s, glyph=g) for i, (n, s, g) in enumerate([
        ("材料費", "材料の消費実績 × 単価", "goods"), ("労務費", "作業時間の実績 × 時間単価", "user"),
        ("間接費", "家賃・償却・電気代などを配賦", "factory")])]
    cy = src[1].cy
    wip = f.box(348, cy - 33, 204, 66, "仕掛品", ["作りかけの在庫", "（工場の中）"], main=True)
    fin = f.box(640, cy - 33, 184, 66, "製品", ["完成した在庫", "（倉庫の中）"])
    cogs = f.box(896, cy - 33, 184, 66, "売上原価", ["売れた分の", "費用"])
    for i, b in enumerate(src):
        f.link(b.right, (312, b.cy), (312, cy), wip.left, join=i != 1)
    f.link(wip.right, fin.left, label="完了報告", at=((wip.r + fin.x) / 2 - 3, cy - 8))
    f.link(fin.right, cogs.left, label="出荷", at=((fin.r + cogs.x) / 2 - 3, cy - 8))
    for x1, x2, s in [(wip.x, fin.r, "まだ売れていない ＝ 会社の資産（在庫）"), (cogs.x, cogs.r, "売れた ＝ 費用")]:
        f.back.append(f'<path d="M{x1:g} 46 V36 H{x2:g} V46" fill="none" stroke="{AC}" stroke-width="1.8"/>')
        f.text((x1 + x2) / 2, 26, s, NAME, 700, AC, "middle")
    f.text(348, 182, "月末にまだ完成していない分は、仕掛品の金額として残る", NAME, 700)
    f.text(348, 204, "実績の入力が締めに間に合わないと、この金額と月の利益が狂う", SUB, 400, M)
    return f.svg()


# ── B-13 メタデータハブの全体像 ──
def hub_overview() -> str:
    f = Fig("B13", 586, "メタデータハブの全体像。管理者がデータのある場所（S3・Redshift・MSK・DynamoDB・SageMaker AI などの AWS のサービスと、Snowflake・Databricks の外部カタログ）をつなぎ、"
                        "自動検出と定期同期で AWS Glue Data Catalog に情報が集まる。データスチュワードが業務の意味を足し、"
                        "人の分析担当と AI エージェントが同じカタログから探す。AI エージェント（Claude Code）は見本の SQL を Athena で実行して答える。")
    f.band(0, 0, W, 132, BG4)
    f.band(0, 462, W, 90, BG4)
    adm = f.box(10, 33, 208, 66, "管理者", ["場所をつなぐ", "権限とひな形を決める"], glyph="user")
    aws = f.box(300, 12, 366, 108, "AWS のサービス", ["Amazon S3・Amazon Redshift", "Amazon DynamoDB", "Amazon MSK（Kafka のトピック）", "Amazon SageMaker AI など"],
                icon=("AWS", "Amazon S3", "Amazon Redshift", "Amazon DynamoDB"))
    ext = f.box(694, 12, 386, 108, "外部のカタログ", ["Snowflake Horizon Catalog", "Databricks Unity Catalog", "読み取り用の認証情報は AWS Secrets Manager"],
                icon="AWS Secrets Manager")
    f.band(268, 176, 814, 246, f"color-mix(in srgb,{AC} 5%,{BG3})", AC)
    stw = f.box(10, 230, 208, 80, "データ\nスチュワード", ["業務に詳しい人", "説明・用語を書く"], glyph="user")
    XS = [280, 479, 678, 877]
    BW, by, bh = 193, 224, 92
    biz = f.box(XS[0], by, BW, bh, "ビジネスメタデータ", ["説明・用語集・フォーム", "例: 純売上高の定義"])
    tec = f.box(XS[1], by, BW, bh, "テクニカルメタデータ", ["スキーマ・パーティション数", "自動で入る（手で書かない）"])
    lin = f.box(XS[2], by, BW, bh, "リネージ", ["どの列を、どのジョブで", "加工したか。OpenLineage で", "dbt・Airflow からも取り込む"])
    ref = f.box(XS[3], by, BW, bh, "参照リンク", ["手順書の場所を指す", "見本の SQL（Golden query）"])
    f.box(XS[1], 334, 2 * BW + 6, 76, "システムテーブル（SQL で点検する）",
          ["S3 Tables の読み取り専用の Iceberg", "例: 持ち主フォームの無い表、PII に書いたジョブ"], icon="Amazon S3")
    f.text(314, 202, "AWS Glue Data Catalog", NAME, 700, AC)
    f.front.append(product_icon("AWS Glue", 282, 185, 24))
    f.box(10, 474, 208, 66, "利用者", ["人も AI エージェントも", "同じカタログから探す"], glyph="user")
    ana = f.box(300, 474, 366, 66, "分析担当（人）", ["業務の言葉で探す（net revenue）", "認定済みの表と参照リンクの 2 件"], glyph="user")
    ai = f.box(694, 474, 386, 66, "AI エージェント（Claude Code）", ["見本の SQL を Athena で実行して集計し、", "根拠を添えて答える"],
               icon=("Claude", "Amazon Athena"))
    f.link(adm.right, aws.left, label="① Connect", at=((adm.r + aws.x) / 2 - 3, adm.cy - 8))
    f.link(stw.right, (XS[0], stw.cy))
    f.text(244, stw.cy - 26, "②", NAME, 700, T, "middle")
    f.text(244, stw.cy - 8, "Enrich", SUB, 700, T, "middle")
    f.link((tec.cx, aws.b), tec.top, label="自動検出（数分で反映）", at=(tec.cx + 8, 158), anchor="start")
    f.link((lin.cx, ext.b), lin.top, label="接続して定期同期（デモは毎日）", at=(lin.cx + 8, 158), anchor="start")
    f.link((biz.cx - 30, biz.b), (biz.cx - 30, ana.y), label="③ Discover", at=(biz.cx - 22, 448), anchor="start")
    f.link((ref.cx, ref.b), (ref.cx, ai.y), label="④ Power Agents", at=(ref.cx - 8, 448), anchor="end")
    f.text(W / 2, 574, "カタログに入るのはメタデータだけ。データを読む権限は、元のサービス（Amazon MSK・AWS Lake Formation）の側で管理する",
           NAME, 700, T, "middle")
    return f.svg()


# ── B-14 デモの流れ ──
def _lane(f, y, h, name, icons, head, alt):
    """製品が受け持つ横の帯。見出しは製品のアイコンと名前。"""
    f.back.append(f'<rect x="0" y="{y:g}" width="{W}" height="{h:g}" fill="{BG4 if alt else BG2}" stroke="{_BD}"/>'
                  f'<rect x="0" y="{y:g}" width="{head:g}" height="{h:g}" fill="{BG4}" stroke="{_BD}"/>')
    cy, ns = y + h / 2, name.split("\n")
    for k, ic in enumerate(icons):
        f.front.append(product_icon(ic, 6, cy - len(icons) * 12.5 + 1.5 + k * 25))
    for k, s in enumerate(ns):
        f.text(32, cy + 5 + (k - (len(ns) - 1) / 2) * 17, s, NAME, 700)


def claude_demo() -> str:
    f = Fig("B14", 424, "デモ: Claude Code が先四半期の純売上高を地域別に答えるまで。質問を受け、カタログの使い方を書いたスキルを読み、"
                        "AWS CLI で Glue Data Catalog を検索して候補 4 つから財務部門が認定した表を選び、詳細と参照リンクの見本の SQL を読み、Athena で集計して、根拠を添えて答える。")
    y, mid = 2, []
    for i, (n, h, ics) in enumerate([("分析担当", 100, ()), ("Claude Code\n（AI）", 92, ("Claude",)),
                                     ("Glue\nData Catalog", 92, ("AWS Glue",)), ("S3 と\nAthena", 92, ("Amazon S3", "Amazon Athena"))]):
        if ics:
            _lane(f, y, h, n, ics, 140, i % 2 == 1)
        else:
            f.lane(y, h, n, head=140)
        mid.append(y + h / 2)
        y += h
    X = [146 + i * 117 for i in range(8)]

    def n(no, col, lane, name, subs, w=106, h=58, **kw):
        return f.box(X[col], mid[lane] - h / 2, w, h, name, subs, num=no, **kw)
    q = f.box(176, mid[0] - 29, 250, 58, "CEO からの質問", "「先四半期の純売上高を地域別に」", num=1)
    s2 = n(2, 1, 1, "スキルを読む", ["カタログの", "使い方"])
    s3 = n(3, 2, 2, "候補を探す", ["AWS CLI で", "SearchAssets", "net revenue"], w=132, h=74, icon="AWS")
    sel = f.box(X[3], mid[1] - 29, 106, 58, "候補を選ぶ", ["4 つのうち", "3 つを見送り"], main=True)
    s4 = n(4, 4, 2, "詳細を見る", ["GetAsset", "認定・持ち主"])
    s5 = n(5, 5, 3, "参照リンク", ["見本の SQL", "を読む", "（S3）"], h=74, icon="Amazon S3")
    s6 = n(6, 6, 3, "集計する", ["Athena で", "見本の SQL", "を実行"], h=74, icon="Amazon Athena")
    ans = f.box(496, mid[0] - 37, 534, 76, "根拠を添えた回答（マーケットプレイス経由の注文を除く）",
                ["北米 940 万・欧州 670 万・アジア太平洋 380 万・中南米 190 万ドル", "合計 2,180 万ドル（2026 年第 3 四半期。数字はデモ用）"],
                num=7, main=True, icon="Claude")
    f.link(f.start(154, q.cy).right, q.left)
    f.link((200, q.b), (200, s2.cy), s2.left)
    f.link(s2.right, (s3.cx, s2.cy), s3.top)
    f.link(s3.right, (sel.cx, s3.cy), sel.bottom)
    f.link(sel.right, (s4.cx, sel.cy), s4.top)
    f.link(s4.right, (s5.cx, s4.cy), s5.top)
    f.link(s5.right, s6.left)
    f.link(s6.top, (s6.cx, ans.b))
    f.link(ans.right, f.end(1060, ans.cy).left)
    tx = s4.cx + 14
    for i, (s, wt) in enumerate([("採用: prod_txn_fact_v2", 700), ("財務部門が認定した表", 400), ("名前に revenue は無い", 400)]):
        f.text(tx, mid[1] - 14 + i * 18, s, SUB, wt, T)
    f.legend(402, {"badge": "デモの順番", "start": "始まり", "end": "終わり", "main": "この図の要（認定で選ぶ・根拠を添える）",
                   "solid": "次の手順"})
    return f.svg()


# ── B-15 エージェントのためのデータ基盤 ──
def agent_foundation() -> str:
    f = Fig("B15", 598, "エージェントのためのデータ基盤（AWS ブログ 2026-12-15）。データベース、分析、ビジネスの文脈の 3 分野の機能と状態"
                        "（一般提供・プレビュー・予定）と、GrowthNow で当たる場所（筆者の考え）。"
                        "Aurora（PostgreSQL・MySQL）、S3 Tables、Glue、Athena、DuckDB、EMR、Redshift、AWS Context が出る。")
    XS, BW = [156, 466, 776], 302
    f.box(156, 2, 922, 52, "記事の問題意識: エージェントは人と違う使い方をする",
          "マシンの速さで DB を作りスキーマを変える・1 つの質問が数百のクエリになり得る・データの意味を知る必要がある")
    heads = [("データベース", "Aurora をエージェント対応に", "Amazon Aurora"), ("分析", "DuckDB で速く・安く", "Amazon Athena"),
             ("ビジネスの文脈", "AWS Context で意味を共有", "AWS")]
    PG = ("Amazon Aurora", "PostgreSQL")
    # 機能・状態・補い・アイコン
    cols = [[("データベースのブランチング", "プレビュー", "（Aurora PostgreSQL）", PG), ("データグループ", "プレビュー", "（Aurora PostgreSQL）", PG),
             ("データベースクラスターグループ", "プレビュー", "（Aurora MySQL）", ("Amazon Aurora", "MySQL")),
             ("S3 Tables との統合", "プレビュー", "。Iceberg へ継続して複製\nGlue データカタログで見つかる", ("Amazon S3", "AWS Glue"))],
            [("DuckDB を搭載した Athena", "プレビュー", "", "Amazon Athena"), ("DuckDB Scales", "プレビュー", "", ()),
             ("EMR・Redshift への組み込み", "予定", "", "Amazon Redshift")],
            [("AWS Context", "一般提供", "（東京には無い）", "AWS"), ("使うほど賢くなる", "一般提供", "", ()),
             ("IAM の継承・根拠の追跡", "一般提供", "", "AWS IAM"),
             ("オントロジー・他社カタログ・自動検出", "プレビュー", "（Snowflake・Databricks）", ()), ("Context for Code", "予定", "", ())]]
    for x, (name, sub, ic), items in zip(XS, heads, cols):
        h = f.box(x, 80, BW, 52, name, sub, icon=ic, tone="sys")
        f.link((h.cx, 54), h.top)
        for i, (n, state, more, ics) in enumerate(items):
            b = f.box(x, 144 + i * 60, BW, 54, n, (state + more).split("\n"), icon=ics,
                      main=state == "一般提供", future=state == "予定")
            if n.startswith("DuckDB"):          # Athena のアイコンがあるときは、その右に並べる
                old_icon(f, "duckdb", "DuckDB", b.x + (32 if ics else 6), b.cy - 11)
    f.text(8, 162, "機能と状態", NAME, 700)
    f.text(8, 474, "GrowthNow で", NAME, 700)
    f.text(8, 494, "当たる場所", NAME, 700)
    f.text(8, 514, "（筆者の考え）", SUB, 400, M)
    f.band(0, 448, W, 90, BG4)
    for x, (name, subs, ics) in zip(XS, [
            ("テナントの分け方の候補", ["Claude Code に本番の分離コピーを渡す", "Aurora から分析基盤へ抽出する方式の候補"], ("Claude", "Amazon Aurora")),
            ("分析基盤の比較の候補", ["今の仮置きは S3（Iceberg）+ Redshift", "多数のクエリの費用は試算なし"], ("Amazon S3", "Amazon Redshift")),
            ("東京に無いことが先の課題", ["知識は Git の Markdown で持つ今の形", "顧客ごとの用語は製品の中に持つ"], ())]):
        f.box(x, 460, BW, 66, name, subs, icon=ics)
    f.legend(566, {"main": "一般提供", "future": "予定", "solid": "問題意識に対する分野"})
    x = 420
    f.front.append(f'<rect x="{x}" y="558" width="26" height="16" rx="3" fill="{BG2}" stroke="{M}" stroke-width="1.2"/>')
    f.text(x + 32, 570, "プレビュー（仕様が変わり得る）", SUB, 400)
    return f.svg()
