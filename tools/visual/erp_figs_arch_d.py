"""AI 駆動開発の将来像の頁（architecture/06-ai-driven-future）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。

ai_blueprint = A-10 ／ knowledge_model_v2 = A-11 ／ ai_steps = A-12 ／ software_factory = A-24 ／ env_loop_v2 = A-25
"""
from erp_parts import AC, BD, BG2, BG4, DG, M, NAME, SUB, T, W, WARN, Box, Fig, product_icon, tw
from erp_figs_arch_b import mark_end, rel


# ── このファイルの中で使う部品 ──
# Playwright のロゴ（400 × 400）。出どころは playwright.dev（2026-12-17 に取得。前の版の図 A-24 で使っていた物）
_PLAYWRIGHT = [
    ("#2D4552",
     "M136.444 221.556C123.558 225.213 115.104 231.625 109.535 238.032C114.869 233.364 122.014 229.08 131.652 226.348C141.51"
     " 223.554 149.92 223.574 156.869 224.915V219.481C150.941 218.939 144.145 219.371 136.444 221.556ZM108.946 175.876L61.08"
     "95 188.484C61.0895 188.484 61.9617 189.716 63.5767 191.36L104.153 180.668C104.153 180.668 103.578 188.077 98.5847 194."
     "705C108.03 187.559 108.946 175.876 108.946 175.876ZM149.005 288.347C81.6582 306.486 46.0272 228.438 35.2396 187.928C30"
     ".2556 169.229 28.0799 155.067 27.5 145.928C27.4377 144.979 27.4665 144.179 27.5336 143.446C24.04 143.657 22.3674 145.4"
     "73 22.7077 150.721C23.2876 159.855 25.4633 174.016 30.4473 192.721C41.2301 233.225 76.8659 311.273 144.213 293.134C158"
     ".872 289.185 169.885 281.992 178.152 272.81C170.532 279.692 160.995 285.112 149.005 288.347ZM161.661 128.11V132.903H18"
     "8.077C187.535 131.206 186.989 129.677 186.447 128.11H161.661Z"),
    ("#2D4552",
     "M193.981 167.584C205.861 170.958 212.144 179.287 215.465 186.658L228.711 190.42C228.711 190.42 226.904 164.623 203.57 "
     "157.995C181.741 151.793 168.308 170.124 166.674 172.496C173.024 167.972 182.297 164.268 193.981 167.584ZM299.422 186.7"
     "77C277.573 180.547 264.145 198.916 262.535 201.255C268.89 196.736 278.158 193.031 289.837 196.362C301.698 199.741 307."
     "976 208.06 311.307 215.436L324.572 219.212C324.572 219.212 322.736 193.41 299.422 186.777ZM286.262 254.795L176.072 223"
     ".99C176.072 223.99 177.265 230.038 181.842 237.869L274.617 263.805C282.255 259.386 286.262 254.795 286.262 254.795ZM20"
     "9.867 321.102C122.618 297.71 133.166 186.543 147.284 133.865C153.097 112.156 159.073 96.0203 164.029 85.204C161.072 84"
     ".5953 158.623 86.1529 156.203 91.0746C150.941 101.747 144.212 119.124 137.7 143.45C123.586 196.127 113.038 307.29 200."
     "283 330.682C241.406 341.699 273.442 324.955 297.323 298.659C274.655 319.19 245.714 330.701 209.867 321.102Z"),
    ("#E2574C",
     "M161.661 262.296V239.863L99.3324 257.537C99.3324 257.537 103.938 230.777 136.444 221.556C146.302 218.762 154.713 218.7"
     "81 161.661 220.123V128.11H192.869C189.471 117.61 186.184 109.526 183.423 103.909C178.856 94.612 174.174 100.775 163.54"
     "5 109.665C156.059 115.919 137.139 129.261 108.668 136.933C80.1966 144.61 57.179 142.574 47.5752 140.911C33.9601 138.56"
     "2 26.8387 135.572 27.5049 145.928C28.0847 155.062 30.2605 169.224 35.2445 187.928C46.0272 228.433 81.663 306.481 149.0"
     "1 288.342C166.602 283.602 179.019 274.233 187.626 262.291H161.661V262.296ZM61.0848 188.484L108.946 175.876C108.946 175"
     ".876 107.551 194.288 89.6087 199.018C71.6614 203.743 61.0848 188.484 61.0848 188.484Z"),
    ("#2EAD33",
     "M341.786 129.174C329.345 131.355 299.498 134.072 262.612 124.185C225.716 114.304 201.236 97.0224 191.537 88.8994C177.7"
     "88 77.3834 171.74 69.3802 165.788 81.4857C160.526 92.163 153.797 109.54 147.284 133.866C133.171 186.543 122.623 297.70"
     "6 209.867 321.098C297.093 344.47 343.53 242.92 357.644 190.238C364.157 165.917 367.013 147.5 367.799 135.625C368.695 1"
     "22.173 359.455 126.078 341.786 129.174ZM166.497 172.756C166.497 172.756 180.246 151.372 203.565 158C226.899 164.628 22"
     "8.706 190.425 228.706 190.425L166.497 172.756ZM223.42 268.713C182.403 256.698 176.077 223.99 176.077 223.99L286.262 25"
     "4.796C286.262 254.791 264.021 280.578 223.42 268.713ZM262.377 201.495C262.377 201.495 276.107 180.126 299.422 186.773C"
     "322.736 193.411 324.572 219.208 324.572 219.208L262.377 201.495Z"),
    ("#D65348",
     "M139.88 246.04L99.3324 257.532C99.3324 257.532 103.737 232.44 133.607 222.496L110.647 136.33L108.663 136.933C80.1918 1"
     "44.611 57.1742 142.574 47.5704 140.911C33.9554 138.563 26.834 135.572 27.5001 145.929C28.08 155.063 30.2557 169.224 35"
     ".2397 187.929C46.0225 228.433 81.6583 306.481 149.005 288.342L150.989 287.719L139.88 246.04ZM61.0848 188.485L108.946 1"
     "75.876C108.946 175.876 107.551 194.288 89.6087 199.018C71.6615 203.743 61.0848 188.485 61.0848 188.485Z"),
    ("#1D8D22",
     "M225.27 269.163L223.415 268.712C182.398 256.698 176.072 223.99 176.072 223.99L232.89 239.872L262.971 124.281L262.607 1"
     "24.185C225.711 114.304 201.232 97.0224 191.532 88.8994C177.783 77.3834 171.735 69.3802 165.783 81.4857C160.526 92.163 "
     "153.797 109.54 147.284 133.866C133.171 186.543 122.623 297.706 209.867 321.097L211.655 321.5L225.27 269.163ZM166.497 1"
     "72.756C166.497 172.756 180.246 151.372 203.565 158C226.899 164.628 228.706 190.425 228.706 190.425L166.497 172.756Z"),
    ("#C04B41",
     "M141.946 245.451L131.072 248.537C133.641 263.019 138.169 276.917 145.276 289.195C146.513 288.922 147.74 288.687 149 28"
     "8.342C152.302 287.451 155.364 286.348 158.312 285.145C150.371 273.361 145.118 259.789 141.946 245.451ZM137.7 143.451C1"
     "32.112 164.307 127.113 194.326 128.489 224.436C130.952 223.367 133.554 222.371 136.444 221.551L138.457 221.101C136.003"
     " 188.939 141.308 156.165 147.284 133.866C148.799 128.225 150.318 122.978 151.832 118.085C149.393 119.637 146.767 121.2"
     "28 143.776 122.867C141.759 129.093 139.722 135.898 137.7 143.451Z"),
]


