---
task_id: "20261216-134037-erp-pre-project-plan"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: completed
mode: "direct"
started: "2026-12-16T13:40:37"
completed: "2026-12-16T14:09:07"
request: "PJ 計画は 2 月にならないと具体的なスケジュールが分からない。1 月までに要件定義をできる程度に整理するスケジュールで、PJ 開始前の事前整理事項の計画を立ててほしい（企画: 費用・ターゲット・ブランディング・マーケティング素案、アーキテクチャブループリント、インプリメント設計の素案）。また共通トランザクションを 7W2H で項目整理し、共通化するもの・個別アプリのみで実装するものを整理する。共通化するもののうちリアルタイム性を求める項目はサービス HUB 構成（API による参照/更新）で考えたい。全体アーキのブループリントにも関わるので確認しながら進めたい"
issue_number: 1080
pr_number: 1079
subagents: [general-purpose]
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: 0.87
l2_retries: 1
l2_scores:
  s1_structure: 0.95
  s2_unverified: 0.88
  s3_evidence: 0.85
  s4_consistency: 0.74
  s5_usefulness: 0.90
  s6_prohibition: 0.90
---

## 実行計画
- **実行モード**: direct（/company-erp 論点・設計モード）
- **アサインされたロール**: secretary（執筆）、general-purpose（L2）
- **判断理由**: オーナー確認（AskUserQuestion）で 4 点確定: サービス HUB は 2 案（今のハブを広げる / 別の層を新設）を図と多観点比較で示して選ぶ、リアルタイムは時間で線を引く、項目は FromWhere・ToWhere + 5W2H、企画の費用は価格と開発・運用費の両方

## エージェント作業ログ
### [2026-12-16 13:40:37] secretary
- 受付。既存の前提を確認: プログラム計画（1/31 = 要件定義・概要設計の締切）、成果物一覧 33 件（1 月必須 18）、未決台帳（未決 40 / 期限超過あり）、アーキ 02 §2（同期 API = 採番・照会、イベント = 確定取引）、04（共通トランザクション 4 件、Q-40 未決）

### [2026-12-16 13:52:58] secretary
- `docs/erp/pre-project-plan.md` を新規作成。D-10（1/31 = 2 月に要件定義を始められる状態にする期限）を台帳に記録。3 本の柱（企画・アーキ・インプリ）、週次計画 P1〜P6（実働 27 日、休みは仮定）、成果物の振り分け、2 月の入場条件 8 つ。成果物一覧に A-8 ブランディング・A-9 マーケティングを追加
- `docs/erp/architecture/07-common-transactions.md` を新規作成。取引 23 件を 7W2H（FromWhere・ToWhere + 5W2H）で洗い出し、共通 6・共通の候補 3・個別 14 に仕分け。時間の線引き（即時・分・時間・日次以降。線は案 N20）で同期 API 7 件。サービス HUB を案 A（ハブを広げる）・案 B（層を新設）で 16 観点比較し、折衷案（A で始め B に切り出せる形）を推しとして提示。方式の決定は N21 としてオーナーに委ねる
- 図: N-01（未着手だった週次スケジュールを事前整理版で実装）、A-16・A-17・A-18（すべて draw.io 原本、review-drawio.js 0 件）
- L0 PASS（33 件、致命 0・警告 0）、カード 1、視覚確認 PASS（docs/erp・architecture。図はライト・ダークを目視）
- L1 セルフ構造ゲート: メタ表の作成日 2026-12-16、未確認事項の章あり、未決依存に Q-NN / N-NN を付記、件数は §4 の表と §0・図 A-18 で照合 → pass

### [2026-12-16 14:08:34] general-purpose
- L2 1 回目: composite 0.72 → fail（致命なし、s4 整合性 0.45）。主な指摘: 案 A の強み「引当と受注を 1 トランザクション」が 03 §4.1・02 §2 と矛盾、与信（04 P12）・承認（04 O15・N3）が 04 にあるのに「04 に無い」と記載、期限超過の件数（26 件 → 正しくは 7 件）、成果物一覧の古い件数（◎ 18・33 件）、N21 を費用試算の前に決める順番

### [2026-12-16 14:08:34] secretary
- 1 回目の指摘 13 件を反映。07: 整合性の主張を「ハブの中は 1 トランザクション、受注と引当は別」に修正、与信・承認を 04 の P12・O15・N3 と対応づけ、N22 を与信の消費と操作の記録に絞る、ハブ停止時の受注を N25 として追加、§5.3 の数えを A 7・B 7 に。計画: 期限超過 7 件、◎ 22・40 件・F 群、N21 は P3 の費用試算の後。成果物一覧の集計（○ 15・合計 40・A 群 9）。図 4 枚を再生成

### [2026-12-16 14:08:34] general-purpose
- L2 2 回目: composite 0.87 → pass。残りの指摘 9 件（02 §3 段階 1 の直接読み、04 の N5・N6 との関係、計画への N22・N25 の追加、Q-14・Q-41・Q-38 の期限、B の監査利点の弱め、図 A-17 の会計からの矢印、A-17 の件数表記）

### [2026-12-16 14:08:34] secretary
- 2 回目の指摘 9 件をすべて反映（再採点はせず。リトライ上限のため）。L0 PASS・カード 1・視覚確認 PASS を再確認。時刻だけ変わった HTML は戻した

## 成果物
- `docs/erp/pre-project-plan.md`（新規）
- `docs/erp/architecture/07-common-transactions.md`（新規）
- `docs/erp/drawio/n-01-pre-project-plan.drawio`（新規）
- `docs/erp/architecture/drawio/a-16-hub-extend.drawio`（新規）
- `docs/erp/architecture/drawio/a-17-service-hub.drawio`（新規）
- `docs/erp/architecture/drawio/a-18-latency-map.drawio`（新規）
- `docs/erp/open-questions.md`（D-10）
- `docs/erp/requirements-deliverables.md`（A-8・A-9・集計）
- `docs/erp/architecture/00-overview.md`（シリーズ表に 07）
- `docs/erp/diagram-inventory.md`（N-01・A-16〜A-18）
- `tools/visual/gen-erp-diagrams.py`（図の差し込み先）

## 未検証事項
- 2 回目の L2 指摘 9 件の反映後は再採点していない（リトライ上限）
- 時間の線引き（N20）の閾値、案 A・B の運用費は試算していない（P3 で試算予定）
- 年末年始の稼働日（Q-27）は仮定のまま
- オーナーが P1 で N20・比較の重みを決められる見込みは確かめていない
- 台帳 SVG の「2027-01-31 両方の締切」の表記は D-10 に合わせて直していない


## reward
```yaml
score: 1.0
signals:
    completed: true
    artifacts_exist: true
    excessive_edits: false
    retry_detected: false
evaluated_at: "2026-12-16T14:09:09"
```
