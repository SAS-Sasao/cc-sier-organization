# 05 — データ管理の将来像（メタデータと MDM に使える AWS / GitHub / Claude）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | アーキテクチャ（将来像。v0.1 叩き台） |
| 文書 ID | **AR-05** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | —（将来像） |
| 対象 | [データアーキテクチャ](04-data.md)で仕分けたデータを、**意味（メタデータ）も含めてどう管理し、人と AI エージェントが同じ定義で使えるようにするか** |
| 決めたいこと | どの製品・サービスを、いつから使う候補にするか。**決定ではありません** |
| 関連 | [04 データアーキテクチャ](04-data.md) / [03 インフラ構成](03-infrastructure.md) / [未決事項台帳](../open-questions.md) |

> **この文書の出発点は、re:Invent 2026 前後に一般提供が始まった AWS の 2 つの機能です**（Glue Data Catalog の業務文脈と、AWS Context）。
> 紹介記事 2 本と AWS の公式ドキュメントを原文で読んで書きました（§10）。**どの製品も手元で動かしていません。**

---

## 0. 先に結論

1. **MDM とメタデータ管理は別の仕事です。** MDM は「値の正本」（この品目の正式名称は何か）、メタデータ管理は「意味の正本」（「純売上」とは何か、どのテーブルを使うべきか、誰が決めるか）を扱います。[04](04-data.md) は前者を整理しました。本書は後者を足して、2 つをつなぎます
2. **中心の候補は AWS Glue Data Catalog です。** 自動検出・業務文脈（用語集・フォーム・参照リンク）・検索は 2026-11-29 に一般提供が始まりました（商用 32 リージョン）。**Aurora のテーブルの中身（列・キー・制約・行レベルセキュリティの設定）を取り込む部分はプレビュー**で、東京を含む 9 リージョンが対象です。04 の表の列（区分・決める人・正本・履歴）は、そのままフォームの項目にできると想定しています（§4）
3. **AI エージェントへの橋渡しは 2 通りあります。** Claude Code が Glue の検索 API を直接呼ぶ形（re:Invent のデモの形）と、AWS Context を MCP でつなぐ形です。**AWS Context は東京リージョンで提供されていません**（2026-12-01 時点で 3 リージョンのみ）。顧客のデータの置き場所を東京に限るなら、当面は前者が候補です。**ただし、Glue の検索 API が東京で使えることが前提で、これは確認できていません**（§9 の 2）
4. **定義の原本は GitHub に置くのがよいと考えます。** 用語集とデータの約束ごとをファイルにし、PR で承認し、Actions でカタログへ反映します。Glue の参照リンクは Git の文書を指せることを公式ドキュメントで確認しました
5. **名寄せには AWS Entity Resolution が候補になります**（ルールや機械学習で同じ相手を結ぶ）。ただし東京で使えるかは確認できていません
6. **これらは「開発・運用する側」の道具です。顧客ごとの業務用語は別に考える必要があります。** Glue の既定のカタログは AWS アカウント × リージョンに 1 つで（外部のカタログは追加できる）、GrowthNow は 1 つの DB を多数のテナントで共有します。テナントごとに見える範囲を分けられるかは確認していません。顧客が自分の言葉で指標を定義する仕組みは、製品の中に作ることになると想定しています（Q-06）

---

## 1. 言葉の整理

### 1.1 MDM とメタデータ管理

| | MDM（マスタデータ管理） | メタデータ管理 |
|---|---|---|
| 扱うもの | **値**。取引先・品目・従業員の 1 件ずつ | **意味**。テーブル・列・指標が何を表すか |
| 問い | この取引先の正式名称は何か。同じ相手はどれか | 「純売上」とは何か。どのテーブルを使えば正しいか |
| 正本 | ハブ（`hub` スキーマ。[04](04-data.md) §3） | **未定**（本書の提案は GitHub。§5.1・N7） |
| 決める人 | マスタ管理・人事・経理など（04 の「決める」の列） | データスチュワード（業務に詳しい人） |
| 失敗すると | 名称や税区分がアプリごとにずれる | **同じ「売上」が画面と帳票で違う数字になる**（メタデータドリフト） |

re:Invent 2026 のセッション（ANT313）は、ツールごとに定義を持つうちに「売上」の意味がずれていく状態を**メタデータドリフト**と呼んでいました（§10 の記事 2）。

### 1.2 メタデータの 4 種類

| 種類 | 中身 | GrowthNow での例 |
|---|---|---|
| テクニカル | テーブル・列・型・制約 | `hub` スキーマの品目のテーブルの列と、行レベルセキュリティの設定 |
| ビジネス | 業務上の名前・定義・所有者・使ってよい用途 | 「このテーブルはゴールデンマスタ。決めるのはマスタ管理。照会は基準日を付ける」 |
| リネージ | どの入力からどの処理で作られたか | 受注 → 仕訳ゲートウェイ → 仕訳。分析基盤の売上の列がどの列から来たか |
| 参照リンク | 定義や集計手順を書いた文書の場所 | [04](04-data.md) §4.1、純売上を出す見本の SQL |

分け方は ANT313 の説明に従いました。

---

## 2. 将来像の全体図

<!-- diagram:a-07 -->

