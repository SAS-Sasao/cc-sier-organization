# 02 — システム構成（正本・連携・データベース・レイヤー）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ（v0.1 素案） |
| 文書 ID | **AR-02** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | E-1・E-2・G-3 |
| 対象 | 正本の所在、モジュール間の連携、データベース構成、レイヤー定義、既存アプリの組み込み方 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [アーキテクチャ全体像](00-overview.md) / [インフラ構成](03-infrastructure.md) / [未決事項台帳](../open-questions.md) |

---

### 文書の立ち位置

左から右へ段階が進む。矢印は、枠の中の文書をまとめて次へ渡す流れ。太い枠がこの文書で、ほかの文書は名前を押すと開く。

<!-- diagram:o-01 -->

<svg viewBox="0 -28 1084 690" role="img" aria-label="文書の立ち位置。左から、入力と計画、事前整理で作る設計の文書、要件定義から先の文書。下はどの段階でも使う文書。太い枠がこの文書" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="adm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bdm" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M0 0 H771 L780 15 L771 30 H0 L9 15 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M776 0 H930 L939 15 L930 30 H776 L785 15 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M936 0 H1075 L1084 15 L1075 30 H936 L945 15 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="206" y="42" width="554" height="438" rx="6" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <rect x="216" y="76" width="534" height="132" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="216" y="218" width="534" height="252" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="0" y="143" width="170" height="236" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="796" y="199" width="288" height="124" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="0" y="494" width="1084" height="44" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="0" y="546" width="1084" height="108" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <path d="M85 223 L85 253" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#adm)"/>
  <path d="M85 287 L85 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#adm)"/>
  <path d="M922 261 L958 261" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#adm)"/>
  <path d="M170 261 L206 261" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#adm)"/>
  <path d="M760 261 L796 261" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#adm)"/>
  <text x="392" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">事前整理</text>
  <text x="859.5" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">要件定義</text>
  <text x="1012" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">概要設計</text>
  <text x="218" y="64" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">事前整理で作る設計の文書</text>
  <text x="228" y="96" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">ERP 製品</text>
  <text x="300.109" y="96" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">製品の構造</text>
  <a href="../architecture/00-overview.html"><title>アーキテクチャ全体像を開く</title>
  <rect x="226" y="106" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">アーキテクチャ全体像</text>
  </a>
  <a href="../architecture/01-business.html"><title>ビジネスアーキテクチャを開く</title>
  <rect x="226" y="138" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ビジネスアーキテクチャ</text>
  </a>
  <rect x="226" y="170" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="189" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">システム構成</text>
  <a href="../architecture/03-infrastructure.html"><title>インフラ構成を開く</title>
  <rect x="518" y="106" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インフラ構成</text>
  </a>
  <a href="../architecture/04-data.html"><title>データモデルを開く</title>
  <rect x="518" y="138" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データモデル</text>
  </a>
  <a href="../architecture/05-data-future.html"><title>データの置き場所と管理を開く</title>
  <rect x="518" y="170" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="189" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データの置き場所と管理</text>
  </a>
  <text x="228" y="238" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AI 駆動開発</text>
  <text x="321.182" y="238" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">作り方</text>
  <a href="../system-implementation-design.html"><title>システムインプリメント設計を開く</title>
  <rect x="226" y="248" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システムインプリメント設計</text>
  </a>
  <a href="../architecture/06-ai-driven-future.html"><title>AI 駆動開発の将来像を開く</title>
  <rect x="518" y="248" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の将来像</text>
  </a>
  <text x="228" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">システムインプリメント設計のサブ 10 本</text>
  <a href="../implementation/01-claude-code.html"><title>AI 駆動開発の環境を開く</title>
  <rect x="226" y="304" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="323" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の環境</text>
  </a>
  <a href="../implementation/02-knowledge-generation.html"><title>知識からデータモデル・アプリ構成を作るを開く</title>
  <rect x="226" y="336" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="355" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">知識からデータモデル・アプリ構成を作る</text>
  </a>
  <a href="../implementation/03-github.html"><title>GitHubを開く</title>
  <rect x="226" y="368" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="387" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GitHub</text>
  </a>
  <a href="../implementation/04-cloud.html"><title>クラウドを開く</title>
  <rect x="226" y="400" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="419" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">クラウド</text>
  </a>
  <a href="../implementation/05-product-standards.html"><title>プロダクトの標準を開く</title>
  <rect x="226" y="432" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="451" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プロダクトの標準</text>
  </a>
  <a href="../implementation/06-docs-generation.html"><title>ドキュメント生成を開く</title>
  <rect x="518" y="304" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="323" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ドキュメント生成</text>
  </a>
  <a href="../implementation/07-change-intake.html"><title>顧客からの改修受付を開く</title>
  <rect x="518" y="336" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="355" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">顧客からの改修受付</text>
  </a>
  <a href="../implementation/08-agent-teams.html"><title>エージェントチームとハーネスを開く</title>
  <rect x="518" y="368" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="387" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">エージェントチームとハーネス</text>
  </a>
  <a href="../implementation/09-bdd-loop.html"><title>BDD のループを開く</title>
  <rect x="518" y="400" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="419" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">BDD のループ</text>
  </a>
  <a href="../implementation/10-harness-lessons.html"><title>ハーネスの知見集を開く</title>
  <rect x="518" y="432" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="451" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ハーネスの知見集</text>
  </a>
  <text x="12" y="163" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">入力と計画</text>
  <rect x="10" y="177" width="150" height="46" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="196" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GrowthNow</text>
  <text x="19" y="214" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ブループリント</text>
  <rect x="10" y="253" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プログラム計画</text>
  <a href="../pre-project-plan.html"><title>事前整理の計画を開く</title>
  <rect x="10" y="317" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="339" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">事前整理の計画</text>
  </a>
  <text x="808" y="219" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">要件定義から先の文書</text>
  <rect x="806" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="815" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">要件定義書</text>
  <rect x="958" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="967" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">概要設計書</text>
  <text x="808" y="307" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どちらも 2 月の PJ 開始の後に書く</text>
  <text x="12" y="513" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">PJ 運営</text>
  <text x="12" y="530" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どの段階でも使う</text>
  <a href="../diagram-inventory.html"><title>図の棚卸しを開く</title>
  <rect x="150" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">図の棚卸し</text>
  </a>
  <a href="../open-questions.html"><title>未決事項台帳を開く</title>
  <rect x="250.1" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="259.1" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">未決事項台帳</text>
  </a>
  <a href="../pj-operation-guide.html"><title>PJ 運営ガイドを開く</title>
  <rect x="364.62" y="502" width="117.191" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="373.62" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">PJ 運営ガイド</text>
  </a>
  <a href="../requirements-deliverables.html"><title>成果物一覧を開く</title>
  <rect x="489.811" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="498.811" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">成果物一覧</text>
  </a>
  <a href="../revision-history.html"><title>改版履歴を開く</title>
  <rect x="589.911" y="502" width="77.68" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="598.911" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">改版履歴</text>
  </a>
  <a href="../verification-items.html"><title>確認事項一覧を開く</title>
  <rect x="675.591" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="684.591" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">確認事項一覧</text>
  </a>
  <text x="12" y="597" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">学習</text>
  <text x="12" y="614" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どの段階でも読む</text>
  <a href="../basics/00-curriculum.html"><title>学習ロードマップを開く</title>
  <rect x="150" y="554" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">学習ロードマップ</text>
  </a>
  <a href="../basics/01-erp-toha.html"><title>ERP とは何かを開く</title>
  <rect x="293.36" y="554" width="111.134" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="302.36" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ERP とは何か</text>
  </a>
  <a href="../basics/02-kaikei.html"><title>会計の基本を開く</title>
  <rect x="412.494" y="554" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="421.494" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">会計の基本</text>
  </a>
  <a href="../basics/03-master-rireki.html"><title>マスタと履歴を開く</title>
  <rect x="512.594" y="554" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="521.594" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">マスタと履歴</text>
  </a>
  <a href="../basics/04-invoice-denchoho.html"><title>インボイス制度と電子帳簿保存法を開く</title>
  <rect x="627.114" y="554" width="236.3" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="636.114" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インボイス制度と電子帳簿保存法</text>
  </a>
  <a href="../basics/05-data-tenant.html"><title>全データ保有とマルチテナントを開く</title>
  <rect x="150" y="586" width="221.88" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">全データ保有とマルチテナント</text>
  </a>
  <a href="../basics/06-erp-landscape.html"><title>世の中の ERP と GrowthNow の差別化を開く</title>
  <rect x="379.88" y="586" width="283.598" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="388.88" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">世の中の ERP と GrowthNow の差別化</text>
  </a>
  <a href="../basics/30-seisan-gyomu.html"><title>生産管理の業務を開く</title>
  <rect x="671.478" y="586" width="120.94" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="680.478" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務</text>
  </a>
  <a href="../basics/31-seisan-kinou.html"><title>生産管理システムに必要な機能を開く</title>
  <rect x="800.418" y="586" width="221.88" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="809.418" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理システムに必要な機能</text>
  </a>
  <a href="../basics/32-seisan-flow.html"><title>生産管理の業務フローを開く</title>
  <rect x="150" y="618" width="164.2" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務フロー</text>
  </a>
  <a href="../basics/33-seisan-yogo.html"><title>生産管理の用語集を開く</title>
  <rect x="322.2" y="618" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="331.2" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の用語集</text>
  </a>
  <a href="../basics/60-metadata-hub.html"><title>メタデータハブ入門を開く</title>
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">メタデータハブ入門</text>
  </a>