def icon(f, name, x, y, s=20):
    """製品のアイコンを好きな場所に置く。"""
    got = product_icon(name, x, y, s)
    if got is None:
        f.err.append(f"アイコンが無い: {name}")
        return
    f.front.append(got)


def playwright(f, x, y, s=22):
    """Playwright のロゴを、ほかの製品と同じ白い板に置く。"""
    pad = s * .1
    body = "".join(f'<path d="{d}" fill="{c}"/>' for c, d in _PLAYWRIGHT)
    f.front.append(f'<g><title>Playwright</title><rect x="{x:.1f}" y="{y:.1f}" width="{s:.1f}" height="{s:.1f}" rx="{s * .2:.1f}" '
                   f'fill="#ffffff" stroke="{BD}" stroke-width="1"/>'
                   f'<g transform="translate({x + pad:.2f},{y + pad:.2f}) scale({(s - 2 * pad) / 400:.5g})">{body}</g></g>')


def head(f, x, y, w, h, names, subs=(), *, fill=BG4, prod=None, glyph=None):
    """横の帯の見出し。名前と補いの 2 段。"""
    f.back.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="var(--border)"/>')
    names = [names] if isinstance(names, str) else list(names)
    ih = 22 if prod or glyph else 0
    yy = y + (h - ih - 17 * len(names) - 17 * len(subs)) / 2
    if prod:
        icon(f, prod, x + w / 2 - 10, yy, 20)
    if glyph:
        f.back.append(DG.glyph(glyph, x + w / 2 - 9, yy, 18, T))
    yy += ih + 13
    for s in names:
        f.text(x + w / 2, yy, s, NAME, 700, T, "middle")
        yy += 17
    for s in subs:
        f.text(x + w / 2, yy, s, SUB, 400, M, "middle")
        yy += 17


