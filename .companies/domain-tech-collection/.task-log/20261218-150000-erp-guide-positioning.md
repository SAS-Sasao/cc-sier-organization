---
task_id: "20261218-150000-erp-guide-positioning"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "direct"
started: "2026-12-18T15:00:00"
completed: ""
request: "PJ運営ガイドラインの役割分担の記述先が変わる — 人の職務記述書ではなく、Subagent 定義と Skill が実体になる / 「完了」の扱いが変わる — AI の「できました」は主張であって事実ではない（§12） / ドキュメントが実行対象になる — ルールを書けば AI の挙動が変わる。読まれない規約は存在しないのと同じ この記述を修正したい 人間向けのPJ運営ガイドラインではあるが、AI駆動でPJを進めるための決めごとをまとめたのはこのガイドラインだと思っている"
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
- **実行モード**: direct（/company-erp 論点外の文書修正）
- **参照したもの**: PJ 運営ガイド §0・§2.2・§2.5・§12・§14.3、改版履歴、確認事項一覧
- **判断理由**: §0 の 3 項目だけの書き直し。§2.5 の置き場所の表とは「分担は本ガイドで決め、AI の側は Subagent 定義・Skill に落とす」で整合させた

## エージェント作業ログ
### [2026-12-18 15:00] secretary
§0 を「本ガイドは人が読む運営ガイドであり、AI 駆動で PJ を進めるための決めごとをまとめる場所」と位置づけ、3 項目を「人と AI の分担を決める」「完了を証拠で判定する」「決めごとを AI が読める形に落とす（原本は本ガイド）」に改めた。改版履歴に 1 行、確認事項一覧に 1 件（決めごととルール・Skill の対応表が無い）を追加。L0 PASS・check-style 0 件