</svg>

**渡す物**: 概要設計書へ「G-3 アーキテクチャ方針・確定版」。**この文書で受け持つ成果物**: 「E-1 アーキテクチャ方針」「E-2 技術スタック前提」。

<!-- /diagram:o-01 -->

> **本書は「マスタはデータ HUB 方式」を前提とする。** 根拠はオーナーの発言で、未決事項台帳では「全データ保有」の持ち方（Q-02）が**未決**（12/19）である。

## 1. この構成の核 — 「正本をどこに置くか」

| 問い | 答えるのは | 理由 |
|---|---|---|
| この得意先は全社でどの法人か | **データ HUB** | コード体系が各モジュールで違うため、対応表が要る |
| この受注を変更できるか | **販売管理** | 業務ルールを持つのは各モジュール |
| この売上は仕訳計上済みか | **会計** | 計上の確定は会計の責務 |

**共通マスタの正本はハブ（データ HUB）、業務トランザクションの正本は各モジュール**に置く。

| 対象 | 正本 | 扱い |
|---|---|---|
| 共通マスタ | ハブ（データ HUB） | 登録・変更する場所は未決（N26）。現行の案はハブの API |
| 業務の取引 | 各モジュール（D-14） | 確定した取引の結果を時間・日次でデータ HUB に集め、共通 ID で結ぶ（D-14・D-15） |

- データ HUB には業務ロジックの結果だけを残す（D-15）。MDM にどこまで上げるかは未決（Q-40）
- 同期の間隔は、データ HUB の置き場所と合わせて未決（N27）

<details>
<summary>詳細: ゴールデンマスタを「項目単位」で割り当てる</summary>

「得意先マスタはどのシステムが持つか」では粗すぎる。**項目ごとに決定権を割り当てる**と設計できる。