# ── A-10 AI 駆動開発のブループリント（直近）──
def ai_blueprint() -> str:
    f = Fig("A10", 702, "AI 駆動開発のブループリント（直近）。上に 1 依頼する、2 知識を読む、3 作る、4 確かめる、5 決める、6 反映・還流、"
                        "7 運用するの 7 段階、横の帯に人、AI（Claude Code）、ソリューション（GitHub・AWS）と扱うもの。"
                        "PM が Issue に書き、Skill model-gen が Issue を読み、knowledge/ を読む範囲を決め、Subagent が台帳差分・ER・DDL と"
                        "構成・ADR・IaC を作って PR を出す。手元の検査と Actions の L2 の結果を人が読み、承認か差し戻し。"
                        "差し戻しは AI が直して push する。main にマージした差分は knowledge/ に還流し、次の案件で読まれる。"
                        "AWS の環境への反映（Aurora の DDL、Glue Data Catalog の同期）と運用（CloudWatch・CloudTrail）は後で使う。運用では AWS Ops Agent と Claude Code が読み取りで調べ、"
                        "人へ結果を返し、Issue と改善の PR を出す。プログラムを作る流れは未設計。")
    X = lambda i: 96 + i * 141
    for i, s in enumerate(["① 依頼する", "② 知識を読む", "③ 作る", "④ 確かめる", "⑤ 決める", "⑥ 反映・還流", "⑦ 運用する"]):
        f.chevron(X(i), X(i) + 140, 0, 34, s, alt=i % 2 == 1)

    # 横の帯
    def lane(y, h, fill):
        f.back.append(f'<rect x="96" y="{y:g}" width="{W - 96}" height="{h:g}" fill="{fill}" stroke="var(--border)"/>')
    for y, h, fill in [(44, 86, BG2), (142, 136, BG4), (306, 128, BG2), (458, 114, BG4), (578, 74, BG2)]:
        lane(y, h, fill)
    head(f, 0, 44, 96, 86, "人", ["決める・", "承認する"], glyph="user")
    head(f, 0, 142, 96, 136, "AI", ["Claude Code", "読む・作る・", "確かめる"], prod="Claude")
    f.back.append(f'<rect x="0" y="306" width="22" height="266" fill="{BG4}" stroke="var(--border)"/>')
    f.front.append(f'<text x="11" y="443.5" text-anchor="middle" font-size="12" font-weight="700" fill="{T}" '
                   f'transform="rotate(-90 11 439)">ソリューション</text>')
    head(f, 22, 306, 74, 128, "GitHub", ["いま使える"], prod="GitHub")
    head(f, 22, 458, 74, 114, "AWS", ["G3 から", "（環境は", "検証環境", "から）"], prod="AWS")
    head(f, 0, 578, 96, 74, "扱うもの")

    # 人
    h1 = f.box(X(0) + 2, 54, 120, 66, "PM", ["案件・要求を", "Issue に書く"])
    f.box(X(1) + 2, 54, 120, 66, "業務の担当", ["用語・業務フローを", "PR で直す"])
    h4 = f.box(X(3) + 2, 54, 120, 66, "レビュー", ["差分と検査結果と", "未検証事項を読む"])
    h5 = f.box(X(4) + 2, 54, 136, 66, "承認", ["データ: スチュワード", "構成: アーキ担当"])
    h6 = f.box(X(5) + 2, 54, 136, 66, "次の案件", ["還流した知識から", "始める"])
    h7 = f.box(X(6) + 2, 54, 136, 66, "運用の判断", ["原因判断・顧客連絡", "操作は1件ずつ承認"])
    # AI
    ay, ah, cl = 154, 112, "Claude"
    a1 = f.box(X(0) + 14, ay, 116, ah, "Skill\nmodel-gen", ["Issue を読み", "gh でブランチ", "を切る"], icon=cl)
    a2 = f.box(X(1) + 2, ay, 124, ah, "読む範囲を\n決める", ["CLAUDE.md・", "ルールも読む", "読んだ一覧を", "記録"], icon=cl)
    a3 = f.box(X(2) + 2, ay, 130, ah, "Subagent\nが作る", ["台帳差分・", "ER・DDL", "構成・ADR・IaC"], icon=cl)
    a4 = f.box(X(3) + 2, ay, 132, ah, "Hooks・検査", ["V1〜V8 を手元で", "claude-code-", "action で", "L2 レビュー"], icon=cl)
    a5 = f.box(X(4) + 2, ay, 120, ah, "直す", ["指摘を反映", "自動は", "1 回まで"], icon=cl)
    f.box(X(5) + 2, ay, 122, ah, "記録を残す", ["task-log・", "Memory", "読んだ版と", "未検証"], icon=cl)
    a7 = f.box(X(6), ay, 125, ah, "原因と\n予防策を出す", ["AWS Ops", "Agent と", "Claude Code"], icon=(cl, "AWS"))
    # GitHub
    gy, gh, hub = 314, 112, "GitHub"
    g1 = f.box(X(0) + 2, gy, 122, gh, "Issues\nProjects", ["Issue", "テンプレート・", "案件ボード"], icon=hub)
    g2 = f.box(X(1) - 9, gy, 125, gh, "knowledge/", ["main が正本", "タグで版"], icon=hub)
    g3 = f.box(X(2) + 2, gy, 124, gh, "ブランチ・PR", ["proposals/", "{案件}/", "前提・未検証を", "記す"], icon=hub)
    g4 = f.box(X(3) + 2, gy, 128, gh, "GitHub\nActions", ["検査 V1〜V8・", "L2 の講評・", "IaC の差分"], icon=("GitHub Actions", hub))
    g5 = f.box(X(4) + 2, gy, 132, gh, "ルールセット", ["CODEOWNERS", "承認と検査が", "必須"], icon=hub)
    g6 = f.box(X(5) + 8, gy, 128, gh, "main・Pages", ["マージで", "知識を更新", "台帳と ER を", "公開"], icon=hub)
    g7 = f.box(X(6), gy, 125, gh, "Issue・\n改善 PR", ["IaC・コードを", "直す", "次の ① の", "依頼に"], icon=hub)
    # AWS
    wy, wh = 468, 94
    w2 = f.box(X(1) + 4, wy, 132, wh, "Glue Data\nCatalog", ["検索 API で引く", "東京は未確認"], icon="AWS Glue", future=True)
    w6 = f.box(X(5) - 6, wy, 118, wh, "AWS の環境", ["IaC を反映", "Aurora に", "DDL を適用", "カタログ同期"],
               icon=("AWS", "Amazon Aurora", "AWS Glue"), future=True)
    w7 = f.box(X(6), wy, 125, wh, "運用の AWS", ["CloudWatch・", "CloudTrail", "AWS Ops", "Agent"],
               icon=("AWS", "Amazon CloudWatch", "AWS CloudTrail"), future=True)

    # 線
    f.link((X(0) + 6, h1.b), (X(0) + 6, g1.y), label="起票", at=(X(0) + 10, 294), anchor="start")
    f.link((a1.cx, g1.y), a1.bottom, label="読む", at=(a1.cx + 5, 294), anchor="start")
    f.link(a1.right, (a2.x, a1.cy))
    f.link((X(1) + 56, g2.y), (X(1) + 56, a2.b), label="読む", at=(X(1) + 60, 294), anchor="start")
    f.link((X(1) + 121, w2.y), (X(1) + 121, a2.b), dash=True, label="G3 で検索", at=(X(1) + 125, 453), anchor="start")
    f.link(a2.right, a3.left)
    f.link((a3.cx - 2, a3.b), (a3.cx - 2, g3.y), label="PR を出す", at=(a3.cx - 7, 294), anchor="end")
    f.link(g3.right, (g4.x, g3.cy))
    f.link((a4.cx, g4.y), a4.bottom, label="L2", at=(a4.cx + 6, 294), anchor="start")
    f.link(a4.top, (a4.cx, h4.b), label="結果", at=(a4.cx + 6, 140), anchor="start")
    f.link(h4.right, (h5.x, h4.cy))
    f.link((a5.cx, h5.b), a5.top, dash=True, label="差し戻し", at=(a5.cx + 6, 140), anchor="start")
    f.link(a5.bottom, (a5.cx, 300), (g3.x + 112, 300), (g3.x + 112, g3.y), dash=True,
           label="直して push", at=(X(3) + 16, 294))
    f.link((X(4) + 131, h5.b), (X(4) + 131, g5.y), label="承認", at=(X(4) + 127, 294), anchor="end")
    f.link(g5.right, (g6.x, g5.cy))
    f.link((X(5) + 132, g6.y), (X(5) + 132, h6.b), label="次へ", at=(X(5) + 128, 140), anchor="end")
    f.link((X(5) + 100, g6.b), (X(5) + 100, w6.y), dash=True, label="反映", at=(X(5) + 104, 453), anchor="start")
    f.link((X(5) + 40, g6.b), (X(5) + 40, 439), (X(1) + 56, 439), (X(1) + 56, g2.b),
           label="還流: 承認された差分が knowledge/ に入り、次の案件の ② で読まれる", at=(640, 453))
    f.link(w6.right, (w7.x, w6.cy), dash=True, label="使う", at=((w6.r + w7.x) / 2, w6.cy - 6))
    f.link(w7.right, (X(6) + 137, w7.cy), (X(6) + 137, a7.cy), a7.right, dash=True,
           label="読み取り", at=(X(6) + 133, 294), anchor="end")
    f.link(a7.top, (a7.cx, h7.b), label="結果", at=(a7.cx + 6, 140), anchor="start")
    f.link(a7.bottom, (a7.cx, g7.y), label="Issue・PR", at=(a7.cx - 5, 294), anchor="end")

    # 扱うもの（中身は §2.4 の表）
    for i, s in enumerate(["Issue", "知識の YAML", "差分・DDL・IaC", "検査と講評", "承認の記録", "知識・SQL・環境", "環境のデータ"]):
        f.box(X(i) + 2, 585, 136, 28, s)
    f.box(X(2) + 2, 619, 136, 28, "プログラムは未設計", future=True)
    f.legend(678, {"solid": "流れ", "dash": "差し戻しと、後で使う流れ", "future": "後で使う（AWS）・未設計"})
    return f.svg()


