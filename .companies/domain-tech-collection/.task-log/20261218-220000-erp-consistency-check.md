---
task_id: "20261218-220000-erp-consistency-check"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "direct"
started: "2026-12-18T22:00:00"
completed: ""
request: "今後1つのドキュメントを更新したら横断的に記載矛盾が発生しないのか確認する仕組みが欲しい。（3 段の案に「よい」）"
issue_number: null
pr_number: null
subagents: []
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: null
l2_retries: 0
---

## 実行計画
- **実行モード**: direct
- **判断理由**: 検査ツールと Skill の手順の追加。案（機械で止める / 影響範囲を出す / L2 に横断の観点）はオーナーが了承

## エージェント作業ログ

### [2026-12-18 22:00] secretary
受付: ERP 文書の横断の矛盾を確かめる仕組み。main から worktree で別ブランチ

### [2026-12-18 23:00] secretary
tools/erp/check-consistency.py（M 節の参照・Q 引用の照合・R 確認事項の番号・N ID の実在・T 台帳の節の主張・S L-NN の状態・F 決まった事実）、tools/erp/facts.yaml、tools/erp/impact.py（影響範囲の一覧）を作成。L0（review-erp-docs.sh）に M として組み込み、/company-erp の §6.3 と L2 の採点プロンプトに影響範囲の一覧を渡す手順を追加（plugins と .claude を同期）。
再現: ビジネスアーキテクチャの簡潔化の時点（5db918d、base 8dd7971）で実行すると、L2 が見つけた 2 件（確認事項一覧の §2.5.4、台帳 N40 の §0）を「今回の変更に関わる」として致命で止めた。ほかに古い引用 6 件も止めた（IaC のブランチで修正済み）。
main に残っていた既存のずれ 4 件（カリキュラムの §5、台帳 Q-40 の §6.1、確認事項一覧 AR-00-20 の §5.5・§3.4）を直した。既存の警告（引用の照合・台帳の節の主張）65 件は残る（変更に関わらない限り止めない）

### 確認していないこと
- 誤検知の率は、いまの文書で見た範囲でしか確かめていない。文書名を新しい言い方で書くと、節の参照の解決を外す可能性がある
- 書いてある中身の食い違い（「G2 は AWS を使わない」と「直近から AWS で運用する」など）は機械では見ていない。impact.py の一覧を L2 が読む前提
- GitHub Actions では走らせていない（/company-erp の L0 を通したときだけ走る）