| データ | 確定する側 | ハブが保持・配信するもの |
|---|---|---|
| 取引先 | 営業・購買が申請 → マスタ管理が承認 | 全社取引先 ID、正式名称、法人番号、各モジュールのコード対応 |
| 商品・品目 | 採番はマスタ管理、製造仕様は生産管理 | 全社品目 ID、標準名称、基準単位、販売単位との換算 |
| 組織・従業員 | 所属・異動は人事、原価センタは会計 | 組織 ID、従業員 ID、**適用期間**、原価センタ対応 |
| 受注・出荷 | 販売管理 | 受注明細 ID、出荷明細 ID、数量、確定・取消の履歴 |
| 製造・在庫 | 生産管理が実績、在庫は入出庫側 | 製造指図 ID、完了数量、入出庫伝票 ID |
| 仕訳・会計期間 | 会計 | 仕訳 ID、計上日、金額、元伝票対応、計上ステータス |

**同一法人でも請求先・納入先・支払先は別に識別する。** 法人 ID ひとつにまとめると、請求や配送が正しく処理できなくなる。

</details>

---

## 2. 連携のしかた

**各モジュールはハブのテーブルを直接更新しない。** 公開 API とイベントだけを経由する（崩すと、モジュールの差し替えで連携が全部壊れる）。

| 経路 | 使う場面 |
|---|---|
| 同期 API | 採番、マスタ照会、権限確認、在庫の照会・引当（共通トランザクション） |
| 非同期イベント | 確定した業務イベント（受注確定・出荷確定・仕訳計上） |
| ファイル | 標準 API を持たない相手。件数・合計の照合を必ず入れる |

共通トランザクションの範囲（MDM にどこまで上げるか。Q-40）と、ハブが止まったときの扱い（N25）は未決である。

<details>
<summary>詳細: 伝票は「明細どうし」を結ぶ（分納があるため）</summary>

受注 100 個を 60 個と 40 個に分納し、出荷基準で売上計上する場合を考える。

| 順 | 起きること | ハブで追えること |
|---|---|---|
| ① | 販売管理が受注明細 SO-100/1（100 個）を確定 | 受注明細を識別できる |
| ② | 出荷明細 SH-201/1（60 個）を確定 | 受注 100 / 出荷済 60 / 未出荷 40 |
| ③ | 会計が計上し、仕訳 ID を返す | SH-201/1 から仕訳まで辿れる |
| ④ | 残り 40 を SH-202/1 で確定 | 出荷ごとの計上状況を個別に追える |

**受注ヘッダに仕訳 ID を 1 つ持たせる設計では、分納も合算計上も表現できない。**
「元の伝票種別・明細 ID」「先の伝票種別・明細 ID」「関係種別」を**行として**持つ。

</details>

<details>
<summary>詳細: 本番で先に決める 3 点</summary>

| # | 決めること | 中身 |
|---|---|---|
| 1 | **ハブが止まったとき何を続けるか** | 各モジュールに承認済みマスタのローカルコピーを持たせ、既存取引先の受注は継続可能にする。新規採番は復旧待ち。画面に最終反映時刻を出す |
| 2 | **再送しても二重計上しない** | 業務更新と送信イベントを**同じトランザクション**で保存する（Transactional Outbox）。受信側はイベント ID で重複排除。会計へは一意の外部参照番号を渡し、タイムアウト時はその番号で結果照会してから再送 |
| 3 | **現在値と取引当時の値を分ける** | 社名が変わっても過去の請求書は当時の宛名が要る。ハブは変更履歴と適用日を持ち、各モジュールは確定時の値を保存する |

2 を外すと、タイムアウトのたびに二重計上の調査が発生する。**後から入れるのは困難だ。**

</details>

### 2.1 連携で守る 5 つの規則

| # | 規則 | 破るとどうなる |
|---|---|---|
| **1** | **仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路のみ** | 同期 API で会計に直接書かせると、**二重仕訳と締め競合が同時に起きる** |
| 2 | マスタはハブが真。アプリ側で更新させない（登録の場所は未決で §1 の表） | 所有権が消えてハブでなくなる |
| **3** | **マスタ参照 API は基準日を必須引数にする** | 「今の所属を取る」API は**必ず誤用され**、履歴が崩れる |
| 4 | CDC は移行期限定（§5）。恒久化するなら「ハブは真ではない」と明記する | どちらが真か分からなくなる |
| 5 | 同じデータに 2 本の経路を作らない | 片方の障害が**検出されなくなる** |

---

## 3. データベース構成（提案）

**全体方針は「分析以外は PostgreSQL 1 系統に寄せる」。** 机上の提案である。

| 用途 | 第一候補 | 理由 |
|---|---|---|
| 基幹（販売・生産・会計） | **Aurora PostgreSQL** | 締めた期間の書き換えを防ぐロックを、**DB の側にも置ける**。MySQL は行ごとの権限（RLS）と範囲型が無く落選 |
| マスタ管理ハブ | **同一クラスタ内の `hub` スキーマ** | 伝票登録と**同一トランザクション**でマスタ整合を検査できる。MDM 製品は単価に乗らない |
| 在庫（高頻度更新・引当） | **同じ PostgreSQL。ただし設計を変える** | 同時の引当で起きる競合は、製品でなく設計で消す |
| 分析 / DWH | **S3 + Iceberg（Bronze/Silver）+ Redshift Serverless（Gold）** | OSS 仕様で「データを引き取れる」と説明できる。監査が 1 クラウドに収まる |
| 検索・全文 | **PostgreSQL 内製**（`tsvector` + GIN / `pg_trgm`） | OpenSearch は必要になってから |
| キュー | **PostgreSQL のジョブテーブル**で始める | テナント別の公平性制御は SQS の標準機能では表現しにくい |
| キャッシュ | **まず入れない** | 入れると「キャッシュとマスタ履歴の時点がずれる」事故を抱える |

