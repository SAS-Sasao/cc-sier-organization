"""ERP 入門（01・03・04・06）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
from erp_parts import AC, BG2, BG3, BG4, DG, M, NAME, SUB, T, W, WARN, Fig, tw


# ── ERP が解くこと（図 B-01）──
def erp_solves() -> str:
    f = Fig("IA1", 352, "ERP が解くこと。受注を 1 回だけ入力して 1 件のデータにすると、営業・在庫・会計・経営がそれぞれの見方で同じデータを見る。")
    src = f.box(10, 104, 260, 72, "受注を 1 回だけ入力", "入力する人も、入力する場所も 1 つ", glyph="user")
    db = f.box(380, 80, 270, 120, "同じ 1 件のデータ", ["見え方は部門ごとに違うが、", "元になっているデータは同じ"], shape="db", tone="sys")
    f.use("shape:db")
    views = [f.box(820, 6 + i * 72, 254, 52, n, s) for i, (n, s) in enumerate([
        ("営業", "受注残として見える"), ("在庫", "引当がかかる"), ("会計", "売掛金が立つ"), ("経営", "売上見込みに反映")])]
    f.link(src.right, db.left, label="記録する", at=(325, 132))
    bus = 796
    f.link(db.right, (bus, db.cy), head=False)
    f.link((bus, views[0].cy), (bus, views[3].cy), head=False, join=True)
    for v in views:
        f.link((bus, v.cy), v.left)
    f.text(723, db.cy - 9, "同じデータを見る", SUB, 400, T, "middle")
    f.band(10, 292, 1064, 30, f"color-mix(in srgb,{WARN} 9%,{BG3})")
    f.text(W / 2, 312, "これが無いと、二重入力・数字の不一致・月次の遅れが起きる", NAME, 700, T, "middle")
    f.legend(342, {"shape:db": "データ（DB）", "solid": "記録する・見る"})
    return f.svg()


# ── 会計への仕訳の出どころ（図 B-02）──
def journal_sources() -> str:
    f = Fig("IA2", 356, "会計への仕訳の出どころ。既存アプリの販売管理の売上と生産管理の原価、既存のサービスを使う経費管理の費用と、勤怠・給与の人件費が、"
                        "会計の総勘定元帳へ集まり、試算表と決算書になる。販売・生産・経費・勤怠は既存システム連携で、給与の扱いは未決（Q-30）。")
    f.band(0, 0, 560, 150, BG4)
    f.band(0, 166, 560, 150, BG4)
    f.text(16, 23, "既存アプリ", NAME, 700)
    f.text(104, 23, "仕訳の IF は「モジュール間」でなく「既存システム連携」（Q-30）", SUB, 400, T)
    f.text(16, 189, "既存のサービスと HCM", NAME, 700)
    f.text(16 + tw("既存のサービスと HCM", NAME) + 14, 189, "経費・勤怠は既存のサービス（D-27）、給与は HCM（扱いは未決 Q-30）", SUB, 400, T)
    src = [f.box(16, y, 210, 48, n, s) for y, n, s in [
        (36, "販売管理", "売上計上"), (92, "生産管理", "原価計上"), (202, "経費管理", "費用計上"), (258, "勤怠 → 給与", "人件費")]]
    gl = f.box(628, 122, 214, 94, "会計（GL）", ["総勘定元帳", "追記のみ・締めでロック"], main=True)
    bus = 590
    for b in src:
        f.link(b.right, (bus, b.cy), head=False)
    f.link((bus, src[0].cy), (bus, src[3].cy), head=False, join=True)
    f.link((bus, gl.cy), gl.left, join=True)
    f.text(400, src[0].cy - 8, "仕訳（既存システム連携）", SUB, 400, T, "middle")
    f.text(400, src[2].cy - 8, "仕訳（経費は既存システム連携）", SUB, 400, T, "middle")
    out = [f.box(906, y, 168, 50, n, s) for y, n, s in [(98, "試算表", "締めた結果"), (190, "決算書", "年度の確定")]]
    b2 = 874
    f.link(gl.right, (b2, gl.cy), head=False)
    f.link((b2, out[0].cy), (b2, out[1].cy), head=False, join=True)
    for o in out:
        f.link((b2, o.cy), o.left)
    f.legend(340, {"main": "仕訳が集まる所", "solid": "仕訳・数字の流れ"})
    return f.svg()


# ── 消費税と仕入税額控除（図 B-03）──
def tax_credit() -> str:
    f = Fig("IA3", 224, "納付する消費税額の計算。売上時に受け取った消費税から、仕入等で支払った消費税を差し引いた残りを納める。"
                        "この差し引きが仕入税額控除で、受けるにはインボイスの保存が必要。")
    a = f.box(10, 10, 280, 72, "売上時に受け取った消費税", "売った分")
    b = f.box(354, 10, 326, 72, "仕入等で支払った消費税", ["買った分。これを差し引くのが", "「仕入税額控除」"], main=True)
    c = f.box(744, 10, 330, 72, "納付する税額", "差し引いた残り")
    f.text((a.r + b.x) / 2, a.cy + 8, "−", 26, 700, M, "middle")
    f.text((b.r + c.x) / 2, a.cy + 8, "＝", 22, 700, M, "middle")
    inv = f.box(404, 126, 226, 56, "インボイスの保存", "控除を受ける条件", shape="document")
    f.use("shape:document")
    f.link(inv.top, (inv.cx, b.b), dash=True, label="保存が必要", at=(inv.cx + 10, 108), anchor="start")
    f.text(660, 150, "インボイスが無い仕入れ・経費は、", SUB, 700, WARN)
    f.text(660, 169, "原則として控除できない（国税庁）", SUB, 700, WARN)
    f.legend(208, {"shape:document": "書類", "main": "控除される分", "dash": "控除の条件"})
    return f.svg()


# ── 価格と業務範囲の位置（図 Y-02）──
def price_position() -> str:
    f = Fig("IA4", 487, "価格と業務範囲の位置。縦軸が月額、横軸がカバーする業務範囲。D365 Business Central の 3 プランは公式の価格、"
                        "現状クラウドサービスと GrowthNow の目標はブループリントの値。GrowthNow の目標は Premium の約 2 分の 1。")
    PL, PW, PT, PH, YMAX = 90, 954, 36, 300, 18000
    px = lambda r: PL + r * PW
    py = lambda v: PT + PH - v / YMAX * PH
    f.text(10, 16, "月額（円 / ユーザー）", NAME, 700)
    for v in (0, 4000, 8000, 12000, 16000):
        dash = "" if v == 0 else ' stroke-dasharray="3 5"'
        f.back.append(f'<line x1="{PL}" y1="{py(v):g}" x2="{PL + PW}" y2="{py(v):g}" stroke="var(--border2)"{dash}/>')
        f.text(PL - 10, py(v) + 4, f"{v:,}", SUB, 400, M, "end")
    f.back.append(f'<line x1="{PL}" y1="{PT - 6}" x2="{PL}" y2="{PT + PH}" stroke="var(--border2)" stroke-width="1.6"/>')
    f.text(PL, 358, "狭い", SUB, 400, M)
    f.text(PL + PW, 358, "全業務", SUB, 400, M, "end")
    f.text(PL + PW / 2, 358, "カバーする業務範囲 →", NAME, 700, T, "middle")
    # GrowthNow と Premium の差
    x0, x1, y0, y1 = px(.905), px(.99), py(16491), py(8000)
    f.back.append(f'<rect x="{x0:g}" y="{y0:g}" width="{x1 - x0:g}" height="{y1 - y0:g}" '
                  f'fill="color-mix(in srgb,{AC} 10%,transparent)" stroke="{AC}" stroke-dasharray="4 4"/>')
    f.text((x0 + x1) / 2, (y0 + y1) / 2 + 5, "約 1/2", NAME, 700, AC, "middle")

    def dot(cx, cy, kind):
        if kind == "official":
            f.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="9" fill="{DG.INFO}"/>')
        elif kind == "blueprint":
            f.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="8" fill="{BG2}" stroke="{M}" stroke-width="2.4" stroke-dasharray="4 3"/>')
        else:
            f.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="9" fill="{AC}"/>'
                           f'<circle cx="{cx:g}" cy="{cy:g}" r="15" fill="none" stroke="{AC}" stroke-width="2"/>')

    def point(r, yen, kind, name, note, lx, ly, anchor):
        dot(px(r), py(yen), kind)
        f.text(lx, ly, name, NAME, 700, T, anchor)
        f.text(lx, ly + 18, f"¥{yen:,}／{note}", SUB, 400, M, anchor)

    point(.04, 400, "blueprint", "現状クラウドサービス", "範囲は未確認", 100, 232, "start")
    f.back.append(f'<line x1="{px(.04):g}" y1="256" x2="{px(.04):g}" y2="{py(400) - 10:g}" stroke="{M}" stroke-width="1"/>')
    point(.14, 1199, "official", "D365 BC Team Members", "参照・承認・限定更新", px(.14) + 20, py(1199) - 14, "start")
    point(.62, 11994, "official", "D365 BC Essentials", "財務・営業・業務管理", px(.62) - 20, py(11994) - 24, "end")
    point(.86, 16491, "official", "D365 BC Premium", "＋サービス管理・製造", px(.86) - 20, py(16491) - 14, "end")
    point(.95, 8000, "target", "GrowthNow（目標）", "全業務アプリ＋全データ", px(.95) - 24, py(8000) + 14, "end")
    for i, s in enumerate([
            "D365 の 3 点: Microsoft 公式（日本）の価格ページ。年払い・税別。2026-12-08 取得",
            "現状クラウド / GrowthNow の 2 点: ブループリント（画像 PDF の目視読み取り）。数値は目標値（D-03）。現状の数字は Q-15 で要確認",
            "SAP / Oracle / 国産統合型 / 業務特化クラウド / kintone は価格を確認していないため非表示。推測で点を置かない",
            "GrowthNow の課金単位は未決（Q-41）。利用者あたりと仮に置いて並べた"]):
        f.text(10, 388 + i * 19, s, SUB, 700 if i >= 2 else 400, WARN if i >= 2 else T)
    f.text(10, 475, "凡例", SUB, 700, M)
    for x, kind, s in [(62, "official", "公式の価格ページの値"), (250, "blueprint", "ブループリントの値（現状）"),
                       (466, "target", "GrowthNow の目標（ブループリントの値）")]:
        dot(x, 471, kind)
        f.text(x + 22, 475, s, SUB, 400, T)
    return f.svg()


# ── 機能の比較の升目（図 Y-04）──
# 判定: o 公式に記載あり / p 上位プランのみ / h 別製品で可 / q 確認できていない / x 記載なし。
# 並びは D365 BC・GEN・GrowthNow。領域の種類ごとの帯に分け、左右 2 列に置く。
MATRIX = [
    [("販売・物", [("販売", "ooo"), ("購買", "oqq"), ("在庫", "ooq"), ("倉庫管理", "oqq")]),
     ("生産・原価", [("生産・製造", "poo"), ("所要量計画（MRP）", "ooq"), ("原価・間接費配賦", "ooq")]),
     ("会計・お金", [("会計・財務", "oqo"), ("固定資産", "oqq"), ("経費精算", "qqo")])],
    [("人", [("人事（記録）", "oqo"), ("勤怠", "xqo"), ("給与計算", "xqo")]),
     ("顧客・仕事の進め方", [("CRM・顧客管理", "oqx"), ("プロジェクト管理", "oox"), ("ワークフロー・承認", "oqq")]),
     ("分析・拡張・提供の形", [("組み込み分析", "ooo"), ("ノーコード拡張", "hoo"), ("API 公開", "ooq"),
                               ("EDI・電子データ交換", "ooq"), ("専有環境の選択", "qoq"), ("業種別エディション", "xox")])],
]
MARKS = {"o": ("✓", "var(--ok)"), "p": ("P", "var(--ok)"), "h": ("△", WARN), "q": ("?", M), "x": ("—", "var(--ng)")}
COLS = [("D365 BC", "Microsoft Learn"), ("GEN", "公式サイト"), ("GrowthNow", "ブループリント・想定")]


def feature_matrix_v2() -> str:
    f = Fig("IA5", 556, "D365 Business Central、GEN、GrowthNow の機能の範囲を 22 の領域で比べた升目。記載があるもの、上位プランのみ、"
                        "別製品で可、確認できていないもの、記載がないものを分けて示す。D365 BC は勤怠と給与計算を持たない。")
    PW, LW, CW, RH, TOP = 536, 170, 122, 26, 46

    def mark(cx, cy, v):
        s, col = MARKS[v]
        f.front.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="10" fill="color-mix(in srgb,{col} 16%,{BG2})" stroke="{col}" stroke-width="1.4"/>')
        f.text(cx, cy + 4.3, s, SUB, 700, col, "middle")

    focus = []
    for p, groups in enumerate(MATRIX):
        x = p * (PW + 12)
        for i, (name, src) in enumerate(COLS):
            cx = x + LW + (i + .5) * CW
            f.band(cx - CW / 2 + 2, 0, CW - 4, 40, f"color-mix(in srgb,{AC} 16%,{BG3})" if i == 2 else BG4)
            f.text(cx, 17, name, NAME, 700, T, "middle")
            f.text(cx, 34, src, SUB, 400, M, "middle")
        y = TOP
        for gname, rows in groups:
            f.band(x, y + 2, PW, RH - 2, BG4)
            f.text(x + 8, y + 19, gname, NAME, 700, AC)
            y += RH
            for k, (label, vals) in enumerate(rows):
                f.band(x, y, PW, RH, BG2 if k % 2 == 0 else BG3)
                f.text(x + 14, y + 18, label, SUB, 400, T)
                for i, v in enumerate(vals):
                    mark(x + LW + (i + .5) * CW, y + RH / 2, v)
                if label in ("勤怠", "給与計算"):
                    focus.append((x + LW + 18, y))
                y += RH
    fx, fy = focus[0]
    f.front.append(f'<rect x="{fx:g}" y="{fy + .5:g}" width="{CW - 36:g}" height="{len(focus) * RH - 1:g}" rx="6" '
                   f'fill="none" stroke="{AC}" stroke-width="2.6"/>')
    f.text(10, 458, "D365 BC は範囲が最も広いが、勤怠と給与計算は持たない（人事は記録が中心）。", NAME, 700, T)
    f.text(10, 480, "GEN も人事まわりは公式サイトで確認できなかった。GrowthNow の ? が多いのは、まだ決めていないということ。", SUB, 400, T)
    f.text(10, 514, "凡例", SUB, 700, M)
    x = 62
    for v, s in [("o", "記載あり"), ("p", "上位プランのみ（BC は Premium）"), ("h", "別製品で可（Power Platform）"),
                 ("q", "確認できていない（無いという意味ではない）"), ("x", "記載なし")]:
        mark(x, 510, v)
        f.text(x + 16, 514, s, SUB, 400, T)
        x += {"o": 130, "p": 230, "h": 214, "q": 292, "x": 0}[v]
    f.front.append(f'<rect x="52" y="529" width="26" height="18" rx="5" fill="none" stroke="{AC}" stroke-width="2.6"/>')
    f.text(84, 542, "太い枠は、D365 BC に記載が無い勤怠と給与計算。✓ の出どころは、列の見出しの下（GrowthNow はブループリントと想定で、公式の資料ではない）", SUB, 400, T)
    return f.svg()


# ── いつからいつまで有効か（図 B-16）──
def history_period() -> str:
    f = Fig("IA6", 204, "人事異動の例。10 月 1 日の発令より前は営業部、この日からは管理部。基準日を 4 月にして参照すると営業部が返り、"
                        "12 月に 4 月分を再発行しても営業部になる。")
    q = f.box(120, 0, 210, 52, "基準日 2026-04-15", "この日の所属を聞く")
    r = f.box(774, 0, 300, 52, "12 月に 4 月分の明細を再発行", "基準日は 4 月のまま")
    old = f.box(120, 92, 520, 56, "営業部", "valid_to = 10/1（この日は含まない）", tone="sys")
    f.box(640, 92, 434, 56, "管理部", "valid_from = 10/1。次の発令が無ければ無期限", tone="sys")
    f.text(10, 116, "社員の", NAME, 700)
    f.text(10, 134, "所属", NAME, 700)
    f.link(q.bottom, (q.cx, old.y), label="営業部が返る", at=(q.cx + 8, 76), anchor="start")
    f.link(r.left, (350, r.cy), (350, old.y), dash=True, label="後から出しても営業部", at=(560, 19))
    f.back.append(f'<line x1="120" y1="166" x2="1070" y2="166" stroke="{M}" stroke-width="1.6"/>'
                  f'<path d="M1074 166 L1064 161 L1064 171 Z" fill="{M}"/>'
                  f'<line x1="640" y1="148" x2="640" y2="172" stroke="{M}" stroke-width="1.6"/>')
    f.back.append(f'<path d="M200 162 V170 M380 162 V170" stroke="{M}" stroke-width="1.6"/>')
    f.text(290, 186, "4 月", SUB, 700, T, "middle")
    f.text(640, 186, "10/1（発令日）", SUB, 700, T, "middle")
    f.text(1074, 186, "時間", SUB, 400, M, "end")
    f.legend(200, {"solid": "基準日を渡して参照", "dash": "後で出す帳票の参照"})
    f.H = 212
    return f.svg()
