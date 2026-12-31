"""データの置き場所と管理の頁（architecture/05-data-future）の図。共通の部品（erp_parts.py）で描く。1 つの関数が 1 枚。"""
import math
from html import escape

from erp_figs_arch_b import layers
from erp_icons import ICONS
from erp_parts import AC, BD, BG2, BG3, BG4, DG, M, NAME, SUB, T, W, WARN, Box, Fig, tw


def _icon(f, name, x, y, size=22):
    got = next((i for i in DG.icons()["icons"] if i["name"] == name), None)
    if got is None:
        f.err.append(f"アイコンが無い: {name}")
        return
    f.front.append(DG.icon_svg(got, x, y, size))


def old_icon(f, key, name, x, y, size=22):
    """部品の一覧に無い製品の印。前の版の絵（erp_icons.py）を、ほかの製品と同じ白い板に置く。"""
    ic = ICONS[key]
    vx, vy, vw, vh = (float(v) for v in ic["vb"].split())
    pad = size * .14
    k = (size - 2 * pad) / max(vw, vh)
    rule = ' fill-rule="evenodd"' if ic["evenodd"] else ""
    body = "".join(f'<path d="{d}" fill="{c}"/>' for c, d in ic["paths"])
    f.front.append(f'<g><title>{escape(name)}</title><rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" '
                   f'rx="{size * .2:.1f}" fill="#ffffff" stroke="{BD}" stroke-width="1"/>'
                   f'<g transform="translate({x + pad:.2f},{y + pad:.2f}) scale({k:.5g}) translate({-vx:g},{-vy:g})"{rule}>{body}</g></g>')


def _band(f, y, h, key, name, *, x2=W - 16, whole=True):
    """図 A-01 と同じ段の帯。左に層の番号と名前。whole は線の相手が段の中の全部。"""
    (f.target if whole else f.band)(8, y, x2 - 8, h, BG4)
    f.text(16, y + 20, key, SUB, 400, M)
    for i, s in enumerate(name.split("\n")):
        f.text(16, y + 40 + i * 18, s, NAME, 700)


