#!/usr/bin/env python3
"""facts.yaml の forbidden（決定と食い違う書き方）の型の試験。使い方: python3 tools/erp/test_facts_forbidden.py"""
import re
import unittest
from pathlib import Path

import yaml

SPEC = yaml.safe_load((Path(__file__).resolve().parent / "facts.yaml").read_text(encoding="utf-8"))
PATS = [re.compile(f["pattern"]) for f in SPEC["forbidden"]]

NG = ["サービス HUB の方式（N21）は未決", "サービス HUB の方式は未決である", "サービス HUB の形は決まった（D-22）", "形は D-22 で確定した", "決まった形（D-22）",
      "BDD のループの G1 で通す", "BDD のループを G1 で回す", "設計を止める問合せは回答済み",
      "PJ 管理チームが案件の種別を確定する", "勤怠を対象に含めるかは未決", "Python（仮）", "販売管理・新規は Python と仮置き",
      "前に出す強みはまだ決まっていない", "前に出す強みは未決",
      "後者を自社の ID で入る人として描いた", "左とは別の人。自社の ID で入る", "それぞれがどの会社の人かは未確認", "それぞれがどの会社の、何をする人かは未確認である",
      "BDD のループを G2 で Actions に載せる", "G3 で並行して回す案", "`build-loop` は G2 からは Issue のラベルで起動する"]
OK = ["旧 N21 から移した", "サービス HUB は 1 つにまとめて始める形で進める（D-22。確定は費用の試算の後）", "サービス HUB の形が確定したら直す（D-22）",
      "生成の段階 G1 の終わりは、台帳を検査できること（D-23）", "G1 の検査と G2 は Actions", "PM が種別を確定し（D-26）",
      "販売管理は Python、新規は Python と仮置き", "新規は Python（仮）", "データ HUB の置き場所は未決（N27）", "価格の課金単位は未決（Q-41）",
      "契約した会社の ID で入る", "Actions で回す段からは Issue のラベルで起動する", "並行して回す段は生成の段階 G3 のころ", "テストは G2〜、打鍵は G3〜"]


class Forbidden(unittest.TestCase):
    def test_決定と食い違う文で鳴る(self):
        self.assertEqual([t for t in NG if not any(p.search(t) for p in PATS)], [])

    def test_正しい文では鳴らない(self):
        self.assertEqual([(t, p.pattern) for t in OK for p in PATS if p.search(t)], [])


if __name__ == "__main__":
    unittest.main()