# ── A-11 Claude Code に渡す知識のメタモデル（ER 図）──
_CAT = {"業務": BG4, "データ": DG.SYSF, "アーキ": DG.EXTF, "判断": f"color-mix(in srgb,{WARN} 14%,{BG2})"}


def _entity(f, x, y, w, name, cat, cols, *, main=False):
    """ER 図の表の箱。見出しに名前と知識の種類、下に項目の例。"""
    h = 26 + 19 * len(cols) + 8
    b = Box(x, y, w, h, name)
    f.boxes.append(b)
    f.edge(x, y, w, h)
    st = f'stroke="{AC}" stroke-width="2.4"' if main else f'stroke="{M}" stroke-width="1.2"'
    if main:
        f.use("main")
    f.front.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="4" fill="{BG2}" {st}/>'
                   f'<rect x="{x + 1.5:g}" y="{y + 1.5:g}" width="{w - 3:g}" height="24" rx="3" fill="{_CAT[cat]}"/>'
                   f'<line x1="{x:g}" y1="{y + 26:g}" x2="{x + w:g}" y2="{y + 26:g}" stroke="{M}" stroke-width="1"/>')
    f.text(x + 9, y + 18, name, NAME, 700, T)
    f.text(x + w - 8, y + 18, cat, SUB, 400, M, "end")
    if tw(name, NAME) + tw(cat, SUB) > w - 22:
        f.err.append(f"見出しが詰まる: {name}")
    for i, s in enumerate(cols):
        if tw(s, SUB) > w - 14:
            f.err.append(f"箱から字がはみ出す: {s}（{tw(s, SUB):.0f} > {w - 14:g}）")
        f.text(x + 9, y + 44 + 19 * i, s, SUB, 400, T)
    return b


