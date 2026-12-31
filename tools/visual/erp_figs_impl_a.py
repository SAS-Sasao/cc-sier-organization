"""インプリメント設計 08 の図 A-26・A-30・A-31（エージェントチーム）。1 つの関数が 1 枚。

3 枚は同じ並び方にそろえる: リードが上、担当がその下、出すものが下、人の関門はひし形。
"""
from erp_parts import BG2, BG4, M, NAME, SUB, T, W, Fig, product_icon


def _gate(f, cx, cy, title, lines, next_name, next_sub):
    """人の関門（ひし形）。左に通す条件、右に次のチーム。cx の真上から線を受ける。"""
    dm = f.diamond(cx, cy, 80, 44, "承認")
    x = dm.x - 12
    f.text(x, cy - 12, title, NAME, 700, T, "end")
    for i, s in enumerate(lines):
        f.text(x, cy + 6 + i * 17, s, SUB, 400, M, "end")
    nx = f.box(W - 156, cy - 26, 156, 52, next_name, next_sub)
    f.link(dm.right, nx.left)
    return dm


# ── 3 つのチームと、人の関門（図 A-26）──
def teams_overview_v2() -> str:
    f = Fig("TM", 696, "3 つのエージェントチームと人の関門の案。顧客との接点を要件定義チームが読み、要件の承認を経て設計チーム、設計の承認を経て実装チームへ渡る。"
                       "実装の後に人がエビデンスを確かめる受入がある。下はハーネスと、GitHub と AWS の置き場所。")
    TX, TW = (208, 534, 860), 224
    GY = 130
    teams = [
        ("要件定義チーム", "手元・Agent Teams", "リード: PM", "Skill req-team",
         ["要望の抽出・スコープ・WBS", "機能・非機能・構成と利用技術", "PJ 計画・課題とリスク・見積もり", "問合せ一覧・レビュー 4 観点"],
         "docs/01-requirements/"),
        ("設計チーム", "手元・Agent Teams", "リード: 設計の担当", "Skill design-team",
         ["機能・画面・IF・API・データ", "アーキテクチャ・諸元・モジュール", "AI 用の設計書・単体テスト仕様", "攻めるレビュー・3 観点"],
         "docs/02-design/・specs/"),
        ("実装チーム", "Actions・Subagent", "オーケストレーター", "Skill build-loop",
         ["テストを先に書く（仕様から起こす）", "実装（仕様書と期待値は直せない）", "観点別のレビュー・リリース", "エビデンス・運用の調査"],
         "src/・tests/（IaC は別）"),
    ]
    for x, (name, place, lead, skill, members, out) in zip(TX, teams):
        f.band(x, 0, TW, 270, BG4, M)
        f.text(x + TW / 2, 20, name, NAME, 700, T, "middle")
        f.text(x + TW / 2, 38, place, SUB, 400, M, "middle")
        f.front.append(product_icon("Claude", x + 10, 13))
        if "Actions" in place:
            f.front.append(product_icon("GitHub Actions", x + TW - 32, 13))
        f.box(x + 6, 48, TW - 12, 48, lead, skill)
        f.box(x + 6, 104, TW - 12, 98, "担当の受け持ち", members)
        f.box(x + 6, 210, TW - 12, 50, "出すもの", out)

    # 入力 → 要件定義 → 承認 → 設計 → 承認 → 実装
    f.box(0, 48, 180, 164, "顧客との接点", ["RFP・議事録・チャット", "チケット（Backlog・", "Jira・GitHub Issues）",
                                            "→ MCP で読む", "（読むだけ）", "既存資料", "過去案件の知識（K9）"], icon="GitHub")
    f.link((180, GY), (TX[0], GY))
    for i, (title, tag) in enumerate([("要件の承認", "タグ req/vN"), ("設計の承認", "タグ spec/vN")]):
        cx = (TX[i] + TW + TX[i + 1]) / 2
        dm = f.diamond(cx, GY, 60, 42, "承認")
        f.text(cx, GY - 30, title, SUB, 700, T, "middle")
        f.text(cx, GY + 40, tag, SUB, 400, M, "middle")
        f.link((TX[i] + TW, GY), dm.left)
        f.link(dm.right, (TX[i + 1], GY))
    cx3 = TX[2] + TW / 2
    dm = f.diamond(cx3, 314, 68, 44, "受入")
    f.link((cx3, 270), dm.top)
    f.text(dm.x - 10, 303, "受入: 人がエビデンスを確かめる", SUB, 700, T, "end")
    f.text(dm.x - 10, 322, "PR を承認（CODEOWNERS）→ リリース", SUB, 400, M, "end")

    # ハーネス
    f.box(0, 348, W, 52, "ハーネス — 汎用版から案件へ写し、直しは同期の PR で届けて 3 チームを囲む",
          "CLAUDE.md（200 行未満）・ルール（対象パスつき）・Skill・Subagent・hooks H1〜H13（案件の設定に置く）・settings.json（権限）・.mcp.json（版を固定）", icon="Claude")

    # GitHub
    f.box(0, 416, 180, 76, "GitHub（正本）", ["案件ごとに 2 つ: アプリ", "とインフラ。版はタグ", "承認は CODEOWNERS"], icon="GitHub")
    g1 = f.box(TX[0], 420, TW, 68, "docs/01-requirements/", ["要件定義書一式（YAML が原本）", "タグ req/vN（要件の承認）"])
    g2 = f.box(TX[1], 420, TW, 68, "docs/02-design/・specs/", ["設計書・Gherkin・詳細の YAML", "タグ spec/vN（仕様書の凍結）"])
    g3 = f.box(TX[2], 420, TW, 68, "src/・tests/ と IaC", ["IaC はインフラのリポジトリ", "タグ vX.Y.Z（リリース）"])
    f.link(g1.right, g2.left, label="読む", at=((g1.r + g2.x) / 2, g1.cy - 8))
    f.link(g2.right, g3.left, label="読む", at=((g2.r + g3.x) / 2, g2.cy - 8))

    # AWS
    f.box(0, 514, 180, 106, "AWS", "直近と近い将来", icon="AWS")
    f.text(TX[0] + TW / 2, 571, "（要件定義では使わない）", SUB, 400, M, "middle")
    cat = f.box(TX[1], 514, TW, 106, "仕様のカタログ\n（近い将来）", ["S3・Glue の業務文脈・", "AWS Context", "GitHub から同期（N44）"], future=True,
                icon=("Amazon S3", "AWS Glue", "AWS", "GitHub"))
    ver = f.box(TX[2], 514, TW, 106, "検証環境とエビデンス", ["IaC で作った環境で E2E", "（反映の権限は OIDC）", "エビデンスは S3", "（できるまでは Actions）"],
                icon=("OpenID Connect", "Amazon S3", "GitHub Actions"))
    f.link(g2.bottom, cat.top, dash=True)
    f.link(g3.bottom, ver.top)

    f.text(0, 640, "全体が案。3 チームは Claude Code で動く。チーム間はファイルとタグで渡し、会話では渡さない。環境は、インフラのリポジトリのチーム（infra-team）が IaC で作る", SUB, 400, T)
    f.text(0, 658, "種別がマイグレか混在の案件は、要件定義の前にマイグレのチームも呼ぶ（マイグレーションのチームの図「案件の種別とチーム」）", SUB, 400, T)
    f.legend(684, {"claude": "Claude Code", "diamond": "人の関門", "future": "近い将来に作る", "solid": "渡す・読む", "dash": "近い将来の同期"})
    return f.svg()