<svg viewBox="0 0 1180 612" role="img" aria-label="データ管理の将来像。GitHub に用語集・データの約束ごと・スキーマの定義を置き、PR でスチュワードが承認する。GitHub Actions が検査して、AWS Glue Data Catalog に用語・フォーム・参照リンクを書き込み、Aurora にスキーマを適用する。Glue Data Catalog は Aurora と分析基盤から資産を自動で取り込み（Aurora のテーブルの中身はプレビュー）、用語集・フォーム・参照リンク・リネージ・システムテーブルを持つ。参照リンクは GitHub の文書を指す。人はコンソールと SQL で、Claude Code は Skill を読んで検索 API で同じカタログを使う。AWS Context は東京リージョンで提供されていないため破線。AWS Entity Resolution は名寄せの候補を出す役で、東京で使えるかは未確認。顧客向けの用語・指標は製品の画面に別に持つ。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA7" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA7" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="22" font-size="12.5" font-weight="700" fill="var(--accent2)">定義の原本は GitHub、意味の台帳は Glue Data Catalog、値の正本は Aurora のハブ。人も AI も同じカタログを見る</text>
  <rect x="20" y="60" width="240" height="262" rx="12" fill="none" stroke="var(--border2)" stroke-width="1.3"/>
  <text x="34" y="80" font-size="11.5" font-weight="700" fill="var(--text)">GitHub — 定義の原本</text>
  <rect x="34" y="92" width="212" height="50" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="140.0" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">用語集</text><text x="140.0" y="132" text-anchor="middle" font-size="9.8" fill="var(--text)">Markdown（純売上・ゴールデンマスタ…）</text>
  <rect x="34" y="152" width="212" height="50" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="140.0" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">データの約束ごと</text><text x="140.0" y="192" text-anchor="middle" font-size="9.8" fill="var(--text)">YAML（04 の区分・決める人・正本）</text>
  <rect x="34" y="212" width="212" height="50" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="140.0" y="234" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">スキーマの定義</text><text x="140.0" y="252" text-anchor="middle" font-size="9.8" fill="var(--text)">マイグレーション</text>
  <rect x="34" y="274" width="212" height="34" rx="17" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="140" y="295" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">PR で承認（CODEOWNERS = スチュワード）</text>
  <rect x="284" y="150" width="150" height="60" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="359.0" y="172" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">GitHub Actions</text><text x="359.0" y="190" text-anchor="middle" font-size="9.8" fill="var(--text)">検査して反映する</text>
  <path d="M246,117 H264 V170 H280" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <path d="M246,177 H280" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <path d="M246,237 H264 V190 H280" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <rect x="490" y="44" width="400" height="290" rx="12" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8" filter="url(#shA7)"/>
  <text x="506" y="66" font-size="12.5" font-weight="700" fill="var(--text)">AWS Glue Data Catalog — 意味の台帳</text>
  <text x="506" y="82" font-size="9.5" fill="var(--muted)">業務文脈・検索は一般提供（32 リージョン。東京は未確認）</text>
  <rect x="506" y="96" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="595" y="122" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">資産（自動検出）</text>
  <text x="595" y="141" text-anchor="middle" font-size="9.6" fill="var(--muted)">Aurora の列・制約はプレビュー</text>
  <rect x="694" y="96" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="783" y="122" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">用語集</text>
  <text x="783" y="141" text-anchor="middle" font-size="9.6" fill="var(--muted)">業務の言葉と定義</text>
  <rect x="506" y="172" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="595" y="198" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">フォーム</text>
  <text x="595" y="217" text-anchor="middle" font-size="9.6" fill="var(--muted)">区分・決める人・正本</text>
  <rect x="694" y="172" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="783" y="198" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">参照リンク</text>
  <text x="783" y="217" text-anchor="middle" font-size="9.6" fill="var(--muted)">Git の 04-data.md・見本 SQL</text>
  <rect x="506" y="248" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="595" y="274" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">リネージ</text>
  <text x="595" y="293" text-anchor="middle" font-size="9.6" fill="var(--muted)">どこから作られたか</text>
  <rect x="694" y="248" width="178" height="62" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1"/>
  <text x="783" y="274" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">システムテーブル</text>
  <text x="783" y="293" text-anchor="middle" font-size="9.6" fill="var(--muted)">SQL で登録漏れを点検</text>
  <path d="M434,180 H486" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <text x="460" y="172" text-anchor="middle" font-size="9.5" fill="var(--muted)">書き込む</text>
  <path d="M790,44 V36 H140 V56" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#arA7)"/>
  <text x="470" y="32" text-anchor="middle" font-size="9.5" fill="var(--muted)">参照リンクは GitHub の文書を指す</text>
  <text x="930" y="58" font-size="11.5" font-weight="700" fill="var(--text)">使う側</text>
  <rect x="930" y="68" width="230" height="62" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.5" filter="url(#shA7)"/><text x="1045.0" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">人（スチュワード・分析者）</text><text x="1045.0" y="108" text-anchor="middle" font-size="9.8" fill="var(--text)">コンソール・Athena の SQL</text>
  <rect x="930" y="146" width="230" height="62" rx="10" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.5" filter="url(#shA7)"/><text x="1045.0" y="168" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">Claude Code + Skill</text><text x="1045.0" y="186" text-anchor="middle" font-size="9.8" fill="var(--text)">SearchAssets → GetAsset → 照会</text><text x="1045.0" y="201" text-anchor="middle" font-size="9.2" fill="var(--muted)">re:Invent のデモの形（東京は未確認）</text>
  <rect x="930" y="224" width="230" height="62" rx="10" fill="none" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="6 4"/><text x="1045.0" y="246" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">AWS Context（MCP）</text><text x="1045.0" y="264" text-anchor="middle" font-size="9.8" fill="var(--text)">コンテキストグラフ・出典つきの答え</text>
  <rect x="1058" y="276" width="96" height="20" rx="10" fill="var(--warn)"/>
  <text x="1106" y="290" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">東京は未提供</text>
  <path d="M890,99 H926" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <path d="M890,177 H926" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <path d="M890,255 H926" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#arA7)"/>
  <rect x="20" y="372" width="1140" height="150" rx="12" fill="none" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="34" y="392" font-size="11.5" font-weight="700" fill="var(--text)">データ — 値の正本（AWS・東京を想定）</text>
  <rect x="34" y="410" width="212" height="92" rx="10" fill="none" stroke="var(--accent)" stroke-width="1.5" stroke-dasharray="6 4"/><text x="140.0" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">AWS Entity Resolution</text><text x="140.0" y="450" text-anchor="middle" font-size="9.8" fill="var(--text)">名寄せの候補を出す</text><text x="140.0" y="465" text-anchor="middle" font-size="9.2" fill="var(--muted)">承認してからハブへ（東京は未確認）</text>
  <rect x="296" y="410" width="270" height="92" rx="10" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.5" filter="url(#shA7)"/><text x="431.0" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text><text x="431.0" y="450" text-anchor="middle" font-size="9.8" fill="var(--text)">hub / sales / production / hcm / ext</text><text x="431.0" y="465" text-anchor="middle" font-size="9.2" fill="var(--muted)">04 の仕分けどおり</text>
  <rect x="606" y="410" width="270" height="92" rx="10" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.5" filter="url(#shA7)"/><text x="741.0" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">S3・Iceberg・Redshift</text><text x="741.0" y="450" text-anchor="middle" font-size="9.8" fill="var(--text)">分析基盤（Q-32）</text><text x="741.0" y="465" text-anchor="middle" font-size="9.2" fill="var(--muted)">Lake Formation で権限・Data Quality で検査</text>
  <rect x="916" y="410" width="230" height="92" rx="10" fill="none" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="6 4"/><text x="1031.0" y="432" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">製品の画面（顧客向け）</text><text x="1031.0" y="450" text-anchor="middle" font-size="9.8" fill="var(--text)">テナントごとの用語・指標</text><text x="1031.0" y="465" text-anchor="middle" font-size="9.2" fill="var(--muted)">Q-06・N8。カタログとは別</text>
  <path d="M246,456 H292" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#arA7)"/>
  <path d="M359,210 V406" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <text x="367" y="300" text-anchor="start" font-size="9.5" fill="var(--muted)">スキーマを適用</text>
  <path d="M520,410 V338" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <text x="528" y="360" text-anchor="start" font-size="9.5" fill="var(--muted)">自動検出</text>
  <path d="M720,410 V338" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA7)"/>
  <text x="728" y="360" text-anchor="start" font-size="9.5" fill="var(--muted)">自動検出</text>
  <rect x="20" y="548" width="22" height="16" rx="5" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.4"/>
  <text x="50" y="560" font-size="10.5" fill="var(--text)">GitHub ／ 人</text>
  <rect x="170" y="548" width="22" height="16" rx="5" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="200" y="560" font-size="10.5" fill="var(--text)">AWS</text>
  <rect x="320" y="548" width="22" height="16" rx="5" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="350" y="560" font-size="10.5" fill="var(--text)">Claude ／ 製品</text>
  <rect x="470" y="548" width="22" height="16" rx="5" fill="none" stroke="var(--muted)" stroke-dasharray="4 3"/>
  <text x="500" y="560" font-size="10.5" fill="var(--text)">破線 = 候補・未提供・別の仕組み</text>
  <text x="20" y="588" font-size="10" fill="var(--muted)">どれも決定ではない。段階 1（GitHub と Claude Code）はクラウドの選定（Q-20）を待たずに始められる</text>
</svg>

<!-- /diagram:a-07 -->

| 層 | 置くもの | 役割 |
|---|---|---|
| **原本**（GitHub） | 用語集（Markdown）、データの約束ごと（YAML。04 の区分・決める人・正本）、スキーマの定義 | 定義を変えるときは PR を出し、スチュワードが承認する |
| **反映**（GitHub Actions） | 検査と書き込みの処理 | 原本を検査し、Glue へ用語・フォーム・参照リンクを書き込む。DB へはスキーマを適用する |
| **データ**（AWS） | Aurora（`hub` ほか）、S3・Iceberg・Redshift（分析） | 値の正本。04 の仕分けどおり |
| **カタログ**（Glue Data Catalog） | 自動で取り込まれた資産、用語集、フォーム、参照リンク、リネージ、システムテーブル | 人と AI が「どのデータを、どの意味で使うか」を探す場所 |
| **使う側** | スチュワード・分析者、Claude Code、AWS Context（将来） | 同じカタログを見る |

---

## 3. 使える製品・サービスの一覧

**「確認」の列**: ◎ = 公式ドキュメントまたは発表を原文で読んだ ／ ○ = 紹介記事だけで確認 ／ △ = 一般的な知識で、最新の仕様を確かめていない。
**「判断」の列は案です。**

### 3.1 AWS

| 製品・機能 | 何をするか | GrowthNow での使い道 | 状態 | 確認 | 判断（案） |
|---|---|---|---|---|---|
| **Glue Data Catalog 自動検出** | アカウント・リージョン単位で有効にすると、対象サービスのリソースを資産として取り込む。**Aurora はテーブル単位で、列・キー・制約・インデックス・行レベルセキュリティの設定を含む** | `hub`・`sales` などのスキーマのテーブルを、手で登録せずにカタログへ載せる | 一般提供（2026-11-29、32 リージョン）。**ただし Aurora PostgreSQL のスキーマ情報（テーブル・列など）はプレビュー**（東京を含む 9 リージョン） | ◎ | **試す**（段階 2。一般提供を待つ） |
| **Glue 業務文脈**（用語集・フォーム・参照リンク） | 資産に業務の用語・定型の項目・手順書へのリンクを付ける | 04 の区分・決める人・正本をフォームに、用語を用語集に、04 本文を参照リンクにする（§4） | 同上 | ◎ | **試す**（段階 2） |
| **Glue セマンティック検索** | 物理名でなく業務の言葉で資産を探す | 「品目の正式名称」で `hub` の版のテーブルが見つかるようにする | 同上 | ◎ | 試す（段階 2） |
| **Glue リネージ** | ジョブ・テーブル・列のつながりをグラフにする。OpenLineage 形式で dbt・Airflow なども取り込める | 分析基盤の売上がどの伝票から来たかを追う（Q-32 で選ぶ道具しだい） | 記事 2 で説明あり。一般提供かは未確認（リネージのシステムテーブルがあることは公式で確認） | ○（記事 2） | 待つ（Q-32 の後） |
| **Glue システムテーブル** | カタログの登録内容とリネージを、読み取り専用の Iceberg テーブルとして SQL で読める | **「フォームが付いていないテーブル」をSQL で抜き出し、スチュワードの作業リストにする** | 一般提供 | ◎ | 試す（段階 2） |
| **AWS Context** | Glue・S3・Aurora などを束ねた「コンテキストグラフ」を作り、エージェントへ MCP で渡す。答えに出典を付け、利用者の権限の範囲だけを見せる | 社内の AI エージェントが、04 の定義どおりに照会・集計する | 一般提供（2026-12-01）。**us-east-1 / us-west-2 / eu-west-1 のみ** | ◎ | **待つ**（東京での提供と、データを国外に出してよいかの判断が先） |
| **Bedrock ナレッジベース** | S3 の文書を検索できるようにする。AWS Context は文書をこれ経由で取り込む | 用語集の Markdown をエージェントに読ませる | 一般提供（提供状況は公式で確かめていない） | ◎（AWS Context からの接続手順のみ） | AWS Context と一緒に判断 |
| **AWS Entity Resolution** | ルール・機械学習・外部データ事業者で、別々に登録された同じ相手を結ぶ。店舗ごとに違う商品コードも結べるとされる | 移行時と運用中の**名寄せ候補**を出す。承認してからハブに登録する | 一般提供 | ◎（概要のみ） | 試す（段階 3。**東京で使えるかは未確認**） |
| **Lake Formation** | 分析側のデータへの権限を、タグで付ける | 分析基盤で個人情報の列を見せる人を絞る | 一般提供 | ◎（概要のみ） | Q-32 と一緒に判断 |
| **Glue Data Quality** | データに検査の規則をかけ、結果を残す | 「全社 ID が空の行が無いか」「有効期間が重なっていないか」を定期的に検査する | 一般提供 | ◎（概要のみ） | 待つ（対象は分析側のデータ。Aurora に直接かけられるかは未確認） |
| Amazon DataZone / SageMaker のカタログ | データの公開・購読・承認の仕組みを持つカタログ | Glue の業務文脈と役割が重なる | 一般提供 | ◎（DataZone の概要のみ） | **保留**。Glue の新機能との使い分けを確かめていない |
| EventBridge スキーマレジストリ | イベントの形を登録する | 送るイベント（受注確定など）の形を管理する | 一般提供 | ◎（概要のみ） | 待つ（Q-33 / Q-34 の後） |

### 3.2 GitHub

| 機能 | 何をするか | GrowthNow での使い道 | 確認 | 判断（案） |
|---|---|---|---|---|
| **リポジトリ（定義の原本）** | ファイルとして版を残す | 用語集・データの約束ごと（YAML）・スキーマの定義を置く。**誰がいつ何を変えたかが残る** | △ | **採る**（段階 1） |
| **PR と CODEOWNERS** | 変更を承認する人を、ファイルの場所ごとに決める | **定義の変更をスチュワードの承認にする**。例: 取引先の定義は営業とマスタ管理、勘定科目は経理 | △ | **採る**（段階 1） |
| **Actions** | PR やマージをきっかけに処理を動かす | 原本を検査する（04 の区分の値が正しいか、決める人が空でないか）。マージ後に Glue へ書き込む | △ | 採る（検査は段階 1、Glue への書き込みは段階 2） |
| **Issues / Projects** | 依頼と進み具合を管理する | マスタの追加・変更の申請を受け付ける（04 の「申請 → 承認」）。**製品の画面で受けるかと比べる必要がある** | △ | 保留 |

本リポジトリの運用（PR・レビュー・Actions での検査）が、そのまま下敷きになります。

### 3.3 Claude

| 機能 | 何をするか | GrowthNow での使い道 | 確認 | 判断（案） |
|---|---|---|---|---|
| **Claude Code + Agent Skills** | 手順を書いたファイルを読み込ませ、その手順で道具を使わせる | 「カタログの引き方」を Skill にする。re:Invent のデモも、Claude Code が Skill を読んでから Glue の検索 API を呼んでいた | ○（記事 2） | **試す**（段階 1 から） |
| **MCP** | 外部の道具を Claude につなぐ共通の手順 | AWS Context や GitHub をつなぐ。**AWS Context の応答が Claude Code の出力上限を超えた例がある**（記事 1。63,625 字） | ○（記事 1） | AWS Context と一緒に判断 |
| **hooks** | 決まった操作の前後に検査を差し込む | 用語集にない言葉を設計書に書いたら警告する、など | △ | 試す |
| **Claude Agent SDK** | 自前のエージェントを組む | スチュワードの手伝い役（テーブルの説明の下書き、名寄せ候補の確認、フォームの空欄探し） | △ | 段階 3 |
| **Claude（Bedrock 経由）** | AWS の中から Claude を呼ぶ | 製品に組み込む AI がデータを AWS の外に出さずに済む | △ | **東京で必要なモデルが使えるかは未確認**（[03](03-infrastructure.md) §11 の 4） |

---

## 4. 04 の整理をカタログに載せるとどう見えるか

<!-- diagram:a-08 -->

<svg viewBox="0 0 1120 560" role="img" aria-label="04 の 1 行がカタログでどう見えるか。品目 I3 を例に、04 の表の区分・決める人・正本・使うアプリ・履歴・範囲を、Glue Data Catalog の資産 hub.item_version（Aurora から自動検出したテーブル。この取り込みはプレビュー。名前は仮）のフォーム「MDM 台帳」の項目に写す。列・制約・行レベルセキュリティの設定は自動で入る。04 の用語は用語集に、判定の理由と照会の規則はGitHub の 04-data.md と見本の SQL への参照リンクにする。リネージはハブの API から分析基盤までをつなぐ。" style="width:100%;height:auto;min-width:min(100%,918px);max-width:1120px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--accent2)">04 の表の列は、そのままカタログのフォームと用語になる（品目 I3 の例。テーブル名は仮）</text>
  <rect x="20" y="44" width="300" height="490" rx="12" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="36" y="68" font-size="12" font-weight="700" fill="var(--text)">04 §3.3 の 1 行（I3 品目）</text>
  <rect x="34" y="84" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="99" font-size="9.5" fill="var(--muted)">区分</text>
  <text x="44" y="114" font-size="11" font-weight="700" fill="var(--text)">ゴールデン</text>
  <rect x="34" y="132" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="147" font-size="9.5" fill="var(--muted)">決める（業務）</text>
  <text x="44" y="162" font-size="11" font-weight="700" fill="var(--text)">マスタ管理が採番</text>
  <rect x="34" y="180" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="195" font-size="9.5" fill="var(--muted)">正本</text>
  <text x="44" y="210" font-size="11" font-weight="700" fill="var(--text)">ハブ</text>
  <rect x="34" y="228" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="243" font-size="9.5" fill="var(--muted)">使うアプリ</text>
  <text x="44" y="258" font-size="11" font-weight="700" fill="var(--text)">全アプリ</text>
  <rect x="34" y="276" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="291" font-size="9.5" fill="var(--muted)">履歴</text>
  <text x="44" y="306" font-size="11" font-weight="700" fill="var(--text)">有効期間</text>
  <rect x="34" y="324" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="339" font-size="9.5" fill="var(--muted)">範囲</text>
  <text x="44" y="354" font-size="11" font-weight="700" fill="var(--text)">テナント</text>
  <rect x="34" y="372" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="387" font-size="9.5" fill="var(--muted)">用語（04 §8）</text>
  <text x="44" y="402" font-size="11" font-weight="700" fill="var(--text)">ゴールデンマスタ・全社 ID</text>
  <rect x="34" y="420" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="435" font-size="9.5" fill="var(--muted)">判定の理由（§3.2・§4）</text>
  <text x="44" y="450" font-size="11" font-weight="700" fill="var(--text)">本文</text>
  <rect x="34" y="468" width="272" height="36" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="44" y="483" font-size="9.5" fill="var(--muted)">照会の規則（§5.2）</text>
  <text x="44" y="498" font-size="11" font-weight="700" fill="var(--text)">基準日を付ける</text>
  <rect x="420" y="44" width="680" height="490" rx="14" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8" filter="url(#shA8)"/>
  <text x="440" y="72" font-size="13.5" font-weight="700" fill="var(--text)">hub.item_version</text>
  <text x="610" y="72" font-size="10" fill="var(--muted)">資産の種類 amazon.rds::Table（Aurora から自動検出。プレビュー）</text>
  <text x="440" y="92" font-size="10" fill="var(--text)">説明: 全社品目の属性。有効期間つきの版。<tspan font-weight="700">販売価格・部品表はここに無い</tspan>（各アプリ）</text>
  <rect x="436" y="106" width="648" height="196" rx="9" fill="var(--bg2)" stroke="var(--border)"/><text x="450" y="125" font-size="10.5" font-weight="700" fill="var(--accent)">フォーム「MDM 台帳」（スチュワードが入れる）</text>
  <text x="454" y="148" font-size="10" fill="var(--muted)">区分</text>
  <rect x="570" y="136" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="150" font-size="10.5" font-weight="700" fill="var(--text)">ゴールデンマスタ</text>
  <text x="454" y="175" font-size="10" fill="var(--muted)">スチュワード</text>
  <rect x="570" y="163" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="177" font-size="10.5" font-weight="700" fill="var(--text)">マスタ管理</text>
  <text x="454" y="202" font-size="10" fill="var(--muted)">正本</text>
  <rect x="570" y="190" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="204" font-size="10.5" font-weight="700" fill="var(--text)">ハブ（hub スキーマ）</text>
  <text x="454" y="229" font-size="10" fill="var(--muted)">使うアプリ</text>
  <rect x="570" y="217" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="231" font-size="10.5" font-weight="700" fill="var(--text)">全アプリ</text>
  <text x="454" y="256" font-size="10" fill="var(--muted)">履歴</text>
  <rect x="570" y="244" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="258" font-size="10.5" font-weight="700" fill="var(--text)">有効期間</text>
  <text x="454" y="283" font-size="10" fill="var(--muted)">範囲</text>
  <rect x="570" y="271" width="230" height="20" rx="5" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="578" y="285" font-size="10.5" font-weight="700" fill="var(--text)">テナント</text>
  <text x="820" y="154" font-size="9.5" fill="var(--muted)">自動で入るもの（プレビュー）</text>
  <text x="820" y="176" font-size="10" fill="var(--text)">・列・型・主キー・外部キー</text>
  <text x="820" y="196" font-size="10" fill="var(--text)">・制約・インデックス</text>
  <text x="820" y="216" font-size="10" fill="var(--text)">・行レベルセキュリティの設定</text>
  <rect x="436" y="312" width="648" height="58" rx="9" fill="var(--bg2)" stroke="var(--border)"/><text x="450" y="331" font-size="10.5" font-weight="700" fill="var(--accent)">用語集</text>
  <rect x="454" y="340" width="106" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)"/>
  <text x="507.0" y="354" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ゴールデンマスタ</text>
  <rect x="568" y="340" width="73" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)"/>
  <text x="604.5" y="354" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">全社 ID</text>
  <rect x="649" y="340" width="40" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)"/>
  <text x="669.0" y="354" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">品目</text>
  <rect x="697" y="340" width="62" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)"/>
  <text x="728.0" y="354" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">有効期間</text>
  <rect x="436" y="380" width="648" height="74" rx="9" fill="var(--bg2)" stroke="var(--border)"/><text x="450" y="399" font-size="10.5" font-weight="700" fill="var(--accent)">参照リンク（AI エージェントが読む）</text>
  <text x="454" y="420" font-size="10.5" fill="var(--text)">・GitHub の docs/erp/architecture/04-data.md（§3.2 判定の理由・§4.1 属性の割り振り）</text>
  <text x="454" y="440" font-size="10.5" fill="var(--text)">・基準日を付けて版を引く見本の SQL</text>
  <rect x="436" y="464" width="648" height="50" rx="9" fill="var(--bg2)" stroke="var(--border)"/><text x="450" y="483" font-size="10.5" font-weight="700" fill="var(--accent)">リネージ</text>
  <text x="454" y="502" font-size="10.5" fill="var(--text)">ハブの API → hub.item_version → 分析基盤の品目（取り込みの方式は Q-32）</text>
  <path d="M306,102 H360 V146 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,150 H374 V173 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,198 H388 V200 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,246 H360 V227 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,294 H374 V254 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,342 H388 V281 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,390 H360 V350 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,438 H374 V416 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
  <path d="M306,486 H388 V436 H446" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA8)" stroke-opacity="0.7"/>