def knowledge_model_v2() -> str:
    f = Fig("A11", 502, "Claude Code に渡す知識のメタモデルの ER 図。知識は 13 個で、業務（案件・要求・業務プロセス・業務用語）、"
                        "データ（分類・利用・エンティティ・属性・ビジネスルール・関連）、アーキ（アプリ）、判断（決定・未決、ADR）。"
                        "1 対 多は、案件と要求、分類とエンティティ、業務用語と属性、アプリと利用、エンティティと利用・属性・関連（元と先）、"
                        "決定と ADR。多対多は、要求と業務プロセス、業務プロセスと業務用語、案件とアプリ、アプリと決定・未決、"
                        "エンティティと決定・未決・ビジネスルール、決定・未決とビジネスルール。利用はゴールデンマスタかどうかの判定に使う。")
    w = 175
    x = [i * 227 for i in range(5)]
    y1, y2, y3 = 0, 154, 338
    anken = _entity(f, x[0], y1, w, "案件", "業務", ["案件 ID・顧客（テナント）", "規模・既存システム", "対象の業務"])
    req = _entity(f, x[1], y1, w, "要求", "業務", ["要求 ID・内容", "優先度", "案件 ID"])
    proc = _entity(f, x[2], y1, w, "業務プロセス", "業務", ["プロセス ID・名前", "部門・頻度", "入力と出力"])
    term = _entity(f, x[3], y1, w, "業務用語", "業務", ["用語・定義", "同義語・使う部門", "出典"])
    cls = _entity(f, x[4], y1, w, "分類", "データ", ["層（5）・主題（4）", "区分（ゴールデン等）", "データモデル §1・§3.1"])
    app = _entity(f, x[0], y2, w, "アプリ", "アーキ", ["アプリ ID・スキーマ", "持ち主の部門", "販売・生産・HCM…"])
    use = _entity(f, x[1], y2, w, "利用", "データ", ["アプリ × エンティティ", "読む・書く・正本", "処理中か・同じ値か"], main=True)
    ent = _entity(f, x[2], y2, w, "エンティティ", "データ", ["エンティティ ID・名前", "分類・決める人", "正本・履歴・範囲"])
    att = _entity(f, x[3], y2, w, "属性", "データ", ["属性名・型・必須", "用語", "個人情報か"])
    dec = _entity(f, x[0], y3, w, "決定・未決", "判断", ["D-NN・Q-NN・N-NN", "決める人・期限", "状態"])
    adr = _entity(f, x[1], y3, w, "ADR", "判断", ["採った案", "捨てた案と理由", "決定 ID"])
    rule = _entity(f, x[2], y3, w, "ビジネスルール", "データ", ["ルール ID・条件・値", "有効期間", "対象のエンティティ"])
    link = _entity(f, x[3], y3, w, "関連", "データ", ["元・先のエンティティ", "多重度", "有効期間の有無"])

    def h(a, b, ka, kb, word):      # 横に並ぶ 2 つを結ぶ。a が左
        y = a.y + 52
        rel(f, (a.r, y), (b.x, y), a=ka, b=kb, label=word, at=((a.r + b.x) / 2, y - 9))

    h(anken, req, "one", "many", None)
    h(req, proc, "many", "many", "対象")
    h(proc, term, "many", "many", "使う")
    h(app, use, "one", "many", None)
    h(use, ent, "many", "one", None)
    h(ent, att, "one", "many", None)
    h(dec, adr, "one", "many", None)
    rel(f, (anken.cx, anken.b), (anken.cx, app.y), a="many", b="many", label="導入する", at=(anken.cx + 8, 128), anchor="start")
    rel(f, (ent.r, 231), (ent.r + 22, 231), (ent.r + 22, 262), (cls.cx, 262), (cls.cx, cls.b), a="many", b="one",
        label="分類される", at=(cls.cx + 8, 128), anchor="start")      # 属性の下を回る（「表す」の線と交わらない）
    rel(f, (att.cx, att.y), (att.cx, term.b), a="many", b="one", label="表す", at=(att.cx + 8, 108), anchor="start")
    rel(f, (app.cx, app.b), (app.cx, dec.y), a="many", b="many", label="決める", at=(app.cx + 8, 310), anchor="start")
    rel(f, (150, dec.y), (150, 292), (ent.x + 30, 292), (ent.x + 30, ent.b), a="many", b="many",
        label="依存する", at=(340, 286))
    rel(f, (ent.cx, rule.y), (ent.cx, ent.b), a="many", b="many", label="制約する", at=(ent.cx - 8, 318), anchor="end")
    rel(f, (link.x + 45, link.y), (link.x + 45, 312), (ent.x + 120, 312), (ent.x + 120, ent.b), a="many", b="one",
        label="元", at=(660, 306))
    rel(f, (link.x + 85, link.y), (link.x + 85, 288), (ent.x + 150, 288), (ent.x + 150, ent.b), a="many", b="one",
        label="先", at=(660, 282))
    rel(f, (dec.cx, dec.b), (dec.cx, 455), (rule.cx, 455), (rule.cx, rule.b), a="many", b="many", label="決める", at=(315, 449))

    # 凡例
    y = 482
    f.text(0, y + 4, "凡例", SUB, 700, M)
    px = 40
    for word, kind in [("多", "many"), ("1", "one")]:
        f.front.append(f'<path d="M{px:g} {y:g} h24" stroke="{M}" stroke-width="1.6" fill="none"/>')
        mark_end(f, (px + 24, y), (px, y), kind)
        f.text(px + 30, y + 4, word, SUB, 400, T)
        px += 30 + tw(word, SUB) + 16
    for cat, fill in _CAT.items():
        f.front.append(f'<rect x="{px:g}" y="{y - 8:g}" width="26" height="16" rx="3" fill="{fill}" stroke="{M}" stroke-width="1.2"/>')
        f.text(px + 32, y + 4, cat, SUB, 400, T)
        px += 32 + tw(cat, SUB) + 16
    f.front.append(f'<rect x="{px:g}" y="{y - 8:g}" width="26" height="16" rx="3" fill="{BG2}" stroke="{AC}" stroke-width="2.4"/>')
    f.text(px + 32, y + 4, "区分の判定に一番効く", SUB, 400, T)
    f.text(W, y + 4, "項目は例。形式は N10 で決める", SUB, 400, M, "end")
    return f.svg()


