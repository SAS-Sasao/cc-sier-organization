"""PJ 運営の頁の図（週次スケジュール N-01・フェーズ × 成果物 R-03）。"""
from erp_parts import AC, BG2, BG3, BG4, DG, M, NAME, SUB, T, W, Fig, product_icon, tw


# ── N-01 事前整理の週次計画 ──
def week_plan_v2() -> str:
    f = Fig("N01", 552,
            "事前整理の週次計画（12/16〜1/29）。週は矢羽で、P1 12/16〜18、P2 12/21〜25、年末年始は休み（仮定）、"
            "P3 1/5〜8、P4 1/12〜15、P5 1/18〜22、P6 1/25〜29、右端が 2 月の PJ 開始。"
            "横の帯は上から柱 1 企画、オーナーの判断、柱 2 アーキ、柱 3 インプリ。"
            "横の矢印は帯の中の流れで、各帯の通し読みと 2 月の入口から 2 月へ進む。"
            "帯をまたぐ矢印は、共通トランザクションとサービス HUB 2 案から比較の観点と重みの判断へ、"
            "費用の試算から HUB の方式の判断へ、その判断から食い違いの反映へ、"
            "ターゲットの判断から目標シナリオ・ブランディングへ、価格の判断からマーケティングへ、"
            "MVP の範囲の判断から素案の確定へ、スタックの前提から穴の明示へ。"
            "実働はカレンダー上 27 日で、オーナーが使える時間は未確認。")
    cols = {"P1": (112, 120), "P2": (248, 140), "P3": (456, 120), "P4": (598, 124), "P5": (744, 122), "P6": (886, 104)}

    for i, (x1, x2, name, sub) in enumerate([
            (108, 240, "P1", "12/16〜18"), (244, 394, "P2", "12/21〜25"), (450, 588, "P3", "1/5〜8"),
            (592, 734, "P4", "1/12〜15"), (738, 878, "P5", "1/18〜22"), (882, 998, "P6", "1/25〜29"),
            (1004, 1084, "2 月", "PJ 開始")]):
        f.chevron(x1, x2, 0, 48, name, sub, alt=i % 2 == 1)

    # 横の帯（企画・オーナーの判断・アーキ・インプリ）
    def lane(y, h, names, subs, fill, person=False, product=""):
        f.back.append(f'<rect x="0" y="{y:g}" width="1000" height="{h:g}" fill="{fill}" stroke="var(--border)"/>')
        f.back.append(f'<rect x="0" y="{y:g}" width="104" height="{h:g}" fill="{BG4}" stroke="var(--border)"/>')
        tot = 18 * len(names) + 17 * len(subs) + (22 if person else 26 if product else 0)
        yy = y + (h - tot) / 2
        if person:
            f.back.append(DG.glyph("user", 8, yy, 18, T))
            yy += 22
        if product:
            f.back.append(product_icon(product, 6, yy, 22))
            yy += 26
        yy += 14
        for s in names:
            f.text(6, yy, s, NAME, 700)
            yy += 18
        for s in subs:
            f.text(6, yy, s, SUB, 400, M)
            yy += 17

    lane(54, 92, ["柱 1 企画"], ["費用・", "ターゲット・", "ブランド・マーケ"], BG2)
    lane(150, 124, ["オーナー", "の判断"], ["その週に", "決めていただく"], BG3, person=True)
    lane(278, 102, ["柱 2 アーキ"], ["ブループリント"], BG2, product="AWS")
    lane(384, 108, ["柱 3 インプリ"], ["インプリメント", "設計の素案"], BG2, product="Claude")

    # 年末年始（休み）の列
    f.back.append(f'<rect x="396" y="0" width="50" height="492" fill="{BG4}" stroke="var(--border2)"/>')
    f.text(421, 15, "年末", SUB, 700, T, "middle")
    f.text(421, 31, "年始", SUB, 700, T, "middle")
    f.text(421, 48, "休み", SUB, 400, M, "middle")
    f.text(421, 64, "（仮定）", SUB, 400, M, "middle")

    def box(col, y, h, name, subs=(), **kw):
        x, w = cols[col]
        return f.box(x, y, w, h, name, subs, **kw)

    ay, ah = 61, 57
    a = [box("P1", ay, ah, "未決の確認", ["期限が 12/12 の", "未決 7 件"]),
         box("P2", ay, ah, "背景・競合", ["ターゲットの素案"]),
         box("P3", ay, ah, "費用の試算", ["価格・開発・運用費"]),
         box("P4", ay, ah, "目標シナリオ", ["ブランディング"]),
         box("P5", ay, ah, "マーケティング", ["ロードマップ・MVP"]),
         box("P6", ay, ah, "通し読み", ["企画素案 1 冊"])]
    dy, dh = 158, 92
    d = [box("P1", dy, dh, "比較の観点\nと重み", ["リアルタイムの線", "N20"]),
         box("P2", dy, dh, "ターゲット", ["D-16 で決定", "MDM の削除の扱い", "与信・操作の記録", "の共通化 N22"]),
         box("P3", dy, dh, "課金単位 Q-41", ["サービス HUB の", "方式の確定 D-22", "停止時の受注 N25"]),
         box("P4", dy, dh, "価格 Q-14"),
         box("P5", dy, dh, "MVP の範囲"),
         box("P6", dy, dh, "2 月の入口", ["入場条件 8 つ"])]
    by, bh = 287, 60
    b = [box("P1", by, bh, "共通\nトランザクション", ["サービス HUB 2 案"]),
         box("P2", by, bh, "全体図の更新", ["MDM の入口"]),
         box("P3", by, bh, "スタックの前提", ["論点の起票"]),
         box("P4", by, bh, "食い違いの反映", ["システム・インフラ", "構成の 5 点"]),
         box("P5", by, bh, "整合の確認"),
         box("P6", by, bh, "通し読み", ["ブループリント"])]
    cy, ch = 399, 78
    c = [box("P2", cy, ch, "位置づけの案", ["システムインプリメント", "設計・サブ設計 10 本", "AI 駆動開発の将来像"]),
         box("P3", cy, ch, "穴の明示", ["2 月に決めること"]),
         box("P4", cy, ch, "小さな試行", ["（任意）"], future=True),
         box("P5", cy, ch, "素案の確定"),
         box("P6", cy, ch, "通し読み", ["インプリ素案"])]
    feb = f.box(1010, ay, 74, cy + ch - ay, "2 月", ["PJ 開始", "要件定義へ", "日程は", "2 月に", "決まる"])

    # 帯の中の流れ
    for row in (a, b, c):
        for p, q in zip(row, row[1:]):
            f.link(p.right, q.left)
    for last in (a[-1], d[-1], b[-1], c[-1]):
        f.link(last.right, (feb.x, last.cy))

    # 帯をまたぐ依存と、判断の効き先
    f.link(b[0].top, (b[0].cx, d[0].b))                  # HUB 2 案の比較 → 観点と重み
    f.link(a[2].bottom, d[2].top)                        # 費用の試算 → HUB の方式
    mid = 138                                            # 企画と判断の間の通り道
    x4, x5 = a[3].x + 32, a[4].x + 40
    f.link(d[1].top, (d[1].cx, mid), (x4, mid), (x4, a[3].b))           # ターゲット → 目標・ブランディング
    f.link((d[3].r - 30, d[3].y), (d[3].r - 30, mid), (x5, mid), (x5, a[4].b))   # 価格 → マーケティング
    low = 266                                            # 判断とアーキの間の通り道
    f.link(d[2].bottom, (d[2].cx, low), (b[3].cx, low), b[3].top)       # HUB の方式 → 食い違いの反映
    f.link(b[2].bottom, (b[2].cx, cy))                   # スタックの前提 → 穴の明示
    gx = d[4].r + 10                                     # P5 と P6 の間の通り道
    f.link(d[4].right, (gx, d[4].cy), (gx, 372), (c[3].cx, 372), c[3].top)      # MVP の範囲 → 素案の確定

    f.text(10, 511, "実働はカレンダー上 27 日（12/29〜1/4 と 1/11 を休みと仮定）。オーナーが使える時間は未確認", SUB, 400, M)
    f.legend(536, {"claude": "Claude Code", "solid": "流れと依存（帯をまたぐ線は、依存か判断の効き先）", "future": "任意"})
    return f.svg()


