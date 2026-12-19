---
task_id: "20261219-170000-erp-business-system-requirements"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "direct"
started: "2026-12-19T17:00:00"
completed: ""
request: "要件定義チームの出力する内容について業務要件とシステム要件は分けてほしい 業務要件でPJTで達成したい/改善したい業務フローや業務内容、誰の業務内容の改善なのかの明確化 システム要件で業務要件で明確にした改善を機能要件/非機能要件として整理する感じ ※業務要件とシステム要件の違いや記載内容はWEB検索かけた上で整理してほしい"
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
- **実行モード**: direct（/company-erp 設計モード）
- **アサインされたロール**: secretary（執筆）、general-purpose（L2）
- **参照したマスタ**: .claude/skills/company-erp/SKILL.md、references/review-prompt.md
- **判断理由**: 08 の 1 文書への追記で、並列にする規模ではない

## エージェント作業ログ
### [2026-12-19 17:00] secretary
受付: 要件定義の出すものを業務要件とシステム要件に分ける。違いと記載内容は Web 検索の上で整理する。

### [2026-12-19 17:30] secretary
WebSearch で候補を出し、一次情報を curl で取得した（デジタル庁 DS-120 実践ガイドブック 2024-05-31 の PDF 443 ページ、IPA の解説資料 2020 の PDF 76 枚）。08 に §4.8 を新設し、§0 の 12・§4.2（biz-analyst を追加）・§4.3・§4.4（段を 4 つに）・§5.4・§9.2・§11（N52）・§13、図 A-29・A-30、台帳 N52（候補 47）、確認事項 AI-08-38〜40、改版履歴を直した。check-style 0、check-consistency 致命 0 / 警告 59、L0 PASS。

### 未実施の確認
- IPA「ユーザのための要件定義ガイド 第 2 版」の本体（498 ページ）と DS-120 の別紙のひな形は読んでいない
- 業務要件とシステム要件のつながりの検査は作っていない
- N52 はオーナー判断待ち
