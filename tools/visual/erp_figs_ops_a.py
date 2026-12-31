"""PJ 運営ガイド（pj-operation-guide）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。

org_chart_v2 = H-02（体制図） ／ dev_loop_v2 = O-07（開発のループ）
"""
from erp_figs_arch_b import keys
from erp_parts import BG4, NAME, SUB, T, W, WARN, Fig


# ── H-02 体制図（仮置き）──
def org_chart_v2() -> str:
    f = Fig("H02", 614, "体制図（仮置き）。上から決裁者、PJ 責任者、PM の順に並び、PM の下に業務・要件、アーキテクチャ、開発、"
                        "品質・レビュー、インフラ・運用の 5 つの役割が並ぶ。PJ 責任者の左に顧客・ユーザー企業を破線で置く。"
                        "顧客のほかの箱の担当はすべて未定。5 つの役割の下に、「作る」を受け持つ AI（Claude Code / Claude）の帯と、"
                        "CI・レビュー・記録の仕組みの帯がある。")
    f.text(0, 14, "仮置き。役割の箱だけで、人の割り当て・兼務・決裁の経路は未定（Q-25: 実際の体制 / Q-26: 投資判断の決裁）", SUB, 700, WARN)

    def role(x, y, w, name, sub, icon=()):
        b = f.box(x, y, w, 70, name, [sub], icon=icon)
        f.text(b.cx + (14 if icon else 0), y + 64, "担当: 未定", SUB, 700, WARN, "middle")
        return b

    top = role(402, 30, 280, "決裁者", "投資判断・顧客合意")
    owner = role(402, 122, 280, "PJ 責任者", "範囲・優先順位・トレードオフ")
    pm = role(402, 214, 280, "PM", "進捗・課題・リスク・未決の台帳")
    cust = f.box(40, 122, 260, 70, "顧客・ユーザー企業", ["要件の確認・受け入れ", "（案件が決まってから）"], future=True)
    f.link(top.bottom, owner.top, head=False)
    f.link(owner.bottom, pm.top, head=False)
    f.link(cust.right, owner.left, dash=True, head=False)

    ai = f.box(0, 410, W, 72, "AI（開発は Claude Code。製品の中の AI は Claude Code と Claude、D-11）",
               ["各チームの「作る」を受け持つ。直近は案まで作り人が承認する（専用の部品を作る流れ。図 A-10）",
                "近い将来は、人へ回す例外以外を自動で流す素案（ラインの素案。図 A-24。例外の範囲は N33）"],
               icon="Claude")
    roles = [("業務・要件", "業務とデータの知識"), ("アーキテクチャ", "方式・データモデル"), ("開発", "AI への指示と確認"),
             ("品質・レビュー", "受け入れ・人が見る変更"), ("インフラ・運用", "AWS・引渡し")]
    for i, (name, sub) in enumerate(roles):
        b = role(i * 221, 318, 200, name, sub, "AWS" if "AWS" in sub else ())
        if i == 2:
            f.link(pm.bottom, b.top, head=False)
        else:
            f.link((pm.cx, 301), (b.cx, 301), b.top, head=False, join=True)
        f.link(b.bottom, (b.cx, ai.y), head=False)

    f.box(0, 496, W, 52, "仕組み", ["CI・機械 / 構造 / 独立レビュー（L0〜L2）・記録（未決事項台帳・task-log）"])
    f.text(W / 2, 570, "箱は役割で、人数ではない（1 人が複数の箱を兼ねてよい）。誰が兼ねるかを含め、人の割り当ては実際の体制（Q-25）で決める", SUB, 400, T, "middle")
    keys(f, 592, [("i", "案件が決まってから"), ("line", "指揮の上下（案。AI の帯へは「作る」の受け持ち）"), ("dashline", "そのときの接点")])
    return f.svg()


# ── O-07 開発のループ ──
def dev_loop_v2() -> str:
    f = Fig("O07", 434, "開発のループ。左から、決める、作る、検証する、レビューする、公開する、動かす・学ぶの 6 つの工程が並び、"
                        "工程ごとに誰が・どこで・何を使ってを升目で示す。6 の動かす・学ぶを人と AI で分ける範囲は未決（N42）。工程の間は依頼、成果物、合格したら、承認、配信で進む。"
                        "外側の周回は 6 から 1 へ次の開発として戻り、内側の周回は 3 の検証で不合格なら 2 に戻って直す。"
                        "下に、周回ごとに更新され次の入力になる記録（未決事項台帳、task-log、Case Bank）がある。")
    X = lambda i: 76 + i * 168
    CX = lambda i: X(i) + 84

    steps = [f.box(CX(i) - 50, 94, 100, 48, s, num=i + 1)
             for i, s in enumerate(["決める", "作る", "検証する", "レビューする", "公開する", "動かす・学ぶ"])]
    for i, s in enumerate(["依頼", "成果物", "合格したら", "承認", "配信"]):
        a, b = steps[i], steps[i + 1]
        f.link(a.right, b.left, label=s, at=((a.r + b.x) / 2, a.cy - 7))
    f.link(steps[2].top, (CX(2), 66), (CX(1), 66), steps[1].top, dash=True,
           label="内側の周回（CI/CD・L0/L1/L2）: 不合格なら直す。1 周の中で何度でも回る", at=((CX(1) + CX(2)) / 2, 58))
    f.link(steps[5].top, (CX(5), 24), (CX(0), 24), steps[0].top, dash=True,
           label="外側の周回（案件ごと）: 次の開発へ。レビューの指摘と記録が次の入力になる", at=(W / 2 + 38, 16))

    for y, h, name in [(156, 56, "誰が"), (216, 56, "どこで"), (276, 56, "何を使って"), (344, 52, "記録")]:
        f.band(0, y, 72, h, BG4)
        f.text(36, y + h / 2 + 4.5, name, SUB, 700, T, "middle")

    def cell(i, y, h, name, sub=(), **kw):
        return f.box(X(i) + 2, y, 164, h, name, sub, **kw)

    cell(0, 156, 56, "人", glyph="user")
    cell(1, 156, 56, "AI", ["Claude Code"], icon="Claude")
    cell(2, 156, 56, "AI＋仕組み", ["Claude と Actions"], icon=("Claude", "GitHub Actions"))
    cell(3, 156, 56, "人", glyph="user")
    cell(4, 156, 56, "仕組み", ["自動で担う"])
    cell(5, 156, 56, "人と AI（案）", ["範囲は未決 N42"], glyph="user")
    for i, s in enumerate(["手元", "手元", "CI", "GitHub", "GitHub"]):
        cell(i, 216, 56, s, icon={"CI": "GitHub Actions", "GitHub": "GitHub"}.get(s, ()))
    cell(5, 216, 56, "クラウド", ["本番 AWS", "PoC Vercel"], icon=("AWS", "Vercel"))
    for i, s in enumerate(["未決事項台帳・論点", "Skill / Memory /\nSubagent", "L0 → L1 → L2 /\nPlaywright",
                           "PR レビュー・\n受入判定", "Actions / Pages", "稼働・task-log・\nCase Bank"]):
        cell(i, 276, 56, s, icon={1: "Claude", 2: "Playwright", 3: "GitHub", 4: ("GitHub Actions", "GitHub")}.get(i, ()))
    f.box(X(0) + 2, 344, W - X(0) - 2, 52, "未決事項台帳 / task-log / Case Bank", ["周回ごとに更新され次の入力になる"])

    f.legend(418, {"badge": "工程の順", "solid": "次の工程へ進む", "dash": "戻り（次の周回・やり直し）"})
    return f.svg()