- **基幹の締めのロック**: CONSTRAINT TRIGGER・`REVOKE UPDATE,DELETE`・`numeric`・EXCLUDE 制約と、RLS を使う。RLS（行レベルセキュリティ）は DB が行ごとに読み書きを制限する仕組みである（[インフラ構成](03-infrastructure.md) §10）
- **在庫**: 残高の UPDATE をやめ、「**在庫移動の追記台帳 + 残高集約**」にする
- **キュー**: ジョブは `FOR UPDATE SKIP LOCKED`（ほかの処理が取った行を飛ばして取る）で取り出す。モジュール間のイベントは Outbox → EventBridge・SQS が仮置き（イベント配信基盤に何を使うか。Q-34。[インフラ構成](03-infrastructure.md) §5.1）

> **製品を足す前に、設計で解決する。** @8,000 円/月では運用対象の数がそのまま粗利を削るためだ。
> ただし**分析だけは最初から外す**。会計は追記専用で法令上消せず単調増加するので、後から剥がすのが最も高くつく。

<details>
<summary>詳細: ハブからの配信方式は段階的に外す</summary>

**「読みは共有スキーマ、書きは API」から始める。**

| 配信方式の段階 | 方式 | いつ |
|---|---|---|
| 1 | 書き込みはハブサービス（MDM）経由 ／ 読み取りは各アプリが `hub` スキーマを**読み取り専用ロール**で直接参照 | 〜1 月 |
| 2 | **PostgreSQL 論理レプリケーション**で射影 | 別クラスタに分かれたら |
| 3 | Outbox + EventBridge | 非 PostgreSQL のモジュールが出たら |

**捨てた案**

| 案 | 捨てた理由 |
|---|---|
| 各アプリが hub に直接書く | 所有権が消えて、ハブでなくなる |
| 全部を同期 API | 明細入力で N+1、かつ単一障害点になる |
| Debezium + Kafka | **マネージド Kafka は費用が重い可能性がある。@8,000 円/月に乗るかは未試算**（Q-34: イベント配信基盤に何を使うか） |

**配信の遅れが会計を壊さないための押さえ**: 伝票の税率・科目・宛名は確定した時点の値を保存する。**月次締めは、hub の版の遅れが 0 であることを条件にする**（版ラグ = 0）。

</details>

<details>
<summary>詳細: Vercel にはデータウェアハウスが無い</summary>

Vercel を選ぶと DWH は必ず外部になり、データの所在が 2 箇所に割れる。問題は性能ではなく**監査証跡が 2 系統になること**だ。分離の単位（データ / 処理 / ファイル / ログ / バックアップ / 鍵）を 2 クラウドに割ると、「誰が何をしたか」を 1 本で説明できなくなる。

→ **データ層は AWS 一本**（D-12: 本番は AWS、PoC 段階は Vercel）。

</details>

---

## 4. レイヤー定義（7 層 + 入口バー + 横断 3 帯）

[アーキテクチャ全体像](00-overview.md) §1.2 は業務アプリ・2 つの HUB・分析の 3 区画で描いている。**設計上の層に分けると 7 層になる**（提案）。

| 層 | 置くもの | 技術の当て先 |
|---|---|---|
| L1 | 利用者接点（チャネル） | Vercel を使うならここだけが素直 |
| **L2** | **拡張・自動化（ノーコード / AI）** | **本体の外側**に置く |
| **＝** | **API ゲートウェイ（同期の単一入口）** | 層ではなく**層間のバー** |
| L3 | 業務アプリケーション［既存 ｜ 新規］ | **Python / Java はここだけ** |
| L4 | **サービス HUB**（SoE）。すぐに要る共通の処理（内訳は表の下） | 契約は**言語非依存**（HTTP/JSON + イベントスキーマ）。方式は未決（サービス HUB の形。N21） |
| L5 | データ基盤。各アプリのスキーマ・サービス HUB のデータ・`hub`（データ HUB）の 3 区画（内訳は表の下） | PostgreSQL（1 クラスタは仮置き〈N27〉） |
| L6 | 分析・活用 | DWH（何にするかは未決 Q-32） |
| L7 | 実行基盤 | 本番は AWS、PoC 段階は Vercel（D-12）。コンテナの土台は Ubuntu と仮置き（オーナー方針） |

横断帯: **A 認証・認可・テナント** / **B 監査・記録・法令対応** / **C 運用（ジョブ・監視・課金・リリース）**

**L4 サービス HUB の内訳**

- 同期 API・共通トランザクション（在庫の照会・引当・移動・ロット）・採番・イベントの中継（Outbox）・仕訳ゲートウェイ・取込
- 与信・承認は共通トランザクションの候補である（与信と操作の記録を共通にするか N22、承認経路を共通にするか N3）
- アプリどうしは直接つながず、この層を通す
- マスタは L5 の `hub`（データ HUB）から配る。配信方式の段階 1 は、各アプリが `hub` を読み取り専用で直接読む（[データの置き場所と管理](05-data-future.md) §1.0）
- ハブサービス（MDM）の実行をどの層で表すかは決めていない（N21・N26）

**L5 データ基盤の内訳**

| 区画 | 置くもの |
|---|---|
| 各アプリのスキーマ | 取引の正本（D-14: 取引の正本はアプリで、データ HUB へ同期） |
| サービス HUB のデータ | `integration`・在庫などのいまの値・採番の連番・冪等キー。置き場所は未決（N27） |
| `hub` = データ HUB（SoR） | 「両方」で持つデータの正本（D-13）と、アプリの業務ロジックの結果（D-15） |