# ── R-03 フェーズ × 成果物 ──
def phase_deliverables_v2() -> str:
    f = Fig("R03", 734,
            "フェーズと成果物の対応。横は企画、業務要件、システム要件、概要設計（基本設計）、詳細設計へ。"
            "縦は企画・投資判断、業務、システム、データ、外部 IF、方式・標準、管理の 7 系統。"
            "矢印は「これが決まらないと次が書けない」向きで、企画書から業務要件定義書、そこからシステム要件定義書と"
            "概念データモデル、システム要件定義書から概念データモデルと外部 IF 一覧、概念データモデルから論理データモデル、"
            "外部 IF 一覧から外部 IF 設計、論理データモデルと外部 IF 設計からアーキテクチャ方針、そこから詳細設計・実装へ進む。"
            "標準ドキュメントと管理ドキュメントは全フェーズで使う。成果物名は正式決定前の呼び名。")
    X0, CW, BW = 124, 192, 162
    col = lambda i: X0 + i * CW
    for i, s in enumerate(["企画", "業務要件", "システム要件", "概要設計（基本設計）", "詳細設計へ"]):
        f.chevron(col(i), col(i) + CW - 1, 0, 34, s, alt=i % 2 == 1)
    f.text(8, 22, "成果物の系統", SUB, 700, M)

    rows = ["企画・投資判断", "業務", "システム", "データ", "外部 IF", "方式・標準", "管理"]
    hs = [92, 92, 92, 92, 92, 100, 66]
    ys = [40 + sum(hs[:i]) for i in range(len(hs))]
    for i, name in enumerate(rows):
        f.lane(ys[i], hs[i], name, head=116, alt=i % 2 == 1, glyph="")

    # 全フェーズで使う帯
    def band(row, title, lines, icons=()):
        y, h = ys[row], hs[row]
        f.band(col(0), y + 5, W - col(0) - 6, h - 10, f"color-mix(in srgb,{AC} 10%,{BG2})")
        yy = y + (h - 18 - 17 * len(lines)) / 2 + 14
        f.text(col(0) + 14, yy, title, NAME, 700)
        for k, p in enumerate(icons):
            f.front.append(product_icon(p, col(0) + 22 + tw(title, NAME) * .94 + k * 24, yy - 16, 20))
        for s in lines:
            yy += 18
            f.text(col(0) + 14, yy, s, SUB, 400, M)

    band(5, "標準ドキュメント（全フェーズで使う）",
         ["E-5 AI 駆動開発標準 ／ E-6 GitHub 運用標準 ／", "E-7 クラウド標準（AWS / Vercel）"], ("GitHub", "AWS", "Vercel"))
    band(6, "管理ドキュメント（全フェーズで使う）", ["F-1 未決事項台帳 ／ PJ 運営ガイド ／ F-3 WBS・体制図"])

    def node(row, c, name, subs):
        return f.box(col(c) + 15, ys[row] + 7, BW, 78, name, subs)

    kikaku = node(0, 0, "企画書 A-1〜A-9", ["背景・市場・競合", "価格・ロードマップ"])
    gyomu = node(1, 1, "業務要件定義書", ["業務一覧・業務フロー・", "法令要件", "B-2〜B-4 ほか"])
    sysreq = node(2, 2, "システム要件定義書", ["機能一覧・権限・非機能", "C-1・C-3・D-1 ほか"])
    dmodel = node(3, 2, "概念データモデル", ["主要エンティティと関連", "C-4"])
    dlogic = node(3, 3, "論理データモデル", ["共通マスタ・テナント方式", "G-1（案）"])
    iflist = node(4, 2, "外部 IF 一覧", ["内部 8 / 外部 11 /", "商流 3", "C-5"])
    ifdes = node(4, 3, "外部 IF 設計", ["項目・電文・エラー処理", "G-2（案）"])
    ay = ys[5] + 11
    arch = f.box(col(3) + 15, ay, BW, 78, "アーキテクチャ方針", ["全体図 A-01 の確定版", "G-3（案）"])
    nxt = f.box(col(4) + 15, ay, BW, 78, "詳細設計・実装", ["ここから先"])

    f.link(kikaku.right, (gyomu.cx, kikaku.cy), gyomu.top)
    f.link(gyomu.right, (sysreq.cx, gyomu.cy), sysreq.top)
    f.link(gyomu.bottom, (gyomu.cx, dmodel.cy), dmodel.left,
           label="法令要件", at=(gyomu.cx + 6, sysreq.cy + 4), anchor="start")
    f.link(sysreq.bottom, dmodel.top)
    gx = sysreq.x - 20
    f.link(sysreq.left, (gx, sysreq.cy), (gx, iflist.cy), iflist.left)
    f.link(dmodel.right, dlogic.left)
    f.link(iflist.right, ifdes.left)
    rx = dlogic.r + 15
    f.link(dlogic.right, (rx, dlogic.cy), (rx, arch.cy - 14), (arch.r, arch.cy - 14))
    f.link(ifdes.bottom, arch.top)
    f.link((arch.r, arch.cy + 14), (nxt.x, arch.cy + 14))

    f.text(10, ys[6] + hs[6] + 20, "成果物名は正式決定前の呼び名。（案）の付く ID は、概要設計の成果物の案", SUB, 400, M)
    f.legend(ys[6] + hs[6] + 46, {"solid": "これが決まらないと次が書けない"})
    return f.svg()
