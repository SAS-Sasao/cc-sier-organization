---
task_id: "20261216-142000-erp-deliverables-reorg"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: completed
mode: "direct"
started: "2026-12-16T14:20:00"
completed: "2026-12-16T14:44:08"
request: "成果物一覧などの内容も今のうちに整理し直したい。要件定義までに必要な成果物一覧と要件定義から必要な成果物一覧を整理し直して既存のカードで整理し直してほしい。成果物の位置づけも修正が必要な気がする。また、AI 駆動開発関連のドキュメントや ERP に関するドキュメントなども整理する必要がある。ID やタグ付けなどで整理してほしい。ID の AI などは凡例を作っておいてほしい"
issue_number: 1081
pr_number: 1079
subagents: [general-purpose]
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: 0.90
l2_retries: 1
l2_scores:
  s1_structure: 0.95
  s2_unverified: 0.92
  s3_evidence: 0.88
  s4_consistency: 0.85
  s5_usefulness: 0.90
  s6_prohibition: 0.92
---

## 実行計画
- **実行モード**: direct（/company-erp 論点・図モード）
- **アサインされたロール**: secretary（執筆）、general-purpose（L2）
- **参照したマスタ**: `docs/erp/requirements-deliverables.md`、`docs/erp/pre-project-plan.md` §4、`.claude/hooks/generate-erp-html.sh`
- **判断理由**: オーナー確認（AskUserQuestion）で 3 点確定: 文書 ID = 領域接頭辞（PM/AR/AI/LB）＋番号とタグ 3 種（領域・段階・成果物）、トップは段階で区切る、同じファイルを触るため PR #1079 に追加コミット

## エージェント作業ログ
### [2026-12-16 14:20:00] secretary
- 受付。文書は 33 本（質問時に 37 本と書いたのは誤り）。成果物一覧は 40 件・必須度（◎○△）で並んでいた
- 全 33 本のメタ表に文書 ID・領域・段階・成果物を追加
- 成果物一覧を §1 要件定義まで（21 件）／§2 要件定義から（要件定義 19 件・概要設計 G 群 5 件の案）に組み替え。材料・受け持つ文書と状態を付け、集計はデータから生成。凡例（ID・タグ・記号、図 A-01 と成果物 A-1 の区別）を新設。E-3 を「AI 駆動開発の方式」に改名
- ERP トップを段階別の区画＋凡例に作り替え（generate-erp-html.sh）。文書の無い成果物もカード化
- O-01 立ち位置図に文書 ID・PM-02・D-10 を反映し、事前整理の計画にも掲載
- /company-erp SKILL.md に「メタ表に 4 行」を追記し .claude/skills へ同期
- L0 PASS（33 件、致命 0・警告 0）、カード 1、視覚確認 PASS（モバイルで凡例の表がはみ出した 1 件を修正後）
- L1: メタ表 4 行が 33 本すべてにあること、集計が表から生成されていることを確認 → pass

### [2026-12-16 14:43:42] general-purpose
- L2 1 回目: composite 0.81 → fail（s4 0.62）。最大の指摘は、文書側の「成果物」タグと成果物一覧の材料列が双方向に 14 か所食い違っていたこと。ほか E-4 の節番号、F-1 を「済」にしていた、§4.1 の「7 週」、G 群の出典、O-01 の「段階」が 2 つの意味、生成器が要件定義・概要設計の段階の文書を拾わない

### [2026-12-16 14:43:42] secretary
- 成果物一覧の材料列を正本にし、`tools/erp/sync-deliverables.py` で §3 集計と各文書のタグを書き出す形に変更（18 件書き出し）。L0 に検査 I（--check、致命）を追加。ほかの指摘もすべて反映

### [2026-12-16 14:43:42] general-purpose
- L2 2 回目: composite 0.90 → pass。残り 5 件（O-01 の未決件数の内訳、B-3 の LB-32 の注記、B-2 の範囲、LB タグの意味、プログラム計画へのトップからの導線）

### [2026-12-16 14:43:42] secretary
- 2 回目の指摘 5 件を反映（再採点はせず。リトライ上限）。L0 PASS・カード 1・視覚確認 PASS を再確認。時刻だけの HTML は戻した

## 成果物
- `docs/erp/requirements-deliverables.md`（凡例、§1 要件定義まで / §2 要件定義から / §3 集計）
- `docs/erp/index.html`（段階別のトップ。生成物）
- `tools/erp/sync-deliverables.py`（新規）
- `.claude/hooks/generate-erp-html.sh`（ID・タグ・段階別トップ・凡例）
- `.claude/hooks/review-erp-docs.sh`（検査 I）
- `tools/visual/gen-erp-diagrams.py`（O-01）
- `docs/erp/pre-project-plan.md`（§4、O-01 掲載）
- `docs/erp/diagram-inventory.md`（O-01 行）
- `plugins/cc-sier/skills/company-erp/SKILL.md`（ID 規則。`.claude/skills/` へ同期）
- docs/erp 配下の全 33 本の MD のメタ表（文書 ID・領域・段階・成果物）

## 未検証事項
- 2 回目の L2 指摘の反映後は再採点していない（リトライ上限）
- 成果物ごとの「材料」「状態」は文書の主題から判断しただけで、中身が成果物の水準に達しているかは測っていない
- G 群（概要設計）の範囲と名前は既存の図から起こした案で、誰とも合意していない
- ERP トップのモバイル表示はスクリプトの機械検査のみで、目視していない
- 生成器の「段階が要件定義・概要設計の文書」を拾う経路は、該当する文書がまだ無いため実データで通していない


## reward
```yaml
score: 1.0
signals:
    completed: true
    artifacts_exist: true
    excessive_edits: false
    retry_detected: false
evaluated_at: "2026-12-16T14:44:10"
```