# ── 図 A-23 サービス HUB とデータ HUB ──
def two_hubs() -> str:
    f = Fig("A23", 868, "サービス HUB とデータ HUB。上から利用者（L1）、業務アプリ（L3）、サービス HUB（L4）、同期、データ HUB（L5 の hub）の順。"
                        "業務アプリは自分のデータを持ち（取引の正本はアプリ。D-14）、アプリどうしは直接つながず、同期 API でサービス HUB を通す。"
                        "サービス HUB には在庫の照会・引当・移動・ロット、与信（候補）・採番・承認の受付（候補）、同期 API の受け口、イベントの中継、仕訳ゲートウェイ、取込がある。"
                        "仕訳は仕訳ゲートウェイから会計へ渡す。アプリの確定した取引とサービス HUB の結果は、時間または日次でデータ HUB へ同期し、"
                        "データ HUB はマスタと取引の正式なデータを 1 つだけ持つ。マスタは業務アプリへ配信し（読むだけ）、分析・AI・BI はデータ HUB を読む。"
                        "右上は 7 アプリをつなぐ線の数の比べで、直接つなぐと 21 本、サービス HUB を通すと 7 本。持つ場所は 3 区分（中身は案）。")
    CX = 150
    # L1 利用者
    f.text(16, 20, "L1 利用者接点", SUB, 400, M)
    f.text(16, 40, "利用者", NAME, 700)
    f.text(16, 57, "SoE の窓口（解釈）", SUB, 400, M)
    w3 = (876 - CX - 28) / 3
    us = [f.box(CX, 0, w3, 56, "社員・店舗・倉庫", "画面（TypeScript）", icon="TypeScript"),
          f.box(CX + w3 + 14, 0, w3, 56, "顧客", "EC・店頭", glyph="user"),
          f.box(CX + 2 * (w3 + 14), 0, w3, 56, "外部", ["他社の API（アドオンは", "L2 拡張・自動化）"], shape="external", tone="ext")]
    f.front.append(DG.glyph("user", us[0].r - 30, us[0].cy - 10, 20, T))     # 人の印は右（左は製品のアイコン）
    # L3 業務アプリ
    _band(f, 76, 122, "L3 業務アプリ", "業務アプリ\n（取引の正本）", x2=884)
    f.text(16, 176, "取引が起きる場所", SUB, 400, M)
    f.text(CX, 96, "それぞれ自分のデータを持つ（正本はアプリ。D-14）。アプリどうしは直接つながない", NAME, 700)
    wa = (876 - CX - 6 * 8) / 7
    apps = [("販売管理", ["Python", "（仮置き）"], None), ("生産管理", ["Java", "（仮置き）"], None), ("店舗管理", [], "未決 Q-31"),
            ("購買", [], "未決 Q-31"), ("HCM", ["既存"], None), ("勤怠・経費・\n明細", ["群は仮"], "未決 Q-39"),
            ("会計", ["イベントで", "受ける"], "未決 Q-39")]
    ic = {"販売管理": "Python", "生産管理": "Java"}
    ab = [f.box(CX + i * (wa + 8), 114, wa, 74, n, s, tag=t, shape="app", tone="sys", icon=ic.get(n, ()))
          for i, (n, s, t) in enumerate(apps)]
    for u in us:
        f.link(u.bottom, (u.cx, 76))
    # L4 サービス HUB
    _band(f, 224, 228, "L4 サービス HUB", "すぐに要る\n共通の処理", x2=852)
    f.text(16, 302, "SoE 側・整理と中継", SUB, 400, M)
    f.tag(96, 328, "未決 N21")
    f.text(CX, 244, "複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通を整理する", NAME, 700)

    def group(y, title, items):
        f.band(CX, y, 548, 68, BG2, BD)
        f.text(CX + 8, y + 16, title, SUB, 700, M)
        n = len(items)
        w = (548 - 16 - (n - 1) * 8) / n
        for i, (nm, sub) in enumerate(items):
            f.box(CX + 8 + i * (w + 8), y + 22, w, 40, nm, sub, shape="app", tone="sys")
    group(254, "SoE・SCM の共通（在庫まわり。当てはめは案）",
          [("在庫の照会", "TR-01"), ("引当", "TR-02"), ("在庫の移動", "TR-03"), ("ロット", "TR-04")])
    group(330, "取引の共通", [("与信", "TR-13・候補"), ("採番", "TR-71"), ("承認の受付", "TR-72・候補")])
    jgw = f.box(712, 254, 132, 92, "仕訳\nゲートウェイ", ["会計へは 1 経路", "（構成の規則 1）"], shape="app", tone="sys")
    f.box(712, 354, 132, 44, "取込", "ファイル・SFTP", shape="app", tone="sys", icon="AWS Transfer Family")
    f.box(CX, 406, 340, 40, "同期 API の受け口", "P2P でつながない線の集約点", shape="api", tone="sys")
    f.box(CX + 356, 406, 844 - CX - 356, 40, "イベントの中継", "アプリ → アプリの通り道", shape="queue", tone="sys")
    for a in ab[:6]:
        f.link(a.bottom, (a.cx, 224))
    f.text(ab[0].cx + 8, 215, "同期 API", SUB, 400, T)
    f.link(jgw.top if abs(jgw.cx - ab[6].cx) < 1 else (ab[6].cx - 12, jgw.y), (ab[6].cx - 12, ab[6].b),
           label="仕訳を渡す", at=(ab[6].cx - 18, 215), anchor="end", dash=True)
    # 同期
    f.text(16, 493, "同期", NAME, 700)
    f.text(16, 510, "L3・L4 → L5", SUB, 400, M)
    f.text(16, 527, "時間・日次", SUB, 400, M)
    f.text(16, 544, "（分の遅れは別）", SUB, 400, M)
    sy = f.box(300, 480, 584, 58, "確定した取引とマスタの変更を送る",
               ["イベント（Outbox）と定時の同期。間隔は時間・日次", "伝票の連結 TR-70・操作の記録 TR-73 は分の遅れ（置き場所は §1.0）"])
    f.tag(468, sy.y, "間隔は未決 N27")
    f.link((360, 452), (360, sy.y), dash=True, label="サービス HUB の結果（引当・移動など）", at=(368, 466), anchor="start")
    f.link((868, 198), (868, sy.y), dash=True, label="アプリの確定した取引", at=(861, 466), anchor="end")
    # L5 データ HUB
    _band(f, 558, 138, "L5 データ基盤", "データ HUB\n（唯一の\n正式データ）", x2=884)
    _icon(f, "Amazon Aurora", 16, 646)
    _icon(f, "PostgreSQL", 42, 646)
    f.text(CX, 575, "マスタも取引も、時間または日次で同期した「正式なデータ」を 1 つだけ持つ", NAME, 700)
    wd = (876 - CX - 3 * 10) / 4
    for i, (n, s, t) in enumerate([("マスタ（MDM）", ["ゴールデン 23・", "共通コード 14"], "未決 N26"),
                                   ("トランザクション", ["全アプリの確定取引と", "サービス HUB の結果"], None),
                                   ("伝票の連結", ["元の取引 ↔ 先の取引", "（X8）"], None),
                                   ("履歴", ["追記のみ・基準日で引ける", "訂正・削除の記録"], None)]):
        f.box(CX + i * (wd + 10), 590, wd, 80, n, s, shape="db", tone="sys", tag=t)
    f.text(CX, 688, "置き場所（同じ Aurora の別スキーマか別の DB か）は未決（N27）。L5 のほかの区画は図 A-19", SUB, 400, M)
    f.link(sy.bottom, (sy.cx, 558), dash=True, label="時間・日次で同期", at=(sy.cx + 8, 553), anchor="start")
    f.link((136, 558), (136, 198), dash=True, label="マスタを配信（読むだけ）", at=(143, 514), anchor="start")

    # 右の列: 線の数の比べと、2 つの系
    RX, RW = 908, 174
    MX = RX + RW / 2
    f.text(MX, 16, "7 アプリをつなぐ線の数", NAME, 700, T, "middle")

    def nodes(cy, r):
        return [(MX + r * math.sin(2 * math.pi * i / 7), cy - r * math.cos(2 * math.pi * i / 7)) for i in range(7)]

    def dot(x, y, r=6):
        f.front.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{DG.SYSF}" stroke="{AC}" stroke-width="1.4"/>')

    p = nodes(68, 36)
    for i in range(7):
        for j in range(i + 1, 7):
            f.back.append(f'<line x1="{p[i][0]:.1f}" y1="{p[i][1]:.1f}" x2="{p[j][0]:.1f}" y2="{p[j][1]:.1f}" '
                          f'stroke="{WARN}" stroke-width="1"/>')
    for x, y in p:
        dot(x, y)
    f.text(MX, 128, "直接（P2P）: 21 本", NAME, 700, T, "middle")
    q = nodes(182, 36)
    for x, y in q:
        f.back.append(f'<line x1="{MX:.1f}" y1="182" x2="{x:.1f}" y2="{y:.1f}" stroke="{AC}" stroke-width="1.8"/>')
    for x, y in q:
        dot(x, y)
    dot(MX, 182, 11)
    f.text(MX, 242, "サービス HUB: 7 本", NAME, 700, T, "middle")
    f.box(RX, 290, RW, 92, "SoE（つながりの系）", ["利用者の操作に応える側", "速さ・止まらないこと", "（呼び方は解釈。未確認）"])
    f.box(RX, 540, RW, 80, "SoR（記録の系）", ["正式な記録を持つ側", "正しさ・1 つであること", "（呼び方は解釈。未確認）"])
    an = f.box(RX, 632, RW, 62, "分析・AI・BI", ["データ HUB を", "読む（L6）"])
    f.link((884, an.cy), an.left)

    # 持つ場所の 3 区分（中身は下の表）
    f.text(16, 726, "持つ場所の", NAME, 700)
    f.text(16, 744, "3 区分（中身は案）", SUB, 400, M)
    wk = (884 - CX - 24) / 3
    for i, (n, s) in enumerate([("サービス HUB だけ", "L5 のサービス HUB のデータ"), ("両方", "いまの値は L4、正式は L5 の hub"),
                                ("データ HUB だけ", "L5 の hub")]):
        f.box(CX + i * (wk + 12), 708, wk, 46, n, s)
    f.text(RX, 728, "各区分の中身は下の表", SUB, 400, M)
    layers(f, 772, {"L4", "L5"})
    f.legend(834, {"shape:external": "外のシステム", "shape:app": "アプリ・処理", "shape:api": "API", "shape:queue": "イベント",
                   "shape:db": "DB（データ）", "tag": "未決", "target": "枠に着く線 = 枠の中の全部が相手",
                   "solid": "すぐにやり取り（同期 API は図 A-21）", "dash": "イベント、または時間・日次で写す"})
    return f.svg()