# ── A-12 生成の流れ（9 手順）──
def ai_steps() -> str:
    f = Fig("A12", 484, "AI でデータモデルとアプリ構成を作る 9 手順の業務フロー。横の帯は人、GitHub、Claude Code、Actions。"
                        "1 人が Issue を起票、2 Claude Code が読む知識を選ぶ、3 データモデル案、4 アプリ構成案、5 PR を作る、"
                        "6 Actions が検査 V1〜V8 と L2、7 人がレビュー・承認、8 main へマージ、9 Actions が反映（G3）。"
                        "6 の不合格や 7 の差し戻しは 3 に戻る（自動の直しは 1 回まで）。8 でマージした知識は次の案件の 2 で読まれる。")
    LY = [0, 92, 184, 276]
    for i, y in enumerate(LY):
        f.back.append(f'<rect x="110" y="{y:g}" width="{W - 110}" height="88" fill="{BG4 if i % 2 else BG2}" stroke="var(--border)"/>')
    head(f, 0, 0, 110, 88, "人", ["PM・スチュワード"], glyph="user")
    head(f, 0, 92, 110, 88, "GitHub", prod="GitHub")
    head(f, 0, 184, 110, 88, "Claude Code", prod="Claude")
    head(f, 0, 276, 110, 88, "Actions", ["検査・反映"], prod="GitHub Actions")

    def n(no, x, lane, name, subs, w=128, **kw):
        return f.box(x, LY[lane] + 11, w, 66, name, subs, num=no, **kw)

    b1 = n(1, 144, 0, "Issue を起票", ["案件・要求"])
    b2 = n(2, 144, 2, "知識を選ぶ", ["Skill が読む範囲", "を決める"])
    b3 = n(3, 290, 2, "データモデル案", ["data-architect", "台帳差分・ER・DDL"])
    b4 = n(4, 436, 2, "アプリ構成案", ["system-architect", "スキーマ・イベント"])
    b5 = n(5, 582, 1, "PR を作る", ["差分・検証結果と", "理由を添える"])
    b6 = n(6, 582, 3, "検査", ["L0（V1〜V8）", "L2 独立レビュー"])
    b7 = n(7, 724, 0, "レビュー・承認", ["CODEOWNERS の", "担当が判断"], w=120)
    b8 = n(8, 930, 1, "main へマージ", ["knowledge/ と", "製品のコード"], w=112)
    b9 = n(9, 930, 3, "反映（G3）", ["DDL・カタログ"], w=112, future=True)
    dm = f.diamond(890, b7.cy, 62, 50, "承認")

    s = f.start(124, b1.cy)
    f.link(s.right, b1.left)
    f.link(b1.bottom, b2.top)
    f.link(b2.right, b3.left)
    f.link(b3.right, b4.left)
    f.link(b4.right, (b5.cx, b4.cy), b5.bottom)
    f.link((b5.cx + 34, b5.b), (b5.cx + 34, b6.y))
    f.link(b6.right, (b7.cx, b6.cy), b7.bottom)
    f.link(b7.right, dm.left)
    f.link(dm.right, (b8.cx, dm.cy), b8.top, label="はい", at=(dm.r + 22, dm.cy - 7))
    f.link(b8.bottom, b9.top, dash=True)
    e = f.end(1066, b8.cy)
    f.link(b8.right, e.left)
    # 不合格・差し戻し → 3
    f.link(b6.bottom, (b6.cx, 382), (b3.cx, 382), b3.bottom, dash=True)
    f.link(dm.bottom, (dm.cx, 382), (b6.cx, 382), dash=True, head=False, join=True, label="差し戻し",
           at=(dm.cx - 8, 162), anchor="end")
    f.text((b3.cx + b6.cx) / 2 + 40, 398, "不合格・差し戻しは 3 に戻る（自動の直しは 1 回まで）", SUB, 400, T, "middle")
    # 還流 8 → 2
    f.link(b8.left, (910, b8.cy), (910, 422), (b2.cx, 422), b2.bottom, dash=True,
           label="還流: 次の案件の 2 は、承認済みの知識から読む", at=(b2.cx + 8, 416), anchor="start")
    f.legend(460, {"badge": "下の表の番号", "start": "始まり", "end": "終わり", "diamond": "分かれ道",
                   "solid": "流れ", "dash": "戻りと、後で（G3）", "future": "G3 で足す"})
    return f.svg()


