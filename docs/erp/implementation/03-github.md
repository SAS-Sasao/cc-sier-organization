# インプリメント設計 03 GitHub

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-03** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-6 |
| 対象 | 作業とソース管理の置き場所としての GitHub（Issue・Projects・ブランチ・PR・Actions・CODEOWNERS・ルールセット・Pages） |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 由来 | 親の旧 §5（GitHub 運用の標準）と、[06](../architecture/06-ai-driven-future.md) の旧 §5.5（GitHub の設定）を 2026-12-15 に移した |
| 関連 | [02 知識からの生成](02-knowledge-generation.md) / [04 クラウド](04-cloud.md) |

---

**GitHub は、AI と人が同じ経路で触る場所です。** 画面操作に頼らず `gh` コマンドで扱えるため、Claude Code も人も同じ Issue・PR・Actions を使います。06 のブループリント（A-10）では「ソリューション」の上段に当たります。

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| L-11 | コードレビュー | 🔶 一部 | 3 層レビューは**成果物（図・文書）向け**。コード向けでない |
| L-12 | CI/CD | 🔶 一部 | Actions は 8 本あるが運営自動化。案件用テンプレ無し |

---

## 2. 運用の標準

| 対象 | 標準 |
|---|---|
| 操作 | `gh` コマンド。画面操作に依存しない |
| ブランチ | `{type}/{日付}-{概要}` |
| PR | 変更・**未確認事項**・レビュー結果・関連 Issue |
| タスク | Issue + Projects |
| 自動化 | Actions。**失敗を握り潰さない**（`set -euo pipefail` を入れる） |
| 権限 | 使う権限だけを明示列挙する |

> **CI で失敗が成功に偽装された実例があります。** パイプで繋ぐと直前のコマンドの失敗が消えるためで、ログ上は緑でした。

---

## 3. 知識と生成物を守る設定（02 の仕組みで使う）

06 の手順 1〜9 のうち、GitHub が受け持つところの設定です。

| 設定 | 中身 | 本リポジトリでの実績 |
|---|---|---|
| Issue テンプレート `case-intake` | 対象業務・規模・既存システム・期限・依存する未決 | 無し（テンプレートは未使用） |
| Projects | 案件ボード。手順の状態（生成中・検査中・承認待ち） | **あり**（TODO の同期で Projects v2 を使用） |
| ブランチの命名 | `{案件}/model/{日付}`、`{案件}/arch/{日付}` | あり（`{組織}/{種別}/{日付}-{概要}`） |
| **CODEOWNERS** | `knowledge/model/` → データスチュワード、`knowledge/arch/` → アーキ担当、`knowledge/decisions/` → PM | **無し**（本リポジトリに CODEOWNERS は無い。2026-12-15 確認） |
| **ルールセット（main の保護）** | PR 必須、検査 V1〜V8 の合格が必須、CODEOWNERS の承認が必須 | **無し**（ルールセット 0 件。2026-12-15 に API で確認） |
| Actions `validate` | V1〜V8 を PR ごとに | **無し**（L0 に当たる検査はスクリプトで手元実行。Actions では動かしていない） |
| Actions `review` | Claude による PR レビュー（L2） | **あり**（`claude-code-review.yml`） |
| Actions `publish` | 台帳と ER を Pages に公開 | 一部（日次ダイジェスト `daily-digest-automation.yml` と TodoInsights `daily-insights-sync.yml` は Actions で HTML を作り main に commit して Pages で配信。ERP の HTML（`docs/erp/`）は手元で生成して commit しており、Actions では作っていない） |
| Actions `sync`（G3） | Glue Data Catalog へ同期 | 無し |
| タグ（知識の版） | 生成時にどの版の知識を読んだかを PR に記録し、再現できるようにする | 無し |

**CODEOWNERS とルールセットは、本リポジトリで使ったことがありません。** 本リポジトリはオーナー 1 人の運用で、承認者を分ける必要がなかったためです。人が承認する仕組みの中心なので、G1 で最初に試す対象です。

---

## このドキュメントで確認していないこと

1. CODEOWNERS とルールセットを本リポジトリで使ったことがありません（§3）。承認の流れが実際に回るかは未確認です
2. GitHub の機能（CODEOWNERS・ルールセット・Projects・Issue テンプレート）の最新の仕様を、公式の文書で確かめていません
3. §2 の「CI で失敗が成功に偽装された」実例は本リポジトリの workflow のもので、案件リポジトリで同じことが起きるかは確かめていません
4. 顧客や他部署のメンバーが GitHub のアカウントを持てるか（承認者を GitHub 上に置けるか）を確認していません

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [02 知識からデータモデル・アプリ構成を作る](02-knowledge-generation.md)
- [06 AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) — A-10 / A-12
