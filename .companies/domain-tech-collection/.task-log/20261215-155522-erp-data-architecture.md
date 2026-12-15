---
task_id: "20261215-155522-erp-data-architecture"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "direct"
started: "2026-12-15T15:55:22"
completed: ""
request: "OKではグロースナウのデータアーキテクチャを考えたい。先ずはゴールデンマスタの内容を整理する為データモデルの概要作成が必要だと思う。横軸として自社組織、取引先、品目。縦軸をリファレンス、リソース、ビジネスルールなどで整理した上で汎化したデータモデル整理をし、その中でMDMでゴールデンマスタとして扱うべきエンティティ（テーブル）を整理したい。個別アプリでのみ管理するべきマスタなのか共通として扱うべきマスタなのかで整理する。アーキ全体やインフラ構成/アプリ構成など全体を確認しながら整理してほしい"
issue_number: null
pr_number: null
subagents: [general-purpose]
l0_gate: pass
l0_retries: 0
l1_gate: pass
l1_retries: 0
l2_composite: 0.89
l2_retries: 1
---

## 実行計画

- **実行モード**: direct（`/company-erp` 設計モード。L2 のみ独立エージェント）
- **出力**: `docs/erp/architecture/04-data.md`（アーキテクチャシリーズの 4 本目）
- **参照**: architecture 00〜03、open-questions（D-08 / D-09 / Q-01〜Q-05 / Q-29〜Q-40）、requirements-deliverables（C-4 / B-6）、basics/03-master-rireki
- **判断理由**: Q-40（MDM にどこまで上げるか、期限 12/19）の叩き台として、成果物 C-4（概念データモデル）の手前の整理を置く。ハブ方式（Q-02）は 02 と同じく仮置きで書く

## エージェント作業ログ

### [2026-12-15 15:55] secretary — 受付と前処理

観測データを main に同期（e473f62）してからブランチを作成。architecture 00〜03、未決事項台帳、成果物一覧、入門 03 を読み、データに関わる既存の記述を集めた。

## reward
```yaml
score: 0.4
signals:
    completed: false
    artifacts_exist: true
    excessive_edits: false
    retry_detected: false
evaluated_at: "2026-12-15T16:05:23"
```

### [2026-12-15 16:00] secretary — 執筆

`docs/erp/architecture/04-data.md` を作成。5 層（リファレンス / リソース / 関係 / ビジネスルール / トランザクション・残高）× 4 主題（自社組織 / 取引先 / 品目 / 横断）に 63 エンティティを配置し、ゴールデン・共通コード・共通トランザクション・個別・MDM の外に仕分け。図 A-04〜A-06 を生成器に追加。00-overview のシリーズ表と diagram-inventory（合計 52 / ★★ 43 / 実装済み 31）を更新。層別集計の誤り 3 か所をスクリプトで数え直して修正。

### [2026-12-15 16:03] secretary → general-purpose（model: opus）

L2 1 回目: composite 0.84 fail（s4 整合 0.70）。判定基準と仕分けの食い違い（2 アプリ以上が使うのに個別 7 件、ルールなのにゴールデン 4 件）、製品標準の置き場所、02 §1 との食い違いの見落とし、拡張の置き場所、変更通知の経路、Q-37 漏れ、D-09 の解釈、決定のような書き方 3 か所。

### [2026-12-15 16:08] secretary

全件反映。判定基準を「同じ値を使うか」に変更し、個別 7 件・付帯ルール 3 件の理由表を追加。X9 採番の規則を共通コードへ移し、ゴールデン 23・共通コード 14 に。食い違いを 6 点に、起票候補に N6 を追加。

### [2026-12-15 16:10] secretary → general-purpose（model: opus）

L2 2 回目: composite 0.89 pass（s1 0.95 / s2 0.88 / s3 0.85 / s4 0.82 / s5 0.90 / s6 0.92）。軽微指摘 6 件（食い違い 5 の勘定科目、§6.2 移行期と B2、Q-33 未記載、P11 の推奨印、§8 の定義、I4 の根拠）を反映。**反映後の再採点はしていない。** A-05 の「ビジネスルール」箱が hub 枠内でハブに置くように読めたため「付帯ルール」に変更。

### [2026-12-15 16:12] secretary

HTML 生成、カード 1 件、視覚確認 PASS（致命 0・警告 0、図 3 点と表・スマホを目視）。

### 検証していないこと

- 既存アプリ（HCM・販売管理・生産管理）がいま持っているマスタ（Q-29 / Q-35）
- 63 件の洗い出しの網羅性（業務一覧 B-2 と未照合）
- 「同じ値を使う／値が別／照会するだけ」の判断はすべて想定
- L2 2 回目の軽微指摘の反映後の再採点