# ── 図 A-16・A-17 サービス HUB の 2 案（同じ並び・同じ位置。違う所は太い枠）──
def _hub_plan(uid: str, b: bool, label: str) -> str:
    f = Fig(uid, 690, label)
    X0, GAP = 180, 8
    w = (1076 - X0 - 6 * GAP) / 7
    cx = lambda i: X0 + i * (w + GAP)
    span = lambda i, j: (cx(i), cx(j) + w - cx(i))          # 列 i から j まで（x, 幅）
    f.text(X0, 12, "業務アプリ（正本は各アプリ）", SUB, 700, M)
    apps = [("販売管理", ["ベータ版あり"], None), ("生産管理", ["PoC"], None), ("店舗管理", ["既存は未確認"], None),
            ("購買", ["対象か未決"], "未決 Q-31"), ("HCM", ["ほぼ完成"], None),
            ("勤怠・経費・明細", ["群は仮"], "未決 Q-39"), ("会計", ["どこに入るか"], "未決 Q-39")]
    ab = [f.box(cx(i), 22, w, 58, n, s, tag=t, shape="app", tone="sys") for i, (n, s, t) in enumerate(apps)]
    usr = f.box(0, 22, 150, 58, "利用者", "社員・店舗・倉庫", glyph="user")
    f.link(usr.right, ab[0].left)
    f.text(165, 44, "画面", SUB, 400, T, "middle")
    ext = f.box(0, 138, 150, 62, "外部", ["顧客のアドオン・", "他社のシステム"], shape="external", tone="ext")
    f.text(75, 218, "外部向けも同じ入口で" if b else "外部向けの入口は未整理", SUB, 400, T, "middle")
    f.box(0, 268, 150, 124, "同期 API の技術",
          ["HTTPS + JSON", "（REST）", "契約は OpenAPI", "利用者の JWT", "（Cognito）", "候補は図 A-21"], icon="Amazon Cognito")

    jx, jw = span(6, 6)
    jgw = f.box(jx, 250, jw, 74, "仕訳ゲートウェイ", ["通り道から受ける"] if b else ["確定イベントを", "仕訳にして渡す"],
                shape="app", tone="sys", main=b)
    f.link(jgw.top, ab[6].bottom, dash=True, label="仕訳（イベント）", at=(ab[6].cx - 7, 108), anchor="end")

    if b:
        ex, ew = span(0, 5)
        gw = f.box(ex, 132, ew, 76, "API の入口",
                   ["認証・認可・流量の制御・操作の記録・API の版",
                    "入口の候補: 自前の API ゲートウェイ（ECS）／ Amazon API Gateway（HTTP API）／ ALB だけ",
                    "後ろのサービスへは ECS Service Connect か内部 ALB（候補）"], shape="api", tone="sys", main=True,
                   icon=("Amazon API Gateway", "Amazon ECS", "Elastic Load Balancing"))
        sv = [f.box(cx(i), 250, w, 74, n, s, shape="app", tone="sys", main=True)
              for i, (n, s) in enumerate([("在庫サービス", ["照会・移動・ロット"]), ("引当サービス", ["TR-02"]),
                                          ("与信サービス", ["TR-13・候補"]), ("承認サービス", ["TR-72・候補"])])]
        mx, mw = span(4, 5)
        sv.append(f.box(mx, 250, mw, 74, "ハブサービス（MDM）", "マスタ・採番・連結", shape="app", tone="sys", main=True))
        bx, bw = span(0, 6)
        bus = f.box(bx, 342, bw, 50, "イベントの通り道（サービスの間・会計へ）",
                    "何を使うかは未決（Q-34）。サービスをまたぐ更新は補償の処理が要る", shape="queue", tone="sys", main=True)
        for i in range(6):
            f.link(ab[i].bottom, (ab[i].cx, gw.y))
        f.link(ext.right, (gw.x, ext.cy))
        for s in sv:
            f.link((s.cx, gw.b), s.top)
            f.link(s.bottom, (s.cx, bus.y), dash=True)
        f.link((jgw.cx, bus.y), jgw.bottom, dash=True)
    else:
        f.use("main")
        f.edge(172, 232, 912, 192)
        f.back.append(f'<rect x="172" y="232" width="911" height="192" rx="10" fill="{BG3}" stroke="{AC}" stroke-width="2.4"/>')
        title = "ハブサービス（マスタ管理ハブ）— デプロイは 1 つ・Python + ASGI on ECS Fargate（仮置き）"
        f.text(628, 414, title, NAME, 700, AC, "middle")
        right = 628 + tw(title, NAME) * .94 / 2 + 8
        _icon(f, "Python", right, 398, 22)
        _icon(f, "Amazon ECS", right + 26, 398, 22)
        tx, tw_ = span(0, 3)
        trn = f.box(tx, 250, tw_, 74, "共通トランザクション（モジュール）",
                    ["在庫の照会・引当・移動・ロット（TR-01〜04）", "与信（TR-13・候補）"])
        mx, mw = span(4, 5)
        mst = f.box(mx, 250, mw, 74, "マスタ", ["ゴールデン・共通コード", "発令で所属を更新"])
        for i, n, s in ((0, "採番", "TR-71"), (1, "伝票の連結", "TR-70"), (2, "操作の記録", "TR-73・候補"), (3, "承認", "TR-72・候補")):
            f.box(cx(i), 342, w, 50, n, s)
        f.box(mx, 342, mw, 50, "イベントの送り出し", "Outbox → ジョブ表")
        for i in range(4):
            f.link(ab[i].bottom, (ab[i].cx, trn.y))
        for i in (4, 5):
            f.link(ab[i].bottom, (ab[i].cx, mst.y))
        f.text(ab[4].cx + 7, 108, "発令", SUB, 400, T)
        f.link(ext.right, (164, ext.cy), (164, 306), (trn.x, 306), dash=True)
    f.text(ab[0].cx + 7, 108, "同期 API", SUB, 400, T)

    bx, bw = span(0, 6)
    db = f.box(bx, 444, bw, 84, "Aurora PostgreSQL" if b else "Aurora PostgreSQL（1 クラスタ）",
               ["サービスごとにスキーマ（または DB）を分ける。分けるかは未決", "サービスをまたいで 1 つのトランザクションにはできない"] if b else
               ["hub・sales・production・hcm・accounting のスキーマ（店舗・購買は未割当。インフラ構成 §4.1）",
                "ハブの中（在庫・引当・与信）は 1 トランザクションにできる。受注（sales）と引当は別のトランザクション"],
               shape="db", tone="sys", main=True, icon=("Amazon Aurora", "PostgreSQL"))
    if b:
        f.link((db.cx, 392), (db.cx, db.y), dash=True)
    else:
        f.link((db.cx, 424), (db.cx, db.y))
    run = ("動かすもの: 入口 1 つ + 共通サービス 5〜6 つ + イベントの通り道 + 各アプリ" if b
           else "動かすもの: ハブサービス 1 つ + 各アプリ（イベントは PostgreSQL のジョブ表で始められる）")
    f.text(X0, 550, run, NAME, 700)
    if not b:
        _icon(f, "PostgreSQL", X0 + tw(run, NAME) * .94 + 8, 534)
    f.text(X0, 570, "名前・API・サービスの切り方は案。仕訳はイベントで受けて会計へ渡す（システム構成の規則 1）", SUB, 400, M)
    layers(f, 584, {"GW", "L3", "L4", "L5"} if b else {"L3", "L4", "L5"})
    f.legend(646, {"shape:external": "外のシステム", "shape:app": "アプリ・処理", "shape:api": "API（入口）", "shape:queue": "イベント",
                   "shape:db": "DB", "main": "案 A と案 B で違う所", "tag": "未決", "solid": "呼び出し（同期 API など）",
                   "dash": "イベント" if b else "イベント・未整理の経路"})
    return f.svg()


