---
task_id: "20261217-003000-erp-architecture-reorg"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: completed
mode: "direct"
started: "2026-12-17T00:30:00"
completed: "2026-12-17T03:10:00"
request: "追加でごめん事前整理（〜1/29）のドキュメントの連番も整理したい。例えば04,05,07なの関連度は大きく04と07はマージできなかなとか整理するべき箇所が多い"
issue_number: 1090
pr_number: 1087
subagents: [general-purpose]
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: 0.87
l2_retries: 1
---

## 成果物
- `docs/erp/architecture/00-overview.md`（旧 08 を §1.1・§1.3〜§1.5・§5.2 に統合、シリーズ表を 7 本に）
- `docs/erp/architecture/04-data.md`（データモデル — マスタと取引。旧 07 の取引を §5 に）
- `docs/erp/architecture/05-data-future.md`（データの置き場所と管理。旧 07 の 2 つの HUB を §1、旧 04 §5 を §2、旧 07 §7 を §3、旧 05 を §4〜§13）
- `docs/erp/architecture/07-common-transactions.md` / `08-growthnow-overview.md`（欠番。移設先の案内だけ）
- 参照の付け替え: 02・03・06、basics/60、implementation/02・04、pj-operation-guide、pre-project-plan、open-questions、requirements-deliverables（材料列）、diagram-inventory
- `tools/visual/gen-erp-diagrams.py`（差し込み先・図の中の参照）、draw.io 7 本（a-16/17/19/20/21/22/23 の参照）
- `.claude/hooks/generate-erp-html.sh`（欠番をシリーズ一覧から外す、AR の範囲）

## 実行計画
- **実行モード**: direct（L2 のみ general-purpose に委譲）
- **判断理由**: 再編案はオーナーが選択（7 本に再編・同じ PR）。節の移動と参照の付け替えは、対応表を作ってスクリプトで一括実行し、誤りを手で直した

## エージェント作業ログ

### [2026-12-17 00:30] secretary
受付: アーキ文書の連番整理。AskUserQuestion で「7 本に再編（推奨）」「#1087 に続けて同じ PR」を選択いただいた

### [2026-12-17 01:10] secretary
完了: 節の移動と参照の付け替え（文書内 113 件 + 他文書 49 件）。付け替えの誤り 4 件（旧 08 の中で 03・プログラム計画の節を指す素の §）を手で戻した。L0 PASS、視覚確認 PASS（10 ページ × 3 表示）

### [2026-12-17 01:20] secretary → general-purpose
委譲: L2（コミット 504c02b）

### [2026-12-17 01:50] general-purpose
L2 1 回目（504c02b）: 0.78 fail（致命軸は 0.5 以上）。移した本文の素の § が移設先の節を指す誤り（05 §2 で 6 件）、付け替えの誤り 4 件、「05 §0 の N」のずれ 4 件、旧番号の残り 4 件、04 の自己参照ほか

### [2026-12-17 02:20] secretary
完了: 指摘をすべて反映（67c0c0b）。途中でオーナーから N30 の回答（「claude code とclaude（チャット形式のをカスタマイズ）で寄せて」）→ 台帳 D-11 として記録し、00・03・図 A-20 に反映

### [2026-12-17 02:25] secretary → general-purpose
委譲: L2 2 回目（67c0c0b）

### [2026-12-17 02:40] secretary
受付・完了: オーナーが Q-20 を決定済みに移すことを了承（「Q-20は移してよい」）→ 台帳 D-12「本番は AWS、Vercel は PoC 段階」。集計を未決 39・決定 12 に、02・03・05・06・00・成果物一覧・事前整理の計画・図 A-19 / A-01 / E-2 系の文言を更新（169f9d3）

### [2026-12-17 02:50] general-purpose
L2 2 回目（67c0c0b）: 0.87 pass（s1 0.95 / s2 0.88 / s3 0.88 / s4 0.78 / s5 0.90 / s6 0.85）。残りの指摘: 集計が D-11 を数えていない、A-20 の aria-label、04 の「04 に無い」3 か所、05 §1.5 の「本書」、D-11 の決定欄に筆者の位置づけが混ざっていた、03 の実行環境の列、リンク表示の旧題名ほか

### [2026-12-17 03:05] secretary
完了: 指摘をすべて反映（f79c75c）。集計は D-12 の追加で決定 12 に更新済み（169f9d3）。L0 PASS、視覚確認 PASS

### [2026-12-17 03:40] secretary
追加: オーナーが N28「データHUBが完全な正本」、N29「個別アプリが最初の入り口のため個別アプリを正本としてデータHUBに同期」と決定 → 台帳 D-13・D-14（決定 14）。05 §1、04 の用語、00・PJ 運営ガイド、図 A-01・A-23 に反映（f8e18be）。L0 PASS、図は拡大撮影で確認。L2 にはかけていない

### [2026-12-17 04:00] secretary
追加: オーナーが「正本 = 登録・訂正の場所、唯一の正式データ = 全社で参照・集計する場所」の区別を了承。さらに「データHUBには個別アプリの業務ロジックの結果のみを正本として残す。※データ算出のための個別計算ロジックなどは個別アプリ側で管理する」→ 台帳 D-15（決定 15）。05 §1・§1.0 の 3 区分・§12、04 の用語、00・PJ 運営ガイド、図 A-01・A-23 に反映（08d1807）。L0 PASS、図は拡大撮影で確認。L2 にはかけていない

## 確認していないこと
- 素の「§」が別の文書を指していた箇所の付け替え誤りは、旧 08・旧 05 の文脈つき一覧で目で確かめた。旧 07・旧 04 の本文は、L2 の確認に頼っている
- 「確認していないこと」の一覧は旧番号のまま移したため、05 §12 と 00 §5 には、1 から始まる一覧が 2 つずつある（「旧 07 §10 の 14」などの参照を保つための判断。読みやすさはオーナーに確認していない）

- D-11 で、製品の中で Claude Code を動かす形（Agent SDK など）と SaaS に組み込むときの利用条件は確かめていない
- D-13 の「同期が済んだ時点の値を正」、D-14 の「訂正はアプリで行い同期で反映」は筆者の読みで、オーナーに確かめていない
- D-15 の「結果」の粒度と、計算途中のデータを残さないで監査に耐えるかは確かめていない
- D-12 で、03 の段階 1（PoC）の構成は AWS のまま。Vercel で PoC をするときの構成は書いていない

## reward
```yaml
score: 1.0
signals:
    completed: true
    artifacts_exist: true
    excessive_edits: false
    retry_detected: false
evaluated_at: "2026-12-16T17:32:40"
```
