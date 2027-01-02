"""ERP の図（テナント分離の実装）。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
from erp_parts import AC, BG2, BG4, M, NAME, SUB, T, Fig, product_icon

_BD = "var(--border)"


# 図 A-39 に出るアイコンの全部と、何をする物か・この図での役目。頁の用語解説と言い方をそろえる
ICONS_IN_PATH = (("Amazon Cognito", "ログインを受け持ち、トークンを出す"), ("OpenID Connect", "会社のアカウントで入るための、共通の決まり"),
                 ("Claude", "Anthropic の AI。頼まれた仕事のために API を呼ぶ"), ("AWS Transfer Family", "取引先とのファイルの受け渡しを受け持つ"),
                 ("PostgreSQL", "無償のデータベース。ジョブの列も、ここの表に置く"), ("Amazon EventBridge", "出来事の知らせを、要る相手へ配る"),
                 ("Amazon ECS", "プログラムを動かし続ける。受付と業務アプリを置く"), ("Amazon Aurora", "AWS が運用を受け持つ DB。業務のデータを置く"),
                 ("Amazon S3", "ファイルの倉庫。証憑や、受け取ったファイルを置く"))


# ── A-39 入口から DB まで、どこで確定しどこで守るか ──
def tenant_path() -> str:
    f = Fig("A39", 626, "テナントを、入口から DB まで、どこで確定し、どこで守るか。左から右へ 4 段で読む。入口は 6 つのまとまり。"
                        "画面・API、企業の ID、顧客の拡張と AI エージェントは、API ゲートウェイがトークンの署名を確かめて 1 社に決める。"
                        "外部からの通知とファイルは、登録した相手の一覧から決める。ジョブとイベントは、行に書いてある tenant_id を使う。"
                        "どれも、業務アプリとワーカーがトランザクションの初めに SET LOCAL で DB に渡し、Aurora PostgreSQL の RLS が自社の行だけに絞る。"
                        "S3 などの DB の外は、置き場所の頭にテナントを入れる。下の 1 つ目の帯は、1 社の負荷を抑える 3 か所。2 つ目の帯は、図に出るアイコン 9 つの名前と役目。DB を共有する形は仮置きで、分離の水準は未決（Q-03）。", width=1260)
    C1, W1, C2, W2, C3, W3, C4, W4 = 0, 290, 346, 290, 702, 218, 990, 270
    for i, (x, w, s) in enumerate(((C1, W1 + 46, "① 入る"), (C2, W2 + 56, "② 1 社に確定する"), (C3, W3 + 60, "③ DB に渡す"), (C4, W4, "④ 守る"))):
        f.chevron(x, x + w, 0, 34, s, alt=i % 2 == 1)
    H, G, Y = 50, 10, 48
    y = lambda i: Y + i * (H + G)
    ui = f.box(C1, y(0), W1, H, "画面・API", "利用者のトークン", icon="Amazon Cognito")
    sso = f.box(C1, y(1), W1, H, "企業の ID での入口", "SAML / OIDC の接続ごとに 1 社", icon="OpenID Connect")
    ext = f.box(C1, y(2), W1, H, "顧客の拡張・AI エージェント", "依頼した利用者のトークンを引き継ぐ", icon="Claude")
    hook = f.box(C1, y(3), W1, H, "外部からの通知・ファイル取込", "受け口と置き場所を会社ごとに分ける", icon="AWS Transfer Family")
    job = f.box(C1, y(4), W1, H, "ジョブ・定期の処理", "1 社ずつ 1 件に分けて積む", icon="PostgreSQL")
    ev = f.box(C1, y(5), W1, H, "イベント", "書いた行のテナントを運ぶ", icon="Amazon EventBridge")

    gw = f.box(C2, y(0), W2, 3 * H + 2 * G, "API ゲートウェイ",
               ["トークンの署名・発行者・宛先・期限を", "確かめ、テナントを 1 つに決める", "URL・画面・AI の出力の値は使わない", "決まらなければ 401 で止める"], main=True, icon="Amazon ECS")
    reg = f.box(C2, y(3), W2, H, "登録した相手の一覧から引く", "無ければ業務に入れず、記録か保留へ")
    row = f.box(C2, y(4), W2, 2 * H + G, "行に書いてある tenant_id", ["積むとき・書くときに、RLS で確かめ済み", "中身の ID からは決めない", "無ければ失敗にする"])
    for a in (ui, sso, ext):
        f.link(a.right, (gw.x, a.cy))
    f.link(hook.right, reg.left)
    for a in (job, ev):
        f.link(a.right, (row.x, a.cy))

    app = f.box(C3, y(0) + 40, W3, 238, "業務アプリ・ワーカー",
                ["トランザクションの初めに", "SET LOCAL で 1 社を渡す", "終われば消えるので、", "接続を使い回しても", "前の会社が残らない", "渡し忘れは 0 件になる"], main=True, icon="Amazon ECS")
    f.link(gw.right, (app.x, gw.cy))
    f.link(reg.right, (app.x, reg.cy))
    f.link(row.right, (669, row.cy), (669, 312), (app.x, 312))

    db = f.box(C4, y(0), W4, 3 * H + 2 * G, "Aurora PostgreSQL", ["RLS が自社の行だけに絞る", "条件の書き忘れでも漏れない", "一意・外部キー・索引にも", "tenant_id を入れる"], main=True, shape="db", icon=("Amazon Aurora", "PostgreSQL"), tag="未決 Q-03")
    s3 = f.box(C4, y(3), W4, H, "S3・暗号鍵", "置き場所の頭にテナントを入れる", icon="Amazon S3")
    oth = f.box(C4, y(4), W4, 2 * H + G, "イベント・ログ・分析・AI の文脈", ["どの行にもテナントを付ける", "AI に渡す前に、DB の側で絞る"])
    f.link((app.r, db.cy), (db.x, db.cy))
    f.link((app.r, s3.cy), s3.left)
    f.link((811, app.b), (811, oth.cy), oth.left)

    B = 410
    f.band(0, B, f.W, 60, BG4, _BD)
    f.text(14, B + 25, "1 社の負荷を広げない", NAME, 700)
    f.text(14, B + 44, "①〜④ と別に、3 か所で抑える", SUB, 400, M)
    f.box(C2, B + 6, W2, 48, "レート制限", "1 社ごとの、時間あたりの呼び出し")
    f.box(C3, B + 6, W3 + 30, 48, "ジョブの順番", "間があいた会社から 1 件ずつ")
    f.box(C4, B + 6, W4, 48, "1 つの問い合わせの上限", "超えたら打ち切る")
    D = 480
    f.band(0, D, f.W, 116, BG4, _BD)
    f.text(14, D + 25, "アイコンの", NAME, 700)
    f.text(14, D + 43, "説明", NAME, 700)
    for i, (n, role) in enumerate(ICONS_IN_PATH):
        x, y0 = 128 + i % 3 * 378, D + 8 + i // 3 * 35
        f.back.append(product_icon(n, x, y0 + 4, 24))
        f.text(x + 34, y0 + 13, n, NAME, 700)
        f.text(x + 34, y0 + 29, role, SUB, 400, M)
    f.legend(612, {"main": "守りの要", "tag": "未決。番号は台帳の番号（DB を共有する形は仮置き）", "solid": "テナントが渡る向き",
                   "shape:db": "データベース"})
    return f.svg()


def _gather(f, cos, db):
    """いくつかの会社の線を 1 本にまとめて、共有の DB に入れる。"""
    for c in cos:
        if abs(c.cx - db.cx) < .6:
            f.link(c.bottom, db.top, join=True)
        else:
            f.link(c.bottom, (c.cx, 104), (db.cx, 104), db.top, join=True, head=c is cos[0])


# ── E-03 4 つの分け方の比較 ──
def tenant_models() -> str:
    f = Fig("E03", 536, "会社の分け方 4 つの比較。左から、会社ごとの DB（サイロ）、会社ごとのスキーマ、同じ表を分ける（プール）、"
                        "共有と専用を混ぜる（ブリッジ。この頁が推す案で、決定ではない。Q-03）。"
                        "上の段は、A 社・B 社・C 社のデータがどこに入るか。下の段は、他社が見える事故、1 社の負荷、表の変更、費用と手間、1 社だけ戻す、の 5 つで比べる。", width=1260)
    L, P, PW = 112, 288, 278
    X = lambda i: L + i * P
    names = [("会社ごとの DB", "サイロ"), ("会社ごとのスキーマ", "AWS の資料で呼び方が割れる"), ("同じ表を分ける", "プール。今の仮置き"), ("共有と専用を混ぜる", "ブリッジ。推す案（Q-03 は未決）")]
    f.back.append(f'<rect x="{X(3) - 2:g}" y="0" width="{PW + 4:g}" height="496" rx="6" fill="color-mix(in srgb,{AC} 7%,{BG2})" stroke="{AC}" stroke-width="2.4"/>')
    f.use("main")
    for i, (n, s) in enumerate(names):
        f.text(X(i) + PW / 2, 24, n, NAME + 1, 700, T, "middle", cls="nm")
        f.text(X(i) + PW / 2, 43, s, SUB, 400, M, "middle")
    f.text(8, 76, "使う会社", NAME, 700)
    f.text(8, 150, "データの", NAME, 700)
    f.text(8, 168, "入る所", NAME, 700)
    cos = ("A 社", "B 社", "C 社")
    CW, CG = 78, 16
    top = lambda i, k: X(i) + 6 + k * (CW + CG)
    Y1, Y2, DH = 58, 124, 78
    tenant = [[f.box(top(i, k), Y1, CW, 28, c) for k, c in enumerate(cos)] for i in range(4)]
    for k in range(3):                       # 会社ごとの DB
        d = f.box(top(0, k), Y2, CW, DH, "DB", f"{cos[k]}だけ", shape="db")
        f.link(tenant[0][k].bottom, d.top)
    f.edge(X(1), Y2 - 8, PW, DH + 12)
    f.back.append(f'<rect x="{X(1)}" y="{Y2 - 8}" width="{PW}" height="{DH + 12}" rx="10" fill="{BG4}" stroke="{M}"/>')
    f.text(X(1) + PW / 2, Y2 + DH - 4, "1 つの DB", SUB, 400, M, "middle")
    for k in range(3):                       # 会社ごとのスキーマ
        d = f.box(top(1, k), Y2 + 4, CW, 50, "スキーマ", f"{cos[k]}だけ")
        f.link(tenant[1][k].bottom, d.top)
    p = f.box(X(2) + 6, Y2, 266, DH, "1 つの DB・同じ表", ["tenant_id で分け、", "RLS で自社の行に絞る"], shape="db")
    _gather(f, tenant[2], p)
    q = f.box(top(3, 0), Y2, 172, DH, "共有の DB", ["A 社と B 社", "中はプールと同じ"], shape="db")
    e = f.box(top(3, 2), Y2, CW, DH, "専用", "C 社だけ", shape="db")
    _gather(f, tenant[3][:2], q)
    f.link(tenant[3][2].bottom, e.top)
    rows = [("他社が見える", "事故", [["起きにくい", "DB が別なので、条件が要らない"], ["起こりうる", "スキーマの選び間違いで見える"], ["起こりうる → RLS で防ぐ", "付け忘れは CI で止める"], ["共有の側は、プールと同じ守り", "専用の側にも同じ RLS を付ける"]]),
            ("1 社の負荷", "", [["広がりにくい", "DB の資源が分かれる"], ["広がる", "同じ DB の資源を取り合う"], ["広がる → 5 章の 3 つで抑える", "DB の資源は取り合う"], ["重い会社を専用へ出せる", "共有の側はプールと同じ"]]),
            ("表の変更", "", [["会社の数だけ当てる", "途中で失敗した会社が残る"], ["会社の数だけ当てる", "途中で失敗した会社が残る"], ["1 回で全社", "1 社ずつ順には出せない"], ["共有 1 回 ＋ 専用の数だけ", "当てる順番が要る（6 章）"]]),
            ("費用と手間", "", [["会社の数だけ増える", "金額は未試算"], ["DB は 1 つ、表は会社の数だけ", "金額は未試算"], ["一番増えにくい", "金額は未試算"], ["専用にした会社の分だけ増える", "金額は未試算"]]),
            ("1 社だけ戻す", "（Q-36）", [["DB ごと戻せる", ""], ["DB の復元だけではできない", ""], ["DB の復元だけではできない", ""], ["専用の会社だけ、DB ごと戻せる", ""]])]
    y = 216
    for j, (a, b, cells) in enumerate(rows):
        h = 58 if j < 4 else 48
        f.lines.insert(0, f'<path d="M0 {y} H{f.W}" stroke="{_BD}" stroke-width="1"/>')
        f.text(8, y + (25 if b else 33), a, NAME, 700)
        if b:
            f.text(8, y + 43, b, NAME if j == 0 else SUB, 700 if j == 0 else 400, T if j == 0 else M)
        for i, (s, t) in enumerate(cells):
            f.text(X(i) + 12, y + (24 if t else 29), s, 13, 700, T)
            if t:
                f.text(X(i) + 12, y + 43, t, SUB, 400, M)
        y += h
    f.legend(520, {"main": "この頁が推す案（決定ではない）", "solid": "会社のデータが入る先", "shape:db": "データベース"})
    return f.svg()


if __name__ == "__main__":
    print(len(tenant_path()), len(tenant_models()))
