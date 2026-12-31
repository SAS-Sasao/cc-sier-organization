"""インプリメント設計 01（AI 駆動開発の環境）と 05（プロダクトの標準）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
from erp_parts import BG4, M, NAME, SUB, T, W, Fig, product_icon


# ── 図 O-05 Claude Code で標準化すべきファイルの一覧 ──
def standard_units_v2() -> str:
    f = Fig("O05", 392, "Claude Code で標準化する 12 の単位の升目。行は役割、列は現状。"
                        "標準あり 5: CLAUDE.md（201 行）、rules/（非公式。9 本）、skills/（19 種）、hooks/（26 本）、.mcp.json。"
                        "一部・基準未定 4: memory（基準未定）、agents/（命名未統一）、settings.json（方針未定）、plugins/（版管理なし）。"
                        "無し 3: agent-teams、keybindings、statusline 他。")
    X0 = 124
    CW = (W - X0) / 3
    for i, (n, s) in enumerate((("標準あり", "5 単位"), ("一部・基準未定", "4 単位"), ("無し（作る）", "3 単位"))):
        x = X0 + i * CW
        f.band(x + 4, 0, CW - 8, 44, BG4)
        f.text(x + CW / 2, 19, n, NAME, 700, T, "middle")
        f.text(x + CW / 2, 36, s, SUB, 400, M, "middle")
    f.front.append(product_icon("Claude", 8, 0, 20))
    f.text(33, 15, "Claude Code", SUB, 700, T)
    f.text(10, 40, "役割＼現状", SUB, 700, M)
    rows = (
        ("指示と記憶", ([("CLAUDE.md", "プロジェクト指示書", "201 行"), ("rules/ ※非公式", "CLAUDE.md の分割", "9 本")],
                        [("memory", "持ち越す事実", "基準未定")],
                        [])),
        ("手順と役割", ([("skills/", "工程の手順＋スラッシュ", "19 種")],
                        [("agents/", "役割（Subagent）", "命名未統一")],
                        [("agent-teams", "並列編成の定義")])),
        ("制御と接続", ([("hooks/", "自動実行", "26 本"), (".mcp.json", "外部接続（版を固定）", "あり")],
                        [("settings.json", "許す・許さない操作", "方針未定")],
                        [])),
        ("配布と\n操作・表示", ([],
                                [("plugins/", "配布の単位", "版管理なし")],
                                [("keybindings", "操作の割り当て"), ("statusline 他", "表示・出力スタイル")])),
    )
    bw = (CW - 24) / 2
    for li, (name, cells) in enumerate(rows):
        y = 52 + li * 78
        f.lane(y, 76, name, head=X0, glyph="", alt=li % 2 == 1)
        for ci, items in enumerate(cells):
            for k, (n, *subs) in enumerate(items):
                f.box(X0 + ci * CW + 8 + k * (bw + 8), y + 7, bw, 62, n, subs, future=ci == 2)
    f.legend(380, {"future": "まだ無い（作る）"})
    return f.svg()


# ── 図 O-08 標準化の 2 軸 ──
def std_axes_v2() -> str:
    f = Fig("O08", 552, "開発環境の標準化とプロダクトの標準化の比べ。開発環境はいつでも直せる。12 の単位があり、変えると開発のやり方が変わる。"
                        "走りながら直してよい。現状は標準あり 5、一部 4、無し 3。プロダクトは後から直せない。8 の単位があり、"
                        "変えると顧客のデータが影響を受けて移行が必要になる。概要設計までに決める（1 月の対象）。8 単位すべて未着手。"
                        "先に決めるのはプロダクトの側。")
    X0, XM = 104, 524
    lx, lw = X0 + 10, XM - X0 - 20
    rx, rw = XM + 10, W - XM - 16
    f.text(10, 29, "比べる点", SUB, 700, M)
    f.box(lx, 0, lw, 48, "開発環境の標準化", "いつでも直せる")
    f.box(rx, 0, rw, 48, "プロダクトの標準化", "後から直せない", main=True)

    f.lane(56, 66, "対象", head=X0, glyph="")
    f.box(lx, 62, lw, 54, "Claude Code（.claude/ 配下）・GitHub・\nクラウドの使い方", size=SUB, icon=("Claude", "GitHub"))
    f.box(rx, 62, rw, 54, "製品のデータ構造・API・イベント", size=SUB)

    f.lane(122, 214, "単位", head=X0, glyph="", alt=True)
    dev = ["CLAUDE.md", "settings.json", ".mcp.json", "rules/", "skills/", "agents/",
           "hooks/", "plugins/", "memory", "agent-teams", "keybindings", "statusline 他"]
    dw = (lw - 16) / 3
    for i, n in enumerate(dev):
        f.box(lx + (i % 3) * (dw + 8), 129 + (i // 3) * 51, dw, 46, n)
    prod = [("共通マスタ DB", "スキーマ・命名・全社 ID の採番"), ("共通トランザクション", "伝票明細どうしの関連"),
            ("イベント定義", "名前・項目・版・互換性"), ("API 規約", "OpenAPI・エラー・認可"),
            ("テナント分離の実装", "判定の置き場所・漏れない保証"), ("監査証跡の形式", "誰が・いつ・何を"),
            ("法令要件の実装", "電帳法・インボイス"), ("マスタの履歴", "有効期間 / バイテンポラル")]
    pw = (rw - 8) / 2
    for i, (n, s) in enumerate(prod):
        f.box(rx + (i % 2) * (pw + 8), 129 + (i // 2) * 51, pw, 46, n, s)

    for k, (name, left, right) in enumerate((
            ("変えると", ("開発のやり方が変わる",), ("顧客のデータが影響を受ける", "移行が必要になる")),
            ("決める時期", ("走りながら直してよい",), ("概要設計までに決める", "1 月の対象")),
            ("現状", ("標準あり 5 / 一部 4 / 無し 3", "内訳は図 O-05"), ("8 単位すべて未着手",)))):
        y = 336 + k * 56
        f.lane(y, 56, name, head=X0, glyph="", alt=k % 2 == 1)
        for x, w, (n, *s) in ((lx, lw, left), (rx, rw, right)):
            f.box(x, y + 6, w, 44, n, s)
    f.text(X0 + 10, 524, "先に決めるのは右側。取り返しがつかないのは右側だから", NAME, 700)
    f.legend(542, {"main": "本書が扱う側"})
    return f.svg()