マスタも `hub` に置くのは [データの置き場所と管理](05-data-future.md) §1.0 の解釈で、登録の場所は未決（N26）。

**図 A-19** システム構成のレイヤー。上の段から下の段へ層が並び、線は層の間の呼び出しとデータの動きである。実線はすぐに呼ぶ・読み書きする経路、破線は同期・配信・コピーである。L1〜L6 はすべて L7 の上で動く。技術の名前は上の表と[インフラ構成](03-infrastructure.md)に、L4・L5 の詳しい形はサービス HUB とデータ HUB の図（図 A-23）にある。L2 の AI は Claude（D-11: 製品の中の AI も Claude に寄せる）。

<!-- diagram:a-19 -->

<svg viewBox="0 -28 1084 970" role="img" aria-label="システム構成のレイヤー。上から利用者、拡張・自動化、入口、業務アプリ、サービス HUB、データ基盤、分析、実行基盤の順で、下に横断の 3 帯。同期は入口を通り、業務アプリは自分のスキーマだけを読み書きし、会計への書き込みは仕訳ゲートウェイの 1 経路。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA19" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="8" y="0" width="1068" height="62" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="68" width="1068" height="66" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="146" width="1068" height="60" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="222" width="1068" height="100" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="8" y="350" width="1068" height="96" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="474" width="1068" height="196" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="686" width="1068" height="68" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="760" width="1068" height="56" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="822" width="1068" height="66" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M190 54 L190 152" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M490 54 L490 152" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M780 54 L780 152" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M348 126 L348 152" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M636 126 L636 152" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M932 126 L932 152" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M604 200 L604 222" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M318 312 L318 366" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M332 399 L356 399" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M826 399 L846 399" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M196 312 L196 490.46" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)" marker-start="url(#bA19)"/>
  <path d="M346 312 L346 490.58" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)" marker-start="url(#bA19)"/>
  <path d="M690 312 L690 490.062" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)" marker-start="url(#bA19)"/>
  <path d="M1008 312 L1008 490.324" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)" marker-start="url(#bA19)"/>
  <path d="M901 432 L901 460 L966 460 L966 490.294" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M540 432 L540 574.809" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA19)"/>
  <path d="M250 545.42 L250 574.292" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA19)"/>
  <path d="M460 618 L430 618" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA19)"/>
  <path d="M150 618 L138 618 L138 322" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA19)"/>
  <path d="M236 661.458 L236 694" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA19)"/>
  <text x="16" y="20" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <text x="16" y="40" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <rect x="150" y="8" width="280" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(157.0,21.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="304" y="27" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">社員・店舗スタッフ</text>
  <text x="304" y="44" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面から使う（枠組みは未決）</text>
  <circle cx="156" cy="4" r="9" fill="var(--text)"/>
  <text x="156" y="8.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="454" y="8" width="280" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(461.0,21.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="608" y="27" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客企業の利用者</text>
  <text x="608" y="44" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企業 SSO で入る</text>
  <rect x="758.0" y="8.0" width="300.0" height="46.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M764.0,8.0 V54.0 M1052.0,8.0 V54.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="908" y="27" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部システム・取引先</text>
  <text x="908" y="44" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">API・ファイル連携</text>
  <text x="16" y="88" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L2 本体の外側</text>
  <text x="16" y="108" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">拡張・自動化</text>
  <rect x="230.0" y="76.0" width="236.0" height="50.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="348" y="97" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客改修機構</text>
  <text x="348" y="114" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">線引きは未決（Q-01）</text>
  <rect x="518.0" y="76.0" width="236.0" height="50.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="636" y="97" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ノーコード設定</text>
  <text x="636" y="114" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客が足す項目（ext）</text>
  <rect x="806.0" y="76.0" width="252.0" height="50.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="932" y="97" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI エージェント</text>
  <text x="932" y="114" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude（D-11）。経路は未決</text>
  <text x="16" y="166" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">層ではなくバー</text>
  <text x="16" y="186" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">入口</text>
  <rect x="154.0" y="152.0" width="900.0" height="48.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="150.0" y="171.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="1053.0" y="171.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="604" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API ゲートウェイ（同期の単一入口）</text>
  <text x="604" y="189" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証・監査・課金計測を必ず通す。自作の薄い層（仮置き）</text>
  <circle cx="156" cy="148" r="9" fill="var(--text)"/>
  <text x="156" y="152.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="16" y="242" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <text x="16" y="262" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務アプリ</text>
  <text x="16" y="280" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（取引の正本）</text>
  <rect x="150.0" y="244.0" width="143.0" height="68.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="221.5" y="274" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="221.5" y="291" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ベータ版</text>
  <rect x="303.0" y="244.0" width="143.0" height="68.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="374.5" y="265.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="374.5" y="282.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC</text>
  <text x="374.5" y="299.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">言語は仮置き</text>
  <rect x="456.0" y="244.0" width="143.0" height="68.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="527.5" y="265.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理・購買</text>
  <text x="527.5" y="282.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">有無と中身は</text>
  <text x="527.5" y="299.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="524.2" y="232" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="559.6" y="245.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="609.0" y="244.0" width="143.0" height="68.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="680.5" y="274" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HCM</text>
  <text x="680.5" y="291" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ほぼ完成</text>
  <rect x="762.0" y="244.0" width="143.0" height="68.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="833.5" y="274" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="833.5" y="291" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">群の分けは仮</text>
  <rect x="830.2" y="232" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="865.6" y="245.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="915.0" y="244.0" width="143.0" height="68.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="986.5" y="274" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="986.5" y="291" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">群の分けは未決</text>
  <rect x="983.2" y="232" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1018.6" y="245.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <text x="16" y="370" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <text x="16" y="390" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">すぐに要る</text>
  <text x="16" y="408" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の処理</text>
  <rect x="32.16" y="419" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="64.08" y="432.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N21</text>
  <rect x="214.0" y="366.0" width="114.0" height="66.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="210.0" y="394.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="327.0" y="394.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="271" y="386.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API</text>
  <text x="271" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">照会・引当</text>
  <text x="271" y="420.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">採番</text>
  <rect x="356.0" y="366.0" width="214.0" height="66.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="463" y="386.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="463" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の照会・引当・移動・ロット</text>
  <text x="463" y="420.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">採番。与信・承認は候補（N22・N3）</text>
  <rect x="580.0" y="366.0" width="96.0" height="66.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="628" y="386.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取込</text>
  <text x="628" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ファイル・</text>
  <text x="628" y="420.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SFTP</text>
  <path d="M712.0,366.0 H818.0 A8.0,33.0 0 0 1 818.0,432.0 H712.0 A8.0,33.0 0 0 1 712.0,366.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M818.0,366.0 A8.0,33.0 0 0 0 818.0,432.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="762" y="386.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベント</text>
  <text x="762" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Outbox 中継</text>
  <text x="762" y="420.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仮置き Q-34</text>
  <rect x="846.0" y="366.0" width="110.0" height="66.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="901" y="386" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳</text>
  <text x="901" y="404" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ゲートウェイ</text>
  <text x="901" y="421" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳の経路</text>
  <text x="310" y="340" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">同期 API</text>
  <text x="16" y="494" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L5 データ基盤</text>
  <text x="16" y="514" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ HUB</text>
  <text x="16" y="532" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（唯一の</text>
  <text x="16" y="550" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">正式データ）</text>
  <text x="16" y="580" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">DB は 1 クラスタ</text>
  <text x="16" y="597" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（仮置き。N27）</text>
  <circle cx="122" cy="490" r="9" fill="var(--text)"/>
  <text x="122" y="494.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <path d="M150.0,497.0 A71.5,7.0 0 0 1 293.0,497.0 V539.0 A71.5,7.0 0 0 1 150.0,539.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M150.0,497.0 A71.5,7.0 0 0 0 293.0,497.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="221.5" y="520.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">sales</text>
  <text x="221.5" y="537.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">販売</text>
  <path d="M303.0,497.0 A71.5,7.0 0 0 1 446.0,497.0 V539.0 A71.5,7.0 0 0 1 303.0,539.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M303.0,497.0 A71.5,7.0 0 0 0 446.0,497.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="374.5" y="520.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">production</text>
  <text x="374.5" y="537.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">生産</text>
  <path d="M609.0,497.0 A71.5,7.0 0 0 1 752.0,497.0 V539.0 A71.5,7.0 0 0 1 609.0,539.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M609.0,497.0 A71.5,7.0 0 0 0 752.0,497.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="680.5" y="520.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">hcm</text>
  <text x="680.5" y="537.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">HCM</text>
  <path d="M915.0,497.0 A71.5,7.0 0 0 1 1058.0,497.0 V539.0 A71.5,7.0 0 0 1 915.0,539.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M915.0,497.0 A71.5,7.0 0 0 0 1058.0,497.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="986.5" y="520.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">accounting</text>
  <text x="986.5" y="537.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">書くのは仕訳 GW</text>
  <text x="833.5" y="506" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">店舗・購買・勤怠・</text>
  <text x="833.5" y="522" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">経費・明細のスキーマは</text>
  <text x="833.5" y="538" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割り当て</text>
  <path d="M150.0,581.0 A140.0,7.0 0 0 1 430.0,581.0 V655.0 A140.0,7.0 0 0 1 150.0,655.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M150.0,581.0 A140.0,7.0 0 0 0 430.0,581.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="290" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">hub = データ HUB（SoR）</text>
  <text x="290" y="620.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデンマスタ（登録の場所は N26）</text>
  <text x="290" y="637.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">両方の正本（D-13）</text>
  <text x="290" y="654.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリの業務ロジックの結果（D-15）</text>
  <path d="M460.0,581.0 A150.0,7.0 0 0 1 760.0,581.0 V655.0 A150.0,7.0 0 0 1 460.0,655.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M460.0,581.0 A150.0,7.0 0 0 0 760.0,581.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="610" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">サービス HUB のデータ</text>
  <text x="610" y="620.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">integration（Outbox・ジョブ・取込）</text>
  <text x="610" y="637.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫のいまの値・採番の連番・冪等キー</text>
  <text x="610" y="654.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">置き場所は未決（N27）</text>
  <path d="M784.0,581.0 A137.0,7.0 0 0 1 1058.0,581.0 V655.0 A137.0,7.0 0 0 1 784.0,655.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M784.0,581.0 A137.0,7.0 0 0 0 1058.0,581.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="921" y="612" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ext</text>
  <text x="921" y="629" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客が足した項目</text>
  <text x="921" y="646" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（拡張機構の持ち物）</text>
  <text x="894" y="456" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳はここだけ</text>
  <text x="548" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">すぐに更新</text>
  <text x="258" y="565" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定した分を同期（D-14。線は販売の例）</text>
  <text x="132" y="336" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)">hub のマスタは</text>
  <text x="132" y="350" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)">読むだけ</text>
  <text x="16" y="706" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <text x="16" y="726" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分析</text>
  <text x="16" y="744" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（将来）</text>
  <path d="M150.0,700.0 V746.0 H420.0 V700.0 H263.4 L247.2,694.0 H153.0 L150.0,700.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="285" y="719" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データレイク</text>
  <text x="285" y="736" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">分析用の写し</text>
  <rect x="444.0" y="694.0" width="260.0" height="52.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="574" y="716" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">意味の目録</text>
  <text x="574" y="733" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本は GitHub（N7）</text>
  <path d="M728.0,701.0 A165.0,7.0 0 0 1 1058.0,701.0 V739.0 A165.0,7.0 0 0 1 728.0,739.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M728.0,701.0 A165.0,7.0 0 0 0 1058.0,701.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="893" y="722.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">DWH・組み込み BI（C-7）</text>
  <text x="893" y="739.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">集計して画面に出す</text>
  <rect x="983.2" y="682" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1018.6" y="695.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-32</text>
  <text x="244" y="682" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">分析へコピー</text>
  <text x="16" y="780" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <text x="16" y="800" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">実行基盤</text>
  <rect x="150" y="766" width="556" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="428" y="784" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">本番は AWS（D-12）</text>
  <text x="428" y="801" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリ・拡張・イベント・保存と鍵を載せる</text>
  <rect x="730" y="766" width="328" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="894" y="784" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PoC 段階は Vercel</text>
  <text x="894" y="801" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">D-12</text>
  <text x="16" y="842" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="16" y="862" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全部に効く</text>
  <rect x="150.0" y="828.0" width="370.0" height="54.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><g transform="translate(504.0,831.0)"><circle cx="3.50" cy="6.00" r="2.50" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 6.00 H11.50 M9.50 6.00 V8.50 M11.50 6.00 V8.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="160" y="842.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text>
  <text x="160" y="859.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 L1 で識別 → 2 入口で確定</text>
  <text x="160" y="876.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">→ 3 L5 で行の権限（RLS）</text>
  <rect x="532.0" y="828.0" width="262.0" height="54.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="542" y="842.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">B 監査・記録・法令</text>
  <text x="542" y="859.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">操作の記録（TR-73 は候補）</text>
  <text x="542" y="876.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">訂正・削除の履歴（電帳法）・保存</text>
  <rect x="806.0" y="828.0" width="252.0" height="54.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><g transform="translate(1042.0,831.0)"><path d="M1.00 10.00 A5.00 5.00 0.00 0.00 1.00 11.00 10.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 10.00 L8.80 5.60 M2.50 7.00 L3.40 7.60 M6.00 4.60 V5.60 M9.50 7.00 L8.60 7.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="816" y="851" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">C 運用</text>
  <text x="816" y="868" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ジョブ・監視・課金・リリース</text>
  <text x="10" y="908" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="894.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,894.0 V914.0 M70.0,894.0 V914.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外のシステム</text>
  <rect x="172.0" y="894.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="204" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ・処理</text>
  <rect x="298.0" y="894.0" width="18.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="294.0" y="900.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="315.0" y="900.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="326" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">API</text>
  <path d="M369.2,894.0 H386.5 A4.3,10.0 0 0 1 386.5,914.0 H369.2 A4.3,10.0 0 0 1 369.2,894.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M386.5,894.0 A4.3,10.0 0 0 0 386.5,914.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="396.88" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント</text>
  <path d="M462.9,898.0 A13.0,4.0 0 0 1 488.9,898.0 V910.0 A13.0,4.0 0 0 1 462.9,910.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M462.9,898.0 A13.0,4.0 0 0 0 488.9,898.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="494.88" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <path d="M526.8,898.0 V914.0 H552.8 V898.0 H537.7 L536.2,894.0 H529.8 L526.8,898.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="558.8" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイル</text>
  <rect x="624.8" y="894.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(634.8,897.0)"><circle cx="3.50" cy="6.00" r="2.50" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 6.00 H11.50 M9.50 6.00 V8.50 M11.50 6.00 V8.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="656.8" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">認証</text>
  <rect x="698.8" y="894.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(708.8,897.0)"><path d="M1.00 10.00 A5.00 5.00 0.00 0.00 1.00 11.00 10.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 10.00 L8.80 5.60 M2.50 7.00 L3.40 7.60 M6.00 4.60 V5.60 M9.50 7.00 L8.60 7.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="730.8" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">運用</text>
  <circle cx="781.8" cy="904" r="9.5" fill="var(--text)"/><text x="781.8" y="908.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="796.8" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">テナントを効かせる 3 か所</text>
  <rect x="967.68" y="896" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="999.68" y="908" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来作る</text>
  <rect x="50" y="919" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="68" y="932.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="92" y="932" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <rect x="152.0" y="919" width="22" height="18" rx="3" fill="none" stroke="var(--muted)" stroke-width="1.2"/><path d="M134.0 928 L152.0 928" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA19)"/>
  <text x="180" y="932" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠に着く線 = 中の全部が相手</text>
  <path d="M362.88 928 L396.88 928" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA19)"/>
  <text x="402.88" y="932" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">すぐに呼ぶ・読み書き</text>
  <path d="M540.88 928 L574.88 928" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA19)"/>
  <text x="580.88" y="932" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">同期・配信・コピー</text>
