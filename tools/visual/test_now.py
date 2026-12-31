#!/usr/bin/env python3
"""いまの汎用版の形（図 A-36）・将来の形（図 A-38）・知識を AWS Glue へ渡す仕組み（図 A-37）を確かめる。

頁が表すのは「どういう形か」だけで、実績の数と進み具合の印は書かない（後から直す手間になる）。入ったら State が止める。

使い方: python3 tools/visual/test_now.py
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ERP = ROOT / "docs/erp"
WIDE = 1084          # 頁の本文の幅
sys.path.insert(0, str(Path(__file__).resolve().parent))


def block(page: str, did: str) -> str:
    """頁の図の印の間にある図。"""
    s = (ERP / f"{page}.md").read_text(encoding="utf-8")
    m = re.search(rf"<!-- diagram:{did} -->\n\n(.*?)\n\n<!-- /diagram:{did} -->", s, re.S)
    return m[1] if m else ""


def words(svg: str) -> list:
    return re.findall(r"<text [^>]*>([^<]*)</text>", svg)


def prose(page: str) -> list:
    """頁の文と表。図と、最後の「この文書の管理」（日付と版を書く所）は見ない。"""
    s = (ERP / f"{page}.md").read_text(encoding="utf-8").split("\n## この文書の管理")[0]
    return re.sub(r"<!-- diagram:(\S+) -->.*?<!-- /diagram:\1 -->", "", s, flags=re.S).splitlines()


def at(svg: str, name: str, low: float = 0) -> tuple:
    """字の場所。low より下にある物だけを見る。"""
    return next((float(x), float(y)) for x, y, t in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]*)</text>', svg) if t == name and float(y) > low)


class Figures(unittest.TestCase):
    AI, IMPL, READ = "architecture/06-ai-driven-future", "system-implementation-design", "architecture/09-blueprint-reading"

    @classmethod
    def setUpClass(cls):
        from erp_figs_now import future_loops, glue_future, now_loops
        from erp_parts import switch
        cls.now, cls.next, cls.glue = now_loops(), future_loops(), glue_future()
        cls.both = switch(("いまの形", cls.now), ("将来の形", cls.next))

    def test_頁の図が作図の元と同じ(self):
        """図の元は 1 つ。片方の頁だけ古くなるのを止める。"""
        for page, did, svg in ((self.AI, "a-36", self.both), (self.IMPL, "a-36", self.now), (self.AI, "a-37", self.glue)):
            with self.subTest(page=page, did=did):
                self.assertTrue(block(page, did) == svg, "図が無いか、作図の元とずれている（gen-erp-diagrams.py を回す）")

    def test_図の置き場所(self):
        """切り替えの図は 2 章に 1 つだけ。専用の部品の流れとラインの素案は、読み方の頁に置く。"""
        s = (ERP / f"{self.AI}.md").read_text(encoding="utf-8")
        self.assertEqual(s.count("<!-- diagram:a-36 -->"), 1)
        self.assertLess(s.index("\n## 2. "), s.index("<!-- diagram:a-36 -->"))
        self.assertLess(s.index("<!-- diagram:a-36 -->"), s.index("\n## 3. "))
        for did in ("a-10", "a-24"):
            self.assertNotIn(f"<!-- diagram:{did} -->", s)
            self.assertTrue(block(self.READ, did).startswith("<svg"), did)

    def test_将来の形は同じ配置と同じ輪(self):
        """知識の置き場所のほかは、箱の場所も輪も動かさない。"""
        track = lambda s: sorted(re.findall(r'<path d="([^"]+)" fill="none" stroke="[^"]+" stroke-width="(?:24|16|11)" stroke-linejoin="round"', s))
        self.assertEqual(len(track(self.now)), 4)
        self.assertEqual(track(self.now), track(self.next))
        name = lambda s: {(x, y, t) for x, y, t in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*font-weight="700"[^>]*>([^<]*)</text>', s) if 100 < float(y) < 640}
        self.assertEqual(name(self.now) - name(self.next), set())
        self.assertGreater(len(name(self.now)), 20)

    def test_1画面に収まり箱の名前が9px以上(self):
        for svg, high in ((self.now, 508), (self.next, 508), (self.glue, 535)):      # 1366×768 で、上の帯と枠（切り替えはボタンの段も）を引いた高さ
            w, h = map(float, re.search(r'viewBox="0 \S+ (\S+) (\S+)"', svg).groups())
            self.assertLessEqual(h * WIDE / w, high)
            size = min(float(x) for x in re.findall(r'font-size="([\d.]+)" font-weight="700" fill="var\(--text\)"', svg) if float(x) >= 15)
            self.assertGreaterEqual(size * WIDE / w, 9)
            self.assertRegex(svg.split(">")[0], r' class="fit"')
            name = re.search(r'data-name="([\d.]+)"', svg)[1]             # 撮影の検査が、この大きさの太字を探して測る
            self.assertIn(f'font-size="{name}" font-weight="700"', svg)

    def test_3つの輪が見える(self):
        for svg in (self.now, self.next):
            t = words(svg)
            for head in ("内の輪", "中の輪", "外の輪"):
                self.assertTrue(any(x.startswith(head) for x in t), head)

    def test_将来の形は案で変わる所が分かる(self):
        t = words(self.next)
        for w in ("将来の形（案）", "いまの形から変わる所", "Glue Data Catalog", "Amazon S3", "Amazon Aurora", "担当が、言葉の意味で探す"):
            self.assertIn(w, t)
        self.assertTrue(any("版と承認は GitHub に残す" in x for x in t))      # 原本の置き場所は未決なので、ここまでしか言わない
        self.assertEqual([x for x in t if "原本" in x and x != "原本から文書を書き出す"], [])
        self.assertNotIn("いまの形から変わる所", words(self.now))

    def test_検査は人の承認より前にある(self):
        """人が承認した後で、顧客名の残りが見つかる流れにしない。2 枚とも同じ順にする。"""
        x = [at(self.next, n, 780)[0] for n in ("記録・気づき・教訓を残す", "自動の検査", "人が PR で承認", "変換して登録")]
        self.assertEqual(x, sorted(x, reverse=True))                      # 右から左へ読む
        self.assertEqual([n for n in "1234" if n not in words(self.next)], [])
        self.assertTrue(any("右の 1 から左の 4 へ" in t for t in words(self.next)))
        self.assertLess(at(self.glue, "自動の検査")[1], at(self.glue, "人が PR で承認")[1])


class State(unittest.TestCase):
    """実績の数と、進み具合の印を書かない。書くと、進むたびに直す手間が出る。今の状態は、汎用版のリポジトリの文書が持つ。"""
    # 字の全部がこれなら、進み具合の印
    MARK = re.compile(r"(一部)?(使っている|動いている|稼働中|運用中|実装済み|対応済み|済み|完了|未完了|未対応|未着手|着手(済み|中)|作業中|進行中)|一部|これから|まだ|[◎○△×●◯]")
    # 未確認・未決・仮・案は、決まっていないことの印で、今の状態ではない。止めない（Open が、残っていることを確かめる）
    # 今の様子の言い方。「いまは…」と「まだ…ていない」は、中身によらず今の様子になる
    WORD = re.compile(r"[✅🔶❌🟢🟡🔴⬜]|(いま|今)は|現在[^。|、]{0,10}\d|まだ(?!決[まめ])[^。|、]{0,16}(ていない|ない|無い)|作っていない|動かしていない|未着手|未実装|実測|(標準|手順)が(無い|ない)$|一部(が|だけ)動い|で動いている|動き始めた|"
                      r"仕組み(あり|がある)$|標準あり \d|現状の|いまの位置|いまどこまで|いま（?20\d\d|20\d\d-\d\d-\d\d ?の?(時点|様子|値|実測)|\d+ ?[%％] ?(完了|済|でき)|"
                      r"^PoC(あり)?$|PoC ?レベル|ベータ版|ほぼ完成|未整備|いま有る物|"
                      r"(整理|開発|準備|対応|検討|調整|構築|検証|整備)中(?=$|[（）。、・])|中?（〜 ?\d+ ?月）|\d+ ?月の対象(?!外)|決定 ?\d+/\d+|^(\d{2,} ?種|\d{3,} ?[行本件])$")
    # 実績の数。案件・版・人の仕事・記録の名前の近くに「数＋単位」があるか、「数＋単位」の後が済んだ言い方。1 件・1 回と、N 回目・N 回までは決まりの言い方なので除く
    # 「1 日 2 回」「2 回回す」は、頻度と手順の決まりなので除く
    _N = r"(?<![\d.])(?<!日 )(?<!日に )(?<!週に )(?<!月に )(?:0|[2-9]|[1-9]\d+|\d+ ?万) ?(?:回|件|本|個|周|週間?)(?!目|まで|以内|以上|以下|ごと|ずつ| ?(?:回す|試す|直す|走る|走らせる|見る|行う|繰り返す))"
    _WHO = r"お試し|試しの|案件|汎用版|これまで|オーナー|起動|成功|失敗|不合格|実績|確定|同期|記録|自動|マージ|main|PR|Issue|決定|気づき|知見集?|方法|教訓|台帳|一覧|マスタ|トランザクション|検査|試験|テスト|Skill|担当|hooks"
    COUNT = re.compile(rf"(?:{_WHO})[^。|、・]{{0,14}}?{_N}|{_N}(?:のうち|[^。|、・]{{0,8}}(?:した|届いた|届い|動いた|動い|入った|回った|できた|終えた|済んだ|終わった))|\d+ ?つの[^。|、]{{0,10}}(?:入った|動いた|できた|届いた)|"
                       r"お試し[^。|、]{0,14}\d+ ?[回件周週本]|(?<![\d.])[1-9]\d* ?回(届い|動い|起動した|回った)|全 ?\d+ ?件|(?:ゴールデン|共通コード)(?:マスタ)? ?\d|約 ?\d+ ?万|^(Skill|担当|hooks) \d+$|"
                       r"harness[^。|]{0,4}\d+\.\d+\.\d+|(?<![A-Za-z] )(?<![\d.v])\d+\.\d+\.\d+(?![\d.])")

    @classmethod
    def bad(cls, t: str) -> bool:
        """1 つの字（図の字か、表の 1 つの欄か、1 行の文）が、今の状態を書いているか。"""
        t = t.replace("**", "").strip()
        return bool(cls.MARK.fullmatch(t) or cls.WORD.search(t) or cls.COUNT.search(t))

    # 図ごとに許す言葉と、その理由。外すのは言葉だけで、同じ図でもほかの言葉は止める
    ALLOW = {"a-02": (r"ほぼ完成|ベータ版|PoC ?レベル|PoC|未着手|未実装", "計画の根拠として、アプリごとの出来上がりを表す図。事前整理の計画だけに置く"),
             "y-07": (r"未着手", "DX 推進指標のレベル 0 の正式な名前"), "y-04": (r"^[◎○△×]$", "他社の製品との比べの記号"),
             "y-02": (r"現状の数字は Q-15 で要確認", "未確認の断り"),
             "b-09": (r"まだ(売れ|完成し|作り終え)ていない", "棚卸資産の説明で、製品の業務の状態")}

    @classmethod
    def left(cls, did: str, svg: str) -> list:
        """図の字と代わりの文のうち、今の状態を書いている物。許した言葉は、除いてから見る。"""
        ok = cls.ALLOW.get(did, ("(?!)",))[0]
        return [t for t in words(svg) + re.findall(r'aria-label="([^"]*)"', svg) if cls.bad(re.sub(ok, "", t.strip()))]

    def test_図(self):
        """頁にある図の全部。新しい図も、足した時から見る。"""
        seen = set()
        for p in sorted(ERP.rglob("*.md")):
            for did, svg in re.findall(r"<!-- diagram:(\S+) -->\n(.*?)<!-- /diagram:\1 -->", p.read_text(encoding="utf-8"), re.S):
                if did in seen:
                    continue
                seen.add(did)
                with self.subTest(did, page=p.name):
                    self.assertEqual(self.left(did, svg), [])
                    self.assertNotEqual(self.left(did, svg + "<text >連携は未実装。お試し案件へ 10 回</text>") if did != "a-02" else ["計画の図"], [])
        self.assertGreater(len(seen), 50)

    def test_DXレベルの図に自社の位置と判断の日付を書かない(self):
        from erp_figs_arch_a import dx_level_map_v2
        self.assertEqual([t for t in words(dx_level_map_v2()) if re.search("オーナー|自社|現在|いま|\\d+/\\d+", t)], [])

    def test_一覧の件数を図に書かない(self):
        """一覧は増減する。件数は、一覧の頁の表だけが持つ。「1 件にする」「1 件に付く」は決まりなので残す。"""
        from erp_figs_arch_b import data_matrix_v2, latency_map, manage_place
        from erp_figs_arch_c import two_hubs
        for f in (data_matrix_v2, manage_place, latency_map, two_hubs):
            svg = f()
            with self.subTest(f.__name__):
                self.assertEqual([t for t in words(svg) + re.findall(r'aria-label="([^"]*)"', svg) if re.search(r"\d ?件(?!に(する|付く))|(ゴールデン|ゴールデンマスタ|共通コード|共通トランザクション|個別アプリ) ?\d", t)], [])

    def test_文と表(self):
        for page in (Figures.AI, Figures.READ, Figures.IMPL):
            with self.subTest(page):
                self.assertEqual([c.strip()[:90] for ln in prose(page) for c in (ln.split("|") if ln.startswith("|") else [ln]) if self.bad(c)], [])

    def test_今の状態は汎用版の文書を指す(self):
        for page in (Figures.AI, Figures.IMPL):
            self.assertIn("https://sas-sasao.github.io/growthnow-harness/", "\n".join(prose(page)))

    def test_止める例(self):
        for t in ("使っている", "**一部**", "これから", "✅", "10 本のうち 6 本が起動した", "確定は 3 回", "自動は 0 回", "これまで 3 周", "お試し案件へ 10 回届いた", "決定 201 件・実行の記録",
                  "知見集 44 件・方法 119 件", "約 2 万件。案件での設定はまだ", "Skill 24", "担当 35", "まだ作っていない", "いま（2027-01-01）", "2026-12-07 の実測", "汎用版 0.4.3 で検査にした",
                  "お試し案件で動いている", "ゴールデンマスタ（23 件）", "全 63 件の抜粋", "3 周した", "起動は 0 回",
                  "お試し案件へ 10 回", "2 章の図。お試し案件へ 10 回。", "試しの案件で 3 周", "お試し案件へ 1 回", "2027-01-01 時点の様子", "いまは使っていない", "3 つの機能が main に入った", "知見は 44 件",
                  "実装済み", "稼働中", "完了", "未対応", "60% 完了", "◎", "○", "△", "🟢", "🟡 確認中", "K1〜K6 は、いまは Markdown の文章だ", "一部だけ動いている（2027-01-01）",
                  "トリガーでの起動（0 回）", "汎用版を 5 週で 12 本直した", "growthnow-harness 0.4.3", "まだ誰も試していない", "ゴールデン 23", "現在 44 件", "テスト 83 件", "10 回の同期が済んだ",
                  "いまは無い", "無し（未実装）", "仕組みあり", "（いまは Actions の成果物）", "標準あり 5 / 一部 4 / 無し 3", "8 単位すべて未着手", "現状の突き合わせ",
                  "PoC", "ベータ版あり", "HCM・GW: 単体はほぼ完成", "標準は未整備", "いま有る物の一覧ではない",
                  "ベータ版（Python）", "PoC レベル", "事前整理中（〜1 月）", "段階 1（事前整理中）は GitHub に置く", "開発中", "準備中", "対応中", "1 月の対象", "19 種", "201 行", "狙う範囲（オーナー決定 12/18）",
                  "検査を 2 回回した", "同期は 12 回", "今は無い", "標準が無い", "手順がない"):
            self.assertTrue(self.bad(t), t)

    def test_止めない例(self):
        for t in ("自動の直しは 1 回まで", "3 つの輪が回る", "要る仕組みは 35 項目", "7 段階", "1 回の実行は人を待たずに終わる", "全体の一部を直す", "これから足す人が読む", "機能を 1 つずつ main へ入れる",
                  "2027-01-01 に AWS の公式文書で確かめた", "合格の線（0.85）", "案件で使っている言葉をそろえる", "案件 1 件を、9 手順で通す", "1 件 1 ファイル", "決定（D-12）", "未決（N7）", "いまの形",
                  "1 周目で不合格なら 2 周目へ", "台帳 1 件", "決定 1 件ごとに番号を付ける", "起動 1 回につき 1 機能", "Python 3.12.1", "Simple Icons 16.41.0", "自動の直しは 3 回まで",
                  "不合格が 2 回目なら人へ", "決めていないことは 6 章にある", "日付は 2027-01-01", "いまの形から変わる所", "○ と △ の意味は次のとおり",
                  "担当 3 人が別々にレビューする", "検査は 8 種類で、PR ごとに走る", "決定の一覧は 3 種類に分ける", "まだ決まっていない所は N7",
                  "できるまでは Actions の成果物", "サブ設計が無い仕組み", "書き出し方が未決", "あるべき姿の DDL",
                  "PoC 段階は Vercel", "本番は AWS・PoC", "Python（仮）",
                  "未確認", "（状況は未確認）", "状況が未確認", "言語が未確認", "言語は未確認", "有無と中身は", "有無が未確認", "既存は未確認", "連携の実装状況が未確認", "基準は未決", "未決 Q-39", "案で、未確認",
                  "検査を 2 回回す", "同期は 1 日 2 回", "自動で 3 回試す", "データの中心", "作業中の版を消さない",
                  "12 件", "3 行", "1 月の対象外", "社内の標準が無い間は公的な様式を使う"):
            self.assertFalse(self.bad(t), t)


class Open(unittest.TestCase):
    """未確認・未決・仮・案は、決まっていないことの印。状態の言葉と一緒に外すと、決まった形に読める。"""
    KEEP = {("architecture/01-business", "y-05"): (("7", "未確認"), ("置く群は未決（Q-39）", "給与への連携は未確認", "（7 は未確認）")),
            ("architecture/00-overview", "a-01"): (("店舗管理・購買", "未決 Q-31"), ("有無と中身は", "未確認", "未決 Q-39", "Python（仮）", "Java と仮置き")),
            ("architecture/00-overview", "a-20"): (("会計", "未決 Q-39"), ("（状況は未確認）", "未確認", "Python（仮）", "Java（仮）")),
            ("architecture/02-system", "a-19"): (("店舗管理・購買",), ("有無と中身は", "未確認")),
            ("architecture/12-service-hub", "a-16"): (("店舗管理",), ("既存は未確認", "未決 Q-31")),
            ("architecture/12-service-hub", "a-17"): (("店舗管理",), ("既存は未確認", "未決 Q-31")),
            ("architecture/03-infrastructure", "e-01"): (("HCM",), ("言語は未確認", "有無が未確認", "未確認・未決")),
            ("architecture/17-dx-level", "y-07"): (("D-16",), ("案で、未確認", "N40")),
            ("implementation/01-claude-code", "o-05"): (("memory", "settings.json"), ("基準は未決", "方針は未決"))}

    def test_図に印が残っている(self):
        for (page, did), (names, marks) in self.KEEP.items():
            t = words(block(page, did))
            with self.subTest(did):
                self.assertEqual([w for w in names + marks if not any(w == x if w == "未確認" else w in x for x in t)], [])

    MARKS = re.compile(r"未確認|未決|未定|未検証|仮(?!想|説)|(?<!提)案(?![件内])|想定|要判断|要確認|候補|(?<![A-Za-z])(?:Q-|N)\d+")
    LIST = Path(__file__).resolve().parent / "figure_marks.json"

    @classmethod
    def marks(cls, svg: str) -> dict:
        """図の字と代わりの文にある印と、その数。"""
        n = {}
        for k, ts in (("字", words(svg)), ("代わりの文", re.findall(r'aria-label="([^"]*)"', svg))):
            for m in (m for t in ts for m in cls.MARKS.findall(t)):
                n.setdefault(k, {}).setdefault(m, 0)
                n[k][m] += 1
        return n

    @staticmethod
    def figures() -> dict:
        return {f"{p.stem}/{did}": svg for p in sorted(ERP.rglob("*.md"))
                for did, svg in re.findall(r"<!-- diagram:(\S+) -->\n(.*?)<!-- /diagram:\1 -->", p.read_text(encoding="utf-8"), re.S) if did != "o-01"}

    def test_印の数が頁と図ごとの一覧と合う(self):
        """減ったら、決まったのか、消えただけなのかを確かめる。決まったのなら `python3 tools/visual/test_now.py --marks` で一覧を直し、決定の番号を PR に書く。"""
        kept, now = json.loads(self.LIST.read_text(encoding="utf-8")), {d: self.marks(s) for d, s in self.figures().items()}
        self.assertGreater(len(now), 50)
        self.assertEqual({d: (kept.get(d), now.get(d)) for d in sorted({*kept, *now}) if kept.get(d) != now.get(d)}, {},
                         "印の数が一覧（左）と違う。消えただけなら戻す。決まったか、図を足したのなら python3 tools/visual/test_now.py --marks")

    def test_同じ図も頁ごとに数える(self):
        """1 つの頁の写しだけから印が消えても、気づけるようにする。"""
        self.assertEqual(len([k for k in self.figures() if k.endswith("/a-20")]),
                         sum("<!-- diagram:a-20 -->" in p.read_text(encoding="utf-8") for p in ERP.rglob("*.md")))
        self.assertGreater(len([k for k in self.figures() if k.endswith("/a-20")]), 1)

    def test_未定と未検証も印として数える(self):
        self.assertEqual(self.marks("<text x>時期は未定</text><text x>未検証</text>"), {"字": {"未定": 1, "未検証": 1}})

    def test_どの図の印も1つ消すと一覧と合わなくなる(self):
        kept = json.loads(self.LIST.read_text(encoding="utf-8"))
        for did, svg in self.figures().items():
            for t in {t for t in words(svg) if self.MARKS.search(t)}:
                with self.subTest(did, text=t):
                    self.assertNotEqual(self.marks(svg.replace(f">{t}</text>", "></text>", 1)), kept[did])

    def test_図O05の代わりの文に未決がある(self):
        label = re.search(r'aria-label="([^"]*)"', block("implementation/01-claude-code", "o-05"))[1]
        for w in ("memory の基準は未決", "settings.json の方針は未決"):
            self.assertIn(w, label)

    def test_勤怠と給与の受け渡しを決まった形で書かない(self):
        """勤怠をどの群に置くかは Q-39 で未決。仮置きは HCM と別の群である。"""
        fig = block("architecture/01-business", "y-05")
        self.assertEqual([t for t in words(fig) if re.search("HCM の中|同じ群|受け渡しのまま", t)], [])
        s = "\n".join(prose("architecture/01-business"))
        self.assertNotIn("HCM の中", s)
        self.assertRegex(s, r"(?m)^\| 7 \| 勤怠 → 給与 \| \*\*未確認\*\* \|.*Q-39")

    def test_つなぐ順は案で会計を確かめてから決める(self):
        for page, head in (("architecture/00-overview", r"2\. "), ("pre-project-plan", r"2\.4 ")):
            ln = [x for x in Maturity.part(page, head).splitlines() if "HCM ↔ 会計" in x]
            with self.subTest(page):
                self.assertTrue(ln)
                self.assertTrue(all("案" in x and "Q-39" in x and "確定する" in x for x in ln), ln)

    def test_破線の説明が図E05の凡例と合う(self):
        self.assertIn("破線は、書き出し方が未決の物", "\n".join(prose("implementation/06-docs-generation")))

    def test_段階の表に月を書かない(self):
        for page in ("architecture/13-data-meaning", Figures.AI):
            self.assertEqual([x[:60] for x in prose(page) if re.search("事前整理中|（〜 ?\\d+ ?月）", x)], [])

    def test_図A23はアプリの状態を書かない(self):
        self.assertNotIn("既存", words(block("architecture/05-data-future", "a-23")))


class Maturity(unittest.TestCase):
    """アプリごとの出来上がり（図 A-02）は状態なので、状態を持つ文書（事前整理の計画）だけに置く。全体像には、状態によらない結論だけを残す。"""
    @staticmethod
    def part(page: str, head: str) -> str:
        s = "\n".join(prose(page))
        m = re.search(rf"(?ms)^(#+) {head}.*?(?=^#{{1,3}} |\Z)", s)
        return m[0] if m else ""

    def test_図A02は事前整理の計画だけにある(self):
        self.assertEqual([str(p.relative_to(ERP)) for p in sorted(ERP.rglob("*.md")) if "<!-- diagram:a-02 -->" in p.read_text(encoding="utf-8")], ["pre-project-plan.md"])

    def test_計画に注記と未決が残っている(self):
        s = self.part("pre-project-plan", r"2\.4 ")
        for w in ("聞き取り", "実物は見ていない", "PM-02-9", "Q-31", "Q-39", "D-08", "HCM ↔ 会計", "As-Is", "HCM は仕上げ", "言語"):
            self.assertIn(w, s)
        ledger = (ERP / "verification-items.md").read_text(encoding="utf-8")
        pm = ledger[ledger.index("\n## PM-02 "):ledger.index("\n## PM-03 ")]
        self.assertRegex(pm, r"(?m)^9\. .*§2\.4.*実物のコード・画面・データを見ていない")

    def test_全体像の2章は状態によらない結論だけ(self):
        s = self.part("architecture/00-overview", r"2\. ")
        self.assertRegex(s.splitlines()[0], "連携層")
        self.assertIn("設計の重心", s)
        self.assertIn("../pre-project-plan.md", s)
        self.assertEqual([x for x in s.splitlines() if State.bad(x) or re.search("PoC|残っている仕事|先行", x)], [])
        self.assertNotRegex("\n".join(prose("architecture/00-overview")), "いま有る物|成熟度|未実装")


class Page(unittest.TestCase):
    """AI 駆動開発の将来像の頁。"""
    def test_未決の番号が6章に残っている(self):
        s = "\n".join(prose(Figures.AI))
        six = s[s.index("\n## 6. "):s.index("\n## 7. ")]
        self.assertEqual([n for n in "N7 N10 N11 N12 N13 N14 N31 N32 N33 N34 N41 N42".split() if not re.search(rf"\b{n}\b", six)], [])

    def test_変わる所の表(self):
        s = "\n".join(prose(Figures.AI))
        two = s[s.index("\n## 2. "):s.index("\n## 3. ")]
        self.assertIn("| 変わる所 | いまの形 | 将来の形 |", two)
        self.assertIn("変わらない所", two)
        self.assertIn("担当が、言葉が違っても意味の近い知識を探す", two)

    def test_未決を変わらない所に書かない(self):
        """人へ回す範囲（N33）は未決なので、「人が承認する」を変わらない所と言い切らない。"""
        line = next(x for x in prose(Figures.AI) if x.startswith("**変わらない所**"))
        self.assertIn("検査と承認を通してから main に入れること", line)
        self.assertIn("どこまでを人が見るかは未決（N33）", line)
        self.assertNotIn("人が承認してから", line)

    def test_S3の役割が1つにそろっている(self):
        """2 章・§3.4・読み方の頁・図 A-37 と A-38 が、同じ物を置くと書く。"""
        role = "過去の案件の資料と、AWS から引く知識の本文"
        ai = [x for x in prose(Figures.AI) if x.startswith("|") and "S3" in x]
        self.assertEqual([x[:60] for x in ai if role not in x and "本文として残す物" not in x], [])
        self.assertEqual(len([x for x in ai if role in x]), 2)
        self.assertEqual([x[:60] for x in prose(Figures.READ) if x.startswith("| Amazon S3") and role not in x], [])
        for did in ("a-36", "a-37"):
            self.assertIn(role, "".join(words(block(Figures.AI, did))), did)          # 箱の幅で 2 行に分かれることがある
        self.assertEqual([x[:80] for x in prose(Figures.AI) + words(block(Figures.AI, "a-37")) if "本文の写し" in x or "要れば S3" in x], [])

    def test_原本の未決をN7より広く書かない(self):
        """N7 は定義の原本の問い。知識ベース全体の原本まで N7 で決まるようには書かない。"""
        self.assertEqual([f"{p.relative_to(ERP)}" for p in sorted(ERP.rglob("*.md")) if "N7 が決まるまで" in p.read_text(encoding="utf-8")], [])

    def test_ボタンが無いときの見え方を題に書く(self):
        for page in (Figures.AI, "architecture/00-overview"):
            line = next(x for x in prose(page) if "図の上のボタンで" in x)
            self.assertIn("ボタンが出ないときと印刷では", line)

    def test_図A37に本文をS3へ置く線がある(self):
        self.assertIn("本文を置く", words(block(Figures.AI, "a-37")))

    def test_汎用版の文書に無い物まであると言わない(self):
        self.assertEqual([f"{p}: {x[:60]}" for p in (Figures.AI, Figures.IMPL) for x in prose(p) if "growthnow-harness/)" in x and re.search("今の状態|動くかどうか", x)], [])

    def test_図A36を実績の根拠に引かない(self):
        self.assertEqual([f"{p.relative_to(ERP)}: {x[:70]}" for p in sorted(ERP.rglob("*.md")) if p.name not in ("revision-history.md", "verification-items.md", "diagram-inventory.md")     # 履歴・確認事項・図の棚卸し（作図の済みを持つ）は状態を持つ文書
                          for x in prose(str(p.relative_to(ERP))[:-3]) if re.search("A-3[68]", x) and State.bad(x)], [])

    def test_部品の流れを古い名前で呼ばない(self):
        """図 A-10 は「専用の部品を作る流れ」。ブループリントは、2 章の形（A-36・A-38）の名前。"""
        self.assertEqual([f"{p.relative_to(ERP)}: {n}" for p in sorted(ERP.rglob("*.md")) if p.name != "revision-history.md"
                          for n in re.findall(r"AI 駆動開発のブループリント（?。?(?:図 A-10|直近)|GrowthNow のソフトウェアファクトリー（?。?図 A-24", p.read_text(encoding="utf-8"))], [])

    def test_頁の頭から2章の図へ飛べる(self):
        """見出しの id は並び順で決まる。章を足して番号がずれたら止める。"""
        to = re.search(r"\[2 章の図\]\(#(h\d+)\)", "\n".join(prose(Figures.AI)))
        self.assertTrue(to)
        self.assertRegex((ERP / f"{Figures.AI}.html").read_text(encoding="utf-8"), rf'<h2 id="{to[1]}">2\. ')

    def test_狭い画面で拡大のボタンが図の字に重ならない(self):
        """切り替えの図がある頁でも、切り替えの外の図には、ボタンの段を空ける決まりが要る。"""
        for p in sorted(ERP.rglob("*.html")):
            s = p.read_text(encoding="utf-8")
            out = re.sub(r'<div class="fig-switch".*?</div>\s*</div>', "", s, flags=re.S)
            if re.search(r'<svg viewBox="0 0 [^"]*" class="fit"', out):
                with self.subTest(p.name):
                    self.assertRegex(s, r'max-width:1124px\)\{[^}]*\{padding-top:44px')

    def test_JavaScriptが無いときと印刷で2枚とも出る(self):
        """いまの形と将来の形は中身が違う。2 枚目を隠してよいのは、ボタンが動くときだけ。"""
        s = (ERP / f"{Figures.AI}.html").read_text(encoding="utf-8")
        css = s.split("</style>")[0]
        screen, paper = css[css.index(".fig-switch{position:relative"):].split("@media print{", 1)
        self.assertEqual([x for x in re.findall(r"([^{}]*)\{display:none;\}", screen) if ".js" not in x and ".off" not in x], [])
        self.assertIn(".js .fig-switch>.fig~.fig{display:none;}", screen)
        self.assertIn("<script>document.documentElement.classList.add('js')</script>", s.split("<body>")[0])
        paper = paper.split("\n}")[0]
        self.assertIn(".fig-switch>.fig{display:block !important;}", paper)
        self.assertNotIn(".fig~.fig{display:none", paper)

    def test_切り替えのボタンの名前が並べ方に限らない(self):
        """読み上げで「図の並べ方」と読まれると、いまと将来の切り替えだと分からない。"""
        s = (ROOT / ".claude/hooks/generate-erp-html.sh").read_text(encoding="utf-8")
        self.assertIn("'aria-label', '図の切り替え'", s)
        self.assertNotIn("図の並べ方", s)


class Text(unittest.TestCase):
    OLD = ("どれもまだ作っていない", "どちらの段もまだ作っていない", "AI 駆動開発の輪は、まだ作っていない",
           "直近（AI 駆動開発のブループリント）もまだ作っていない", "検査が入る前の 73 件")

    def test_古い断りが残っていない(self):
        left = [f"{p.relative_to(ERP)}: {w}" for p in sorted(ERP.rglob("*.md")) if p.name != "revision-history.md"
                for w in self.OLD if w in p.read_text(encoding="utf-8")]
        self.assertEqual(left, [])

    # Glue の業務文脈と検索は、東京で使えることを公式の表で確かめた（2027-01-01）
    TOKYO = re.compile(r"東京[^。、（]{0,16}(未確認|確かめていない|確認していない|見ていない)")
    LATER = ("implementation/", "system-implementation-design")           # 書き直しの後に直す頁

    @classmethod
    def old_glue(cls, text: str) -> list:
        """Glue の業務文脈・検索について、東京は未確認と書いた所。図の字は、同じ箱の前の 3 つと合わせて見る。"""
        out, figure = [], []
        for line in text.splitlines():
            t = re.findall(r"<text [^>]*>([^<]*)</text>", line)
            figure = (figure + t)[-4:] if t else []
            near = " ".join(figure) if t else line
            if cls.TOKYO.search(t[0] if t else line) and re.search(r"Glue|業務文脈|SearchAssets|AWS Context を除く", near) and "Entity Resolution" not in near:
                out.append((t[0] if t else line)[:80])
        return out

    def test_Glueが東京で使えることを未確認のままにしない(self):
        left = []
        for p in sorted(ERP.rglob("*.md")):
            name = str(p.relative_to(ERP))
            if p.name == "revision-history.md" or name.startswith(self.LATER):
                continue
            s = p.read_text(encoding="utf-8")
            if p.name == "verification-items.md":
                s = re.sub(r"(?ms)^## AI-.*?(?=^## (?!AI-))", "", s)
            left += [f"{name}: {x}" for x in self.old_glue(s)]
        self.assertEqual(left, [])

    def test_未確認の探し方が当たる物と当たらない物(self):
        box = '<text x="1">{0}</text>\n<text x="1">（東京は未確認）</text>'
        self.assertEqual(len(self.old_glue("業務文脈の機能が東京で使えるかは**未確認**")), 1)
        self.assertEqual(len(self.old_glue(box.format("SearchAssets → GetAsset"))), 1)
        self.assertEqual(self.old_glue(box.format("Entity Resolution")), [])
        self.assertEqual(self.old_glue("業務文脈は東京で使える"), [])


if __name__ == "__main__":
    if "--marks" in sys.argv:
        Open.LIST.write_text(json.dumps({d: Open.marks(v) for d, v in sorted(Open.figures().items())}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    else:
        unittest.main()
