---
task_id: "20261219-000500-erp-repos-migration"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "direct"
started: "2026-12-19T00:05:00"
completed: ""
request: "OKごめんgit hubのAI駆動開発のリポジトリなんだけど1案件にアプリ開発とインフラ（IaC）の2リポジトリで運用する形にできないかな？ Git hubの理解度が高い人材が不足しており、いきなり複数のリポジトリ跨ぐ開発はハードルが高い気がする また、AXマイグレーションのようにマイグレーション対応をメインとするclaude codeのチームも必要だと思う マイグレーションの場合は結果をコンペアするなどの観点も必要 要件定義や設計に関しても特化したチームを作るべきか？※あまり種類が増えすぎても管理出来なくなるリスクがある。出来れば上手く汎化してチームを作成したい ／ あとAIが読むドキュメントはGherkinだよね？BDDの思想で考えると、振舞いを確認してプログラムに起こすから 人間用のドキュメントはHTMLやM365系のもの起こして読む認識（中間点としてYAMLで表すのはありだけど） ／ YAML補完する必要があるのはAPI仕様やUI仕様って感じだよね？DBの設計は何で起こそうか？出来れば仕様書からDDLを自動生成する仕組みをプログラムする。マイグレーションファイルは仕様書更新したらGit hub actionsで自動追加する仕組みとかだとミスがないと思うんだけど"
issue_number: null
pr_number: null
subagents: [general-purpose]
l0_gate: null
l0_retries: 0
l1_gate: null
l1_retries: 0
l2_composite: null
l2_retries: 0
---

## 実行計画
- **実行モード**: direct（/company-erp 設計モード相当）
- **アサインされたロール**: secretary（執筆）、general-purpose（L2 独立レビュー）
- **参照したマスタ**: docs/erp/open-questions.md、docs/erp/requirements-deliverables.md、docs/erp/diagram-inventory.md、.claude/skills/company-erp/references/review-prompt.md
- **判断理由**: 直前の PR #1126 で書いたインプリメント設計 08・09 の改訂であり、同じファイルを続けて触るため 1 本の PR にまとめる（git-workflow の「同一ファイルを連続で触る作業」）

## エージェント作業ログ
### [2026-12-19 00:05] secretary
受付: 案件ごとのリポジトリをアプリとインフラの 2 つにする案、マイグレーションの型（チームを増やさず担当と現新比較を足す）、AI は Gherkin を読み人は YAML から生成した HTML・M365 を読む整理。

### [2026-12-19 00:05] secretary
調査: IPA のセミナー資料（PDF 39 ページ）・Wikipedia の Characterization test・J. B. Rainsberger の記事・GitHub Docs（Projects の自動追加）を curl で取得して読んだ。資料に「現新比較」の語は無い。

### [2026-12-19 00:10] secretary
作成: 08 に §7「案件の型」を新設（旧 §7〜§12 を 1 つずらし、他文書の参照も合わせた）。§9.1・§9.2 を 2 リポジトリに組み替え。図 A-33・A-34 を追加、A-26・A-28・A-32 を修正。09 に §4.6。台帳に N46〜N48。

### [2026-12-19 00:15] secretary
追加の依頼を受付: DB の設計を何で起こすか・DDL の自動生成・マイグレーションを Actions で自動追加。Atlas（diff・lint・機能表・HCL）・Alembic（autogenerate）・sqldef（README）を curl で取得。08 に §5.6 と図 A-35、N15 の問いを広げた。

### 未実施の確認
- 生成器・`db-migrate`・2 リポジトリの構成・マイグレーションの担当と現新比較は、どれも作って動かしていない
- Atlas の検査が無償版で使えるかは公式の記述が食い違い、確かめていない
- IPA のガイド本体と Feathers の原著は読んでいない