# ── A-24 ソフトウェアファクトリー（近い将来・素案）──
def software_factory() -> str:
    f = Fig("A24", 810, "GrowthNow のソフトウェアファクトリー（近い将来・素案）。中央は AI の自動ループで、両端を弧でつないだトラックの上に、"
                        "投入口、設計、AI が承認、開発、AI が承認、テスト、AI が承認、リリース、段階反映、打鍵、運用・監視が並び、投入口へ戻る。"
                        "各工程の中も AI が作る、別の AI がレビュー、承認か差し戻しを回す。例外だけループを止めて人を呼ぶ。"
                        "ループの外に、人の仕事（知識ベースを整理する、次のアプリの仕様と事業を考える、例外を判断する、打鍵の結果を確認する）、"
                        "知識ベース（AWS の S3・Glue Data Catalog・Aurora）、ラインを直すループ（実行の記録、定期の集計、改善案の PR、"
                        "人が確かめて取り込む）がある。いちばん下は土台で、ハーネス、GitHub、GitHub Actions、Claude Code、モデル（Claude。経路は未決）、"
                        "AWS Ops Agent、IaC、Playwright、ランナー（Ubuntu）、Docker。")
    u = f.uid

    # 人の仕事（ループの外）
    f.text(0, 4, "人の仕事（PM・開発担当者・業務の担当）", NAME, 700)

    def person(x, w, name, sub):
        return f.box(x, 16, w, 56, name, sub, glyph="user")
    p1 = person(1, 205, "知識ベースを整理", ["過去案件を知識に（N31）", "改善案も確かめる"])
    p2 = person(216, 250, "次のアプリの仕様と事業", ["意図と受け入れの条件を書く"])
    p3 = person(696, 160, "例外を判断", ["呼ばれたときだけ"])
    p4 = person(476, 210, "打鍵の結果を確認", ["後から録画・ログを見る", "おかしければ戻す"])

    # トラック。上下の直線の上に工程、両端は楕円の弧
    yt, yb = 168, 396
    cy, ry = (yt + yb) / 2, (yb - yt) / 2
    lc, rc, rx = 325, 950, 84

    def stage(x, y, w, name, subs=(), icon=(), h=70, **kw):
        return f.box(x, y - h / 2, w, h, name, subs, icon=icon, **kw)
    s0 = stage(196, cy, 96, "投入口", ["仕様の", "チケット"], "GitHub")
    s1 = stage(316, yb, 100, "設計", ["構成と IaC", "も作る"], "Claude")
    g1 = stage(440, yb, 72, "AI が\n承認", ["設計検査"])
    s2 = stage(536, yb, 100, "開発", ["テストも", "書く"], "Claude")
    g2 = stage(660, yb, 72, "AI が\n承認", ["CI・講評"])
    s3 = stage(756, yb, 98, "テスト", ["受け入れの", "条件で判定"], "Claude")
    g3 = stage(876, yb, 72, "AI が\n承認", ["受け入れ"])
    rl = stage(954, cy, 128, "リリース", ["Actions が反映", "本番 AWS へ", "ECS・Aurora", "PoC は Vercel"],
               ("GitHub Actions", "AWS", "Amazon ECS", "Amazon Aurora", "Vercel"), h=132)
    g4 = stage(850, yt, 98, "段階反映", ["AI が判定し", "悪ければ戻す"])
    s5 = stage(510, yt, 160, "打鍵", ["AI が画面を操作", "（Playwright）"])
    playwright(f, s5.x + 6, s5.cy - 11)
    s6 = stage(312, yt, 146, "運用・監視", ["CloudWatch と", "AWS Ops Agent"], ("Amazon CloudWatch", "AWS"))

    def arc(d):
        f.back.append(f'<path d="{d}" fill="none" stroke="{M}" stroke-width="1.6" marker-end="url(#a{u})"/>')

    def onx(y, center, side):          # 高さ y の弧の横の位置（side は -1 が左の端、+1 が右の端）
        return center + side * rx * (1 - ((y - cy) / ry) ** 2) ** .5
    arc(f"M{lc:g} {yt:g} A{rx} {ry} 0 0 0 {onx(s0.y, lc, -1):.1f} {s0.y:g}")                       # 運用 → 投入口
    arc(f"M{onx(s0.b, lc, -1):.1f} {s0.b:g} A{rx} {ry} 0 0 0 {lc - 9:g} {yb - .6:.1f}")            # 投入口 → 設計
    arc(f"M{g3.r:g} {yb:g} H{rc:g} A{rx} {ry} 0 0 0 {onx(rl.b, rc, 1):.1f} {rl.b:g}")              # AI が承認 → リリース
    arc(f"M{onx(rl.y, rc, 1):.1f} {rl.y:g} A{rx} {ry} 0 0 0 {rc:g} {yt:g} H{g4.r:g}")              # リリース → 段階反映
    for a, b in [(s1, g1), (g1, s2), (s2, g2), (g2, s3), (s3, g3)]:
        f.link(a.right, b.left)
    f.link(g4.left, s5.right)
    f.link(s5.left, s6.right)

    # ループの内側
    f.text(352, 232, "各工程の中も AI が回す", SUB, 700, M)
    m1 = f.box(352, 238, 126, 42, "作る", "Claude Code", icon="Claude")
    m2 = f.box(494, 238, 92, 42, "レビュー", "別の AI")
    m3 = f.box(608, 238, 72, 42, "承認", "AI")
    f.link(m1.right, m2.left)
    f.link(m2.right, m3.left)
    f.link(m2.bottom, (m2.cx, 298), (m1.cx, 298), m1.bottom, dash=True, label="差し戻し", at=((m1.cx + m2.cx) / 2, 294))
    f.text(748, 236, "AI の自動ループ", NAME, 700, AC)
    f.text(748, 254, "近い将来・素案", SUB, 400, M)
    f.text(748, 272, "承認まで AI が回す", SUB, 400, M)
    ex = f.box(422, 314, 512, 32, "例外だけ人へ（ループを止めて呼ぶ。案・範囲は N33）", main=True)
    for g in (g1, g2, g3):
        f.link(g.top, (g.cx, ex.b), dash=True)
    f.link((g4.x + 76, g4.b), (g4.x + 76, ex.y), dash=True)

    # 人とループ
    f.link((216 + 4, p2.b), (220, s0.y))
    f.link((s5.cx + 20, s5.y), (s5.cx + 20, p4.b), both=True)
    f.link((720, ex.y), (720, p3.b), dash=True)

    # 知識ベース（外の左）
    f.band(0, 150, 168, 264, BG4, M)
    icon(f, "AWS", 10, 157)
    f.text(96, 172, "知識ベース（AWS）", NAME, 700, T, "middle")
    for i, (nm, label) in enumerate([("Amazon S3", "Amazon S3"), ("AWS Glue", "Glue Data Catalog"), ("Amazon Aurora", "Amazon Aurora")]):
        y = 186 + i * 50
        f.back.append(f'<rect x="5" y="{y:g}" width="160" height="42" rx="4" fill="{BG2}" stroke="{M}" stroke-width="1.2"/>')
        icon(f, nm, 10, y + 11)
        f.text(35, y + 26, label, SUB, 700, T)
    f.text(84, 346, "製品・過去の案件・開発の", SUB, 700, T, "middle")
    f.text(84, 362, "仕方・環境の知識を置く", SUB, 700, T, "middle")
    f.text(84, 386, "案。版と承認は GitHub", SUB, 400, M, "middle")
    f.text(84, 402, "正本の置き場所は未決（N7）", SUB, 400, M, "middle")
    f.link((168, cy), s0.left)
    f.link((p1.x + 84, p1.b), (p1.x + 84, 150))

    # ラインを直すループ（外の下）
    f.band(0, 446, W, 172, BG4)
    f.text(W - 10, 610, "ラインを直すループ（取り込むかは人が決める）", NAME, 700, T, "end")
    rec = f.box(190, 460, 884, 54, "実行の記録が GitHub に残る（PR・Issue・Actions の結果。全工程）", icon=("GitHub", "GitHub Actions"))
    for x in (s1.cx, s2.cx, s3.cx, 1058):
        top = s1.b if x < 900 else rl.b
        f.link((x, top), (x, rec.y), dash=True)
    r3 = f.box(804, 536, 240, 54, "定期の集計", ["Actions × Claude Code"], icon=("GitHub Actions", "Claude"))
    r2 = f.box(464, 536, 240, 54, "改善案の PR", ["Claude Code が出す"], icon=("Claude", "GitHub"))
    r1 = f.box(20, 536, 244, 54, "人が確かめて取り込む", ["PM・開発担当者"], glyph="user")
    f.link((r3.cx, rec.b), r3.top)
    f.link(r3.left, r2.right)
    f.link(r2.left, r1.right)
    f.link((84, r1.y), (84, 414), dash=True, label="改善が戻る", at=(90, 436), anchor="start")

    # 土台（中身は §2.5 の表）
    f.band(0, 630, W, 146, BG4)
    f.text(14, 700, "土台", NAME, 700)
    f.text(14, 718, "全工程で使う", SUB, 400, M)
    base = [("ハーネス", ["ルール・Skill・", "検査・権限"], dict(glyph="gear")), ("GitHub", ["リポジトリ・PR・Issue"], dict(icon="GitHub")),
            ("GitHub Actions", ["ループの起動・", "状態・ログ"], dict(icon="GitHub Actions")),
            ("Claude Code", ["Skill・Subagent・", "Agent SDK"], dict(icon="Claude")),
            ("モデル（Claude）", ["経路は未決", "Bedrock 東京か API か"], dict(icon=("Claude", "Amazon Bedrock"))),
            ("AWS Ops Agent", ["障害の調査・", "リスク判定"], dict(icon="AWS")), ("IaC", ["環境の定義", "書き方は未決 N41"], dict(glyph="doc")),
            ("Playwright", ["打鍵・E2E の操作と", "録画"], {}), ("ランナー（Ubuntu）", ["使い捨て", "実行ごとに消える"], dict(icon="Ubuntu")),
            ("Docker", ["手元と CI で同じ土台"], dict(icon="Docker"))]
    for i, (nm, subs, kw) in enumerate(base):
        b = f.box(98 + i % 5 * 196, 640 + i // 5 * 66, 190, 60, nm, subs, **kw)
        if nm == "Playwright":
            playwright(f, b.x + 6, b.cy - 11)
    f.legend(792, {"main": "ループを止める条件", "solid": "流れ", "dash": "差し戻し・例外・記録（条件つき・戻り）"})
    return f.svg()


# ── A-25 環境のデータが回る流れ（直近の形。案）──
def env_loop_v2() -> str:
    f = Fig("A25", 312, "環境のデータが回る流れ（直近の形。案）。左から右へ、IaC のコード、PR と検査（人が承認）、GitHub Actions による反映（OIDC）、AWS の環境（ECS・Aurora）"
                        "（検証環境ができてから）、環境のデータ（CloudWatch・CloudTrail）、AI が読み取りだけで読んで案を出す、人が判断する。"
                        "直すのは IaC の PR で、左端の IaC のコードへ戻る。復旧の操作は、人が承認したものだけが AI から AWS の環境へ届く。"
                        "IaC の書き方（CloudFormation・CDK・Terraform。N41）と、AI に任せる範囲・承認する人・費用の上限（N42）は未決。")
    ws = [154, 108, 142, 122, 138, 150, 132]          # 字の長い箱ほど広くする
    X = [sum(ws[:i]) + i * (W - sum(ws)) / 6 for i in range(7)]
    f.chevron(0, X[4] - 14, 0, 30, "作る（コードで書き、PR で変え、反映する）")
    f.chevron(X[4] - 8, W, 0, 30, "読む（AI は読み取りだけ）", alt=True)
    y, h = 84, 110

    def b(i, name, subs, ic=(), **kw):
        return f.box(X[i], y, ws[i], h, name, subs, icon=ic, **kw)
    bs = [b(0, "IaC のコード", ["GitHub に置く", "書き方は未決 N41", "CloudFormation", "CDK・Terraform"],
            ("GitHub", "AWS CloudFormation", "Terraform")),
          b(1, "PR と検査", ["差分と", "AI レビュー", "人が承認する"], "GitHub"),
          b(2, "反映", ["GitHub Actions", "OIDC で AWS へ", "AI に書込の", "鍵は渡さない"], ("GitHub Actions", "OpenID Connect", "AWS")),
          b(3, "AWS の環境", ["ECS・Aurora", "検証環境から", "いまは無い", "（D-12）"], ("AWS", "Amazon ECS", "Amazon Aurora"), future=True),
          b(4, "環境のデータ", ["状態・ログ・費用", "CloudWatch・", "CloudTrail", "意図・変更の記録"], ("Amazon CloudWatch", "AWS CloudTrail")),
          b(5, "AI が調べて\n案を出す", ["Claude Code", "（MCP で読む）", "AWS Ops Agent"], ("Claude", "AWS"), main=True),
          b(6, "人が判断する", ["原因の判断・", "顧客への連絡", "操作は 1 件ずつ", "承認"], glyph="user")]
    for a, c in zip(bs, bs[1:]):
        f.link(a.right, c.left)
    f.link(bs[5].top, (bs[5].cx, 62), (bs[3].cx, 62), bs[3].top, dash=True,
           label="復旧の操作は、人が承認したものだけ（既定は無効）", at=((bs[3].cx + bs[5].cx) / 2, 55))
    f.link(bs[6].bottom, (bs[6].cx, 224), (bs[0].cx, 224), bs[0].bottom, dash=True,
           label="直すのは IaC の PR で（改善の PR は人が確かめて取り込む。検査とルールを弱める変更は人だけ）", at=(W / 2, 242))
    f.text(0, 274, "全体が案。AI に任せる範囲・承認する人・費用の上限は未決（N42）。", SUB, 400, M)
    f.legend(296, {"main": "AI が受け持つ所", "solid": "流れ", "dash": "戻りと、承認が要る操作", "future": "まだ無い"})
    return f.svg()