def hub_plan_a() -> str:
    return _hub_plan("A16", False,
                     "案 A 今のハブを広げる。利用者は画面から業務アプリ（販売・生産・店舗・購買・HCM・勤怠・経費・明細・会計）を使う。"
                     "販売・生産・店舗・購買は同期 API でハブサービスの共通トランザクションのモジュール（在庫の照会・引当・移動・ロット、与信は候補）を呼び、"
                     "HCM と勤怠・経費・明細はマスタを呼び（発令）、仕訳ゲートウェイはイベントで会計へ仕訳を渡す。ハブには採番・伝票の連結・操作の記録（候補）・承認（候補）・"
                     "イベントの送り出しもある。デプロイは 1 つで、Aurora の 1 クラスタにハブとアプリのスキーマが同居し、ハブの中は 1 トランザクションにできる。"
                     "外部向けの入口は未整理。太い枠は案 B と違う所。")


def hub_plan_b() -> str:
    return _hub_plan("A17", True,
                     "案 B 共通ごとにサービスに分け、入口を置く。業務アプリ（会計はイベントで受けるだけ）と外部は、同期 API で API の入口"
                     "（認証・認可・流量の制御・操作の記録・API の版）を呼ぶ。入口の後ろに在庫・引当・与信（候補）・承認（候補）の各サービスとハブサービス（MDM）が並び、"
                     "サービスの間はイベントの通り道でつながる。仕訳ゲートウェイは通り道から受けて会計へ渡す。Aurora はサービスごとにスキーマ（または DB）を分け、"
                     "サービスをまたいで 1 つのトランザクションにはできない。太い枠は案 A と違う所。")