</svg>

<!-- /diagram:a-19 -->

図から読み取ってほしいことは 3 つ。

1. **利用者・拡張からの同期は入口バーを通る**。L1 の画面も L2 の拡張も、業務アプリを直接呼ばない。業務アプリ → サービス HUB は、案 A・折衷案では入口を通らず、案 B では 2 つ目の入口を通る（N21: サービス HUB の形）
2. **各アプリが読み書きするのは自分のスキーマだけ**。共通マスタは `hub` を読むだけで、会計 `accounting` に書けるのは仕訳ゲートウェイだけ（§2.1 規則 1・2）
3. **横断 3 帯は層ではなく、複数の層に実装点を持つ**。たとえばテナントは L1・入口・L5 の 3 か所で効く

サービス HUB 層を新しく置くか（在庫・引当などを共通のサービスにするか）は未決で、ハブが止まったときの引当・与信と合わせて 1/8 までに判断する（N21・N25）。[データの置き場所と管理](05-data-future.md) §1 で、**サービス HUB 案 A（今のハブを広げる。図 A-16）** と **サービス HUB 案 B（サービス HUB 層を新設。図 A-17）** を比べている。

<details>
<summary>詳細: なぜこの切り方なのか（捨てた案つき）</summary>

| 判断 | 理由 |
|---|---|
| **拡張を L3 の外に置く** | 内側だと「全データ保有 ⇔ 個社アドオン」の衝突が**コードの中で起きる** |
| **分析をデータ層と分ける** | データ層の一部にすると、**指標定義を誰が持つか（Q-06）が図から消える** |
| **入口を層にしない** | L1 からも L2 からも通る単一入口にしないと、**認証・監査・課金計測を取りこぼす** |
| **横断を層にしない** | テナント分離は「L1 で識別 → 入口バーで確定 → **L5 で RLS 強制**」の 3 点が揃って成立する。1 層に押し込むと実装点の抜けに気づけない |

