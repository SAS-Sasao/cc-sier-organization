"""データモデルの頁（architecture/04-data）と、そこから分けた 2 頁（14-entity-list・15-transaction-items）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
from erp_parts import AC, BD, BG2, BG3, BG4, DG, M, NAME, SUB, T, W, WARN, Box, Fig, tw

# 区分の塗りと枠。6 枚で同じ意味にそろえる（凡例に言葉を出す）
KIND = {
    "g": (DG.SYSF, AC, ""),                                        # ゴールデンマスタ
    "c": (BG2, M, ""),                                             # 共通コード
    "t": (f"color-mix(in srgb,{WARN} 14%,{BG2})", WARN, ""),       # 共通トランザクション
    "i": (BG2, M, ' stroke-dasharray="6 4"'),                      # 個別アプリ
}


# ── このファイルの中で使う部品 ──
def kbox(f, x, y, w, h, kind, name, subs=(), *, tag=None):
    """区分の色の箱。名前 1 行と補い。"""
    fill, stroke, dash = KIND[kind]
    b = Box(x, y, w, h, name)
    f.boxes.append(b)
    f.edge(x, y, w, h)
    f.front.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="4" fill="{fill}" '
                   f'stroke="{stroke}" stroke-width="1.2"{dash}/>')
    subs = [subs] if isinstance(subs, str) else list(subs)
    tot = 18 + 17 * len(subs)
    if tot > h - 2:
        f.err.append(f"箱の高さが足りない: {name}")
    for s, size, lim in [(name, NAME, w - 4)] + [(s, SUB, w - 6) for s in subs]:
        if tw(s, size) > lim:
            f.err.append(f"箱から字がはみ出す: {s}（{tw(s, size):.0f} > {lim:g}）")
    yy = y + (h - tot) / 2 + 13.5
    f.text(x + w / 2, yy, name, NAME, 700, T, "middle")
    yy += 17
    for s in subs:
        f.text(x + w / 2, yy, s, SUB, 400, M, "middle")
        yy += 17
    if tag:
        f.tag(x + w - 4, y - 5, tag)          # 名前に掛からないよう、箱の上の辺に載せる
    return b


def table(f, x, y, w, name, cols, *, kind="g", notes=()):
    """ER 図の表の箱。上に表の名前、下に項目、最後に補い。"""
    fill, stroke, dash = KIND[kind]
    h = 26 + 19 * (len(cols) + len(notes)) + 8
    b = Box(x, y, w, h, name)
    f.boxes.append(b)
    f.edge(x, y, w, h)
    f.front.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="4" fill="{BG2}" '
                   f'stroke="{stroke}" stroke-width="1.2"{dash}/>'
                   f'<rect x="{x + 1:g}" y="{y + 1:g}" width="{w - 2:g}" height="25" rx="3" fill="{fill}"/>'
                   f'<line x1="{x:g}" y1="{y + 26:g}" x2="{x + w:g}" y2="{y + 26:g}" stroke="{stroke}" stroke-width="1"/>')
    for s, size in [(name, NAME)] + [(s, SUB) for s in list(cols) + list(notes)]:
        if tw(s, size) > w - 10:
            f.err.append(f"箱から字がはみ出す: {s}（{tw(s, size):.0f} > {w - 10:g}）")
    f.text(x + w / 2, y + 18, name, NAME, 700, T, "middle")
    for i, s in enumerate(cols):
        f.text(x + 9, y + 44 + 19 * i, s, SUB, 400, T)
    for i, s in enumerate(notes):
        f.text(x + 9, y + 44 + 19 * (len(cols) + i), s, SUB, 400, M)
    return b


def mark_end(f, p, q, kind):
    """線の端の記号。p は箱に付く端、q は 1 つ先の点。many = 鳥の足、one = 縦棒、isa = 汎化の三角。"""
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = (dx * dx + dy * dy) ** .5 or 1
    ux, uy = dx / n, dy / n
    vx, vy = -uy, ux
    pt = lambda a, b: f"{p[0] + ux * a + vx * b:g} {p[1] + uy * a + vy * b:g}"
    if kind == "many":
        d = f"M{pt(0, 6)} L{pt(10, 0)} L{pt(0, -6)}"
        f.front.append(f'<path d="{d}" fill="none" stroke="{M}" stroke-width="1.6"/>')
    elif kind == "one":
        f.front.append(f'<path d="M{pt(7, 6)} L{pt(7, -6)}" fill="none" stroke="{M}" stroke-width="1.6"/>')
    elif kind == "isa":
        f.front.append(f'<path d="M{pt(0, 0)} L{pt(12, 8)} L{pt(12, -8)} Z" fill="{BG2}" stroke="{M}" stroke-width="1.4"/>')


def rel(f, *pts, a="many", b="one", dash=False, join=False, label=None, at=None, anchor="middle"):
    """ER 図の線。a は始点の記号、b は終点の記号（None は付けない）。"""
    f.link(*pts, head=False, dash=dash, join=join, label=label, at=at, anchor=anchor)
    if a:
        mark_end(f, pts[0], pts[1], a)
    if b:
        mark_end(f, pts[-1], pts[-2], b)


def keys(f, y, items, x=10, head=True):
    """凡例。items は (記号の種類, 言葉)。幅を超えたら次の行へ。最後の行の y を返す。"""
    if head:
        f.text(x, y + 4, "凡例", SUB, 700, M)
    x += 40
    for kind, word in items:
        gw = 34 if kind in ("line", "dashline", "onemany") else 24 if kind in ("many", "one", "isa") else 26
        if kind == "tag":
            gw = 36
        if kind == "none":
            gw = -6
        if x + gw + 6 + tw(word, SUB) > f.W - 4:
            x, y = 50, y + 24
        g = f.front
        if kind in KIND or kind == "cand":
            fill, stroke, dash = KIND["g" if kind == "cand" else kind]
            dash = ' stroke-dasharray="6 4"' if kind == "cand" else dash
            g.append(f'<rect x="{x:g}" y="{y - 8:g}" width="26" height="16" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="1.2"{dash}/>')
        elif kind in ("db", "dbsys", "dbdash"):
            g.append(DG.shape_svg("db", x, y - 10, 26, 20, stroke=AC if kind == "dbsys" else M,
                                  fill=DG.SYSF if kind == "dbsys" else BG2, sw=1.2, dash=kind == "dbdash"))
        elif kind in ("line", "dashline"):
            d = ' stroke-dasharray="6 4"' if kind == "dashline" else ""
            g.append(f'<path d="M{x:g} {y:g} h34" stroke="{M}" stroke-width="1.6" fill="none"{d}/>')
        elif kind in ("many", "one", "isa"):
            g.append(f'<path d="M{x:g} {y:g} h24" stroke="{M}" stroke-width="1.6" fill="none"/>')
            mark_end(f, (x + 24, y), (x, y), kind)
        elif kind == "onemany":
            g.append(f'<path d="M{x:g} {y:g} h34" stroke="{M}" stroke-width="1.6" fill="none"/>')
            mark_end(f, (x, y), (x + 34, y), "one")
            mark_end(f, (x + 34, y), (x, y), "many")
        elif kind == "tag":
            g.append(f'<rect x="{x:g}" y="{y - 9:g}" width="36" height="18" rx="9" fill="{BG2}" stroke="{WARN}" stroke-width="1.4"/>')
            f.text(x + 18, y + 4.3, "札", SUB, 700, WARN, "middle")
        f.text(x + gw + 6, y + 4, word, SUB, 400, T)
        x += gw + 6 + tw(word, SUB) + 18
    return y


def layers(f, y, on):
    """システム構成のレイヤー（図 A-19）のどこを描いた図か。太い枠がこの図の層。"""
    f.text(f.W - 6, y + 4, "システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層", SUB, 400, M, "end")
    chips = [("L1", "L1 利用者接点"), ("GW", "入口バー"), ("L2", "L2 拡張・自動化"), ("L3", "L3 業務アプリ"),
             ("L4", "L4 サービス HUB"), ("L5", "L5 データ基盤"), ("L6", "L6 分析・活用"), ("L7", "L7 実行基盤"),
             ("X", "横断 3 帯")]
    ws = [tw(t, SUB) + 16 for _, t in chips]
    x = f.W - 6 - sum(ws) - 4 * (len(ws) - 1)
    for (k, t), w in zip(chips, ws):
        hit = k in on
        st = f'fill="{DG.SYSF}" stroke="{AC}" stroke-width="2.4"' if hit else f'fill="{BG2}" stroke="{BD}" stroke-width="1"'
        f.front.append(f'<rect x="{x:g}" y="{y + 13:g}" width="{w:g}" height="22" rx="11" {st}/>')
        f.text(x + w / 2, y + 28.3, t, SUB, 700 if hit else 400, T if hit else M, "middle")
        x += w + 4


# ── 図 A-04 汎化したデータモデル（5 層 × 4 主題の升目）──
def data_matrix_v2() -> str:
    f = Fig("DMX", 772, "汎化したデータモデル。縦はリファレンス・リソース・関係・ビジネスルール・トランザクションと残高の 5 層、"
                        "横は自社組織・取引先・品目・横断の 4 主題。升目ごとに代表の名前と件数を書き、63 件のうち MDM の外の 1 件を除く 62 件を入れた。"
                        "区分はゴールデンマスタ 23、共通コード 14、共通トランザクション 4（仮）、個別アプリ 21。線は参照で、鳥の足が多の側。"
                        "会社と取引先は法人を指す（推奨案。N2 で未決）。所属などの関係は会社・組織の升目を、取引口座は取引先と会社を、"
                        "品目×拠点は品目と拠点を、取引条件は取引口座を、単位換算と在庫ルールは品目を、在庫の移動は品目×拠点を指す。"
                        "伝票の連結は各アプリの伝票と在庫を結ぶ。", width=1620)
    COL = {"O": 130, "P": 546, "I": 950, "X": 1304}          # 主題の列の左の端。間は参照の線を通す幅
    CW = 290
    R = {k: x + CW for k, x in COL.items()}
    MID = {k: x + CW / 2 for k, x in COL.items()}
    TOP = [36, 166, 296, 426, 556]
    IND = 72                                                  # 升の中の 2 つ目の箱の位置
    for k, name in zip("OPIX", ["自社組織", "取引先", "品目", "横断"]):
        f.band(COL[k], 0, CW, 28, BG4)
        f.text(MID[k], 19, name, NAME, 700, T, "middle")
    for i, (y, name) in enumerate(zip(TOP, ["リファレンス", "リソース", "関係", "ビジネス\nルール", "トランザク\nション・残高"])):
        f.band(0, y, f.W, 124, BG4 if i % 2 == 0 else BG2)
        ns = name.split("\n")
        for j, t in enumerate(ns):
            f.text(6, y + 34 + (j - (len(ns) - 1) / 2) * 18, t, NAME, 700)

    def cell(col, row, kind, name, sub, ind=False, tag=None):
        return kbox(f, COL[col], TOP[row] + (IND if ind else 6), CW, 46, kind, name, sub, tag=tag)

    # リファレンス
    cell("O", 0, "c", "役職・組織の種別", "共通コード 2 件")
    cell("O", 0, "i", "雇用区分", "個別 1 件", ind=True)
    cell("P", 0, "c", "取引先の区分・締め", "共通コード 2 件")
    cell("I", 0, "c", "品目区分・分類", "共通コード 2 件")
    cell("X", 0, "c", "通貨・税・勘定科目ほか", "共通コード 6 件")
    # リソース
    cell("O", 1, "g", "会社・組織・拠点・従業員", "ゴールデン 7 件")
    cell("O", 1, "i", "設備・作業区", "個別 1 件", ind=True)
    kbox(f, 450, TOP[1] + 8, 66, 46, "g", "法人", "推奨案")
    f.tag(516, TOP[1] + 2, "未決 N2")
    cell("P", 1, "g", "取引先・拠点・口座", "ゴールデン 3 件")
    cell("P", 1, "i", "取引先の担当者", "個別 1 件", ind=True)
    cell("I", 1, "g", "品目", "ゴールデン 1 件")
    cell("I", 1, "t", "ロット・シリアル", "共通トランザクション 1 件", ind=True, tag="仮")
    # 関係
    cell("O", 2, "g", "所属・階層・原価の対応", "ゴールデン 3 件")
    cell("P", 2, "g", "取引口座・役割ほか", "ゴールデン 3 件")
    cell("P", 2, "i", "得意先 × 担当営業", "個別 1 件", ind=True)
    cell("I", 2, "g", "品目×拠点・代替品", "ゴールデン 2 件", tag="拠点は仮")
    cell("I", 2, "i", "取引先の品番", "個別 1 件", ind=True)
    cell("X", 2, "g", "コード対応表", "ゴールデン 1 件")
    # ビジネスルール
    cell("O", 3, "i", "承認経路・人事の規程", "個別 3 件", tag="承認は要判断")
    cell("P", 3, "g", "取引条件", "ゴールデン 1 件（付帯）", tag="未決 N4")
    cell("P", 3, "i", "与信・価格・仕入単価", "個別 3 件", ind=True)
    cell("I", 3, "g", "単位換算・在庫ルール", "ゴールデン 2 件（付帯）", tag="在庫は仮")
    cell("I", 3, "i", "価格表・部品表・補充", "個別 3 件", ind=True)
    cell("X", 3, "c", "採番・端数処理", "共通コード 2 件")
    cell("X", 3, "i", "仕訳の決め方", "個別 1 件", ind=True)
    # トランザクション・残高
    cell("O", 4, "i", "勤怠・給与・評価の記録", "個別 1 件")
    cell("P", 4, "i", "受注〜請求・発注・受入", "個別 2 件")
    cell("I", 4, "t", "在庫の移動と残高・引当", "共通トランザクション 2 件", tag="仮 Q-40・引当は要判断")
    cell("I", 4, "i", "製造指図・POS の売上", "個別 2 件", ind=True)
    cell("X", 4, "t", "伝票の連結", "共通トランザクション 1 件", tag="仮")
    cell("X", 4, "i", "仕訳・元帳", "個別 1 件", ind=True)

    # 参照の線（鳥の足 = 参照する側、縦棒 = 参照される側）
    T0, T1, T2, T3, T4 = TOP
    A, Z, C = 6, 52, IND + 23                                # 1 つ目の箱の上と下の端、2 つ目の箱の真ん中
    O, P, I, X = (COL[k] for k in "OPIX")
    rel(f, (MID["I"], T1 + A), (MID["I"], T0 + Z))                                          # 品目 → 品目区分
    rel(f, (R["O"], T1 + 21), (450, T1 + 21), a="one")                                      # 会社 → 法人
    rel(f, (P, T1 + 21), (516, T1 + 21), a="one")                                           # 取引先 → 法人
    rel(f, (MID["P"], T1 + IND), (MID["P"], T1 + Z))                                        # 担当者 → 取引先
    rel(f, (MID["I"], T1 + IND), (MID["I"], T1 + Z))                                        # ロット → 品目
    rel(f, (O, T2 + 29), (O - 14, T2 + 29), (O - 14, T1 + 29), (O, T1 + 29))                # 所属ほか → 組織・従業員
    g = [R["P"] + d for d in (20, 40, 58)]                                                  # 取引先と品目の間を縦に通る線
    rel(f, (R["P"], T2 + 20), (g[0], T2 + 20), (g[0], T1 + 29), (R["P"], T1 + 29))          # 取引口座 → 取引先
    rel(f, (P, T2 + 29), (P - 18, T2 + 29), (P - 18, T1 + 62), (MID["O"] + 26, T1 + 62), (MID["O"] + 26, T1 + Z))     # 取引口座 → 会社
    rel(f, (I, T2 + 20), (I - 14, T2 + 20), (I - 14, T1 + 40), (I, T1 + 40))                # 品目×拠点 → 品目
    rel(f, (I, T2 + 42), (I - 30, T2 + 42), (I - 30, T2 - 5), (P - 18, T2 - 5), b=None, join=True)     # 品目×拠点 → 拠点
    rel(f, (I, T3 + 29), (I - 14, T3 + 29), (I - 14, T2 + 20), b=None, join=True)           # 換算・在庫ルール → 品目
    rel(f, (R["P"], T3 + 29), (g[1], T3 + 29), (g[1], T2 + 40), (R["P"], T2 + 40))          # 取引条件 → 取引口座
    rel(f, (R["P"], T4 + 29), (g[2], T4 + 29), (g[2], T2 + 48), (R["P"], T2 + 48), dash=True)          # 伝票 → 取引口座
    rel(f, (R["P"], T3 + C), (g[2], T3 + C), b=None, dash=True, join=True)                  # 与信・価格 → 取引口座
    h, k = R["I"] + 22, R["I"] + 42                                                         # 品目と横断の間
    rel(f, (R["I"], T4 + 19), (h, T4 + 19), (h, T2 + 29), (R["I"], T2 + 29))                # 在庫 → 品目×拠点
    rel(f, (X, T4 + 38), (R["I"], T4 + 38))                                                 # 伝票の連結 → 在庫
    base = T4 + 134
    rel(f, (k, T4 + 38), (k, base), (MID["P"], base), (MID["P"], T4 + Z), a=None, join=True)            # 伝票の連結 → 各アプリの伝票
    rel(f, (MID["I"], base), (MID["I"], T4 + IND + 46), a=None, join=True)                  # 伝票の連結 → 製造指図
    e = R["X"] + 14
    rel(f, (R["X"], T3 + C), (e, T3 + C), (e, T0 + 23), (R["X"], T0 + 23), dash=True)       # 仕訳の決め方 → 勘定科目
    rel(f, (R["X"], T4 + C), (e, T4 + C), (e, T3 + C), b=None, dash=True, join=True)        # 仕訳・元帳 → 勘定科目

    f.text(6, 712, "法人は推奨案で足した箱で、会社と取引先が法人を指す。63 件には数えない。利用者・権限は MDM の外（1 件。X13）で、升目に入れていない。", SUB, 400, M)
    f.text(6, 730, "同じ升目の中の参照（拠点 → 会社、引当 → 在庫など）と、個別アプリからの参照の多くは線にしていない。", SUB, 400, M)
    keys(f, 756, [("g", "ゴールデンマスタ 23 件"), ("c", "共通コード 14 件"), ("t", "共通トランザクション 4 件（仮）"),
                  ("i", "個別アプリ 21 件"), ("tag", "未決・仮・要判断"), ("many", "参照する側（多）"), ("one", "参照される側（1）"),
                  ("line", "参照"), ("dashline", "個別アプリからの参照（主なもの）")])
    return f.svg()


# ── 図 A-05 ゴールデンマスタの持ち方の型（ER 図）──
def golden_pattern_v2() -> str:
    f = Fig("GPT", 540, "ゴールデンマスタの持ち方の型。品目を例にした ER 図。hub スキーマの中心に全社 ID だけを持つ ID 台帳を置く。"
                        "版（名称・基準単位・税区分・JAN と有効期間）は ID 台帳を指し、区分は共通コードのコード値で持つ。"
                        "関係は 2 つの ID と種類と有効期間を持ち、別の ID 台帳と結ぶ。コード対応表は各アプリのコードと全社 ID を結ぶ。"
                        "付帯ルール（単位換算・在庫の管理ルール）は品目 1 件に付く。販売・生産・拡張の各スキーマの表は、版ではなく ID 台帳を外部キーで指す。")
    f.frame(0, 0, W, 324, "hub スキーマ — ゴールデンマスタ（品目の例）")
    table(f, 10, 40, 210, "コード対応表", ["販売の商品コード", "全社品目 ID"], notes=["移行期は必須"])
    table(f, 290, 40, 250, "ID 台帳", ["全社品目 ID", "作った日", "廃止した日"], notes=["中身は変えない"])
    for k in (2, 1):
        f.back.append(f'<rect x="{610 + 6 * k}" y="{40 - 4 * k}" width="220" height="129" rx="4" fill="{BG2}" stroke="{BD}"/>')
    table(f, 610, 40, 220, "版", ["全社品目 ID", "名称・基準単位", "税区分・JAN", "有効期間（4/1〜）"], notes=["版を足していく"])
    table(f, 900, 40, 174, "共通コード", ["コード値", "品目区分・単位・税区分"], kind="c", notes=["区分の名前が変わっても", "版は直さない"])
    table(f, 10, 200, 230, "付帯ルール", ["全社品目 ID", "単位換算", "在庫の管理ルール"], notes=["1 件に付く値だけハブ（§3.2）"])
    table(f, 610, 200, 220, "関係", ["ID・ID", "種類", "有効期間"], notes=["品目 × 拠点、代替品など"])
    table(f, 900, 200, 174, "別の ID 台帳", ["拠点・組織・取引先の ID"], notes=["同じ型で作る"])

    f.text(14, 356, "各アプリのスキーマ — アプリだけが使う属性", NAME, 700)
    table(f, 130, 390, 260, "販売（sales）", ["全社品目 ID（外部キー）", "販売単位・標準売価", "販売の可否"], kind="i")
    table(f, 405, 390, 260, "生産（production）", ["全社品目 ID（外部キー）", "部品表・工順", "リードタイム"], kind="i")
    table(f, 790, 390, 260, "拡張（ext）", ["全社品目 ID（外部キー）", "顧客が足した項目"], kind="i")

    rel(f, (220, 80), (290, 80), label="対応", at=(255, 73))
    rel(f, (610, 80), (540, 80), label="ID を持つ", at=(575, 73))
    rel(f, (830, 80), (900, 80), label="コード値", at=(873, 73))
    rel(f, (610, 250), (500, 250), (500, 149), label="ID を持つ", at=(555, 243))
    rel(f, (830, 236), (900, 236), label="ID を持つ", at=(865, 229))
    rel(f, (240, 250), (320, 250), (320, 149), label="1 件に付く", at=(280, 243))
    rel(f, (360, 390), (360, 149))
    rel(f, (430, 390), (430, 149))
    rel(f, (920, 390), (920, 345), (470, 345), (470, 149))
    f.text(486, 368, "ID 台帳を指す（版は指さない）", SUB, 400, M)

    keys(f, 520, [("g", "ハブの表（ゴールデンマスタ）"), ("c", "共通コード"), ("i", "アプリの表（個別）"),
                  ("many", "参照する側（多）"), ("one", "参照される側（1）")])
    return f.svg()


# ── 図 A-06 ゴールデンマスタか個別アプリかの判断の流れ ──
def master_decision_v2() -> str:
    f = Fig("MDC", 468, "ゴールデンマスタか個別アプリかの判断の流れ。2 つ以上のアプリが業務の処理中に同じ値を使わなければ個別アプリ"
                        "（照会だけ・分析だけ・アプリごとに別の値は数えない）。使う場合、日々増える記録なら、2 つ以上のアプリが書くときは"
                        "共通トランザクション、書かないときは個別アプリでハブには伝票の連結だけを置く。記録でない場合、同一と識別するか、"
                        "ゴールデンマスタの 1 件に付く値ならゴールデンマスタ。違う場合、法令や標準で決まれば製品共通の共通コード、"
                        "決まらなければテナント設定の共通コード。属性ごとに同じ問いを当てる。")
    q1 = f.diamond(110, 84, 200, 64, "処理中に共有するか")
    q2 = f.diamond(350, 84, 200, 64, "日々増える記録か")
    q4 = f.diamond(590, 84, 200, 64, "同一と識別するか")
    q5 = f.diamond(840, 84, 200, 64, "法令・標準で決まるか")
    q3 = f.diamond(350, 200, 200, 64, "2 つ以上が書くか")
    for cx, a, b in [(110, "2 つ以上のアプリが", "同じ値を使うか"), (350, "受注・在庫の移動など", "増えていく記録"),
                     (590, "名寄せが要るか、または", "その 1 件に付く値か"), (840, "法令や標準で", "決まる値か")]:
        f.text(cx, 16, a, SUB, 400, M, "middle")
        f.text(cx, 34, b, SUB, 400, M, "middle")
    for i, s in enumerate(["照会だけ・分析だけ・", "アプリごとに別の値は", "数えない"]):
        f.text(118, 142 + 17 * i, s, SUB, 700, T)
    kbox(f, 10, 320, 200, 66, "i", "個別アプリ", ["そのアプリのスキーマ", "（全社 ID は持つ）"])
    kbox(f, 250, 320, 200, 66, "t", "共通トランザクション", ["ハブ。例: 在庫"], tag="仮 Q-40")
    kbox(f, 490, 320, 200, 66, "g", "ゴールデンマスタ", ["ハブ。申請と承認で更新"])
    kbox(f, 740, 176, 200, 58, "c", "共通コード（製品共通）", ["提供元が全テナントへ配る"])
    kbox(f, 830, 320, 214, 66, "c", "共通コード（テナント設定）", ["ハブ。顧客が管理画面で設定"])

    f.link(q1.right, q2.left, label="はい", at=(230, 77))
    f.link(q2.right, q4.left, label="いいえ", at=(470, 77))
    f.link(q4.right, q5.left, label="いいえ", at=(715, 77))
    f.link(q1.bottom, (110, 320), label="いいえ", at=(102, 200), anchor="end")
    f.link(q2.bottom, q3.top, label="はい", at=(358, 146), anchor="start")
    f.link(q3.bottom, (350, 320), label="はい", at=(358, 282), anchor="start")
    f.link(q3.left, (170, 200), (170, 320), label="いいえ", at=(244, 192), anchor="end")
    f.text(178, 272, "ハブには伝票の連結だけ", SUB, 400, M)
    f.link(q4.bottom, (590, 320), label="はい", at=(598, 222), anchor="start")
    f.link(q5.bottom, (840, 176), label="はい", at=(848, 146), anchor="start")
    f.link(q5.right, (1064, 84), (1064, 353), (1044, 353), label="いいえ", at=(1058, 220), anchor="end")

    f.text(10, 414, "1 つのエンティティを丸ごと仕分けるのではない。属性ごとに同じ問いを当てる（品目なら、税区分はゴールデン・部品表は個別。§4）。",
           NAME, 700)
    keys(f, 448, [("g", "ゴールデンマスタ"), ("c", "共通コード"), ("t", "共通トランザクション"), ("i", "個別アプリ"),
                  ("tag", "仮・未決")])
    return f.svg()


# ── 図 A-15 どこで何を管理するか（置き場所 × 区分）──
def manage_place() -> str:
    f = Fig("MPL", 632, "どこで何を管理するか。置き場所ごとに区分を分けた図。製品共通には法令・標準で決まる共通コードと、標準を配って顧客が足す"
                        "共通コードの標準部分。ハブ（hub スキーマ・ハブサービス）にはゴールデンマスタ 23 件、共通コード（テナント設定）、"
                        "共通トランザクション 4 件（仮）。各アプリのスキーマには個別の 21 件。MDM の外は認証基盤の利用者・権限。"
                        "各アプリはハブの API で書き、ハブの値は読み取り専用で読む。")

    def area(x, y, w, h, name, sub):
        f.band(x, y, w, h, BG4, BD)
        f.text(x + 10, y + 19, name, NAME, 700)
        f.text(x + 10, y + 36, sub, SUB, 400, M)

    area(0, 0, 216, 420, "製品共通", "全テナント共通。当社が配る")
    area(232, 0, 492, 540, "ハブ（hub スキーマ・ハブサービス）", "全アプリが共有する 1 か所")
    area(826, 0, 258, 540, "各アプリのスキーマ", "個別 21 件。そのアプリだけが書く")

    kbox(f, 8, 46, 200, 116, "c", "法令・標準で決まる", ["通貨 X1", "国・地域 X2", "税区分・税率 X4", "祝日 X5"])
    f.tag(210, 11, "置き場所は未決 N1")
    kbox(f, 8, 176, 200, 134, "c", "標準を配り、顧客が足す", ["組織の種別 O2", "取引先の区分 P1", "締め・支払の区分 P2",
                                                   "品目区分 I1・単位 X3", "勘定科目 X6"])
    f.text(16, 402, "tenant_id を持たない", SUB, 400, M)
    kbox(f, 8, 440, 200, 60, "c", "MDM の外: 認証基盤", ["利用者・権限 X13"])

    f.band(240, 46, 476, 278, f"color-mix(in srgb,{AC} 7%,{BG2})", AC)
    f.text(250, 66, "ゴールデンマスタ 23 件 — 名寄せして 1 件にする", NAME, 700, AC)
    kbox(f, 248, 74, 226, 118, "g", "自社組織 10 件", ["会社 O4・事業所 O5", "組織 O6・階層 O12", "従業員 O7・所属 O13",
                                              "倉庫 O8・店舗 O9", "原価センタ O10・O14"])
    kbox(f, 482, 74, 226, 118, "g", "取引先 7 件", ["取引先 P3・拠点 P4", "銀行口座 P5", "役割 P7・関係 P8", "取引口座 P9",
                                             "取引条件 P11（付帯。推奨・N4）"])
    kbox(f, 248, 198, 226, 118, "g", "品目 5 件", ["品目 I3", "品目 × 拠点 I5（仮）", "代替品・後継品 I6", "単位換算 I8（付帯）",
                                            "在庫の管理ルール I9（付帯・仮）"])
    kbox(f, 482, 198, 226, 118, "g", "横断 1 件", ["コード対応表 X7", "各アプリのコードと", "全社 ID を結ぶ"])
    kbox(f, 240, 336, 476, 70, "c", "共通コード（テナント設定）4 件と稼働日",
         ["役職 O1・品目分類 I2・採番 X9・端数処理 X10、稼働日 X5", "製品標準に顧客が足した分（O2・P1・P2・I1・X3・X6）"])
    kbox(f, 240, 420, 476, 108, "t", "共通トランザクション 4 件 — 2 つ以上のアプリが書く",
         ["在庫の移動と残高 I13（仮）・伝票の連結 X8", "ロット・シリアル I4（仮）・引当 I14（置き場所は未定）",
          "正本はデータ HUB（D-13）。在庫・引当・ロットは", "即時はサービス HUB が受ける"], tag="仮 Q-40")

    kbox(f, 834, 46, 242, 130, "i", "販売・購買", ["担当者 P6・担当営業 P10・与信 P12", "価格・値引 P13・価格表 I10",
                                             "取引先の品番 I7", "仕入単価 P14（生産も）", "受注・出荷・請求 P15", "発注・受入 P16"])
    kbox(f, 834, 184, 242, 78, "i", "生産", ["設備・作業区 O11・部品表・工順 I11", "補充の条件 I12（店舗も）", "製造指図・実績 I15"])
    kbox(f, 834, 270, 242, 46, "i", "店舗", ["POS の売上 I16・店舗の売価（I10）"])
    kbox(f, 834, 324, 242, 78, "i", "HCM", ["雇用区分 O3・勤務体系 O16", "給与・評価の規程 O17", "勤怠・給与の記録 O18"])
    kbox(f, 834, 410, 242, 64, "i", "会計", ["仕訳の決め方 X11", "仕訳・元帳 X12（Q-39）"])
    f.text(836, 498, "承認経路 O15 は各アプリが持つ", SUB, 400, M)
    f.text(836, 515, "（要判断）", SUB, 400, M)

    f.link((826, 134), (716, 134))
    for i, (s, wt) in enumerate([("書く:", 700), ("ハブの API", 700), ("（案・N26）", 400)]):
        f.text(771, 91 + 17 * i, s, SUB, wt, T, "middle")
    for i, s in enumerate(["取引先・品目は", "申請 → 承認"]):
        f.text(771, 154 + 17 * i, s, SUB, 400, T, "middle")
    f.link((724, 252), (826, 252))
    f.text(775, 244, "読む:", SUB, 700, T, "middle")
    f.text(775, 270, "読み取り専用", SUB, 400, T, "middle")
    f.link((108, 310), (108, 371), (240, 371))

    keys(f, 560, [("g", "ゴールデンマスタ"), ("c", "共通コードほか"), ("t", "共通トランザクション"), ("i", "個別アプリ"),
                  ("line", "矢印 = 値が渡る向き"), ("tag", "仮・未決")])
    layers(f, 584, {"L5", "X"})
    return f.svg()


# ── 図 A-18 取引の時間の線引き ──
def latency_map() -> str:
    f = Fig("LAT", 556, "取引を許容する遅れで 4 段に並べた図。即時（操作の応答の中、目安 1 秒）の 7 件は在庫の照会・引当・移動・ロット、採番、"
                        "与信の確認と消費（候補）、承認の受付（候補）で、同期 API。分の 4 件は伝票の連結、操作の記録（候補）、受注の確定、出荷の確定でイベント。"
                        "時間の 7 件は請求・発注・受入・POS の売上・仕訳・入金と消込・経費精算でイベント（会計へは仕訳ゲートウェイの 1 経路）。"
                        "日次以降の 4 件は製造の実績・所要量計算の結果・勤怠の締め・給与の確定で、定時の処理・ファイルか締めのイベント。"
                        "評価は他のアプリに出ないので段に入れていない。線 1〜3 の位置は案。")
    CW, STEP = 256, 276
    for i, (n, s) in enumerate([("即時 7 件", "操作の応答の中（目安 1 秒）"), ("分 4 件", "数分のうちに他で見えればよい"),
                                ("時間 7 件", "当日のうちに"), ("日次以降 4 件", "締め・計画の単位")]):
        f.chevron(i * STEP, min(i * STEP + CW + 8, W), 0, 46, n, s, alt=i > 0)
    cols = [f.target(i * STEP, 76, CW, 246, BG4, BD) for i in range(4)]
    for i in range(3):
        x = i * STEP + CW + 10
        f.back.append(f'<line x1="{x}" y1="72" x2="{x}" y2="326" stroke="{WARN}" stroke-width="2.4"/>')
        f.text(x, 66, f"線 {i + 1}（案）", SUB, 700, WARN, "middle")

    def group(col, y, h, kind, name, subs, cand=False):
        fill, stroke, dash = KIND["g" if kind != "i" else "c"]
        if cand:
            dash = ' stroke-dasharray="6 4"'
        x = col * STEP + 6
        f.boxes.append(Box(x, y, CW - 12, h, name))
        f.edge(x, y, CW - 12, h)
        f.front.append(f'<rect x="{x}" y="{y}" width="{CW - 12}" height="{h}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.2"{dash}/>')
        f.text(x + 8, y + 18, name, NAME, 700)
        for k, s in enumerate(subs):
            if tw(s, SUB) > CW - 26:
                f.err.append(f"箱から字がはみ出す: {s}")
            f.text(x + 8, y + 36 + 17 * k, s, SUB, 400, T)

    group(0, 82, 80, "g", "共通 5 件", ["在庫の照会・引当・移動（TR-01〜03）", "ロット・シリアルの記録（TR-04）", "採番（TR-71）"])
    group(0, 170, 98, "g", "共通の候補 2 件", ["与信の確認・消費（TR-13）", "　一覧では個別（P12）", "承認の受付（TR-72）",
                                          "　一覧では要判断（N3）"], cand=True)
    group(1, 82, 46, "g", "共通 1 件", ["伝票の連結（TR-70）"])
    group(1, 136, 64, "g", "共通の候補 1 件", ["操作の記録（TR-73）", "　一覧の 63 件に無い"], cand=True)
    group(1, 208, 64, "i", "個別 2 件", ["受注の確定（TR-10）", "出荷の確定（TR-11）"])
    group(2, 82, 132, "i", "個別 7 件", ["請求（TR-12）", "発注・受入（TR-20・21）", "POS の売上（TR-40）", "仕訳の計上（TR-60）",
                                       "入金・消込（TR-61）", "経費精算（TR-62）"])
    group(3, 82, 98, "i", "個別 4 件", ["製造の実績（TR-30）", "所要量計算の結果（TR-31）", "勤怠の締め（TR-50）", "給与の確定（TR-51）"])

    ms = [("同期 API（参照・更新）", ["サービス HUB／ハブが受ける"]),
          ("イベント（確定のあと）", ["Outbox で送り、", "受け側で重複を除く"]),
          ("イベント", ["会計へは仕訳ゲートウェイの", "1 経路（システム構成の規則 1）"]),
          ("定時の処理・締めのイベント", ["定時の処理・ファイル 2 件", "締めのイベント 2 件。件数と合計を照合"])]
    for i, (n, subs) in enumerate(ms):
        b = f.box(i * STEP, 356, CW, 70, n, subs, tone="sys" if i == 0 else None)
        f.link(cols[i].bottom, b.top, dash=i > 0)

    f.text(6, 450, "段に入れていないのは 1 件: 評価（TR-52。他のアプリに出ない）。線の位置と各取引の置き場所は案。", SUB, 400, M)
    f.tag(820, 446, "未決 N20")
    y = keys(f, 478, [("g", "共通（正本はデータ HUB。D-13）"), ("cand", "共通の候補（一覧では個別・要判断、または無い）"),
                      ("c", "個別（正本は発生元のアプリ）")])
    keys(f, y + 26, [("line", "すぐ（操作の中で呼ぶ）"), ("dashline", "後で（確定のあと・定時）"),
                     ("none", "枠に着く線 = 枠の中の全部が相手")], head=False)
    layers(f, 516, {"L3", "L4"})
    return f.svg()


# ── 図 A-22 取引テーブルの汎化（素案。ER 図）──
def transaction_model() -> str:
    f = Fig("TXM", 706, "取引テーブルの汎化の素案の ER 図。上は汎化した取引で、取引ヘッダ（取引 ID・テナント・種類・Who・When・Where・Why・状態。直さず追記）と"
                        "取引明細（What・FromWhere・ToWhere・How はお金以外の量・How much はお金）が 1 対 多。残高は取引の集計、伝票の連結は元と先の取引を結ぶ。"
                        "中の段は約定・移動・金銭・記録の 4 種で、上の列を引き継ぎ固有の列を足す。下は各アプリの個別の表 18 件で、約定は受注・発注・引当・与信の消費、"
                        "移動は在庫の移動・出荷・受入・製造の実績、金銭は請求・入金と消込・経費精算・給与・仕訳・POS の売上、記録は勤怠・承認・操作の記録・評価。", width=1562)
    GW, GP = 380, 394                         # 4 種の列の幅と送り
    MX = 607                                  # 汎化した取引の枠の真ん中
    f.band(0, 0, 2 * MX, 204, BG4, BD)
    f.text(12, 21, "取引 — すべての取引が持つ列の組（7W2H）。汎化（共通の型・論理）の素案", NAME, 700)
    table(f, 10, 32, 530, "取引ヘッダ（1 件の取引に 1 行）",
          ["取引 ID（全社 ID）・テナント・取引の種類", "Who 当事者（起票者・承認者・取引先）と役割", "When 発生日時・計上日・基準日",
           "Where 拠点・倉庫・店舗・チャネル", "Why 事由（区分・理由）・元の取引", "状態（未確定 → 確定 → 取消）。直さず追記"], kind="c")
    table(f, 674, 32, 530, "取引明細（1 件の取引に複数行）",
          ["What 品目・サービス", "FromWhere 移動元（場所・口座・相手）", "ToWhere 移動先（場所・口座・相手）",
           "How 数量・単位・時間（お金以外の量）", "How much 金額・単価・税・通貨（お金）"], kind="c")
    rel(f, (540, 92), (674, 92), a="one", b="many", label="1 対 多", at=(MX, 85))
    kbox(f, 1270, 32, 292, 84, "c", "残高（取引の集計）", ["在庫・売掛・与信の残り・休暇の残", "取引から計算し、直接は書かない"])
    kbox(f, 1270, 126, 292, 78, "c", "伝票の連結（X8）", ["元の取引 ↔ 先の取引", "受注 → 出荷 → 請求 → 仕訳を辿る"])
    f.link((1204, 60), (1270, 60), dash=True, label="集計", at=(1242, 53))
    f.text(MX, 196, "下の 4 種は、この列の組をそのまま引き継ぎ、種類に固有の列だけを足す", SUB, 700, T, "middle")

    kinds = [("約定（約束）", ["相手との約束。状態が進む", "主な列: Who・What・How・How much", "足す列: 納期・有効期限"]),
             ("移動（物の動き）", ["From / To が場所", "主な列: What・How（数量）", "足す列: ロット（I4）"]),
             ("金銭（お金の動き）", ["From / To が勘定・口座・相手", "主な列: How much", "足す列: 支払期日・税区分"]),
             ("記録（実績・申請）", ["物もお金も動かない事実", "主な列: Who・When・How（時間）", "足す列: 承認の段階"])]
    for i, (n, cols) in enumerate(kinds):
        table(f, i * GP, 248, GW, n, cols, kind="c")
    # 4 種 → 取引（汎化）。1 本の母線にまとめる
    rel(f, (GW / 2, 248), (GW / 2, 226), (MX, 226), (MX, 204), a=None, b="isa")
    for x in (GW / 2 + i * GP for i in (1, 2, 3)):
        f.link((x, 248), (x, 226), (MX, 226), head=False, join=True)

    S, H, C, HC = (False, False), (True, False), (False, True), (True, True)      # (ハブ, 未割当・候補)
    rows = [
        [("受注", "sales・P15・TR-10", S), ("発注", "未割当（Q-31）・P16・TR-20", C),
         ("引当", "hub（仮。N5）・I14・TR-02", H), ("与信の消費", "hub（候補）・TR-13", HC)],
        [("在庫の移動", "hub・I13・TR-03", H), ("出荷", "sales・P15・TR-11", S),
         ("受入", "未割当（Q-31）・P16・TR-21", C), ("製造の実績", "production・I15・TR-30", S)],
        [("請求", "sales・P15・TR-12", S), ("入金・消込", "accounting・TR-61", S), ("経費精算", "未割当（Q-39）・TR-62", C),
         ("給与", "hcm・O18・TR-51", S), ("仕訳", "accounting・X12・TR-60", S), ("POS の売上", "未割当（Q-31）・I16・TR-40", C)],
        [("勤怠", "hcm・O18・TR-50", S), ("承認", "hub（候補）・TR-72", HC), ("操作の記録", "hub（候補）・TR-73", HC),
         ("評価", "hcm・TR-52", S)],
    ]
    for i, items in enumerate(rows):
        x = i * GP
        grp = f.target(x, 376, GW, 36 + 58 * ((len(items) + 1) // 2), BG4, BD)
        f.text(x + GW / 2, 396, "個別の表（スキーマ）", SUB, 700, M, "middle")
        for k, (name, sub, (hub, cand)) in enumerate(items):
            f.box(x + 8 + k % 2 * 185, 406 + 58 * (k // 2), 179, 52, name, sub, shape="db", tone="sys" if hub else None, future=cand)
        cx = x + GW / 2
        rel(f, (cx, grp.y), (cx, 339), a=None, b="isa")

    f.text(6, 610, "スキーマ名はインフラ構成 §4.1（hub は今のマスタ管理ハブ。サービス HUB・データ HUB への分け方は N27）。番号はエンティティの一覧と §4。", SUB, 400, M)
    f.text(6, 628, "汎化は列の名前と意味を揃える論理の汎化で、物理の表は各アプリに置く案（§6.3 の案 2）。1 つの汎用の表にまとめる案は採らない。", SUB, 400, M)
    keys(f, 654, [("isa", "汎化（下は上の列を持つ）"), ("onemany", "1 対 多"), ("dbsys", "ハブ（hub）の表"),
                  ("db", "各アプリの表"), ("dbdash", "未割当・候補"), ("dashline", "集計する")])
    layers(f, 670, {"L5"})
    return f.svg()