# ── 図 A-21 同期 API の技術（候補）──
def sync_api() -> str:
    f = Fig("A21", 636, "同期 API の技術の候補を、呼ぶ側・呼び方・認証・入口・業務アプリ・アプリからハブ・データベースの 7 段に並べた図。"
                        "太い枠が推しか仮置きの経路で、画面、HTTPS と JSON（REST。推し）、利用者の JWT（推し）、自前の API ゲートウェイ（仮置き）、"
                        "Python と ASGI（仮置き。生産管理は Java の仮置き）、案 A のハブを直接呼ぶ形（推し）、Aurora PostgreSQL（推し）。破線の枠は候補。"
                        "どの技術でも決める API の約束は 6 点。")
    steps = ["呼ぶ側", "呼び方", "認証", "入口", "業務アプリ", "アプリ → ハブ", "データベース"]
    P, BW = 155, 143
    X = lambda i: 3 + i * P
    for i, s in enumerate(steps):
        f.chevron(i * P, i * P + 153, 0, 36, s, alt=i % 2 == 1)
    top = [("画面（利用者）", ["推し", "TypeScript", "（枠組みは未決）", "ブラウザから"]),
           ("HTTPS\n+ JSON", ["推し（REST）", "契約は OpenAPI", "（GitHub に置く）", "システム構成の", "言語に依存", "しない契約"]),
           ("利用者の JWT", ["推し", "Cognito が発行", "入口で検証し", "テナントを確定", "（システム構成の", "横断 A）"]),
           ("自前の API\nゲートウェイ", ["仮置き", "ECS Fargate・", "Python", "（インフラ構成）", "CloudFront →", "ALB の後ろ"]),
           ("Python\n+ ASGI", ["仮置き", "（インフラ構成", "§4）", "販売・新規", "（FastAPI など）"]),
           ("案 A: ハブを\n直接呼ぶ", ["推し", "入口を通らない", "（図 A-16）", "ハブの中は", "モジュール呼び出し"]),
           ("Aurora\nPostgreSQL", ["推し", "ハブの中は 1", "トランザクション", "RLS でテナントを", "分ける"])]
    ti = {0: "TypeScript", 1: "GitHub", 2: "Amazon Cognito",
          3: ("Amazon CloudFront", "Elastic Load Balancing", "Amazon ECS", "Python"), 4: ("Python", "FastAPI"),
          6: ("Amazon Aurora", "PostgreSQL")}
    tb = [f.box(X(i), 46, BW, 146, n, s, main=True, icon=ti.get(i, ())) for i, (n, s) in enumerate(top)]
    for i in range(6):
        f.link((tb[i].r, 70), (tb[i + 1].x, 70))
    mid = {0: ("外部", ["顧客のアドオン・他社", "外部向けの入口は", "分ける（§1.4）"]),
           1: ("gRPC", ["内部だけの候補", "型は厳密", "ブラウザからは", "使いにくい"]),
           2: ("OAuth 2.0", ["サービス間の候補", "client", "credentials", "Cognito で発行"]),
           3: ("Amazon\nAPI Gateway", ["HTTP API", "インフラ構成 §9", "で一度不採用。", "見直す条件:", "従量課金・", "公開 API"]),
           4: ("Java", ["生産管理の仮置き", "（Q-38）", "Spring Boot など"]),
           5: ("案 B: 入口を\n通して呼ぶ", ["共通サービスの前の", "入口（図 A-17）", "監査を 1 か所に", "入れられる"]),
           6: ("RDS Proxy", ["接続をまとめる", "（候補）", "RLS との相性は", "未確認", "（インフラ構成）"])}
    for i, (n, s) in mid.items():
        mi = {2: "Amazon Cognito", 3: "Amazon API Gateway", 4: "Java", 6: "Amazon RDS"}
        f.box(X(i), 200, BW, 142, n, s, future=i != 4, main=i == 4, tag="未決 Q-38" if i == 4 else None, icon=mi.get(i, ()))
    low = {0: ("定時の処理", ["利用者のいない呼び出し", "サービス間の認証が要る"]),
           1: ("GraphQL", ["画面の集約の候補", "権限・キャッシュが", "複雑になる"]),
           2: ("IAM 署名", ["サービス間の候補", "SigV4", "API Gateway を", "使う場合の候補"]),
           3: ("ALB だけ", ["認証（OIDC）は", "ALB で", "監査・課金計測は", "各サービスで"]),
           5: ("ネットワーク\nの経路", ["ECS Service", "Connect か", "内部 ALB（候補）"])}
    for i, (n, s) in low.items():
        li = {2: ("AWS IAM", "Amazon API Gateway"), 3: ("Elastic Load Balancing", "OpenID Connect"),
              5: ("Amazon ECS", "Elastic Load Balancing")}
        f.box(X(i), 350, BW, 100, n, s, future=True, icon=li.get(i, ()))
    f.band(0, 462, W, 76, BG4)
    f.text(10, 482, "どの技術を採っても決めておく API の約束 6 点（中身は下の表）", NAME, 700)
    wr = (W - 20 - 5 * 8) / 6
    for i, s in enumerate(["版", "冪等キー", "時間切れと再試行", "基準日", "相関 ID", "エラーの形"]):
        f.box(10 + i * (wr + 8), 494, wr, 34, s)
    f.text(0, 556, "AWS の各機能の仕様と費用は公式で確かめていない（未確認）。アプリ → ハブは、画面からの呼び出しを受けた業務アプリが共通を呼ぶ段",
           SUB, 400, M)
    layers(f, 572, {"L1", "GW", "L3", "L4", "L5"})
    f.legend(624, {"main": "推し・仮置き（太い枠の上の段は、案 A で始める場合の経路）", "future": "候補（どれを採るかは未決）",
                   "tag": "未決", "solid": "推し・仮置きの経路"})
    return f.svg()