**言語は「販売管理・新規は Python、生産管理は Java」と仮置き**する（オーナー方針）。生産管理は Java である可能性が高いためで、実物は未確認である。
Python への統一は生産管理を作り直さない限り成り立たない。そこで**混在を前提に、言語の境界を L3 と L4 の間の 1 本に限り**、L4 の契約（HTTP/JSON とイベントスキーマ）を言語に依存させない。Python に統一するか併存するかは未決である（Q-38）。
Java への統一は、既存の販売管理と別の言語になり担当が分断されるため捨てる。

</details>

---

## 5. 既存アプリをどう組み込むか — 推奨は B2

| 観点 | A 作り直し | **B2 サービス HUB で包む** | C そのまま連携 |
|---|---|---|---|
| マスタの一意性 | 保証 | **ハブが真。アプリは読む側へ** | **二重のまま** |
| 「全データ保有」 | 成立 | 成立 | **実質不成立** |
| D-07（既存アプリのブラッシュアップ）との整合 | **食い違う** | 整合 | 整合 |
| Q-29（既存アプリの中身）が未決のまま進めるか | **As-Is 分析が先に立ち締切と衝突** | 方針だけで概要設計へ進める | 進める |
| 本体更新の自由度 | 高 | 中 | **低** |

**B2 の進め方**: 既存アプリの前に窓口（ファサード）を立て、マスタの所有権を先にハブへ移す。取引は CDC（DB の変更を取り出して写す方式）で寄せ、そのうえで機能単位に順次ハブ側へ移す。

