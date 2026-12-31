"""ERP の図（システムインプリメント設計と、サブの 06・07）。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
from erp_parts import BG4, M, NAME, SUB, T, W, WARN, Fig, product_icon

_BD = "var(--border)"


def _head(f, y, names, subs=()):
    """帯の左の見出し。"""
    for i, s in enumerate(names):
        f.text(14, y + 24 + i * 18, s, NAME, 700)
    for i, s in enumerate(subs):
        f.text(14, y + 24 + len(names) * 18 + i * 17, s, SUB, 400, M)


# ── E-04 前提とする構成 ──
def stack_v2() -> str:
    f = Fig("E04", 460, "前提とする構成。手元のローカル端末でオーナーが決め、Claude Code が作る。gh コマンドで GitHub へ送り、"
                        "本番は AWS、PoC 段階は Vercel の実行環境へデプロイする（D-12）。手元の開発環境は Ubuntu と Docker（D-21）。")
    MX = 618                       # 段をまたぐ矢印の位置（AWS と Vercel の間）

    f.band(0, 0, W, 166, BG4, _BD)
    _head(f, 0, ["手元"], ["ローカル端末", "オーナーの PC。", "ここで対話し、", "ここで AI が動く"])
    owner = f.box(170, 14, 236, 72, "オーナー", ["人 — 決める・確かめる", "範囲 / 優先順位 / 受入判定"], glyph="user")
    cc = f.box(478, 14, 592, 72, "Claude Code", ["AI — 作る（調査・設計・実装・文書・図）", "Skill・Subagent・Rules・Memory・MCP"],
               icon="Claude")
    f.link(owner.right, cc.left, label="依頼", at=(442, cc.cy - 8))
    f.box(478, 96, 592, 58, "開発環境は Ubuntu と Docker（D-21）", icon=("Ubuntu", "Docker"))

    f.band(0, 212, W, 92, BG4, _BD)
    _head(f, 212, ["ソース管理と", "自動実行"], ["クラウド"])
    f.box(170, 224, 900, 68, "GitHub", ["Issue・PR・Actions", "画面操作に依存しない。AI も同じ経路で触れる"], icon=("GitHub", "GitHub Actions"))
    f.link((MX, 166), (MX, 212), label="gh コマンドで送る", at=(MX + 10, 193), anchor="start")

    f.band(0, 350, W, 110, BG4, _BD)
    _head(f, 350, ["実行環境"], ["クラウド"])
    f.box(170, 362, 420, 56, "AWS", "本番（D-12）・基幹データ", icon="AWS")
    f.box(646, 362, 424, 56, "Vercel", "PoC 段階（D-12）・画面", icon="Vercel")
    f.text(MX, 395, "＋", NAME, 700, M, "middle")
    f.link((MX, 304), (MX, 350), label="デプロイ", at=(MX + 10, 331), anchor="start")
    f.text(170, 445, "本番は AWS、PoC 段階は Vercel（D-12）。PoC から本番へ移す扱いと、Vercel を扱う標準は未整備", SUB, 700, WARN)
    return f.svg()


# ── O-09 インプリメント設計の親とサブ ──
def impl_map() -> str:
    f = Fig("O09", 478, "インプリメント設計の構成。上に親のシステムインプリメント設計、その下にサブ 10 本が、左から AI 駆動開発（5 本）、ソリューション（2 本）、"
                        "プロダクトと周辺（3 本）の 3 つのまとまりで並ぶ。各サブは扱う仕組みの ID を持つ。02 は承認と検査に 03 を、G3 の AWS に 04 を使う。", width=1336)
    CW, GAP = 306, 8                          # サブの箱の幅と間
    TOP, RY, RH, PITCH = 112, 170, 74, 82
    groups = [(0, 2, "AI 駆動開発", "Claude Code に何を置き、何を読ませて作らせるか"),              # (左の端, 箱の列の数, 名前, 補い)
              (668, 1, "ソリューション", "置く・つなぐ・守る（ブループリントの同名の段）"),
              (1014, 1, "プロダクトと周辺", "製品の決まりと、成果物・顧客との接点")]
    wide = [GAP + n * (CW + GAP) for _, n, _, _ in groups]
    cx = [groups[0][0] + GAP, groups[0][0] + 2 * GAP + CW, groups[1][0] + GAP, groups[2][0] + GAP]      # 箱の 4 つの列
    mid = groups[1][0] + wide[1] / 2

    parent = f.box(mid - 220, 2, 440, 70, "システムインプリメント設計（親）",
                   ["必要な仕組み 35 項目（L-01〜L-21・X-01〜X-14）", "現状の突き合わせ・作る順・完了判定（L-10・X-08）"], main=True)
    for (x, _, name, desc), w in zip(groups, wide):
        f.band(x, TOP, w, RY + 3 * PITCH - TOP, BG4, _BD)
        f.text(x + 12, TOP + 24, name, NAME, 700)
        f.text(x + 12, TOP + 43, desc, SUB, 400, M)
        c = x + w / 2
        if c == mid:
            f.link(parent.bottom, (mid, TOP))
        else:
            f.link(parent.bottom, (mid, 92), (c, 92), (c, TOP), join=True)
    f.front.append(product_icon("Claude", wide[0] - 30, TOP + 8))

    def sub(col, row, name, what, ids, **kw):
        return f.box(cx[col], RY + row * PITCH, CW, RH, name, [*what.split("\n"), ids], **kw)

    sub(0, 0, "01 環境（Claude Code）", "CLAUDE.md・Skill・Subagent・Plugin ほか", "L-01 / X-01〜X-07 / X-10", icon="Claude")
    s02 = sub(1, 0, "02 知識からの生成", "台帳・検査 V1〜V8・再現テスト", "L-05 / L-07 / X-13 / X-14")
    sub(0, 1, "08 エージェントチームとハーネス", "3 チームと hooks（詳しくは 11〜17 の 7 頁）", "L-02〜L-04 / L-06 / L-13（IaC）/ X-09")
    sub(1, 1, "09 BDD のループ", "Gherkin の仕様書 → テスト → E2E → エビデンス", "L-08 / L-09 / L-10")
    sub(0, 2, "10 ハーネスの知見集", "汎用版と試しの案件で分かったこと", "知見集（仕組みは持たない）")
    s03 = sub(2, 0, "03 GitHub", "Issue・PR・Actions・\nCODEOWNERS・ルールセット", "L-11 / L-12", icon=("GitHub", "GitHub Actions"))
    s04 = sub(2, 1, "04 クラウド（AWS / Vercel）", "選び方・G3 で AWS を使うところ", "L-13 / L-14", icon=("AWS", "Vercel"))
    sub(3, 0, "05 プロダクトの標準", "共通マスタ・API・イベント・テナント・監査", "X-11 / X-12 / L-19〜L-21")
    sub(3, 1, "06 ドキュメント生成", "MD 原本 → HTML・Word・PowerPoint", "L-16")
    sub(3, 2, "07 顧客からの改修受付", "画面 → CI → AI → 記録", "L-18")

    gx = (s02.r + s03.x) / 2
    f.link((s02.r, s02.cy - 12), (s03.x, s02.cy - 12))
    f.link((s02.r, s02.cy + 12), (gx, s02.cy + 12), (gx, s04.cy), s04.left)

    for i, t in enumerate(["02 から 03・04 への矢印 = 02 が使う設定・基盤", "（承認と検査は 03、G3 の AWS は 04）"]):
        f.text(s04.x, s04.b + 26 + i * 18, t, SUB, 400, T)
    f.text(0, 440, "サブ設計がまだ無い仕組み: L-15・L-17（親 §5.2）", SUB, 700, WARN)
    f.legend(462, {"main": "この文書（親）", "solid": "親からまとまりへの分け・02 が使う先"})
    return f.svg()


# ── E-05 ドキュメントの変換 ──
def doc_pipeline_v2() -> str:
    f = Fig("E05", 344, "ドキュメントの変換。原本の Markdown から、HTML は仕組みがあり、Word と PowerPoint の書き出しはまだ無い（Q-10 / Q-11）。"
                        "社内フォーマットを再現できるかは未検証（Q-12）。")
    md = f.box(40, 97, 300, 72, "Markdown", ["原本。Git で差分管理", "ここだけを編集する"], main=True, icon=())
    X, BW = 620, 424
    html = f.box(X, 3, BW, 68, "HTML", ["読む用・GitHub Pages", "仕組みあり"], icon="GitHub")
    word = f.box(X, 99, BW, 68, "Word", ["要件定義書・設計書", "無し（未実装）"], future=True, tag="未決 Q-10")
    ppt = f.box(X, 195, BW, 68, "PowerPoint", ["企画・投資判断資料", "無し（未実装）"], future=True, tag="未決 Q-11")
    f.link((md.r, md.cy - 20), (480, md.cy - 20), (480, html.cy), html.left)
    f.link((md.r, word.cy), word.left, dash=True)
    f.link((md.r, md.cy + 20), (480, md.cy + 20), (480, ppt.cy), ppt.left, dash=True)
    f.text(md.cx, 194, "Office 側は直接編集しない", SUB, 700, T, "middle")
    f.text(md.cx, 211, "（原本が 2 つに割れる）", SUB, 400, M, "middle")
    f.text(40, 290, "社内フォーマットを、Markdown からの変換で再現できるかは未検証（Q-12）", SUB, 700, WARN)
    f.legend(326, {"main": "原本", "future": "まだ無い書き出し先", "tag": "未決。番号は台帳の番号", "solid": "仕組みがある",
                   "dash": "まだ無い"})
    return f.svg()


# ── O-04 顧客からの改修受付の仕組み（decision-cockpit の card-review）──
def card_review_v2() -> str:
    f = Fig("O04", 374, "顧客からの改修受付の仕組み。利用者が画面のカードを押すと、サーバが受理して CI を起動し、CI の中で AI が実行し、"
                        "結果を記録する。画面はポーリングで結果を取りに来て、AI の完了を待たない。コードを読んだだけで動作確認はしていない。")
    f.lane(0, 100, "利用者の\n画面", head=108)
    f.lane(100, 110, "サーバと\nDB", head=108, alt=True, glyph="")
    f.lane(210, 100, "CI の中", head=108, glyph="")
    BW, BH = 160, 60
    card = f.box(160, 20, BW, BH, "画面のカード", "利用者が押す", num=1)
    acc = f.box(346, 125, BW, BH, "受理", "サーバ側で引き当て", num=2)
    ci = f.box(610, 125, BW, BH, "CI を起動", ["GitHub Actions の", "workflow_dispatch"], num=3, icon="GitHub Actions")
    ai = f.box(736, 230, BW, BH, "AI が実行", "CI の中で動く", num=4)
    rec = f.box(910, 125, BW, BH, "結果を記録", "画面が取りに来る", num=5)
    s = f.start(132, card.cy)
    f.link(s.right, card.left)
    f.link(card.bottom, (card.cx, acc.cy), acc.left, label="識別子のみ", at=(card.cx + 7, 118), anchor="start")
    f.link(acc.right, ci.left, label="受け付けて記録", at=((acc.r + ci.x) / 2, acc.cy - 8))
    f.link(ci.bottom, (ci.cx, ai.cy), ai.left, label="起動", at=(ci.cx - 7, 228), anchor="end")
    f.link(ai.right, (rec.cx, ai.cy), rec.bottom, label="結果を書き戻す", at=(rec.cx - 6, ai.cy + 20), anchor="middle")
    f.link(rec.top, (rec.cx, card.cy), card.right, dash=True,
           label="画面がポーリングして表示（AI の完了を待たない）", at=((card.r + rec.cx) / 2, card.cy - 9))
    f.text(10, 334, "コードを読んだだけで、動作確認はしていない。管理者限定・同時 1 件が前提で、マルチテナントでは条件が変わる",
           SUB, 700, WARN)
    f.legend(362, {"badge": "進む順", "start": "始まり", "solid": "次へ渡す", "dash": "画面が後で取りに来る"})
    return f.svg()