# ── 図 A-07 データ管理の将来像 ──
def data_flow_future() -> str:
    f = Fig("A07", 560, "データ管理の将来像。定義の原本は GitHub（用語集・データの約束ごと・スキーマの定義。PR で承認）。GitHub Actions が検査して、"
                        "AWS Glue Data Catalog（意味の台帳）へ書き込み、Aurora へスキーマを適用する。カタログは Aurora と分析基盤を自動検出し、"
                        "参照リンクは GitHub の文書を指す。使う側は人（スチュワード・分析者）、Claude Code と Skill、AWS Context（東京は未提供）。"
                        "名寄せの AWS Entity Resolution と製品の画面（顧客向け）は候補か別の仕組み。")
    # GitHub
    f.band(0, 26, 226, 268, BG4)
    f.edge(0, 26, 226, 268)
    f.text(10, 46, "GitHub — 定義の原本", NAME, 700)
    _icon(f, "GitHub", 196, 30, 22)
    src = [f.box(8, 56 + i * 62, 210, 54, n, s) for i, (n, s) in enumerate([
        ("用語集", ["Markdown", "（純売上・ゴールデンマスタ…）"]), ("データの約束ごと", ["YAML（データモデルの", "区分・決める人・正本）"]),
        ("スキーマの定義", ["マイグレーション"])])]
    f.box(8, 242, 210, 46, "PR で承認", "CODEOWNERS = スチュワード")
    act = f.box(248, 110, 142, 66, "GitHub\nActions", "検査して反映する", icon="GitHub Actions")
    f.link(src[1].right, (act.x, src[1].cy))
    f.link(src[0].right, (240, src[0].cy), (240, src[1].cy), head=False, join=True)
    f.link(src[2].right, (240, src[2].cy), (240, src[1].cy), head=False, join=True)
    # Glue
    gx, gw_ = 446, 366
    f.edge(gx, 26, gw_, 268)
    f.back.append(f'<rect x="{gx}" y="26" width="{gw_}" height="268" rx="8" fill="{DG.SYSF}" stroke="{AC}" stroke-width="2.4"/>')
    f.use("main")
    _icon(f, "AWS Glue", gx + 8, 32, 22)
    f.text(gx + 36, 48, "AWS Glue Data Catalog — 意味の台帳", NAME, 700)
    f.text(gx + 10, 68, "業務文脈・検索は一般提供（32 リージョン。東京は未確認）", SUB, 400, M)
    for i, (n, s) in enumerate([("資産（自動検出）", ["Aurora の列・制約は", "プレビュー"]), ("用語集", ["業務の言葉と定義"]),
                                ("フォーム", ["区分・決める人・正本"]), ("参照リンク", ["Git の 04-data.md", "見本の SQL"]),
                                ("リネージ", ["どこから作られたか"]), ("システムテーブル", ["SQL で登録漏れを点検"])]):
        f.box(gx + 8 + (i % 2) * 179, 78 + (i // 2) * 71, 171, 64, n, s, icon="Amazon Aurora" if i == 0 else ())
    f.link(act.right, (gx, act.cy), label="書き込む", at=((act.r + gx) / 2, act.cy - 7))
    f.link((gx + 90, 26), (gx + 90, 12), (114, 12), (114, 26), dash=True,
           label="参照リンクは GitHub の文書を指す", at=(340, 8))
    # 使う側
    ux, uw = 842, 240
    f.text(ux, 36, "使う側", NAME, 700)
    u1 = f.box(ux, 46, uw, 56, "人（スチュワード・分析者）", "コンソール・Athena の SQL", icon="Amazon Athena")
    u2 = f.box(ux, 116, uw, 90, "Claude Code + Skill", ["SearchAssets → GetAsset", "→ 照会", "re:Invent のデモの形", "（東京は未確認）"],
               icon="Claude")
    u3 = f.box(ux, 228, uw, 60, "AWS Context（MCP）", "コンテキストグラフ・出典つきの答え", future=True, tag="東京は未提供", icon="AWS")
    f.link((gx + gw_, u1.cy), u1.left)
    f.link((gx + gw_, u2.cy), u2.left)
    f.link((gx + gw_, u3.cy), u3.left, dash=True)
    # データ
    f.band(0, 320, W, 128, BG4)
    f.text(10, 340, "データ — 値の正本（AWS・東京を想定）", NAME, 700)
    _icon(f, "AWS", 10 + tw("データ — 値の正本（AWS・東京を想定）", NAME) * .97 + 8, 324)
    er = f.box(8, 352, 216, 88, "Entity Resolution", ["　名寄せの候補を出す", "　承認してからハブへ", "　（東京は未確認）"], future=True)
    old_icon(f, "entityresolution", "AWS Entity Resolution", 14, 385)
    au = f.box(254, 352, 262, 88, "Aurora PostgreSQL", ["hub / sales / production", "/ hcm / ext", "データモデルの仕分けどおり"],
               shape="db", tone="sys", icon=("Amazon Aurora", "PostgreSQL"))
    s3 = f.box(546, 352, 260, 88, "S3・Iceberg・Redshift", ["分析基盤（Q-32）", "Lake Formation で権限", "Data Quality で検査"],
               shape="storage", tone="sys", tag="未決 Q-32", icon=("Amazon S3", "Amazon Redshift"))
    f.box(836, 352, 240, 88, "製品の画面（顧客向け）", ["テナントごとの用語・指標", "カタログとは別（Q-06・N8）"], future=True)
    f.link((332, act.b), (332, au.y), label="スキーマを適用", at=(340, 312), anchor="start")
    f.link((448, au.y), (448, 294), label="自動検出", at=(456, 312), anchor="start")
    f.link((630, s3.y), (630, 294), label="自動検出", at=(638, 312), anchor="start")
    f.link(er.right, au.left, dash=True)
    f.text(0, 468, "どれも決定ではない。データ管理の段階 1（GitHub と Claude Code）は AWS の環境（D-12）を待たずに始められる", NAME, 700)
    layers(f, 480, {"L5", "L6"})
    f.legend(542, {"shape:db": "DB", "shape:storage": "ファイル", "main": "意味の台帳", "future": "候補・未提供・別の仕組み",
                   "tag": "未決・未提供の印", "solid": "渡す・読み書き", "dash": "参照・候補の経路"})
    return f.svg()


# ── 図 A-08 データモデルの 1 行がカタログでどう見えるか ──
def catalog_asset_v2() -> str:
    f = Fig("A08", 600, "データモデルの 1 行がカタログでどう見えるか。品目 I3 を例に、データモデルの区分・決める人・正本・使うアプリ・履歴・範囲を、"
                        "Glue Data Catalog の資産 hub.item_version（名前は仮）のフォーム「MDM 台帳」の項目に写す。用語は用語集に、判定の理由と照会の規則は参照リンクにする。"
                        "列・型・キー・制約・行レベルセキュリティの設定は自動で入る（プレビュー）。リネージはハブの API、hub.item_version、分析基盤の品目の順。")
    LW, RX = 286, 374
    f.text(0, 16, "データモデル §3.3 の 1 行（I3 品目）", NAME, 700)
    f.edge(RX - 14, 0, W - RX + 13, 562)
    f.back.append(f'<rect x="{RX - 14}" y="0" width="{W - RX + 13}" height="562" rx="10" fill="{BG4}" stroke="{AC}" stroke-width="1.8"/>')
    _icon(f, "AWS Glue", RX, 8, 22)
    f.text(RX + 28, 24, "hub.item_version（テーブル名は仮）", NAME, 700)
    f.text(RX, 45, "資産の種類 amazon.rds::Table（Aurora から自動検出。プレビュー）", SUB, 400, M)
    f.text(RX, 63, "説明: 全社品目の属性。有効期間つきの版。販売価格・部品表はここに無い（各アプリ）", SUB, 400, T)

    def left(y, h, key, val):
        """左はデータモデルの 1 項目。上に項目の名前、下に値。"""
        box = Box(0, y, LW, h, val)
        f.boxes.append(box)
        f.edge(box.x, box.y, box.w, box.h)
        f.front.append(f'<rect x="{box.x:g}" y="{box.y:g}" width="{box.w:g}" height="{box.h:g}" rx="4" fill="{BG2}" stroke="{M}" stroke-width="1.2"/>')
        f.text(10, y + h / 2 - 4, key, SUB, 400, M)
        f.text(10, y + h / 2 + 14, val, NAME, 700)
        return box

    f.text(RX, 88, "フォーム「MDM 台帳」（スチュワードが入れる）", NAME, 700, AC)
    for i, (k, v, rk, rv) in enumerate([("区分", "ゴールデン", "区分", "ゴールデンマスタ"),
                                        ("決める（業務）", "マスタ管理が採番", "スチュワード", "マスタ管理"),
                                        ("正本", "ハブ", "正本", "ハブ（hub スキーマ）"),
                                        ("使うアプリ", "全アプリ", "使うアプリ", "全アプリ"),
                                        ("履歴", "有効期間", "履歴", "有効期間"), ("範囲", "テナント", "範囲", "テナント")]):
        y = 96 + i * 44
        a = left(y, 40, k, v)
        b = Box(RX, y + 4, 316, 32, rk)                     # 右はフォームの 1 項目（左に名前、右に値）
        f.boxes.append(b)
        f.edge(b.x, b.y, b.w, b.h)
        f.front.append(f'<rect x="{b.x:g}" y="{b.y:g}" width="{b.w:g}" height="{b.h:g}" rx="4" fill="{BG2}" stroke="{M}" stroke-width="1.2"/>')
        f.text(b.x + 10, b.y + 21, rk, SUB, 400, M)
        f.text(b.x + 110, b.y + 21, rv, NAME, 700)
        f.link(a.right, b.left)
    f.text(730, 116, "自動で入るもの（プレビュー）", SUB, 700, M)
    for i, s in enumerate(["列・型・主キー・外部キー", "制約・インデックス", "行レベルセキュリティの設定"]):
        f.text(730, 138 + i * 20, s, SUB, 400, T)

    f.text(RX, 376, "用語集", NAME, 700, AC)
    a = left(364, 40, "用語（データモデル §7）", "ゴールデンマスタ・全社 ID")
    x, chips = RX + 66, []
    for s, cw in (("ゴールデンマスタ", 140), ("全社 ID", 80), ("品目", 60), ("有効期間", 84)):
        chips.append(f.box(x, 368, cw, 32, s))
        x += cw + 10
    f.link(a.right, chips[0].left)

    f.text(RX, 424, "参照リンク（AI エージェントが読む）", NAME, 700, AC)
    a1 = left(432, 46, "判定の理由（§3.2・§4）", "本文")
    a2 = left(486, 40, "照会の規則（§2.2）", "基準日を付ける")
    r1 = f.box(RX, 432, 696, 46, "GitHub の docs/erp/architecture/04-data.md", "§3.2 判定の理由・§4.1 属性の割り振り", icon="GitHub")
    r2 = f.box(RX, 486, 696, 40, "基準日を付けて版を引く見本の SQL")
    f.link(a1.right, r1.left)
    f.link(a2.right, r2.left)

    f.text(RX, 549, "リネージ", NAME, 700, AC)
    l1 = f.box(RX + 80, 531, 150, 26, "ハブの API")
    l2 = f.box(RX + 260, 531, 180, 26, "hub.item_version")
    l3 = f.box(RX + 470, 531, 140, 26, "分析基盤の品目")
    f.tag(l3.r + 84, l3.cy, "未決 Q-32")
    f.link(l1.right, l2.left)
    f.link(l2.right, l3.left)
    f.legend(584, {"tag": "取り込みの方式が未決", "solid": "データモデルの項目が入る所・データの流れ"})
    return f.svg()


# ── 図 A-09 データ管理の段階 ──
def future_stages_v2() -> str:
    f = Fig("A09", 424, "データ管理の段階。段階 1（事前整理中）は GitHub に用語集と約束ごとの YAML を置き、Actions で検査し、Claude Code の Skill で読む。"
                        "AWS は使わない。段階 2（検証環境）は Actions から Glue へ書き込み、自動検出と業務文脈、システムテーブルでの点検を使い、"
                        "Skill で Glue の検索 API を呼ぶ。段階 3（本番・製品機能）は条件つきで、申請の受付、名寄せ、AWS Context、補助のエージェント、顧客向けの用語・指標を足す。")
    X0 = 124
    CW = (W - X0) / 3
    for i, (n, s) in enumerate([("データ管理の段階 1", "事前整理中（〜1 月）"), ("データ管理の段階 2", "検証環境（AWS の環境ができてから。D-12）"),
                                ("データ管理の段階 3", "本番・製品機能")]):
        f.chevron(X0 + i * CW, X0 + (i + 1) * CW - 2, 0, 44, n, s, alt=i % 2 == 1)
    f.text(10, 27, "足す物", NAME, 700, M)
    cells = {
        (0, 0): ["用語集・約束ごとの YAML", "PR + CODEOWNERS で承認／Actions で検査"],
        (0, 1): ["Actions から Glue へ書き込み"],
        (0, 2): ["申請の受付を Issues か画面か"],
        (1, 1): ["Glue 自動検出・業務文脈", "システムテーブルで点検"],
        (1, 2): ["Entity Resolution で名寄せ", "AWS Context（東京提供後）"],
        (2, 0): ["Claude Code の Skill で YAML を読む"],
        (2, 1): ["Skill で Glue の検索 API"],
        (2, 2): ["スチュワード補助のエージェント", "顧客向けの用語・指標（Q-06）"],
    }
    for li, (name, icon) in enumerate((("GitHub", "GitHub"), ("AWS", "AWS"), ("Claude", "Claude"))):
        y = 56 + li * 104
        f.lane(y, 100, name, head=X0 - 8, glyph="", alt=li % 2 == 1)
        _icon(f, icon, 76, y + 39, 22)
        for si in range(3):
            x = X0 + si * CW + 5
            items = cells.get((li, si), [])
            for k, t in enumerate(items):
                n, *sub = t.split("／")
                ic = [p for key, p in (("Actions", "GitHub Actions"), ("Glue", "AWS Glue"), ("AWS Context", "AWS"),
                                       ("Claude Code", "Claude")) if key in t]
                b = f.box(x, y + 7 + k * 46, CW - 12, 50 if len(ic) > 1 else 40, n, sub, future=si == 2, icon=ic)
                if "Entity Resolution" in t:
                    old_icon(f, "entityresolution", "AWS Entity Resolution", b.x + 6, b.cy - 11)
    f.text(X0 + CW / 2, 56 + 104 + 55, "使わない", SUB, 400, M, "middle")
    f.text(0, 388, "段階 1 は GitHub と Claude Code だけで始められる。AWS の製品は段階 2 から", NAME, 700)
    f.legend(410, {"future": "条件つき（東京での提供・費用の試算・Q-06 などが先）。段階の時期はすべて案で、合意していない"})
    return f.svg()
