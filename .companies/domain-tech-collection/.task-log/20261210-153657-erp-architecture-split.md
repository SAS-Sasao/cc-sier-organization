---
task_id: "20261210-153657-erp-architecture-split"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "direct"
started: "2026-12-10T15:36:57"
completed: ""
request: "昨日のネクストアクションを実行。システムアーキテクチャ図は PJ 運営ガイドにも残す。製品構成などの詳細はアーキテクチャページ側で管理（全体図はアーキテクチャページにも載せる）。全体図は PJ 運営ガイドの 1 章で最初に提示し、体制役割を 2 章にする"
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

- **実行モード**: direct（既存文書の移設と章番号の振り直しが中心で、機械的に実行できるため）
- **Skill**: `/company-erp` 設計モード
- **参照**: `docs/erp/open-questions.md` / `.claude/rules/review-pattern.md`
- **判断理由**: 1 ファイルにせずシリーズ方式（`docs/erp/architecture/`）にした。移設分だけで約 720 行あり、ビジネス / インフラを足すと同じ肥大を繰り返すため

## エージェント作業ログ

### [2026-12-10 15:36] secretary — 受付と前処理

観測データを main に同期（03066c1）してからブランチを作成。

### [2026-12-10 15:50] secretary — 移設

| 対象 | 内容 |
|---|---|
| `pj-operation-guide.md` | 旧 §1.5 を抜き、新 §1「アーキテクチャ全体図」を新設。旧 §1〜§10 を §2〜§11 へ繰り下げ。1,183 行 → 498 行（図を含む） |
| `architecture/00-overview.md` | 全体図 A-01 / 成熟度 A-02 / 製品構成 A-03 / 未決と図の対応 |
| `architecture/02-system.md` | 正本・連携・連携規則・DB・レイヤー・既存アプリ・顧客改修 |
| `architecture/03-infrastructure.md` | クラウド配置（旧 §1.5.10）。方針のみ |
| 他文書からの参照 | 5 ファイル 14 箇所を張り替え（§1.5 → アーキテクチャ、運営ガイド §6 → §7） |
| `gen-erp-diagrams.py` | A-01 を 2 文書へ差し込み。O-01 の「どう作るか」列を 2 冊に分割 |
| `generate-erp-html.sh` | シリーズ `architecture` を追加。ディレクトリをまたぐリンクの変換を修正 |

### [2026-12-10 16:05] secretary — 途中で見つけた不具合 2 件

1. **`basics/` から上位文書へのリンクが 404 だった**（既存の不具合）。`../open-questions.md` が
   `blob/main/open-questions.md` に変換されていた。アーキテクチャシリーズは上位文書との相互リンクが
   前提なので、生成器の `fix_link` を直した。`basics/` 側の既存リンクも同時に直っている
2. **O-01 の低い箱で、本文に波線が重なった**。現在地の太線が文字を横切るため、高さ 70 未満の箱は波を浅くした

### [2026-12-10 16:10] secretary — L0 / L1 / 視覚確認

- L0: pass（致命 0 / 警告 0、対象 15 件）
- L1: pass
- 視覚確認: pass（18 ページ × 3 表示、致命 0）。O-01（修正後）と全体像のファーストビューを目視

## 検証していないこと

- 移設した本文の**内容は再検証していない**（位置を移しただけ）
- 目視したのは O-01 とファーストビューの 3 枚。A-01 / A-02 / A-03 は前日から変更していないため見ていない
- O-01 内の件数表記（文書 34 件 / 図 31 件 / 未決 39）が現状と合っているかは確認していない
- モバイル表示は機械検査のみ
