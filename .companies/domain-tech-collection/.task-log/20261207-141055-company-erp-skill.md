---
task_id: "20261207-141055-company-erp-skill"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: completed
mode: "direct"
started: "2026-12-07T14:05:00"
completed: "2026-12-07T14:10:55"
request: "ERP 案件を進めるための skill コマンドを用意（既存にあるなら名前を教えて）。インプリメント設計は SVG/JavaScript で図示。5W2H の観点で必要な図を整理。PJ 運営ガイドとインプリメント設計は立ち位置を説明する図が必要。HTML のデザイン性が低く見づらいので draw.io を参考に改善"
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
- **判断理由**: Skill 新設・hook 改修・ドキュメント更新が連動するため分割せず一括

## エージェント作業ログ

### [2026-12-07] secretary — 既存 Skill の確認

ERP 用 Skill は **存在しなかった**（18 種すべて組織運営系。名前・本文とも ERP 該当なし）。
新規作成と判断。

### [2026-12-07] secretary — /company-erp 新設

`plugins/cc-sier/skills/company-erp/` を作成し `.claude/skills/` へ同期（diff 一致を確認）。

- SKILL.md 6,323 字（既存 18 種の中で最短。company-diagram-v2 は 15,331 字）
- モード 6 種: 論点 / 要件 / 設計 / 基礎 / **図** / 棚卸し
- 8 フェーズ（L0 → L1 → L2 → HTML → PR → task-log）
- references/review-prompt.md に L2 の 6 軸採点を定義（致命軸 s1/s2/s6）

**s2 を「未検証の明示」にしたのが設計の肝**。本組織の最大の弱点（completed 237 件中
92.4% が未検証事項を書いていない）を採点軸に昇格させた。

CLAUDE.md の Skill 台帳を 18 → 19 に更新。

### [2026-12-07] secretary — L0 スクリプト新設

`.claude/hooks/review-erp-docs.sh` を作成。7 検査（A〜G）、致命は A/B/E。

| 検査 | 内容 | 初回実行結果 |
|---|---|---|
| A ★ | 未検証事項の章があるか | 全 5 件 pass |
| B ★ | 相対リンク切れ | 0 件 |
| D | 未決台帳の「決める人」「期限」空欄 | **Q-15 / Q-16 を検出** → 修正 |
| E ★ | docs/index.html の ERP カードが 1 件 | pass |
| G | SVG の aria-label / max-width / viewBox | **誤検知 → 修正**（後述） |

**G の誤検知**: 文中のコード表記 `<svg viewBox="...">` を図と誤認。
行頭一致に限定しコード片を除外して解消（生成器の素通し条件と検査条件を一致させた）。

### [2026-12-07] secretary — SVG 素通しの実装（実測で判明した欠陥）

**生成器が SVG をエスケープしていた**。プローブで `<svg` → `&lt;svg` を確認。
図を書いても文字列として出る状態だったため、先に生成器を修正した。

`generate-erp-html.sh` の md_to_html に素通し処理を追加:
`<svg` `<figure` `<style` `<script` を行頭に検出したら閉じタグまで無加工で出力。
コードブロック判定より前に置く。

検証: SVG 1 件通過 / エスケープ残 0 / `**強調**` は従来どおり動作 / 既存 4 本の HTML サイズ変化なし。

### [2026-12-07] secretary — 図の棚卸し（5W2H）

`docs/erp/diagram-inventory.md` を作成。**27 件**（★★ 18 / ★ 8 / ☆ 1）。

| 観点 | 件数 | ★★ |
|---|---|---|
| Why / What / Who / When / Where / How / How much | 3/6/3/3/3/6/3 | 2/5/2/1/3/4/1 |

実装済みは **O-01 立ち位置図のみ**（SVG 81 行）。PJ 運営ガイド・インプリメント設計・
本棚卸しの 3 文書に埋め込み。残り 26 件は未着手。

### [2026-12-07] secretary — HTML デザイン刷新（draw.io 参考）

- キャンバス: ドットグリッド背景 + シート（角丸・影・枠線）
- テーブル: 角丸コンテナ + sticky ヘッダ + ホバー行 + 列区切り + zebra
- **バッジ化**: 状態・優先度セル（✅🔴⬜◎○△★★ 等）を pill に変換。**30 件生成**
- 見出し: h2 にグラデーション帯 + アクセントバー
- 引用 → 注記パネル、目次 → 2 段組、カード → 浮き上がり
- 印刷用スタイル追加

誤バッジ検証: 日付・数値セルのバッジ化 **0 件**（6 文字以内かつ記号一致のみ対象）。

### [2026-12-07] secretary — 未実施事項

- **L2 独立レビューは実行していない**（採点プロンプトを定義しただけ）
- **/company-erp を実際に起動して通していない**（定義のみ。初回実行は次回）
- JavaScript を使う図は **1 つも作っていない**（SVG のみ検証）
- 図 27 件のうち 26 件が未着手
- デザインは**ブラウザで目視確認していない**（HTML 構造と生成数の確認のみ）
- 印刷スタイルは**未検証**

## reward
```yaml
score: 1.0
signals:
    completed: true
    artifacts_exist: true
    excessive_edits: false
    retry_detected: false
evaluated_at: "2026-12-07T14:12:00"
```