</svg>

<!-- /diagram:a-08 -->

| 04 の項目 | カタログでの表現 | 補足 |
|---|---|---|
| 区分（ゴールデン / 共通コード / 共通トランザクション / 個別） | **フォーム**「MDM 台帳」の項目 | 選択肢を固定する |
| 決める（業務） | フォームの項目（スチュワード） | ANT313 のデモでは「所有者」をフォームに入れていた |
| 正本・使うアプリ・履歴・範囲 | フォームの項目 | 履歴は 04 §3.3 の値に揃える（「有効期間 / 有効期間 + 遡及訂正 / 追記のみ」など） |
| ゴールデンマスタ・名寄せ・全社 ID などの用語 | **用語集** | [04](04-data.md) §8 が元になる。業務用語は入門の用語集（例: [入門 33 生産管理の用語集](../basics/33-seisan-yogo.md)）も使える |
| 判定の理由（04 §3.2）、属性の割り振り（04 §4） | **参照リンク**（GitHub の 04-data.md を指す） | 文書を写さず、リンクで指す |
| 間違えやすいテーブル | 資産の**説明**に「使ってよい用途」を書く | ANT313 では、間違えて使いそうなデータにも説明を書いていた |
| 照会の規則（基準日を付ける） | 参照リンク（見本の SQL） | エージェントが規則どおりに SQL を組めるようにする |
| 登録漏れの点検 | **システムテーブルへの SQL** | フォームが付いていない `hub` のテーブルを一覧にする |

