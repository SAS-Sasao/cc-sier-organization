---
task_id: "20270102-154500-erp-tenant-isolation"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "subagent"
started: "2027-01-02T15:45:00"
completed: ""
request: "テナント分離の実装の頁を足し、入口から DB・負荷・専用の DB・試験までを 1 枚で引けるようにする"
issue_number: null
pr_number: 1236
subagents: [general-purpose]
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: 0.88
l2_retries: 0
---

## 実行計画
- **実行モード**: subagent
- **アサインされたロール**: general-purpose（調べ・試験・執筆）、general-purpose（L2。書いた担当と別）
- **参照したマスタ**: company-erp の Skill（設計モード）、quality-gates
- **判断理由**: 計画と見本を先に作り、了承の後に枝へ移した。製品の構造の話なので、置き場所はアーキテクチャの側（AR-18）にした

## エージェント作業ログ
### general-purpose（調べ・試験・執筆）
公式の文書と実務の記事を読み、ひな形の SQL を PostgreSQL 17.12 と 16.16 で動かした。DB だけで済む 25 件が通り、守りを 1 つずつ外した 29 通りは狙った試験が落ちた。散っていた記述との食い違い 8 つを直した

### general-purpose（L2）
平均 0.88 で合格。致命の軸に当たる物は無い。中の指摘 9 件を、合格の後に直した。直した後の採点はしていない

## 成果物
- docs/erp/architecture/18-tenant-isolation.md（図 A-39・図 E-03）
- tools/erp/tenant-check/（試験の台本）

## 未検証
- RDS・Aurora・RDS Proxy・Cognito・S3・イベントの実機では動かしていない（試験の表の T24〜T31 は未実施）
- 1 社を専用の DB へ移す手順の、切り替えた後と、本番の量での時間
- 冒頭だけで要点が伝わるかを、人の読み手では確かめていない