def _team_top(f, lead, lead_sub, in_name, in_subs, frame_h):
    """リード・担当の枠・入力。戻り値は担当の枠の下の端。"""
    ld = f.box(208, 0, W - 208, 56, lead, lead_sub, icon="Claude")
    f.band(208, 80, W - 208, frame_h, BG4, M)
    f.link(ld.bottom, (ld.cx, 80))
    f.box(0, 80, 180, frame_h, in_name, in_subs)
    f.link((180, 80 + frame_h / 2), (208, 80 + frame_h / 2))
    return 80 + frame_h


# ── 要件定義チーム（図 A-30）──
def req_team_v2() -> str:
    f = Fig("RT", 696, "要件定義チームの構成の案。リードが上、担当がその下、出すものと 4 観点のレビュアーがさらに下。要件の承認を通ると設計チームへ渡る。")
    bottom = _team_top(f, "リード: PM のセッション（Claude Code） + Skill req-team", "計画・割り振り・突き合わせ。問合せ一覧（INQ）をまとめ、PM が顧客に送る",
                       "入力（MCP で読む）", ["RFP（PDF・Word・", "PPT・Excel）", "議事録・チャット（M365）", "チケット（Backlog・Jira）",
                                              "議事録などは H13 で", "伏せ字にして渡す", "過去案件の型（K9）"], 292)
    X0, IW, BH = 216, 860, 80

    def row(y, items, gaps):
        w = (IW - sum(gaps)) / len(items)
        out, x = [], X0
        for i, (n, subs) in enumerate(items):
            out.append(f.box(x, y, w, BH, n, subs))
            x += w + (gaps[i] if i < len(gaps) else 0)
        return out

    row(90, [("req-elicitor", ["RFP・入力の取り込み", "RFP 項目（RFP）・要望一覧（RQ）", "PMBOK: スコープ（引き出し）"]),
             ("stakeholder-analyst", ["ステークホルダー", "決める人・関心・会議体", "PMBOK: ステークホルダー"]),
             ("scope-analyst", ["スコープと WBS", "対象・対象外・未決（Q）", "PMBOK: スコープ（定義・構造）"])], [12, 12])
    r2 = row(180, [("biz-analyst", ["業務要件", "誰の業務をどう変えるか", "SIer 固有（BR）"]),
                   ("fr-analyst", ["システム要件: 機能", "機能・画面・帳票・IF", "SIer 固有（FN）"]),
                   ("nfr-analyst", ["システム要件: 非機能", "非機能要求グレード", "SIer 固有（NF）"]),
                   ("system-architect", ["構成と利用技術", "ハード・OS・ミドル", "SIer 固有"])], [24, 12, 12])
    f.link(r2[0].right, r2[1].left)
    f.link((r2[0].cx, 260), (r2[0].cx, 272), (r2[2].cx, 272), (r2[2].cx, 260))
    row(284, [("pm-planner", ["PJ 計画書・日程", "体制・会議体・変更管理", "PMBOK: ガバナンス・日程・資源"]),
              ("risk-manager", ["課題とリスク", "影響・対応・期限・持ち主", "PMBOK: リスク"]),
              ("estimator", ["見積もり（案）", "工数・金額。過去案件が根拠", "PMBOK: ファイナンス"])], [12, 12])

    # レビュアーと出すもの
    OY, OH, OX = bottom + 28, 152, 480
    rv = f.box(208, OY, 248, OH, "req-reviewer ×4", ["新しい文脈で採点だけする", "網羅・整合・顧客の言葉との", "対応・設計できる粒度か", "0.85 未満なら 1 回だけ直す"])
    f.link((rv.cx, bottom), rv.top)
    f.band(OX, OY, W - OX, OH, BG2, M)
    f.text(OX + 16, OY + 24, "出すもの（docs/01-requirements/）", NAME, 700)
    cols = [["RFP 項目一覧・入力の整理表", "要望一覧（RQ）・スコープ定義", "未決の一覧（Q）・問合せ一覧（INQ）", "ステークホルダー一覧・会議体",
             "WBS・スケジュール", "課題・リスク管理表（IS・RK）"],
            ["PJ 計画書", "業務要件（BR・BP。誰の業務か）", "システム要件: 機能（FN）・非機能（NF）", "構成の全体イメージ・利用技術",
             "見積もり（工数・金額）", "用語集（TM。確定は人）"]]
    for i, items in enumerate(cols):
        for k, s in enumerate(items):
            f.text(OX + 16 + i * 290, OY + 48 + k * 18, s, SUB, 400, T)
    f.link(((OX + W) / 2, bottom), ((OX + W) / 2, OY))

    GY = OY + OH + 48
    dm = _gate(f, (OX + W) / 2, GY, "要件の承認（人の関門）", ["顧客と読み合わせ・段が「要件」の問合せは回答済み", "金額は人が決める → タグ req/vN"],
               "設計チームへ", "req/vN を読む")
    f.link((dm.cx, OY + OH), dm.top)
    f.text(0, GY + 56, "全体が案。メンバーどうしは直接メッセージで食い違いを指摘し合う（Agent Teams）", SUB, 400, T)
    f.text(0, GY + 74, "「PMBOK:」は PMBOK ガイド第 8 版の領域から引いた担当、「SIer 固有」は PMBOK に無い担当。領域の名前は二次情報で、PMI の原文では確かめていない", SUB, 400, T)
    f.legend(GY + 100, {"diamond": "人の関門", "solid": "渡す"})
    f.H = GY + 112
    return f.svg()


