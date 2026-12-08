---
task_id: "20261208-110431-erp-diagram-design"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: completed
mode: "direct"
started: "2026-12-08T11:00:00"
completed: "2026-12-08T11:04:31"
request: "前提とする構成のデザインが良くない。人/システム/クラウドを表現してほしい。これだけでなく全体の図に対して言っている。文書の立ち位置のようにパワポみたいにデザインにこだわってほしい。参照実装（decision-cockpit の card-review）も図にして"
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

- **実行モード**: direct（/company-erp 図モード）
- **判断理由**: 「箱を並べただけ」が問題の本体なので、個別に手直しせず
  **共通部品（アイコン・雲・影）を先に作ってから**各図へ適用する方針とした

## エージェント作業ログ

### [2026-12-08] secretary — 共通部品の整備

`tools/visual/gen-erp-diagrams.py` に追加:

| 部品 | 内容 |
|---|---|
| アイコン 9 種 | person / laptop / git / server / chip / doc / brain / plug / shield / db |
| `cloud()` | 雲の形。**クラウド側であることを形で示す**（箱だと手元と区別が付かない） |
| `iconbadge()` | 円の台座にアイコン。SmartArt に寄せた見せ方 |
| `defs()` | 影（feDropShadow）2 段・グラデーション・矢印マーカー |

**アイコンはすべてパスで描いた**（外部アセットを読まない方針のため）。
色は引数で渡し、CSS 変数をそのまま入れられるようにしてテーマ追従を維持。

### [2026-12-08] secretary — 形の使い分けを決めた

| 対象 | 形 |
|---|---|
| 手元（ローカル端末） | 角丸パネル（破線の囲み） |
| クラウド | 雲 |
| 文書 | 書類（下辺が波打つ） |
| 文書群 | 書類を重ねる |
| 担い手 | 円の台座＋アイコン |

棚卸し（diagram-inventory.md）§5 に明文化した。

### [2026-12-08] secretary — 図の作業

| 図 | 作業 |
|---|---|
| **E-04 前提とする構成** | **全面的に作り直し**。手元＝破線パネル / GitHub・実行環境＝雲 / 人・AI・Git・サーバをアイコンで表現 |
| **O-04 顧客改修受付** | **新規**。5 段の経路（画面 → 受理 → CI 起動 → AI 実行 → 記録）＋戻りのポーリング線＋安全策 8 項目 |
| O-07 開発の全体図 | レーン見出しにアイコン（人 / AI / Git / サーバ）と影を追加 |
| O-01 立ち位置図 | 書類の箱に影を追加 |

### [2026-12-08] secretary — 視覚確認で見つけた不具合 4 件

**撮って見たから分かったもの**。いずれも HTML の文字列検査では検出できない。

1. **E-04 オーナーカードで「人」と「決める・確かめる」が重なっていた** → sub を 1 行に統合
2. **E-04 の AWS 箱の本文が「または」と衝突していた** → 箱を 180px に広げ中央と 50px 空けた
3. **O-07 で「Claude Code（AI）」がレーン枠を越えてセルに重なっていた**
   → レーン幅 150→166、名前を短縮し担い手は place 側へ
4. **O-07 の「クラウド / gh で操作」も枠を越えていた** → 「クラウド / gh」へ短縮

### [2026-12-08] secretary — 視覚確認ツールの修正

部品ショットの上限が **3 枚**で、4 枚目の図（O-04）が撮られていなかった。
`Math.min(nsvg, 3)` → `Math.min(nsvg, 6)` に変更。

### [2026-12-08] secretary — レビュー結果

| 層 | 結果 |
|---|---|
| L0 | pass（致命 0 / 警告 0） |
| L1 | pass |
| L2 | **未実施**（Agent ツール利用の制約） |
| 視覚確認 | pass（6 ページ × 3 表示、致命 0 / 警告 0） |

図は **29 件中 5 件が実装済み**（O-01 / O-04 / O-05 / O-07 / E-04）。

### [2026-12-08] secretary — 未実施事項

- **L2 独立レビューは未実施**。内容品質の第三者評価を受けていない
- 視覚確認の全ショットのうち**目視したのは 5 枚**
- O-04 は **decision-cockpit のコードを読んだだけ**で動作確認していない
- 残り **24 件の図が未着手**
- アイコンの見え方は **desktop の light/dark のみ確認**。mobile では未確認
- 印刷時の図の見え方は**未検証**

## reward
```yaml
score: 0.8
signals:
    completed: true
    artifacts_exist: false
    excessive_edits: false
    retry_detected: false
evaluated_at: "2026-12-08T11:05:23"
```
