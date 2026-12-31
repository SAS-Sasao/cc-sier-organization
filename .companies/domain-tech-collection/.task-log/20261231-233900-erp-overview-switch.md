---
task_id: "20261231-233900-erp-overview-switch"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "subagent"
started: "2026-12-31T23:39:00"
completed: ""
request: "全体イメージ詳細（図 A-20）を 1 画面に収まる形に組み直し、横に並べる版と縦に並べる版を頁の中で切り替えられるようにする"
issue_number: null
pr_number: 1192
subagents: [general-purpose]
l0_gate: pass
l0_retries: 0
l1_gate: null
l1_retries: 0
l2_composite: null
l2_retries: 0
---

## 実行計画
- **実行モード**: subagent
- **アサインされたロール**: general-purpose（図と切り替えの実装）
- **参照したマスタ**: company-erp の Skill、quality-gates
- **判断理由**: 図・頁の生成・撮影の検査がつながっているため、1 人の担当で作り、レビューは別の担当が行う

## エージェント作業ログ
### general-purpose（図と切り替えの実装）
- 前の図は高さ 2,182px で、ノートパソコンの画面 3 枚分だった。4 列に組む横の版と、6 段を積む縦の版を、同じ中身で描いた
- 切り替えは、図の生成器の決まった囲み 1 つで付く部品にした。使う頁にだけ CSS と JavaScript が入る
- 前の図・横の版・縦の版の部品（字・アイコン・箱・札・線）を機械で照らし、落ちた物 0 件
- 高さ（ボタンと枠を含む。1366×768）: 横 596px、縦 619px。箱の名前は表示で 9.0px、補いは 7.0px
- 撮影の検査が、隠れている図を「大きさ 0」と数えて止まったため、ボタンを押して 1 枚ずつ確かめる形にした。壊した頁で止まることも確かめた

## 未検証
- 独立したレビューの前
- 実物のノートパソコンのブラウザと、スマートフォンの実機では見ていない
- 補いの字 7px は、拡大して読む前提
