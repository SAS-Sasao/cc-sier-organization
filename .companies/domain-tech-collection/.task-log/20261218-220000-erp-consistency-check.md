---
task_id: "20261218-220000-erp-consistency-check"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: completed
mode: "direct"
started: "2026-12-18T22:00:00"
completed: "2026-12-19T00:10:00"
request: "今後1つのドキュメントを更新したら横断的に記載矛盾が発生しないのか確認する仕組みが欲しい。（3 段の案に「よい」）"
issue_number: 1125
pr_number: 1124
subagents: []
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: 0.88
l2_retries: 1
---

## 実行計画
- **実行モード**: direct
- **判断理由**: 検査ツールと Skill の手順の追加。案（機械で止める / 影響範囲を出す / L2 に横断の観点）はオーナーが了承

## エージェント作業ログ

### [2026-12-18 22:00] secretary
受付: ERP 文書の横断の矛盾を確かめる仕組み。main から worktree で別ブランチ

### [2026-12-18 23:00] secretary
tools/erp/check-consistency.py（M 節の参照・Q 引用の照合・R 確認事項の番号・N ID の実在・T 台帳の節の主張・S L-NN の状態・F 決まった事実）、tools/erp/facts.yaml、tools/erp/impact.py（影響範囲の一覧）を作成。L0（review-erp-docs.sh）に M として組み込み、/company-erp の §6.3 と L2 の採点プロンプトに影響範囲の一覧を渡す手順を追加（plugins と .claude を同期）。
（再現の数字は L2 の指摘の後の版で取り直した。下の 2026-12-18 23:50 を見る）
main に残っていた節の参照のずれ 4 件を直した。本当の誤りはカリキュラムの §5 だけで、残り 3 件（台帳 Q-40 の §6.1、確認事項一覧 AR-00-20 の §5.5・§3.4）は人には文脈で読めたが、検査器が文脈を辿れないため文書名を書き足した。既存の警告（引用の照合・台帳の節の主張）65 件は残る（変更に関わらない限り止めない）

### 確認していないこと
- 誤検知の率は、いまの文書で見た範囲でしか確かめていない。impact の出力は大きな変更（4 コミット・節の書き換え多数）で 660 行あり、L2 が §1 を全件読めるかは試していない。文書名を新しい言い方で書くと、節の参照の解決を外す可能性がある
- 書いてある中身の食い違い（「G2 は AWS を使わない」と「直近から AWS で運用する」など）は機械では見ていない。impact.py の一覧を L2 が読む前提
- GitHub Actions では走らせていない（/company-erp の L0 を通したときだけ走る）

### [2026-12-18 23:20] general-purpose → secretary
L2 1 回目: composite 0.76 fail（s2 0.74 / s5 0.62 / s6 0.70）。主な指摘: 格上げが BASE の時点と比べておらず、前からあった警告まで致命にしていた（IaC ブランチで致命 11 件、うち Q-31・Q-39 の §0 は誤検知）／エラーを黙って捨てる（--base の打ち間違い・origin/main が無い・facts.yaml が無い）／hook の演算子の優先順位で traceback が消える／impact の出力が大きな変更で 865 行／「X の §N」を文書名として拾わない／task-log の再現の数字と、改版履歴の書き方

### [2026-12-18 23:50] secretary
全件を反映。BASE の時点の文書で同じ検査を走らせ、そのときに無かった Q・T だけを格上げ。facts.yaml に ignore（理由つきの既知の誤検知）を追加。エラーは stderr に出し、L0 で WARN として見せる（明示した --base が不正なら止める）。impact は §1 を行ごとにまとめ、ID が多いときは ID ごとに先頭 3 件だけ出す。--files の打ち間違いで止める。
再現（取り直し）: 5db918d（base 8dd7971）で致命 7 件 = main からあった節の参照 4 件 + 今回の変更で生じた 3 件（台帳 N40 の §0 が 2 か所＝L2 が見つけたもの、確認事項一覧 161 の引用）。L2 が見つけたもう 1 件（確認事項一覧の §2.5.4 の引用）は 8dd7971 の時点から言い換えで一致しておらず、格上げしない（警告には出る）。IaC ブランチ（8387ef2、base 8dd7971）で致命 4 件＝main からあった 4 件だけ（このブランチで直したもの）。impact は IaC ブランチで 660 行（指摘時 865 行）

### [2026-12-18 23:59] general-purpose → secretary
L2 2 回目: composite 0.88 pass。再生の数字（5db918d で致命 7、8387ef2 で致命 4＝main からあった分だけ）を確かめた。軽い指摘 3 件（ignore の contains・reason の必須化、BASE 側の失敗理由を出す、前からの警告を件数で相殺）を反映し、同じ数字になることを確かめた

### [2026-12-19 00:10] secretary
PR #1124・Issue #1125 を作成。マージはオーナー

## reward
```yaml
score: 0.8
signals:
    completed: true
    artifacts_exist: false
    excessive_edits: false
    retry_detected: false
evaluated_at: "2026-12-18T13:23:47"
```