**テーブル名は例です。** `hub` スキーマの物理設計はまだありません。

---

## 5. 段階 — いつ何を使うか

<!-- diagram:a-09 -->

<svg viewBox="0 0 1100 404" role="img" aria-label="データ管理の段階。段階 1（要件定義中）は GitHub に用語集と約束ごとの YAML を置き、Actions で検査し、Claude Code の Skill で読む。AWS は使わない。段階 2（検証環境）は Actions から Glue Data Catalog へ書き込み、自動検出と業務文脈、システムテーブルでの点検を使い、Claude Code の Skill から Glue の検索 API を呼ぶ。段階 3（本番・製品機能）は条件つきで、Entity Resolution での名寄せ、東京で提供された後の AWS Context、スチュワード補助のエージェント、顧客向けの用語・指標を検討する。" style="width:100%;height:auto;min-width:min(100%,902px);max-width:1100px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA9" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA9" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">段階 1 は GitHub と Claude Code だけで始められる。AWS の製品は段階 2 から（Q-20 の後）</text>
  <rect x="154" y="40" width="304" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="306.0" y="58" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">段階 1</tspan>　要件定義中（〜1 月）</text>
  <rect x="466" y="40" width="304" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="618.0" y="58" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">段階 2</tspan>　検証環境</text>
  <rect x="778" y="40" width="304" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="930.0" y="58" text-anchor="middle" font-size="11.5" fill="var(--text)"><tspan font-weight="700">段階 3</tspan>　本番・製品機能</text>
  <rect x="20" y="74" width="1060" height="86" rx="10" fill="none" stroke="var(--border)"/>
  <rect x="20" y="74" width="118" height="86" rx="10" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.4"/>
  <text x="79" y="122.0" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">GitHub</text>
  <rect x="160" y="86" width="284" height="28" rx="8" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.3"/>
  <text x="170" y="104" font-size="10.5" font-weight="700" fill="var(--text)">用語集・約束ごとの YAML</text>
  <rect x="160" y="122" width="284" height="28" rx="8" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.3"/>
  <text x="170" y="140" font-size="10.5" font-weight="700" fill="var(--text)">PR + CODEOWNERS で承認・Actions で検査</text>
  <rect x="472" y="86" width="284" height="28" rx="8" fill="var(--bg3)" stroke="var(--text)" stroke-width="1.3"/>
  <text x="482" y="104" font-size="10.5" font-weight="700" fill="var(--text)">Actions から Glue へ書き込み</text>
  <rect x="784" y="86" width="284" height="28" rx="8" fill="none" stroke="var(--text)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="104" font-size="10.5" font-weight="400" fill="var(--text)">申請の受付を Issues か画面か</text>
  <rect x="20" y="168" width="1060" height="86" rx="10" fill="none" stroke="var(--border)"/>
  <rect x="20" y="168" width="118" height="86" rx="10" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="79" y="216.0" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">AWS</text>
  <text x="166" y="198" font-size="10.5" fill="var(--muted)">（使わない）</text>
  <rect x="472" y="180" width="284" height="28" rx="8" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="482" y="198" font-size="10.5" font-weight="700" fill="var(--text)">Glue 自動検出・業務文脈</text>
  <rect x="472" y="216" width="284" height="28" rx="8" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="482" y="234" font-size="10.5" font-weight="700" fill="var(--text)">システムテーブルで点検</text>
  <rect x="784" y="180" width="284" height="28" rx="8" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="198" font-size="10.5" font-weight="400" fill="var(--text)">Entity Resolution で名寄せ</text>
  <rect x="784" y="216" width="284" height="28" rx="8" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="234" font-size="10.5" font-weight="400" fill="var(--text)">AWS Context（東京提供後）</text>
  <rect x="20" y="262" width="1060" height="86" rx="10" fill="none" stroke="var(--border)"/>
  <rect x="20" y="262" width="118" height="86" rx="10" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <text x="79" y="310.0" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">Claude</text>
  <rect x="160" y="274" width="284" height="28" rx="8" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/>
  <text x="170" y="292" font-size="10.5" font-weight="700" fill="var(--text)">Claude Code の Skill で YAML を読む</text>
  <rect x="472" y="274" width="284" height="28" rx="8" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/>
  <text x="482" y="292" font-size="10.5" font-weight="700" fill="var(--text)">Skill で Glue の検索 API</text>
  <rect x="784" y="274" width="284" height="28" rx="8" fill="none" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="292" font-size="10.5" font-weight="400" fill="var(--text)">スチュワード補助のエージェント</text>
  <rect x="784" y="310" width="284" height="28" rx="8" fill="none" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="794" y="328" font-size="10.5" font-weight="400" fill="var(--text)">顧客向けの用語・指標（Q-06）</text>
  <text x="20" y="372" font-size="10" fill="var(--muted)">破線 = 条件つき（東京での提供・費用の試算・Q-06 などが先）。時期はすべて案で、合意していない</text>
