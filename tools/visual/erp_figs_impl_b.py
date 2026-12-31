"""エージェントチームとハーネス（implementation/08）と BDD のループ（09）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
from erp_figs_arch_a import _area, _icon
from erp_figs_arch_b import keys, rel, table
from erp_parts import BD, BG2, BG4, M, NAME, SUB, T, W, Fig, product_icon


def _notes(f, y, lines):
    """図の下の但し書き。"""
    for i, s in enumerate(lines):
        f.text(f.W / 2, y + 18 * i, s, SUB, 400, M, "middle")


# ── 図 A-27 BDD のループ ──
def bdd_loop_v2() -> str:
    f = Fig("A27", 654, "BDD のループ（案）。左は担当ごとの横の帯に、1 読む、2 テストの仕様を読む、3 テストを先に書く、4 実装する、5 回す、"
                        "6 AI がレビューする、7 E2E とエビデンス、8 人の受入を並べた業務フロー。5 で落ちたら 3・4 へ戻り、6 の指摘は 4 へ戻る。"
                        "右に、人を呼んで止める条件、ループの外で合格の条件を守る仕組み、残すもの。", width=1464)
    RX, RW = 1100, 364                        # 右の列
    X0, STEP, BW, BH, HEAD_W = 138, 114, 102, 74, 134
    lanes = [("build-loop と\nActions", 116, ""), ("test-writer", 86, ""), ("implementer", 86, ""),
             ("review-*\n（3 観点）", 100, ""), ("evidence-\nreporter", 86, ""), ("PM・業務の\n担当", 86, "user")]
    ys, y = [], 34
    for i, (n, h, g) in enumerate(lanes):
        f.lane(y, h, n, head=HEAD_W, alt=i % 2 == 1, glyph=g, right=W)
        # 見出しの印: Actions で回す帯と、Claude Code の担当（Skill・Subagent）の帯
        if i == 0:
            f.front += [product_icon("GitHub Actions", 9, y + 12), product_icon("Claude", 35, y + 12)]
        elif not g:
            f.front.append(product_icon("Claude", HEAD_W - 21, y + h / 2 - 9, 18))
        ys.append(y)
        y += h

    def n(col, lane, name, subs):
        top = ys[lane] + (34 if lane == 0 else 6)
        return f.box(X0 + (col - 1) * STEP, top, BW, BH, name, subs, num=col)
    b1 = n(1, 0, "読む", ["凍結した仕様書と", "設計の YAML・", "知識を読む"])
    b2 = n(2, 1, "テストの\n仕様を読む", ["穴があれば", "止めて設計へ"])
    b3 = n(3, 1, "テストを\n先に書く", ["落ちるのを", "確かめる（赤）"])
    b4 = n(4, 2, "実装する", ["仕様書と期待値", "は直せない"])
    b5 = n(5, 0, "回す", ["単体→API", "→E2E の順"])
    b6 = n(6, 3, "レビュー", ["仕様との一致", "セキュリティ", "保守性と規約"])
    b7 = n(7, 4, "E2E と\nエビデンス", ["証拠をまとめる", "道具は未決 N43"])
    b8 = n(8, 5, "人の受入", ["PR を承認し", "マージ・リリース"])

    s = f.start(b1.cx + 16, ys[0] + 14)
    f.text(s.r + 8, s.cy + 4.5, "Issue に loop:run", SUB, 400, T)
    f.link(s.bottom, (s.cx, b1.y))
    f.link(b1.right, (b2.cx, b1.cy), b2.top)
    f.link(b2.right, b3.left)
    f.link(b3.bottom, (b3.cx, b4.cy), b4.left)
    f.link(b4.top, (b4.cx, b5.cy), b5.left)
    f.link(b5.right, (b6.cx, b5.cy), b6.top)
    f.link(b6.right, (b7.cx, b6.cy), b7.top)
    f.link(b7.right, (b8.cx, b7.cy), b8.top)
    e = f.end(1066, b8.cy)
    f.link(b8.right, e.left)
    f.link(b5.top, (b5.cx, 22), (b3.cx, 22), b3.top, dash=True,
           label="落ちた: 失敗を記録して 3・4 へ戻る（上限 5 周の案）", at=((b3.cx + b5.cx) / 2, 15))
    f.link(b5.bottom, (b5.cx, b4.cy), b4.right, dash=True)
    yb = ys[3] + 92
    f.link(b6.bottom, (b6.cx, yb), (b4.cx, yb), b4.bottom, dash=True, label="指摘があれば 4 へ戻る", at=(622, yb - 6))

    bh, bp = 176, 192                         # 右の 3 つの箱の高さと送り。帯の上の端から下の端までに並べる
    f.box(RX, ys[0], RW, bh, "人を呼んで止める（loop:blocked）",
          ["やり直しの上限に達した（5 周の案）", "仕様の誤りの疑い（シナリオが矛盾する）", "検査やテストを弱めたい",
           "費用の上限に達した（額は未決）", "ほかの条件は、BDD のループ §4.3", " "], align="start")
    f.box(RX, ys[0] + bp, RW, bh, "ループの外で守る（AI が変えられない）",
          ["hooks H3: 仕様書と期待値の書き換えを止める", "（features・design・unit）", "hooks H6: 速い検査が通るまで終わらせない",
           "CODEOWNERS: specs/ は PM・業務・設計の担当ほか", "ルールセット: main は PR と検査の合格が必須", " "], align="start", main=True)
    f.box(RX, ys[0] + 2 * bp, RW, bh, "残すもの",
          ["エビデンス: 結果・スクリーンショット・動画・", "trace・ログ・版・費用・対応表", "Actions の成果物 → S3（AWS ができたら）",
           "実行の記録: 周回の数・費用・人の介入", "状態はランナーの外（Issue と PR）に置く", "不安定なテストは隔離して Issue にする"],
          align="start", icon=("GitHub Actions", "Amazon S3", "AWS"))
    _notes(f, y + 20, ["全体が案。周回の上限の数・費用の上限の額・E2E の道具（N43）は未決。合格の条件（仕様書と期待値）は、ループの中の AI が変えられない場所に置く"])
    f.legend(y + 44, {"claude": "Claude Code", "badge": "段の順番", "start": "始まり", "end": "終わり", "main": "合格の条件を守る所",
                       "solid": "次の段へ", "dash": "戻り"})
    f.H = y + 58
    return f.svg()


# ── 図 A-28 GitHub のリポジトリと AWS の置き場所 ──
def repos_aws_v2() -> str:
    f = Fig("A28", 596, "GitHub のリポジトリと AWS の置き場所（案）。案件ごとのリポジトリはアプリとインフラの 2 つ。"
                        "左は案件をまたぐ共通のハーネスと知識、案件ボードの Projects。右は AWS の検証環境、エビデンスの置き場所、"
                        "仕様のカタログ、ループを回すランナー。アプリの workflow がアプリの反映を、インフラのリポジトリが環境を受け持つ。")
    f.text(0, 16, "共通（案件のメンバーは触らない）", SUB, 700, M)
    hn = f.box(0, 34, 196, 124, "ハーネス（汎用版）", ["3 チームの Skill・", "Subagent", "hooks のスクリプト・検査",
                                                       "マイグレのチーム", "（/mig-team）", "写して配り、同期は PR"], align="start", icon=("GitHub", "Claude"))
    kn = f.box(0, 172, 196, 128, "知識", ["K1〜K10（業務・データの型・", "台帳・判定・アーキ・決定・", "過去案件）",
                                          "読むだけ。持ち主ごとに承認", "置き場所は未決（N11）"], align="start")
    f.text(95, 320, "版を指定して読む", SUB, 400, M, "middle")
    f.text(95, 337, "（どの版の知識で作ったかを残す）", SUB, 400, M, "middle")
    f.box(0, 372, 196, 142, "Projects\n（案件ボード 1 枚）", ["アプリとインフラの", "Issue・PR を 1 枚に", "自動で載せる workflow は",
                                                          "リポジトリごと（Free は", "1 つまで）"], align="start", icon="GitHub")

    _area(f, 224, 0, 496, 316, fill=BG2)
    _icon(f, "GitHub", 234, 8, 20)
    f.text(262, 23, "{案件}-app — 案件のメンバーが毎日触る", NAME, 700)
    cols = (232, 393, 537, 604)
    for x, s in zip(cols, ["置き場所", "中身", "タグ", "承認"]):
        f.text(x, 50, s, SUB, 700, M)
    rows = [("docs/01-requirements/", "要件定義書一式", "req/vN", "PM"), ("docs/02-design/", "基本設計書一式", "—", "設計の担当"),
            ("specs/features/", "Gherkin（受け入れ条件）", "spec/vN", "PM・業務の担当"),
            ("specs/design/", "詳細の YAML・対応表", "spec/vN", "PM・業務の担当"),
            ("design/…/entities/", "エンティティ定義", "spec/vN", "データスチュワード"),
            ("specs/unit/", "単体テストの仕様", "spec/vN", "設計・業務の担当"),
            ("db/", "DDL・スキーマの版", "—", "データスチュワード"),
            ("src/・tests/", "コードとテスト（※）", "vX.Y.Z", "開発の担当"),
            (".claude/・CLAUDE.md", "案件の設定・種別・hooks", "—", "ハーネスの担当")]
    for i, row in enumerate(rows):
        yy = 68 + i * 16.5
        f.back.append(f'<line x1="234" y1="{yy - 12.8:g}" x2="712" y2="{yy - 12.8:g}" stroke="{BD}" stroke-width="1"/>')
        for k, (x, s) in enumerate(zip(cols, row)):
            f.text(x, yy, s, SUB, 700 if k == 0 else 400, T)
    wf = f.box(232, 214, 480, 92, ".github/workflows/（GitHub Actions）",
               ["spec-check・ci・review・build-loop（loop:run）・e2e", "release: アプリとスキーマの反映だけ（環境は変えない）",
                "ルールセット: PR 必須・検査の合格・CODEOWNERS・force push 禁止"], align="start", icon="GitHub Actions")
    _area(f, 224, 378, 496, 136, fill=BG2)
    _icon(f, "GitHub", 234, 386, 20)
    f.text(262, 401, "{案件}-infra — インフラの担当と IaC を書く担当だけ", NAME, 700)
    for i, t in enumerate(["IaC: 環境ごと（プレビュー・検証・本番）。Terraform を仮置き（未決 N41）",
                           "Actions: 差分の確認（PR ごと）・反映（マージ後。本番は人の承認）",
                           "環境（ネットワーク・DB の設定・IAM）を変える権限はここだけ", "Issue は立てない。PR はアプリの Issue を指す",
                           "環境の変更はインフラの PR を先にマージする"]):
        f.text(262, 424 + i * 19, t, SUB, 400, T)
    f.front += [product_icon("Terraform", 235, 411, 18), product_icon("GitHub Actions", 235, 430.5, 18)]
    f.frame(808, 0, 276, 474, "AWS", icon="aws_cloud")
    ve = f.box(818, 36, 256, 112, "直近: 検証環境（ECS・Aurora）", ["インフラのリポジトリが IaC で作る", "E2E の実行先（できるまでは",
                                                               "Vercel のプレビュー）", "AI に書き込みの鍵は渡さない", "（OIDC）"], future=True,
               icon=("Amazon ECS", "Amazon Aurora", "Vercel", "OpenID Connect"))
    s3 = f.box(818, 156, 256, 100, "直近: エビデンスの\n置き場所（S3）", ["できるまでは Actions の成果物", "（保存の期間は未確認）",
                                                                  "現新比較の結果もここへ"], shape="storage", future=True,
               icon=("Amazon S3", "GitHub Actions"))
    cat = f.box(818, 264, 256, 134, "近い将来: 仕様のカタログ", ["ファイル: S3（GitHub から同期）", "項目の対応: Glue Data Catalog の",
                                                          "業務文脈", "AI へ: AWS Context か", "Bedrock KB"], future=True,
                icon=("Amazon S3", "GitHub", "AWS Glue", "AWS", "Amazon Bedrock"))
    f.box(818, 406, 256, 58, "並行の段: ループのランナー", "ECS など", future=True, icon="Amazon ECS")

    f.link(hn.right, (224, hn.cy), label="導入", at=(210, hn.cy - 8))
    f.link(kn.right, (224, kn.cy), label="読む", at=(210, kn.cy - 8))
    f.link((470, 378), (470, 316), dash=True, label="接続先などの値を渡す（AWS 側に置く。二重に持たない）", at=(478, 352), anchor="start")
    f.link((wf.r, 232), (730, 232), (730, 100), (ve.x, 100), label="アプリ", at=(736, 94), anchor="start")
    f.link((wf.r, 260), (752, 260), (752, 190), (s3.x, 190))
    f.link((wf.r, 290), (774, 290), (774, 300), (cat.x, 300), dash=True)
    f.link((720, 436), (796, 436), (796, 116), (ve.x, 116), label="環境", at=(724, 430), anchor="start")
    _notes(f, 536, ["全体が案。仕様書の正本はアプリのリポジトリに残し、AWS のカタログへは同期だけ（正本を移すかは N44）。2 つに分けるかは N46",
                    "AWS Context は東京で提供されていない"])
    f.legend(578, {"claude": "Claude Code", "shape:storage": "ファイルの置き場", "future": "後で作る（直近・近い将来・並行して回す段）", "solid": "導入・読む・反映",
                   "dash": "参照・後で同期"})
    return f.svg()


# ── 図 A-29 設計書のつながり（ER 図）──
def design_trace_v2() -> str:
    f = Fig("A29", 640, "設計書のつながり（案）の ER 図。要望一覧と業務要件から機能一覧がつながり、画面一覧、API 一覧、バッチ一覧、外部 IF 一覧が機能 ID を持つ。"
                        "CRUD マトリックスが機能とエンティティをつなぐ。画面の項目と外部 IF の項目はエンティティの属性を指す。"
                        "シナリオは要件 ID と機能 ID のタグを持ち、テストと結果はシナリオを指す。下に trace-check の検査。")
    rq = table(f, 26, 30, 230, "要望一覧（要件定義）", ["RQ-001 要望・出典", "扱い（要件にした／対象外）"], kind="c")
    br = table(f, 26, 180, 230, "業務要件・業務フロー", ["BR-NNN 業務要件・BP-NN", "要望 ID（FK）・誰の業務か"], kind="c")
    fn = table(f, 296, 100, 240, "機能一覧", ["FN-NNN 機能", "業務要件 ID（多対多）・要望 ID（FK）"], kind="c")
    sc = table(f, 572, 20, 200, "画面一覧・画面設計書", ["SC-NNN 画面", "機能 ID（FK）・画面の項目"], kind="c")
    api = table(f, 572, 110, 200, "API 一覧・API 定義", ["API-NNN エンドポイント", "機能 ID（FK）・入出力の項目"], kind="c")
    bt = table(f, 572, 226, 200, "バッチ一覧", ["BT-NN バッチ", "機能 ID（FK）・入出力"], kind="c")
    xif = table(f, 572, 316, 200, "外部 IF 一覧・IF 定義", ["IF-NN 相手・方向・方式", "機能 ID（FK）・項目の行き先"], kind="c")
    en = table(f, 888, 20, 196, "エンティティ一覧・定義", ["エンティティ ID（台帳 K3）", "属性・型・制約"], kind="c")
    crud = table(f, 888, 168, 196, "CRUD マトリックス", ["機能 ID × エンティティ ID", "C / R / U / D"], kind="c")
    ft = table(f, 296, 434, 240, "シナリオ（*.feature）", ["Scenario（要件 ID のタグ）", "@RQ・@FN（FK）"], kind="t")
    ts = table(f, 572, 434, 200, "テストと結果", ["テスト（tests/）", "シナリオ（FK）・結果"], kind="t")

    rel(f, (br.cx, br.y), (br.cx, rq.b), b="many")
    rel(f, (fn.x, 120), (276, 120), (276, rq.cy), (rq.r, rq.cy))
    rel(f, (fn.x, 170), (276, 170), (276, br.cy), (br.r, br.cy), b="many")
    # 機能 ID を持つ 4 つ。API の線を幹にして、ほかは合流させる
    mid = api.cy
    rel(f, (api.x, mid), (fn.r, mid))
    rel(f, (sc.x, sc.cy), (554, sc.cy), (554, mid), b=None, join=True)
    rel(f, (bt.x, bt.cy), (554, bt.cy), (554, mid), b=None, join=True)
    rel(f, (xif.x, xif.cy), (554, xif.cy), (554, mid), b=None, join=True)
    rel(f, (crud.cx, crud.b), (crud.cx, 412), (500, 412), (500, fn.b))
    rel(f, (crud.cx, crud.y), (crud.cx, en.b))
    rel(f, (sc.r, sc.cy), (en.x, sc.cy), b="many", dash=True, label="画面の項目", at=(830, sc.cy - 8))
    f.text(830, sc.cy + 17, "= 属性", SUB, 400, T, "middle")
    rel(f, (xif.r, xif.cy), (840, xif.cy), (840, 90), (en.x, 90), b="many", dash=True,
        label="項目の行き先", at=(848, xif.cy + 18), anchor="start")
    rel(f, (api.r, api.cy), (840, api.cy), b=None, dash=True, join=True)
    f.text(780, api.cy + 18, "項目", SUB, 400, T)
    rel(f, (ft.cx, ft.y), (ft.cx, fn.b))
    rel(f, (ft.x, ft.cy), (10, ft.cy), (10, rq.cy), (rq.x, rq.cy))
    rel(f, (ts.x, ts.cy), (ft.r, ts.cy))

    f.band(0, 528, W, 66, BG4, M)
    f.text(12, 548, "検査（trace-check の案）— 次などを見つけたら落とす。全部は図の下の表", NAME, 700)
    for x, y, s in [(12, 568, "要件にした要望が、業務要件を通じて機能につながらない"), (560, 568, "機能に画面・API・バッチのどれもつながっていない"),
                    (12, 586, "画面・API の項目がエンティティの属性に無い"), (560, 586, "要件に受け入れのシナリオが 1 本も無い")]:
        f.text(x, y, s, SUB, 400, T)
    _notes(f, 614, ["特許庁の設計書関連図（様式案 1）の考え方を借り、ID は本案件の台帳と要件の ID に合わせた（案）",
                    "1 と多の別も案で、実際の件数では確かめていない"])
    keys(f, 651, [("c", "要件と設計の文書"), ("t", "テストの側"), ("many", "多の側"), ("one", "1 の側"),
                  ("dashline", "項目が属性を指す")])
    f.H = 663
    return f.svg()


# ── 図 A-32 ハーネスの部品と hooks ──
def harness_parts_v2() -> str:
    f = Fig("A32", 700, "ハーネスの部品と hooks（案）。左の上は置き場所の 3 つ（汎用版のリポジトリ、アプリのリポジトリ、各人の手元）。"
                        "左の下は 1 セッションの流れの各時点で効く hooks H1〜H13。H3、H4、H12、H8 は止め、H7、H6 は続けさせ、H13 は伏せ字に置き換える。"
                        "右は、H3 が要の理由と、hooks の公式の決まり。", width=1464)
    RX, RW = 1100, 364                        # 右の列
    f.box(0, 0, 356, 166, "汎用版のリポジトリ（写して同期する）",
          ["Skill: req-team・design-team・build-loop", "req-extract・estimate・design-docs", "trace-check・spec-gen・test-plan",
           "e2e-evidence・review・status ほか", "Subagent 約 30・マイグレのチーム（/mig-team）", "hooks のスクリプト（H1〜H13）",
           "検査のスクリプト・テンプレート"], align="start", icon=("GitHub", "Claude"))
    f.box(364, 0, 356, 166, "アプリのリポジトリ（案件ごと）",
          ["CLAUDE.md（200 行未満）。中身はチームと", "触ってよい場所・人の関門・やってはいけない", "こと・完了の言い方",
           ".claude/rules/（対象パスつき）: requirements・", "design・spec-writing・testing・coding・infra・", "security・migration・presentation",
           ".claude/settings.json・.mcp.json（版を固定）"], align="start", icon=("GitHub", "Claude"))
    f.box(728, 0, 356, 166, "各人の手元（~/.claude/）",
          ["Agent Teams を有効にする設定", "（実験的。要件定義と設計の人だけ）", "表示の好み"], align="start", icon="Claude")

    f.text(30, 192, "hooks が効く時点（上から下へ、1 セッションの流れ）", NAME, 700)
    lanes = [("SessionStart", [("H1 状態を読む", "")]),
             ("UserPromptSubmit", [("H2 顧客名", "警告")]),
             ("PreToolUse", [("H3 仕様書の書き換え", "止める"), ("H4 force push・本番", "止める"), ("H12 書いてよい場所", "止める")]),
             ("PostToolUse", [("H5 整形・lint・構文", "警告"), ("H13 MCP の出力を伏せる", "置き換える")]),
             ("SubagentStop", [("H7 出力の形・証拠", "続けさせる")]),
             ("TaskCompleted\nTeammateIdle", [("H8 成果物と検査", "TaskCompleted で止める"), ("H9 未提出なら続ける", "TeammateIdle で続けさせる")]),
             ("Stop", [("H6 速い検査", "続けさせる")]),
             ("PreCompact", [("H10 途中の状態", "")]),
             ("SessionEnd", [("H11 実行の記録", "")])]
    y0 = y = 204
    for i, (ev, hooks) in enumerate(lanes):
        h = 48
        f.lane(y, h, ev, x=30, head=170, alt=i % 2 == 1, glyph="", right=W)
        for k, (name, act) in enumerate(hooks):
            f.box(212 + k * 290, y + 3, 280, 42, name, act or (), main=name.startswith("H3 "))
        y += h
    s, e = f.start(12, y0 + 12), f.end(12, y - 12)
    f.link(s.bottom, e.top)

    bh, bp = 201, 217                         # 右の 3 つの箱の高さと送り。図の上の端から帯の下の端までに並べる
    f.box(RX, 0, RW, bh, "H3 が要の理由", ["AI は、通らないテストを消す・期待値を書き換える・", "検査の仕掛けを触る近道を取ることがある。合格の条件",
                                          "（仕様書と期待値）を、ループの中の AI が変えられない", "場所に置く（agent_type で判定）"], align="start")
    f.box(RX, bp, RW, bh, "公式の決まり（2026-12-18 に確認）", ["Stop で続けさせるのは連続 8 回で打ち切り", "（環境変数で変更可）",
                                                       "TaskCompleted・TeammateIdle は終了コード 2 で", "完了を止めて差し戻す（Agent Teams）"], align="start")
    f.box(RX, 2 * bp, RW, bh, "Subagent の定義に書いた hooks", ["プロジェクトの Subagent では -p で動かず、", "Plugin の Subagent では無視される",
                                                    "→ 案件の設定（settings.json）に置く"], align="start")
    _notes(f, y + 20, ["全体が案。取り方は D-17・D-19（MCP で都度読み、原文を置かない。RFP は伏せない）。議事録などの伏せ字の範囲は N50（未決）",
                        "Skill と Subagent の数は、試しに 1 機能を通してから見直す"])
    f.legend(y + 62, {"claude": "Claude Code", "start": "始まり（セッション）", "end": "終わり", "main": "要の hook（合格の条件を守る）", "solid": "時間の順"})
    f.H = y + 74
    return f.svg()


# ── 図 A-33 案件の種別とチーム ──
def case_types_v2() -> str:
    f = Fig("A33", 612, "案件の種別とチーム（2026-12-22 の決定）。PM が種別を確定し（D-26）、マイグレか混在のときだけマイグレのチーム /mig-team を呼ぶ。"
                        "マイグレのチームは現行の側の材料を要件定義に渡す。"
                        "要件定義、設計、実装のチームはどの種別でも回す。データ移行は種別とは別の印 data_migration で決め、移行手順書は全種別で作る。"
                        "下に共同の成果物の主と副、受入。")
    pj = f.box(0, 0, 250, 148, "PM", ["案件の種別を確定する（D-26）", "スクラッチ・マイグレ・混在・未定", "PM が選び、AI は RFP と",
                                             "食い違えば警告する", "データ移行の印（有・無）も決める"])
    f.band(472, 0, 612, 148, BG4, M, dash=True)
    f.edge(472, 0, 612, 148)
    f.text(484, 22, "マイグレのチーム /mig-team — 種別がマイグレか混在のときだけ呼ぶ", NAME, 700)
    f.text(484, 40, "混在は、現行を引き継ぐまとまりだけを回す", SUB, 400, M)
    f.box(482, 50, 292, 90, "legacy-analyst（現行の解析）", ["現行資産一覧・現行仕様書", "現新比較の方針と差の原因の分類",
                                                         "（出力の比較）", "凍結の後の現行の変更の追随"])
    f.box(782, 50, 292, 90, "migration-mapper", ["非互換と変換の材料", "非互換の一覧の下書き", "プログラムやジョブの移し方の材料",
                                                 "トレーサビリティマトリックスの現行の列"])

    f.text(W - 6, 192, "どの種別でも回すチーム（人の関門の数と位置は同じ）", SUB, 700, M, "end")
    req = f.box(270, 206, 230, 72, "要件定義チーム", ["次期の要件を決める", "移行計画の担当を含む"])
    des = f.box(570, 206, 230, 72, "設計チーム", ["新しい作りを決める", "変換仕様書・移行設計書は設計が主"])
    imp = f.box(870, 206, 214, 72, "実装チーム", ["開発とテストのループ", "移行ツールの実装を含む"])
    f.link(pj.right, (472, pj.cy), dash=True)
    f.text(361, pj.cy - 26, "マイグレ・混在", SUB, 700, T, "middle")
    f.text(361, pj.cy - 9, "のときだけ呼ぶ", SUB, 400, M, "middle")
    f.link((125, pj.b), (125, req.cy), req.left, label="全種別", at=(133, 214), anchor="start")
    f.link((490, 148), (490, req.y), dash=True, label="現行の側の材料を渡す（マイグレと混在のときだけ）", at=(498, 172), anchor="start")
    f.link(req.right, des.left, label="承認", at=(535, req.cy - 8))
    f.link(des.right, imp.left, label="承認", at=(835, des.cy - 8))

    f.band(0, 296, W, 154, BG4)
    f.text(12, 318, "データ移行 — 種別とは別の印 data_migration（既定は「有」）で決める。マイグレの案件では、マイグレのチームが現行の側の材料を足す", NAME, 700)
    f.box(12, 330, 420, 106, "「有」なら種別に関わらず作る。主は migration-planner",
          ["移行計画書・データの照合と移行リハーサル・", "移行結果報告書", "インフラは副。照合の SQL は設計"], align="start")
    f.box(442, 330, 370, 106, "「有」なら作る。主は設計", ["移行設計書・データの対応表・移行ツール・", "変換仕様書のデータの部分"], align="start")
    f.box(822, 330, 250, 106, "全種別で作る（印が「無」でも）", ["移行手順書", "主は migration-planner と", "インフラ"], align="start")

    f.box(0, 466, 560, 72, "共同の成果物の主と副", ["現行を知る側が書くもの → マイグレが主",
                                              "新しい作りを決めるもの（変換仕様書・移行設計書の章） → 設計が主"], align="start")
    f.box(570, 466, 514, 72, "受入（マイグレ・混在）", ["E2E のエビデンス + 現新比較の結果", "切り替えの判断は人だけが決める"], align="start")
    _notes(f, 564, ["チームの分け方・担当・データ移行の印は決定（2026-12-22）。種別を PM が確定するのは D-26"])
    f.legend(590, {"solid": "流れ", "dash": "条件つき（マイグレ・混在のときだけ）"})
    f.H = 602
    return f.svg()


# ── 図 A-34 現新比較 ──
def compare_flow_v2() -> str:
    f = Fig("A34", 550, "現新比較（案）。業務の期間と境界から選んだ同じ入力を、現行と新のシステムに流し、揺れる値を伏せてから比べる。"
                        "差は一致、許容する差、意図した差、不一致の 4 つに分ける。不一致はループへ戻す。受入の証拠は、観点ごとの差の件数と分類、不一致 0、"
                        "承認した許容と意図の差の一覧。")
    f.lane(0, 100, "現行", head=56, glyph="")
    f.lane(100, 100, "新", head=56, alt=True, glyph="")
    inp = f.box(100, 14, 168, 172, "同じ入力", ["業務の期間（日次・", "月次・締め・年次）", "と境界から選ぶ", "件数で網羅したと",
                                              "言わない。本番の写し", "を使うとき、どこで・", "どう伏せるかは", "N48（未決）"])
    cur = f.box(292, 12, 158, 76, "現行のシステム", ["顧客の環境で", "動かすか出力をもらう"])
    new = f.box(292, 112, 158, 76, "新のシステム", ["検証環境", "（BDD のループ）"])
    co = f.box(472, 12, 188, 76, "現行の出力", ["golden master", "tests/golden/ に置く。", "AI は直せない（hooks H3）"])
    no = f.box(472, 112, 188, 76, "新の出力", ["DB の更新・帳票・", "IF・画面"])
    mask = f.box(684, 14, 148, 172, "揺れる値を\n伏せる", ["日時・採番・並び順", "伏せる項目は", "現新比較方針書に", "書き、人が承認する"])
    cmp_ = f.box(856, 14, 228, 172, "比べる観点", ["件数（テーブルごと）", "合計（金額・数量。科目別・月別）", "キー（漏れ・余り・重複）",
                                             "値（変換の規則どおりか）", "処理の結果（DB・帳票・IF・画面）", "期間の処理・時間・切替"])
    s = f.start(70, inp.cy)
    f.link(s.right, inp.left)
    f.link((inp.r, cur.cy), cur.left)
    f.link((inp.r, new.cy), new.left)
    f.link(cur.right, co.left)
    f.link(new.right, no.left)
    f.link(co.right, (mask.x, co.cy))
    f.link(no.right, (mask.x, no.cy))
    f.link(mask.right, cmp_.left)

    cls = [("一致", ["そのまま合格"], None), ("許容する差", ["日時の形式・並び順・採番", "伏せて比べる。人が承認した範囲だけ"], "未決 N47"),
           ("意図した差", ["仕様の変更・不具合の修正・端数処理", "非互換の一覧などに載せ、人が承認"], None),
           ("不一致", ["不具合か方針の漏れ", "ループへ戻す（AI は分類し直せない）"], None)]
    boxes = [f.box(i * 274, 236, 262, 76, n, s_, tag=t) for i, (n, s_, t) in enumerate(cls)]
    bus = 214
    f.link(cmp_.bottom, (cmp_.cx, bus), (boxes[0].cx, bus), boxes[0].top)
    for b in boxes[1:]:
        f.link((b.cx, bus), b.top, join=True)

    f.box(0, 332, W, 54, "受入の証拠: 観点ごとの差の件数と分類・不一致 0・承認した許容と意図の差の一覧（BDD のループの 7 と 8）",
          "現新比較の結果は E2E のエビデンスと一緒に PR に付ける", main=True, tag="未決 N47")
    _notes(f, 412, ["全体が案。golden master は現行の動きを記録するだけで、正しさは示さない（characterization test）。現行の不具合を引き継ぐか直すかは人が決める",
                    "許容する差の範囲と合格の条件を誰が決めるかは N47（未決）",
                    "件数・合計・キー・値の照合はデータ移行の共通の作業。処理の結果と期間の処理の比較はマイグレのチーム（§4 の表）"])
    f.legend(478, {"start": "始まり", "main": "人の受入に出す物", "tag": "未決の項目", "solid": "流れ"})
    f.H = 492
    return f.svg()


# ── 図 A-35 DB の設計から DDL とスキーマのマイグレーションまで ──
def ddl_flow_v2() -> str:
    f = Fig("A35", 510, "DB の設計から DDL とスキーマのマイグレーションまで（案）。AI はエンティティ定義の YAML だけを書き、生成器が DDL を作り、"
                        "Actions の db-migrate が次の版のマイグレーションを PR に足して検査する。人が承認してから deploy-db で当てる。"
                        "下に、差分から作れないもの。")
    X0, STEP, BW, BH = 128, 131, 120, 90
    f.lane(0, 92, "AI", head=92, glyph="")
    f.lane(92, 102, "生成器と\nActions", head=92, alt=True, glyph="")
    f.lane(194, 92, "人", head=92, glyph="user")
    f.front += [product_icon("Claude", 34, 35), product_icon("GitHub Actions", 72, 142, 18)]

    def n(col, y, name, subs, **kw):
        kw = {"w": BW, "h": BH, **kw}
        return f.box(X0 + (col - 1) * STEP, y, kw.pop("w"), kw.pop("h"), name, subs, **kw)
    y1 = n(1, 6, "エンティティ\n定義の YAML", ["台帳 K3 の差分", "data-architect"], h=80)
    gen = n(2, 98, "生成器", ["AI を使わない", "RLS の対象は未決"], tag="未決 N1・N16")
    sql = n(3, 98, "db/\nschema.sql", ["あるべき姿の DDL", "生成物。直さない"])
    mig = n(4, 98, "Actions\ndb-migrate", ["差分で次の版を", "PR に足す"], icon="GitHub Actions")
    ver = n(5, 98, "db/\nmigrations", ["版つきの SQL", "マージ後は直さない"])
    chk = n(6, 98, "検査", ["破壊的な変更など", "同じ workflow で"])
    apv = n(6, 200, "人の承認", ["データスチュワード", "が承認する"], h=80)
    dep = n(7, 98, "反映", ["release の前に", "deploy-db で", "ECS の 1 回実行", "→ Aurora"], w=142,
            icon=("GitHub Actions", "Amazon ECS", "Amazon Aurora"))
    f.text(y1.r + 26, 34, "AI（data-architect）は YAML を書く・直すだけ。", NAME, 700)
    f.text(y1.r + 26, 56, "DDL とマイグレーションは書かない（hooks H3）", SUB, 400, M)

    s = f.start(108, y1.cy)
    f.link(s.right, y1.left)
    f.link(y1.bottom, (y1.cx, gen.cy), gen.left)
    for p, q in ((gen, sql), (sql, mig), (mig, ver), (ver, chk)):
        f.link(p.right, q.left)
    f.link(chk.bottom, apv.top)
    f.link(apv.right, (dep.cx, apv.cy), dep.bottom)
    e = f.end(1074, dep.cy)
    f.link(dep.right, e.left)

    f.text(0, 314, "差分から作れないもの（変え方の意図は差分に出ない）", NAME, 700)
    f.box(0, 326, 356, 86, "名前の変更（表・列）", ["差分では削除と追加に見え、データが消える", "YAML の renamed_from から生成器が出す"])
    f.box(364, 326, 356, 86, "データの移し替え", ["空の列を埋める・表を分ける", "db/data/ に人が書き、版と順番を合わせる"])
    f.box(728, 326, 356, 86, "道具が扱えないもの", ["RLS のポリシーは Atlas では有償版", "道具は N15 で決める"], tag="未決 N15")
    _notes(f, 438, ["全体が案。差分を取る道具の候補は Atlas・sqldef・Alembic（N15 で未決）",
                    "台帳を正本にし DDL を台帳から作る方針（AI 駆動開発の将来像 §7.3）を、実装の手順まで下ろしたもの"])
    f.legend(488, {"claude": "Claude Code", "start": "始まり", "end": "終わり", "tag": "未決の項目", "solid": "流れ"})
    f.H = 502
    return f.svg()
