#!/usr/bin/env python3
"""facts.yaml の forbidden（決定と食い違う書き方）の型の試験。使い方: python3 tools/erp/test_facts_forbidden.py"""
import importlib.util
import unittest
from pathlib import Path

import yaml

SPEC = yaml.safe_load((Path(__file__).resolve().parent / "facts.yaml").read_text(encoding="utf-8"))
_m = importlib.util.spec_from_file_location("check_consistency", Path(__file__).resolve().parent / "check-consistency.py")
CC = importlib.util.module_from_spec(_m)
_m.loader.exec_module(CC)


def hits(text, page="a.md"):
    """page の 1 行として text を見たときに鳴る型の名前。"""
    return [f["name"] for f in SPEC["forbidden"] if CC.forbidden_hits(f, page, text)]


NG = ["サービス HUB の方式（N21）は未決", "サービス HUB の方式は未決である", "サービス HUB の形は決まった（D-22）", "形は D-22 で確定した", "決まった形（D-22）",
      "BDD のループの G1 で通す", "BDD のループを G1 で回す", "設計を止める問合せは回答済み",
      "PJ 管理チームが案件の種別を確定する", "勤怠を対象に含めるかは未決", "Python（仮）", "販売管理・新規は Python と仮置き",
      "前に出す強みはまだ決まっていない", "前に出す強みは未決",
      "後者を自社の ID で入る人として描いた", "左とは別の人。自社の ID で入る", "後者は自社の ID（企業 SSO）で入る", "顧客企業の利用者は、自社の ID で入る",
      '<text x="4" y="5">自社の ID で入る</text>',  # 図 A-20 の箱の字（1 行がこの字だけ）
      "顧客企業の利用者は自社の ID を使って入る", "顧客企業の利用者は自社の ID（SSO）で入る", "後者は自社の ID による企業 SSO で入る",
      "それぞれがどの会社の人かは未確認", "それぞれがどの会社の、何をする人かは未確認である"]
# BDD のループを書く 4 頁だけで鳴る文（段の古い呼び名）。同じ行に「生成の段階」とあれば、古い呼び名が混ざっていても鳴らない（検査の限界）
LOOP = ["直近（通しの試しと G2）は、マージの前で人が受け入れる", "**通しの試しで 1 機能を手元で通し、G2 で Actions に載せ、G3 で並行して回す案である。**",
        "| G2 | Actions の `build-loop` で回す |", "| G3 | 複数の機能を並行して回す |", "G2 から GitHub Actions（ヘッドレス）", "並列は G3 で複数のランナーに分ける",
        "G2 からは Issue のラベル `loop:run`", "G3: ループを回すランナー", "後で作る（直近・近い将来・G3）",
        "G3で並行して回す", "次のG2で Actions に載せる"]
PAGES = ["implementation/08-agent-teams.md", "implementation/09-bdd-loop.md", "implementation/15-harness-parts.md", "implementation/16-project-repo.md"]
OK = ["旧 N21 から移した", "サービス HUB は 1 つにまとめて始める形で進める（D-22。確定は費用の試算の後）", "サービス HUB の形が確定したら直す（D-22）",
      "生成の段階 G1 の終わりは、台帳を検査できること（D-23）", "G1 の検査と G2 は Actions", "PM が種別を確定し（D-26）",
      "販売管理は Python、新規は Python と仮置き", "新規は Python（仮）", "データ HUB の置き場所は未決（N27）", "価格の課金単位は未決（Q-41）",
      "契約した会社の ID で入る", "Actions で回す段からは Issue のラベルで起動する", "並行して回す段は生成の段階 G3 のころ", "テストは G2〜、打鍵は G3〜",
      "検査を G2 から GitHub Actions で動かす", "G3 で並行して複数の案件へ配る",
      "顧客企業の利用者は契約した会社の人で、自社の ID は使わない",
      "顧客企業の利用者は、自社の ID ではなく、契約した会社の ID で入る", "顧客企業の利用者とは別の人。自社の ID で入るかは未確認",
      # 作る側の人が何の ID で入るかは未確認（確認事項一覧の AR-00-27）。正しいという意味ではなく、決まったときに止めないために置く
      "社員・店舗スタッフは自社の ID で入る"]


class Forbidden(unittest.TestCase):
    def test_決定と食い違う文で鳴る(self):
        self.assertEqual([t for t in NG if not hits(t)], [])

    def test_ループの段の古い呼び名はループの頁だけで鳴る(self):
        self.assertEqual([(p, t) for p in PAGES for t in LOOP if not hits(t, p)], [])
        self.assertEqual([t for t in LOOP if hits(t, "architecture/06-ai-driven-future.md")], [])
        self.assertEqual(hits("生成の段階 G1〜G3 とは別に数える。G2・G3 は将来像 §6 にある", PAGES[1]), [])

    def test_止めない文では鳴らない(self):
        self.assertEqual([(t, hits(t)) for t in OK if hits(t)], [])


if __name__ == "__main__":
    unittest.main()
