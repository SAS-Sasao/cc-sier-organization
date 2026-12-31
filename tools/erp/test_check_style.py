#!/usr/bin/env python3
"""check-style.py の S（今の状態を本文に書かない）の試験。使い方: python3 tools/erp/test_check_style.py"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_style", HERE / "check-style.py")
cs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)


def kinds(body, name="page.md"):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / name
        p.write_text("# 題\n\n" + body + "\n", encoding="utf-8")
        return [k for _, k, _, _ in cs.check(p)]


class State(unittest.TestCase):
    def test_今の状態は止まる(self):
        for t in ["いまは手で写している", "今は 1 人で運用する", "| 01 | 会計の基本 | 作成中 |", "連携はどのアプリでも未実装である",
                  "この部品はまだ作っていない", "1 つも動かしていない", "開発で使用中", "現時点では 3 つある",
                  "標準の手順は無い（2026-12-07 実測）", "正しさの担保（**Q-18**。期限 1/9）", "水準（Q-03） — ともに 12/19",
                  "N21・N25 は 1/8 までに判断する", "原本を置くか（N7。12/26）",
                  "| 生産管理 | PoC レベル（D-08） |", "販売管理はベータ版、HCM はほぼ完成である", "枠だけで、中身は 2/1 以降に書く", "標準は未整備である",
                  "検証環境はまだ無い", "決めることは、本書にまだ書いていない（§1）", "2026-12-17 時点で未決である", "Q-18 の期限は 1/9", "Q-18（期限: 1/9）",
                  "問合せは現在 44 件", "方式の既定（作業中・未マージ）", "ずれの数（実測（2026-12-07））", "どの頁も作成中で、07 は欠番である"]:
            self.assertIn("S", kinds(t), t)

    def test_形と未決と言葉の説明は止まらない(self):
        for t in ["形（N21）は未決である", "どちらにするかは、まだ決めていない", "仕掛品は、作り始めたが、まだ完成していない物",
                  "4/1 付の異動を 6/15 に登録する", "Premium の約 1/2 になる", "1/31 の期限（D-10）に効く順に作る",
                  "AWS Context は東京に無い（2026-12-01 時点）", "現状クラウドサービスの正体（Q-15）", "確認事項一覧の「作っていない」を見る",
                  "3/31 までの売上を当期に入れる", "稼働中の設備の数を実績から数える", "製造指図の状態は、未着手・着手・完了", "見積が作成中のとき",
                  "使用中の倉庫は消せない", "支払期限 4/30 の請求書", "申告の期限 5/31", "現時点の値を返す API", "昨今は人手が足りない", "部品を作っていない工場",
                  "アプリが、まだ無い環境を前提にしない"]:
            self.assertNotIn("S", kinds(t), t)

    def test_状態を持つ役目の頁と管理の節は見ない(self):
        for n in ["open-questions.md", "verification-items.md", "revision-history.md", "pre-project-plan.md",
                  "requirements-deliverables.md", "diagram-inventory.md"]:
            self.assertNotIn("S", kinds("連携は未実装", n), n)
        self.assertNotIn("S", kinds("本文\n\n## この文書の管理\n\n| 状態 | 作成中 |"))

    def test_正式な名前は許す(self):
        self.assertNotIn("S", kinds("| 0 未着手 / 1 一部の部門での散発的実施 | 段 |"))
        self.assertIn("S", kinds("移行の設計は未着手"))


if __name__ == "__main__":
    unittest.main()