</svg>

<!-- /diagram:a-09 -->

| 段階 | 時期（案） | やること | 前提 |
|---|---|---|---|
| **1** | 要件定義中（〜1 月） | 04 の表を YAML にして GitHub に置く。PR と CODEOWNERS で承認し、Actions で検査する。Claude Code の Skill から読む | **N7**（定義の原本を GitHub に置くか。12/26）。クラウドの選定（Q-20）は要らない |
| **2** | 検証環境 | Glue の自動検出を有効にし、Actions からフォーム・用語・参照リンクを書き込む。システムテーブルで登録漏れを点検する | Q-20（AWS）、Glue の業務文脈・検索が東京で使えること（未確認）、**Aurora のスキーマ情報の一般提供**（いまはプレビュー） |
| **3** | 本番・製品機能 | Entity Resolution で名寄せ候補を出す。AWS Context でエージェントに渡す。顧客向けの用語集・指標定義を製品に載せる | 東京での提供、費用の試算、Q-06 |

**段階 1 はクラウドの選定（Q-20）を待たずに始められます**（N7 で GitHub を原本にすると決めれば）。 原本が GitHub にあれば、後でどのカタログを選んでも書き込み先を変えるだけで済みます。

### 5.1 定義の原本をどこに置くか（N7）

**判断の行は案です。** N7 で決めます。

