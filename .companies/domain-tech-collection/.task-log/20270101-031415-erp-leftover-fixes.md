---
task_id: "20270101-031415-erp-leftover-fixes"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: completed
mode: "subagent"
started: "2027-01-01T03:14:15"
completed: "2027-01-01T03:23:15"
request: "ERP の頁に残っている誤りのうち、事実や決定を変えずに直せる物を直す"
issue_number: 1217
pr_number: 1218
subagents: [general-purpose]
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: 0.94
l2_retries: 0
---

## 実行計画
- **実行モード**: subagent
- **アサインされたロール**: general-purpose（残りの誤りの照合、L2）、統括（直し）
- **参照したマスタ**: company-erp の Skill、quality-gates
- **判断理由**: 更新日のずれは手で直すと再び起きるため、道具がそろえる形にした。試験を先に書いた

## エージェント作業ログ
### general-purpose（照合）
前に拾った誤りの残り 92 件を、書き直した後の頁と照らした。直っていた物 45 件、残っていた物 47 件

### 統括（直し）
参照先に中身が無かった 3 か所、番号の付け違い 1 か所、作成済みの図を未定と読める 1 か所、自分の頁の呼び方、更新日の古い 4 頁を直した。更新日は、改版履歴の最後の日に道具がそろえる

### general-purpose（L2）
0.94 で合格。致命軸なし。指摘は中 2・軽 5 で、全部直した（道具が日付を黙って戻すこと、試験がつなぎ込みを見ていないこと、読めない日付、呼び方の残りなど）

## 未検証
- 指摘を直した後の L2 の採点はしていない（合格のため）
- 図 A-10 の未決の印と、確認事項一覧の図の説明 2 か所は直していない（図は別の直しが同じ所を触っており、確認事項一覧は記録の文を変えない決まりのため）
- 決定や事実を変えないと直せない物は、ここでは直していない
