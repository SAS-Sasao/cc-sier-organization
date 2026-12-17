# インプリメント設計 02 知識からデータモデル・アプリ構成を作る

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・素案） |
| 文書 ID | **AI-02** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3 |
| 対象 | Claude Code に業務・データ・アーキの知識を渡し、案件ごとのデータモデル案とアプリ構成案を PR で出させる仕組み |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) / [データモデル](../architecture/04-data.md) / [インプリメント設計「GitHub」](03-github.md) |

---

**何を作りたいか（将来像・ブループリント・知識の一覧・生成の流れ）は [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) にある。** 本書はそれを動かすための部品の設計である。知識 K1〜K9、手順 1〜9、生成の段階 G1〜G3 は同書の番号をそのまま使う。

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測。X-13・X-14 は 2026-12-16） | 根拠（実測） |
|---|---|---|---|
| L-05 | 基本設計 | ❌ 本リポジトリに無し | decision-cockpit に `basic-design` あり |
| L-07 | 設計レビュー | ❌ 本リポジトリに無し | decision-cockpit に多観点レビュアー 3 種あり |
| X-13 | 知識の正本と版管理 | ❌ 無し | `knowledge/` は未作成。構成案は §2 |
| X-14 | 過去の受託・SES の知識の取り込み | ❌ 無し | 棚卸し未着手。使ってよい範囲（N31）が未決 |

[システムインプリメント設計](../system-implementation-design.md) §3 の L-05 基本設計・L-07 設計レビュー・X-13・X-14 を受け持つ。X-14 は**システムインプリメント設計 §2.3 の K9（過去の受託開発・SES の業務知識）を `knowledge/past/` に取り込む仕組み**である。取り込む前に N31（使ってよい範囲）を決める必要があるため、中身はまだ書かない。L-17 図の生成（ER 図。サブ設計は無い。システムインプリメント設計 §5.2）と X-03 ルール体系（[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)）は**使う側**だ。X-11 の中身（共通マスタの形）は [インプリメント設計「プロダクトの標準」](05-product-standards.md) で決め、本書は検査で守らせる側だ。

---

## 2. リポジトリの構成（案）

```
knowledge-repo/            ← 製品リポジトリの中か、知識専用か（N11）
├── knowledge/
│   ├── business/          … 業務プロセス・業務用語（K1）
│   ├── model/
│   │   ├── metamodel.yaml … 層・主題・区分の定義（K2）
│   │   └── entities/      … 1 エンティティ 1 ファイル（K3）
│   ├── rules/             … 判定ルール・命名・テナント（K4）
│   ├── arch/              … アプリ・スキーマ・イベントの標準（K5）
│   ├── decisions/         … D-NN・Q-NN・ADR（K6）
│   └── past/              … 過去の受託・SES の業務知識（K9。案。N31 が決まるまで作らない）
├── schemas/               … 上の YAML の JSON Schema（V1）
├── proposals/{案件}/       … 生成物。PR で入る
├── tools/validate/        … 検査 V1〜V8
├── .claude/
│   ├── skills/            … model-gen・arch-gen・knowledge-import
│   ├── agents/            … data-architect・system-architect
│   └── rules/
├── .github/
│   ├── CODEOWNERS
│   ├── ISSUE_TEMPLATE/    … case-intake
│   └── workflows/         … validate・review・publish・sync
└── CLAUDE.md
```

**エンティティを 1 件 1 ファイルにする理由**: 63 行の表 1 つだと、2 つの案件が同時に別の行を直しても同じファイルの衝突になる。1 件 1 ファイルなら、PR の差分がそのままレビューの単位になる。

---

## 3. エンティティ台帳の項目（案）

[データモデル](../architecture/04-data.md) §3.3 の列を、そのまま項目にする。

| 項目 | 例（I3 品目） | データモデルでの列 |
|---|---|---|
| `id` / `name` | `I3` / 品目 | # / エンティティ |
| `layer` / `theme` / `kind` | リソース / 品目 / ゴールデン | 層 / （見出し） / 区分 |
| `owner_business` | マスタ管理が採番 | 決める（業務） |
| `source_of_truth` | ハブ | 正本 |
| `uses[]` | `{app: 販売, use: 読む, in_process: true, same_value: true}` を 2 件以上 | 使うアプリ |
| `history` / `scope` | 有効期間 / テナント | 履歴 / 範囲 |
| `terms[]` | 品目、商品 | （新規。業務用語への参照） |
| `depends_on[]` | Q-40（MDM にどこまで上げるか） | （本文の Q-NN） |
| `identity_needed` | true（同じ品目だと識別する必要がある） | （新規。データモデル §3.2 の問い） |
| `exception_reason` | 空（V3 の (a)・(b) に当たる行だけ必須） | （新規。(a) を満たさない理由、または複数のアプリが処理中に使うのに個別にした理由。データモデル §3.2 の 7 件の「値が別」「照会だけ」など） |

**`in_process`・`same_value`・`identity_needed` がデータモデルに無かった列だ。** データモデルでは本文で判断していた。データモデルで個別にした理由「値が別」（I7・I10・I12・P6 など）は `same_value: false` で表す。**`same_value: false` の行も、V3 の (b) に当たれば理由の記入が要る**（見落としを拾うため、あえて人に一言書かせる）。**この 3 項目でデータモデル §3.2 の判定をすべて表せるかは確かめていない**（[確認事項一覧](../verification-items.md) の AI-02-6）。