<details>
<summary>詳細: 所有権の割り当てと、捨てた案の理由</summary>

**データの真の持ち主**

| 真の持ち主 | データ | 他のモジュール |
|---|---|---|
| **ハブ** | 取引先・商品・組織・従業員・勘定科目・税区分 | 読むだけ。更新はハブ API 経由 |
| 発生元モジュール | 受注・出荷・請求／製造指示・原価 | 正規化コピーをハブへ。仕訳はハブ経由で会計へ |
| **会計** | 仕訳・総勘定元帳 | ハブは参照のみ |
| **拡張機構の格納域（`ext`）** | 拡張データ（顧客が足した項目） | **アプリ本体のテーブルに入れない** |

**捨てた案**

| 案 | 捨てた理由 |
|---|---|
| A 作り直し | **D-07「ブラッシュアップ」と正面から食い違う。** Q-29（既存アプリの中身）が未決で As-Is 工数が出ず、1 月に対してリスクが取れない |
| B1（CDC を恒久構成に） | ハブとアプリ双方がデータを持ち続け、**「どちらが真か」が曖昧なまま固定**される |
| C そのまま連携 | 統合の 3 要素（マスタの共有・伝票の連結・参照の整合）のうち、**マスタの共有と参照の整合が満たせない**。取引先が販売と会計で別物のまま残り、中核主張が崩れる |

</details>

---

## 6. 顧客改修機構はどこに置くか

**L2（本体の外側・入口バーの手前）＋ L5 の拡張データ格納域。**

| # | 原則 | 破ると |
|---|---|---|
| 1 | **メタデータ駆動**（定義はデータ。コード生成して本体に混ぜない） | 本体更新で顧客の生成物が壊れ、個社保守が無限化する（個社カスタムが本体を侵食しない構造。Q-17） |
| 2 | **拡張データは専用格納域。本体テーブルの列を増やさない** | スキーマが顧客ごとに分裂し、横断分析が不可能になる |
| 3 | **本体 → 拡張は一方向依存** | 本体のリファクタが拡張に引っかかる |
| 4 | **実行は分離**（サンドボックス・タイムアウト・テナント別クォータ） | 1 社の重い拡張が他テナントの締めを待たせる |

> 顧客が自由に改修できる範囲（Q-01）の線引きは、**「既定の拡張枠まで」**（分析可能な範囲）を推奨する。任意項目・任意テーブルの追加は「申請・審査つき例外」とする案である。売り文句のどちらを優先するかという経営判断になる。

---

## 7. 先に動かすべきこと

| # | やること | なぜ |
|---|---|---|
| 1 | **既存 DB の 6 項目を調べる**（Q-35） | **接続できれば数時間**。これなしに移行工数は 1 桁の精度でも出ない |
| 2 | **現状クラウドサービスの数字（Q-15）を確定させる** | テナント数とライセンス数は、パーティション設計とコスト試算の**入力**でもある |

1 の 6 項目は、`tenant_id` の有無 / 金額列に浮動小数を使っていないか / マスタに有効期間列があるか / 伝票を UPDATE・DELETE しているか / 制約の有無 / テーブル数とデータ量である。

---

## 関連

- [アーキテクチャ全体像](00-overview.md)
- [インフラ構成](03-infrastructure.md)
- [未決事項台帳](../open-questions.md)