| 観点 | **A GitHub を原本にする** | B Glue Data Catalog を原本にする | C 製品の DB を原本にする |
|---|---|---|---|
| 承認の履歴 | **PR とレビューで残る**。差分が読める | 変更の記録は残るが、承認の流れは別に作る必要がある（未確認） | 自前で作る |
| クラウドの選定（Q-20）への依存 | **無い**。段階 1 から始められる | AWS に決まるまで始められない | 製品の設計が固まるまで始められない |
| AI から読めるか | Claude Code がファイルを直接読める。Glue へは参照リンクで渡せる | 検索 API・AWS Context から読める | 読む仕組みを自前で作る |
| 業務の人が直せるか | **Markdown・YAML を直す必要がある**。人を選ぶ | コンソールの画面で直せる | 画面を作れば直せる |
| テナントごとの拡張 | 向かない（製品共通の定義用） | 向かないと想定（§6.2） | **向く**（`ext` と並べられる） |
| 判断 | **推奨（製品共通の定義）** | 採らない。原本にすると Q-20 待ちになり、承認の流れも作り直しになる。**写し（台帳）として使う** | 採らない（製品共通の定義には）。**顧客ごとの用語・指標の原本としては有力**（N8） |

**A の弱点は「業務の人が直しにくい」ことです。** スチュワードが Markdown を直せない場合は、画面で受けて PR を作る仕組みが要ります（§3.2 の Issues の行と同じ論点）。

