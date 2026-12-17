# インプリメント設計 04 クラウド（AWS / Vercel）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-04** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-7 |
| 対象 | 製品と AI 駆動開発の仕組みを載せる実行環境（AWS / Vercel）の選び方と、AWS を使う箇所 |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インフラ構成](../architecture/03-infrastructure.md) / [インプリメント設計「GitHub」](03-github.md) / [未決事項台帳](../open-questions.md) |

---

**製品そのものの配置（どのサービスに何を置くか）は [インフラ構成](../architecture/03-infrastructure.md) にある。** 本書は、開発の仕組みとしてクラウドをどう選び、AI 駆動開発のどこで使うかを扱う。

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| L-13 | IaC | 🔶 一部 | AWS 用 MCP はあるが標準手順が無い |
| L-14 | リリース | ❌ **無し** | 「デプロイ」Skill **0 件**、Vercel 関連 **0 件** |

---

## 2. AWS と Vercel の選び方

### 2.1 選択基準（案）

| 寄せる先 | 条件 |
|---|---|
| **Vercel** | 画面主体、素早く出す、小〜中規模 |
| **AWS** | 基幹データ、長時間処理、バッチ、既存連携 |
| **AWS** | 顧客のデータ所在・監査要件が厳しい |
| 両方 | 画面 Vercel + データ・処理 AWS |

> **GrowthNow は D-12（AWS と Vercel の使い分け）で、本番は AWS、Vercel は PoC 段階と決定済み。** 上の表は一般論だ。ERP は会計データと監査証跡を扱うため、画面と基幹を分けると**データの所在が 2 箇所に割れる**。分けるときは §2.2 を先に決める。

### 2.2 決めること

| # | 論点 |
|---|---|
| 1 | データの所在をどちらに置くか。両方に置かない |
| 2 | 認証基盤をどちらに置くか |
| 3 | IaC を何で書くか |
| 4 | 環境（開発 / 検証 / 本番）の分け方 |
| 5 | 顧客ごとの分離をインフラ層でやるか、アプリ層でやるか |

**現状、Vercel を扱う標準は 1 件もない。**

---

## 3. AI 駆動開発で AWS を使うところ（G3）

[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) の AI 駆動開発のブループリント（直近）（図 A-10）では「ソリューション」の下段、点線の箱にあたる。**G1・G2 は GitHub と Claude Code だけで動き、AWS は使わない。**

| ブループリントの段階（図 A-10） | AWS のサービス | 何をするか | 前提・確認していること |
|---|---|---|---|
| ② 知識を読む | AWS Glue Data Catalog | Skill から検索 API を呼び、業務文脈つきのカタログを引く | 業務文脈の機能が東京で使えるかは**未確認**（[データの置き場所と管理](../architecture/05-data-future.md) §9.1） |
| ⑥ 反映 | Amazon Aurora | 承認された DDL を適用する（Actions から ECS の 1 回実行タスク経由。[インフラ構成](../architecture/03-infrastructure.md) §8） | クラウドは本番 AWS（D-12: AWS と Vercel の使い分け）。検証環境の用意が前提 |
| ⑥ 反映 | AWS Glue Data Catalog | 承認された台帳をカタログへ同期する（Actions `sync`） | Aurora のテーブルの中身の取り込みはプレビュー（データの置き場所と管理 §9.1） |

**MCP でつなぐ AWS Context は東京に提供されていない**（[データの置き場所と管理](../architecture/05-data-future.md) §9.1）。使うかどうかは同書の N9（メタデータを東京の外で扱ってよいか）次第だ。

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [インフラ構成](../architecture/03-infrastructure.md)
- [データの置き場所と管理](../architecture/05-data-future.md) — Glue Data Catalog の調査
- [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) — 生成の段階 G3