# ── 設計チーム（図 A-31）──
def design_team_v2() -> str:
    f = Fig("DT", 772, "設計チームの構成の案。リードが上、担当がその下で、番号は書く順。出すものと 3 観点のレビュアーがさらに下。設計の承認を通ると実装チームへ渡る。")
    bottom = _team_top(f, "リード: 設計の担当のセッション（Claude Code） + Skill design-team", "要件の版を固定して読む。割り振り、ID のつながりを検査する（Skill trace-check）",
                       "入力", ["承認済みの要件", "（タグ req/vN）", "知識（K1〜K9）", "過去案件の設計", "プロダクトの標準"], 342)
    X0, BW, BH = 216, 278, 76
    rows = [
        ("構造とデータ", [(1, "system-architect", ["アーキテクチャと諸元", "C4 のコンテナ図・配置・ADR", "C4・arc42（横断の概念）"]),
                          (2, "data-architect", ["データ設計", "エンティティ定義の YAML・ER・CRUD", "特許庁: エンティティ一覧・定義"]),
                          (2, "module-designer", ["モジュール構成とクラス", "層・依存の向き・主要なクラス", "arc42: ビルディングブロック"])]),
        ("機能・画面・IF", [(2, "function-designer", ["機能とバッチ", "機能一覧・機能設計書・バッチ", "特許庁: 機能一覧・バッチ一覧"]),
                            (2, "ux-designer", ["画面と帳票（UI/UX）", "画面一覧・遷移図・画面設計書", "特許庁: 画面一覧・遷移図"]),
                            (2, "interface-designer", ["IF と API・入出力", "外部 IF・API・データフロー", "特許庁: 外部 IF・サービス IF"])]),
        ("AI 用の設計書", [(3, "spec-writer", ["AI 用の設計書", "Gherkin のシナリオと詳細 YAML", "BDD（発見・定式化・自動化）"]),
                           (3, "test-designer", ["単体テスト仕様", "パターン網羅と期待値（UT）", "同値・境界値・決定表・状態遷移"]),
                           (3, "spec-challenger", ["仕様を攻める", "抜け・矛盾・テストできない書き方", "O'Reilly: 下書き → 攻める → 人"])]),
    ]
    for r, (label, items) in enumerate(rows):
        top = 84 + r * 111
        f.text(X0, top + 17, label, SUB, 700, M)
        for i, (no, n, subs) in enumerate(items):
            f.box(X0 + i * (BW + 13), top + 32, BW, BH, n, subs, num=no)

    # レビュアーと出すもの
    OY, OH, OX = bottom + 28, 164, 480
    rv = f.box(208, OY, 248, OH, "design-reviewer ×3", ["新しい文脈で採点だけする", "データ・セキュリティ・", "テストのしやすさの観点", "0.85 未満なら 1 回だけ直す"])
    f.link((rv.cx, bottom), rv.top)
    f.band(OX, OY, W - OX, OH, BG2, M)
    f.text(OX + 14, OY + 24, "出すもの", NAME, 700)
    cols = [(OX + 14, "docs/02-design/（人が読む・YAML が原本）",
             ["機能一覧・機能設計書（FN）・バッチ（BT）", "画面一覧・遷移図・画面設計書（SC）・帳票", "外部 IF（IF）・API（API）・データフロー",
              "エンティティ・ER・CRUD マトリックス", "アーキテクチャ・ADR・諸元", "モジュール構成・クラス（MD）"]),
            (OX + 330, "specs/（AI 用の設計書）",
             ["features/ … Gherkin（要件 ID のタグ）", "design/ … 画面・API・データ・ルール", "unit/ … 単体テスト仕様（UT）"])]
    for x, head, items in cols:
        f.text(x, OY + 46, head, SUB, 700, T)
        for k, s in enumerate(items):
            f.text(x, OY + 64 + k * 17, s, SUB, 400, T)
    f.link(((OX + W) / 2, bottom), ((OX + W) / 2, OY))

    GY = OY + OH + 48
    dm = _gate(f, (OX + W) / 2, GY, "設計の承認（人の関門）", ["設計の担当・PM・業務の担当", "仕様書を凍結 → タグ spec/vN"],
               "実装チームへ", "spec/vN を読む")
    f.link((dm.cx, OY + OH), dm.top)
    f.text(0, GY + 56, "全体が案", SUB, 400, T)
    f.legend(GY + 82, {"badge": "書く順。1 を先に出し（ほかの前提）、2 は並行、3 は 2 のあと", "diamond": "人の関門", "solid": "渡す"})
    f.H = GY + 94
    return f.svg()
