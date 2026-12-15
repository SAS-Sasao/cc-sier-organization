---
task_id: "20261215-142809-erp-basics-seisan"
org: "domain-tech-collection"
operator: "SAS-Sasao"
status: in-progress
mode: "direct"
started: "2026-12-15T14:28:09"
completed: ""
request: "ERPの勉強資料に生産管理システムで必要な機能についての解説および、業務についての解説ページを用意して欲しい"
issue_number: null
pr_number: null
subagents: [general-purpose]
l0_gate: null
l0_retries: 0
l1_gate: null
l1_retries: 0
l2_composite: null
l2_retries: 0
---

## 実行計画

- **実行モード**: direct（入門シリーズへのトピック追加 2 本。執筆は秘書が行い、L2 だけ独立エージェントへ出す）
- **Skill**: `/company-erp` 基礎モード
- **参照**: `docs/erp/basics/00-curriculum.md` / `docs/erp/open-questions.md` / `.claude/rules/web-content-fetch.md`
- **判断理由**: 依頼は「業務の解説」と「必要な機能の解説」の 2 点。読み手が違う（業務側 / 作る側）ため 1 本にまとめず 2 本に分けた。ロードマップ上は第 3 部（生産管理）にあたる

## エージェント作業ログ

### [2026-12-15 14:10] secretary — 受付と前処理

観測データを main に同期（1ba175d）し、リモートの 14 コミットを取り込んでからブランチを作成。

### [2026-12-15 14:12] secretary — 一次情報の取得

curl で原文を取得した（要約経由ではない）。

| 出典 | 取得結果 | 使った箇所 |
|---|---|---|
| JIS Z 8141:2001 生産管理用語（転載サイト） | 46,227 字 | 用語の定義全般 |
| Microsoft Learn 生産プロセスの概要（英語版） | 13,718 字 | 生産形態 4 分類、製造指図の段階 |
| Microsoft Learn 部品表とフォーミュラ（英語版） | 11,163 字 | 部品表の種類・版・承認 |
| Microsoft Learn 工順と工程（英語版） | 26,477 字 | 工順の構成要素 |
| Microsoft Learn 原価管理 / Business Central 製造概要（英語版） | 3,971 字 / 4,707 字 | 原価計算の方式、実績の種類 |
| e-Gov 法令 API 取適法（昭和 31 年法律第 120 号） | 条文 11,715 字 | 外注の明示義務・支払期日・手形・記録保存 |
| ISA-95 公式ページ | 14,765 字 | ERP と MES の境界 |
| GEN 生産管理 / TECHS-S NOA 製品ページ | 5,665 字 / 3,887 字 | 国産製品が公開している機能 |

取得できなかったもの: JIS Z 8141:2022（現行版。転載サイトに無し）、公正取引委員会の取適法解説ページ（403）、J-Net21（404）、中小企業庁（403）。
Microsoft Learn の日本語版は機械翻訳で用語が崩れていた（かんばんが「Banbans」等）ため、英語版を根拠にした。