---

## 6. 注意点

### 6.1 リージョンとデータの置き場所

| 製品 | 提供リージョン | 確認 |
|---|---|---|
| Glue 業務文脈・自動検出・セマンティック検索 | 商用 32 リージョン | 発表で確認。**東京が含まれるかは一覧を見ていない** |
| Glue の Aurora PostgreSQL スキーマ情報（テーブル・列など） | **プレビュー**。米国東部 2・米国西部（オレゴン）・アジア太平洋 4（**東京を含む**）・欧州 2 の 9 リージョン | 公式ドキュメント（Asset types for AWS services）で確認。一般提供の時期は未確認 |
| Glue と Snowflake・Databricks の連携 | Glue Data Catalog のある全リージョン | 発表で確認 |
| AWS Context | **us-east-1 / us-west-2 / eu-west-1** | 発表で確認。**東京なし** |
| Entity Resolution | 未確認 | — |

**AWS Context を使うと、カタログの中身（テーブルの説明や用語の定義）と、照会の結果が東京の外で扱われる可能性があります。** 顧客のデータを国内に置く約束をするか（契約・SLA）が決まっていないので、判断できません。

### 6.2 マルチテナントとの相性

| 観点 | 開発・運用する側（自社） | 顧客（テナント） |
|---|---|---|
| 何を説明したいか | 製品のスキーマ（全テナント共通） | 自社の業務用語・指標・拡張項目 |
| Glue のカタログで足りるか | **足りると想定** | **足りないと想定**。既定のカタログはアカウント × リージョンに 1 つで、テナントは 1 つの DB を共有している。テナントごとに権限を分けられるかは未確認 |
| 置き場所の案 | Glue Data Catalog | 製品の中（`ext` スキーマの拡張定義と並べる。Q-01 / Q-06） |

AWS Context は「利用者が見てよい情報だけを答える」としていますが、**行レベルセキュリティで分けたテナントの境界をそのまま守るかは確認していません。**

### 6.3 費用

| 製品 | 料金の仕組み（公表値） | 試算 |
|---|---|---|
| Glue の業務文脈 | 検索・読み取り・書き込みの回数と、作ったメタデータの保存量 | していない |
| AWS Context | **1 agent-unit あたり 0.04 USD**。AWS のデータから作るグラフの作成・保存は無料。最初の 30 日は 3,750 agent-unit が無料 | していない |

**@8,000 円/月に乗るかは、使い方（社内だけか、製品機能として顧客に開くか）で大きく変わります。** 製品機能にするなら、顧客の質問の数だけ agent-unit がかかります。

### 6.4 記事の検証の規模

AWS Context の記事（記事 1）は、**顧客 40 件・注文 551 件のデータで 3 問**を試し、3 問とも正解と一致した、という結果です。GrowthNow の規模で同じ精度が出るかは分かりません。

---

## 7. 未決と、この文書が出す論点

### 7.1 依存する未決

| 未決 | 本書のどこに効くか |
|---|---|
| Q-20 クラウド（AWS / Vercel） | 段階 2 以降のすべて |
| Q-06 指標の定義は誰が持つか | §6.2 の顧客向けの用語集・指標定義 |
| Q-32 分析基盤 | リネージ・Lake Formation・Data Quality |
| Q-40 / Q-05 | カタログに載せる「区分」「履歴」の値（04 で仮置き） |
| Q-01 顧客改修の線引き | 顧客が足した項目の説明をどこに持つか |
| Q-36 テナント単位の復元 | §6.1 のデータの置き場所と同じく、契約・SLA で決まる |

### 7.2 起票していない候補

[04](04-data.md) §7.2 の N1〜N6 に続けて番号を振りました。**未決事項台帳には起票していません。**

| 候補 | 問い | 決まらないと | 決める人（案） | 期限（案） |
|---|---|---|---|---|
| N7 | **定義の原本を GitHub に置くか**（カタログを原本にするか） | 定義の承認の流れが決まらない。段階 1 が始められない | アーキ + 業務 | 12/26 |
| N8 | 顧客向けの用語集・指標定義を**製品の機能にするか** | Q-06（BI ツール不要の水準）の答えの形が決まらない | 企画 | 1/9 |
| N9 | **メタデータや照会を東京の外で扱ってよいか**（AWS Context の利用条件） | AWS Context を検討できるかが決まらない | 企画 + アーキ | 1/9 |

---

## 8. 用語

