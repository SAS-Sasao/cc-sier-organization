---
task_id: "20261215-150408-erp-seisan-flow-glossary"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "direct"
started: "2026-12-15T15:04:08"
completed: ""
request: "生産管理の業務フロー図もほしい。だれがいつどの時点で何をするかを整理したい。あと用語集はもっと記載してほしい解説を諸学者でもわかる粒度で記載してほしい"
issue_number: null
pr_number: null
subagents: [general-purpose]
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: null
l2_retries: 0
---

## 実行計画

- **実行モード**: direct（入門シリーズへの追加 2 本。L2 だけ独立エージェントへ出す）
- **Skill**: `/company-erp` 基礎モード + 図モード
- **参照**: `docs/erp/basics/30-seisan-gyomu.md` / `31-seisan-kinou.md` / `docs/erp/open-questions.md`
- **判断理由**: 依頼は 2 つ。業務フロー図は 26 工程を 1 枚に収めると横幅が 2,400 を超えるため、前半（計画〜手配）と後半（製造〜締め）の 2 枚に分け、周期（月次・週次・日次・随時）の図を 1 枚足す。用語集は各トピックの §5 を伸ばすのではなく、独立した 1 ページにまとめる（30・31・32 から引けるようにするため）。同じファイル群を触るので PR は 1 本にする

## エージェント作業ログ

### [2026-12-15 15:04] secretary — 受付と前処理

観測データを main に同期（aaf9984）してからブランチを作成。出典は PR #1055 で取得済みの原文（JIS Z 8141:2001 ほか）を使い、用語集に載せる語の定義を JIS の原文と突き合わせた。

### [2026-12-15 15:04〜15:19] secretary — 執筆と図

- `docs/erp/basics/32-seisan-flow.md`（新規）: 9 つの立場 × 26 工程。工程ごとに「いつ・だれが・何をする・見るもの・残るもの・機能」。周期（月次・週次・日次・随時）、予定どおりに進まないとき、立場ごとの整理
- 図 3 点を `tools/visual/gen-erp-diagrams.py` に追加: B-10（前半 1〜12）、B-11（後半 13〜26）、B-12（周期）
- `docs/erp/basics/33-seisan-yogo.md`（新規）: 159 語。場面ごとの 12 表、略語の早見表、まぎらわしい言葉 16 組、五十音索引。語ごとに出典の印（J 78 / D 18 / I 2 / 法 1 / 未確認 60）
- 更新: `00-curriculum.md`（第 3 部を 4 本に）、`diagram-inventory.md`（B-10〜B-12、合計 49 / 40、実装済み 28）、`30-seisan-gyomu.md`・`31-seisan-kinou.md`（32・33 への案内）

図は目視で 1 回直した（箱と縦線の間隔が 4px しかなかったため箱の幅を 80 → 74、「翌月の 1・2 へ」が帯の境界線に重なっていたため位置を変更）。用語集の語数は最初 141 語と書いていたが、数え直して 159 語に訂正（索引の抜け 3 語も追加）。

### [2026-12-15 15:19] secretary — L0 / L1 / 視覚確認

- L0: `review-erp-docs.sh docs/erp` 致命 0 / 警告 0（対象 20 件）
- L1: 2 本とも 7 章・メタ表・未確認事項あり。相対リンク切れ 0。`docs/index.html` の ERP カード 1 件
- 視覚確認: `capture-visual.sh docs/erp/basics` 致命 0 / 警告 0。図 3 点はライト・ダークを目視