---

## 4. Skill と Subagent（案）

| 部品 | 役割 | 手元の資産 |
|---|---|---|
| Skill `knowledge-import` | データモデルの Markdown の表を YAML 台帳に変換する（G1 で 1 度） | 無し |
| Skill `model-gen` | 手順 1〜5 を通す。読む範囲を決め、data-architect に渡し、検査して PR を出す | 本リポジトリの `/company-erp` が近い形（L0〜L2・PR） |
| Skill `arch-gen` | データモデルの承認後に、アプリ構成と ADR を作る | 無し |
| Subagent `data-architect` | 台帳の差分・ER・DDL 案 | 本リポジトリにある（`.claude/agents/`） |
| Subagent `system-architect` | アプリ構成・イベント・API | 本リポジトリにある |
| Hooks（手元の検査） | PR を出す前に、手元で V1〜V8 を走らせる（Actions の `validate` と同じスクリプト） | 本リポジトリの L0（`review-erp-docs.sh` を手で実行）が近い形。Hooks にはしていない |
| L2 レビュー | 独立した文脈で採点する | `/company-erp` の L2 と同じ形 |

---

## 5. 機械検査 V1〜V8（案）

| # | 検査 | 何を見るか | 元になる決まり |
|---|---|---|---|
| V1 | 形式 | YAML が JSON Schema に合うか | §3 |
| V2 | 分類 | 全エンティティに層・主題・区分があるか | [データモデル](../architecture/04-data.md) §1 |
| V3 | **区分と根拠の両向き** | (a) 区分がゴールデンなら、`in_process` かつ `same_value` のアプリが 2 つ以上あるか。(b) 区分が個別なのに `in_process` のアプリが 2 つ以上あるか。(a) を満たさない行と (b) に当たる行は `exception_reason` が必須 | データモデル §3.2 |
| V4 | 参照の向き | 個別アプリのテーブルが、他のアプリのテーブルを直接参照していないか（ハブの ID 台帳を指す） | [データの置き場所と管理](../architecture/05-data-future.md) §2.1 |
| V5 | テナント | テナント範囲の表にテナントの列と行レベルセキュリティがあるか | データモデル §1.3、Q-03（分離水準） |
| V6 | 履歴 | 台帳の履歴の型と DDL の列（有効期間など）が合っているか | データの置き場所と管理 §2.3、Q-05（人事マスタの履歴） |
| V7 | 用語 | 表・列の名前が業務用語集にあるか（無ければ同じ PR に用語の追加があるか） | K1 |
| V8 | 未決と決定 | 未決（Q-NN）に依存する箇所に印があるか。決定済み（D-NN）と矛盾しないか | K6 |

**V1〜V3 は G1 で作れる**（YAML と台帳だけで判定できるため）。V4〜V6 は DDL が要るので G2、V7・V8 は用語集と決定の YAML ができてからだ。

---

## 6. GitHub の設定

Issue テンプレート・CODEOWNERS・ルールセット・Actions（validate / review / publish / sync）は [インプリメント設計「GitHub」](03-github.md) §3 にまとめた。本リポジトリでの実績も同じ表にある。

---

## 7. 人の役割

| 人 | 承認するもの | 見るところ |
|---|---|---|
| PM | 案件の範囲（Issue）、未決の決定 | Issue・`knowledge/decisions/` |
| データスチュワード | 台帳の差分（区分・正本・履歴） | `knowledge/model/`・`proposals/*/entities-diff.yaml` |
| アーキ担当 | アプリ構成・ADR・判定ルールの変更 | `knowledge/arch/`・`knowledge/rules/` |
| 業務の担当 | 業務用語・業務プロセス | `knowledge/business/` |

**誰がスチュワードになるかは未決**（[未決事項台帳](../open-questions.md) §4 の N14）。

---

## 8. 再現テスト（GrowthNow 自身で確かめる）

| | 中身 |
|---|---|
| 入力 | K2（[データモデル](../architecture/04-data.md) §1・§2.2）、K4（データモデル §3.2 の判定基準）、K5（[システム構成](../architecture/02-system.md) のアプリ一覧）、K1 の用語。**データモデル §3.3 の仕分け結果は渡さない** |
| させること | 63 エンティティの区分・正本・履歴を判定させる |
| 比べるもの | 手で書いたデータモデル §3.3。**ただしこの節自体が To-Be の想定**（購買・在庫が対象か（Q-31）、会計が中にあるか（Q-39）が未決）で、正解ではなく比較の基準 |
| 見るところ | 区分の一致の割合。食い違った行ごとに、知識が足りないのか、データモデルが間違っているのか |
| 合格の基準 | **決めていない**（N13: 再現テストの合格の基準） |

食い違いの中身が、**知識に書けていないこと**の一覧になる。データモデルを書いたときに本文で判断した「処理中か」などが、ここで表に出ると想定している。

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) — 何を作りたいか（AI 駆動開発のブループリント（図 A-10）・知識のメタモデル（図 A-11）・生成の流れ（図 A-12））
- [データモデル](../architecture/04-data.md) — 台帳の中身（63 エンティティ）と判定基準
- [インプリメント設計「GitHub」](03-github.md) — 承認と検査の設定