| 用語 | 本書での意味 |
|---|---|
| メタデータ | データについてのデータ。テーブルの列、業務上の意味、作られ方、手順書の場所 |
| データカタログ | メタデータを集めて検索できるようにした台帳 |
| データスチュワード | 担当業務のデータの意味を決め、説明を書き、変われば直す人 |
| 用語集（グロッサリ） | 業務用語と定義の一覧。資産に関連付けて使う |
| フォーム | 資産ごとに入れる定型の項目（所有者・区分など）のひな形 |
| 参照リンク | 定義や集計手順を書いた文書（S3・Git・Wiki）への案内。AI エージェントが読む |
| リネージ | データがどこから、どの処理で作られたかのつながり |
| メタデータドリフト | 同じデータの定義が、道具ごとに少しずつずれていくこと |
| コンテキストグラフ | AWS Context が作る、用語・数字の出し方・規則のつながり |
| MCP | 外部の道具を AI エージェントにつなぐ共通の手順（Model Context Protocol） |

---

## 9. このドキュメントで確認していないこと

1. **どの製品も動かしていない。** 本書の内容は記事 2 本と公式ドキュメントの読み取りによる
2. **Glue の業務文脈・検索の API が東京リージョンで使えるかを確認していない**（発表は「商用 32 リージョン」とだけ書いている）。**Aurora のスキーマ情報は東京が対象だがプレビュー**で、一般提供の時期は確認していない
3. Aurora のテーブルが取り込まれる条件（対象になるクラスタ・エンジンの版）を確認していない。公式ドキュメントは Aurora のユーザーガイドを参照するよう書いているが、読んでいない
4. **AWS Entity Resolution が東京で使えるかを確認していない**（リージョン一覧のページを取得できなかった）
5. **費用を試算していない**（§6.3）
6. GitHub と Claude の機能（§3.2・§3.3 の △）は、一般的な知識と本リポジトリの運用に基づく。**最新の仕様を公式ドキュメントで確かめていない**
7. Amazon DataZone / SageMaker のカタログと、Glue の業務文脈の使い分けを確かめていない
8. AWS Context が行レベルセキュリティのテナント境界を守るか、確認していない（§6.2）
9. Glue のカタログを多数のテナントに使えないという §6.2 の判断は、**カタログの権限の仕組みを読まずに置いた想定**
10. Glue Data Quality を Aurora のテーブルに直接かけられるかを確認していない
11. 記事 2 は re:Invent のセッションの紹介で、**デモの数字はすべて架空**（記事に明記）。記事 1 の検証は小さなデータでの 3 問
12. 段階（§5）の時期は案で、合意していない
13. 本書の 3 つの図はこちらの整理で、決まったものではない
14. **Glue のフォームで項目の選択肢を固定できるか（型・許容値の制約）を確認していない。** §0 の 2 と §4 の「選択肢を固定する」はこれを前提にしている

---

## 10. 出典

取得日はすべて 2026-12-15。記事は curl で原文を取得しました（記事 1: 10,475 字、記事 2: 11,827 字）。

| # | 文書 | 何を確かめたか |
|---|---|---|
| 記事 1 | [Claude CodeからAWS ContextのMCPサーバーにつないで、業務用語の定義どおりのSQLが組み立てられるか試してみた](https://dev.classmethod.jp/articles/aws-context-glossary/)（DevelopersIO、2026-12-12） | S3 の用語集と Glue のテーブルを AWS Context にまとめ、Claude Code から MCP で 3 問。出力上限の件 |
| 記事 2 | [AWS Glue Data Catalog をメタデータハブとして活用する（ANT313）](https://dev.classmethod.jp/articles/reinvent-2026-ant313-aws-glue-data-catalog-metadata-hub/)（DevelopersIO、2026-12-13） | メタデータの 4 種類、3 つの役割、メタデータドリフト、デモの流れ |
| 発表 | [AWS Context is now generally available](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/)（2026-12-01） | 提供リージョン 3 つ、接続できるデータ、つなげるエージェント |
| 発表 | [AWS Glue Data Catalog now supports automatic metadata ingestion, annotation, and semantic search](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/)（2026-11-29） | 32 リージョン、料金の仕組み、対象サービス |
| 発表 | [AWS Glue Data Catalog adds Snowflake and Databricks integrations](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/)（2026-11-29） | 外部カタログの取り込み |
| 公式 | [Enabling auto-discovery](https://docs.aws.amazon.com/glue/latest/dg/catalog-auto-discovery.html) / [Asset types for AWS services](https://docs.aws.amazon.com/glue/latest/dg/aws-service-assets.html) | 対象サービス、Aurora がテーブル単位で列・制約・行レベルセキュリティの設定を含むこと |
| 公式 | [Adding business context](https://docs.aws.amazon.com/glue/latest/dg/catalog-business-context.html) / [Reference links for AI agents](https://docs.aws.amazon.com/glue/latest/dg/catalog-reference-links.html) / [System tables](https://docs.aws.amazon.com/glue/latest/dg/catalog-system-tables.html) | フォーム・用語集・参照リンク。参照リンクが Git の文書を指せること |
| 公式 | [AWS Context pricing](https://aws.amazon.com/data/context/pricing/) / [AWS Glue tables and S3 tables - AWS Context](https://docs.aws.amazon.com/context/latest/userguide/glue-data-catalog-source.html) | 0.04 USD / agent-unit、無料枠。Glue から渡る項目 |
| 公式 | [What is AWS Entity Resolution?](https://docs.aws.amazon.com/entityresolution/latest/userguide/what-is-service.html) / [What is AWS Lake Formation?](https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html) / [What is Amazon DataZone?](https://docs.aws.amazon.com/datazone/latest/userguide/what-is-datazone.html) / [AWS Glue Data Quality](https://docs.aws.amazon.com/glue/latest/dg/glue-data-quality.html) / [EventBridge schema registries](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-schema-registry.html) | 各製品の概要（冒頭のみ） |

---

## 関連

- [04 データアーキテクチャ](04-data.md) — 何をゴールデンマスタにするか
- [03 インフラ構成](03-infrastructure.md) — AWS の構成とスキーマの割り当て
- [06 AI 駆動開発の将来像](06-ai-driven-future.md) — 同じ知識を Claude Code の入力として使う
- [00 全体像](00-overview.md)
- [未決事項台帳](../open-questions.md)
