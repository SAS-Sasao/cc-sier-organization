# 05 — データの置き場所と管理（サービス HUB・データ HUB、メタデータと MDM の将来像）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2026-12-17 |
| ドキュメント種別 | アーキテクチャ（§1 は**比較の素案。方式は未決**、§4〜§9 は将来像。v0.1 叩き台） |
| 文書 ID | **AR-05** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | C-4・E-1・G-3 |
| 対象 | [データモデル](04-data.md)で仕分けたマスタと取引を、**どこに置き・どう流すか**（リアルタイムの共通はサービス HUB、唯一の正式データはデータ HUB。同期 API の技術。スキーマと読み書きの経路）と、**意味（メタデータ）も含めてどう管理し、人と AI エージェントが同じ定義で使えるようにするか** |
| 決めたいこと | サービス HUB の方式（N21）とデータ HUB の置き場所（N27）の判断材料。どの製品・サービスを、いつから使う候補にするか。**決定ではない** |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [データモデル](04-data.md) / [アーキテクチャ全体像](00-overview.md) / [システム構成](02-system.md) / [インフラ構成](03-infrastructure.md) / [AI 駆動開発の将来像](06-ai-driven-future.md) / [事前整理の計画](../pre-project-plan.md) / [未決事項台帳](../open-questions.md) |

> **§4 以降（メタデータと MDM の将来像）は、re:Invent 2026 前後に一般提供が始まった AWS の 2 つの機能（Glue Data Catalog の業務文脈と、AWS Context）を出発点にしている**（出典は §11）。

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
  <a href="../architecture/02-system.html"><title>システム構成を開く</title>
  <rect x="226" y="170" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="189" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システム構成</text>
  </a>
  <a href="../architecture/03-infrastructure.html"><title>インフラ構成を開く</title>
  <rect x="518" y="106" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インフラ構成</text>
  </a>
  <a href="../architecture/04-data.html"><title>データモデルを開く</title>
  <rect x="518" y="138" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データモデル</text>
  </a>
  <rect x="518" y="170" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="189" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データの置き場所と管理</text>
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

**渡す物**: 要件定義書へ「C-4 概念データモデル」、概要設計書へ「G-3 アーキテクチャ方針・確定版」。**この文書で受け持つ成果物**: 「E-1 アーキテクチャ方針」。

<!-- /diagram:o-01 -->
## 0. 先に結論

**置き場所 — 2 つの HUB（§1〜§3）**

1. **HUB は 2 つ**（オーナー方針。§1.0、サービス HUB とデータ HUB（図 A-23））。データは「サービス HUB だけ」「両方」「データ HUB だけ」の 3 区分に分かれる想定。
   - **サービス HUB**（SoE 側。SoE という呼び方は解釈）: 各アプリは自分のデータを持つ
     - アプリ同士を直接（P2P）つなぐとスパゲッティになる。そこで、**複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通**をここで整理し、アプリ同士はここを通してつなぐ
     - オーナーの言葉は「SCM 系の共通項目とトランザクション系の共通項目」。どの取引を当てるかは案（§1.0）
     - 即時の同期 API（[データモデル](04-data.md) §5.3）もここで受ける
   - **データ HUB**（SoR 側。SoR という呼び方も解釈）: マスタも取引も含めて、時間または日次で同期した**唯一の正式データ**
     - **「両方」で持つデータは、データ HUB が完全な正本（D-13 で決定）**
     - **マスタの正式なデータもデータ HUB に置く（解釈）。** マスタを登録・変更する場所（N26）は未決
     - **個別の取引の正本は発生元のアプリで、データ HUB へ同期する（D-14 で決定）**
     - 「唯一の正式データ」は全社で参照・集計するときの唯一の場所、正本は取引を登録・訂正する場所、と分けて使う
     - **データ HUB に残すのは個別アプリの業務ロジックの結果だけで、データを算出する計算ロジックはアプリが持つ（D-15 で決定）**

   §1.1〜§1.4 は**サービス HUB の作り方（1 つにまとめるか、サービスに分けるか）の比較**である。
   - 案 A は今のハブを広げる。案 B は共通ごとにサービスに分けて API の入口を置く
   - **規模・整合性・未決への依存では A、障害の影響の分け方・外部公開・変更のしやすさでは B が有利**
   - **費用は試算していない**（動かすものの数からは A が小さい見込み）
2. **推すのは「A で始め、B に切り出せる形にしておく」折衷案**（§1.4）。サービス HUB の形（N21）は、**費用の試算（[事前整理の計画](../pre-project-plan.md) P3）の後**にオーナーが決める。システムアーキテクチャ全体図（図 A-01）と[インフラ構成](03-infrastructure.md)はその後に描き直す（§3）
3. **同期 API の技術は、HTTPS + JSON（REST・契約は OpenAPI）と利用者の JWT を推す**（§1.6、同期 API の技術（図 A-21））。入口（自前・API Gateway・ALB）と実装の枠組みは未決
4. **どちらの案でも、ハブ（入口）が止まると引当・与信を使う受注が止まる。** [システム構成](02-system.md) §2 の「ハブが止まっても既存取引先の受注は続けられる」とどう両立させるかは、まだ決めていない（ハブが止まったときの受注の扱い。N25）

**管理 — メタデータと MDM の将来像（§4〜§9）**

5. **MDM とメタデータ管理は別の仕事。** MDM は「値の正本」（この品目の正式名称は何か）、メタデータ管理は「意味の正本」（「純売上」とは何か、どのテーブルを使うべきか、誰が決めるか）を扱う。[データモデル](04-data.md) は前者を整理した。本書は後者を足して、2 つをつなぐ
6. **中心の候補は AWS Glue Data Catalog。**
   - 自動検出・業務文脈（用語集・フォーム・参照リンク）・検索は 2026-11-29 に一般提供が始まった（商用 32 リージョン）
   - **Aurora のテーブルの中身（列・キー・制約・行レベルセキュリティの設定）を取り込む部分はプレビュー**で、東京を含む 9 リージョンが対象
   - [データモデル](04-data.md) の表の列（区分・決める人・正本・履歴）は、そのままフォームの項目にできると想定している（§7）
7. **AI エージェントへの橋渡しは 2 通りある。** Claude Code が Glue の検索 API を直接呼ぶ形（re:Invent のデモの形）と、AWS Context を MCP でつなぐ形である。
   - **AWS Context は東京リージョンで提供されていない**（2026-12-01 時点で 3 リージョンのみ）
   - 顧客のデータの置き場所を東京に限るなら、当面は前者が候補
   - **ただし、Glue の検索 API が東京で使えることが前提**（未確認。[確認事項一覧](../verification-items.md) の AR-05-2）
8. **定義の原本は GitHub に置くのがよいと考える。** 用語集とデータの約束ごとをファイルにし、PR で承認し、Actions でカタログへ反映する。Glue の参照リンクは Git の文書を指せることを公式ドキュメントで確認した
9. **名寄せには AWS Entity Resolution が候補になる**（ルールや機械学習で同じ相手を結ぶ）。ただし東京で使えるかは確認できていない
10. **これらは「開発・運用する側」の道具だ。顧客ごとの業務用語は別に考える必要がある。**
    - Glue の既定のカタログは AWS アカウント × リージョンに 1 つで（外部のカタログは追加できる）、GrowthNow は 1 つの DB を多数のテナントで共有する。テナントごとに見える範囲を分けられるかは確認していない
    - 顧客が自分の言葉で指標を定義する仕組みは、製品の中に作ることになると想定している（「BI ツール不要」の水準と指標定義の持ち主。Q-06）

---

## 1. サービス HUB とデータ HUB

どの取引を共通にするか（洗い出し・仕分け・7W2H・汎化）は [データモデル](04-data.md) §5 にある。

### 1.0 2 つの HUB

**図 A-23** サービス HUB とデータ HUB

オーナーのイメージ（2026-12-16）を図にした。アプリ同士は直接つながずサービス HUB で整理し、正式なデータはデータ HUB に 1 つ持つ。上から下へ、利用者、業務アプリ、サービス HUB、同期、データ HUB の順に読む。右上は 7 アプリをつなぐ線の数の比べで、下の 3 区分の中身は、図の下の「どちらの HUB で持つか — 3 区分」の表にある。

<!-- diagram:a-23 -->

<svg viewBox="0 -28 1084 896" role="img" aria-label="サービス HUB とデータ HUB。上から利用者（L1）、業務アプリ（L3）、サービス HUB（L4）、同期、データ HUB（L5 の hub）の順。業務アプリは自分のデータを持ち（取引の正本はアプリ。D-14）、アプリどうしは直接つながず、同期 API でサービス HUB を通す。サービス HUB には在庫の照会・引当・移動・ロット、与信（候補）・採番・承認の受付（候補）、同期 API の受け口、イベントの中継、仕訳ゲートウェイ、取込がある。仕訳は仕訳ゲートウェイから会計へ渡す。アプリの確定した取引とサービス HUB の結果は、時間または日次でデータ HUB へ同期し、データ HUB はマスタと取引の正式なデータを 1 つだけ持つ。マスタは業務アプリへ配信し（読むだけ）、分析・AI・BI はデータ HUB を読む。右上は 7 アプリをつなぐ線の数の比べで、直接つなぐと 21 本、サービス HUB を通すと 7 本。持つ場所は 3 区分（中身は案）。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA23" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="8" y="76" width="876" height="122" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="8" y="224" width="844" height="228" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="150" y="254" width="548" height="68" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="150" y="330" width="548" height="68" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="8" y="558" width="876" height="138" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <line x1="995.0" y1="32.0" x2="1023.1" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="995.0" y1="32.0" x2="1030.1" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="995.0" y1="32.0" x2="1010.6" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="995.0" y1="32.0" x2="979.4" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="995.0" y1="32.0" x2="959.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="995.0" y1="32.0" x2="966.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1023.1" y1="45.6" x2="1030.1" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1023.1" y1="45.6" x2="1010.6" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1023.1" y1="45.6" x2="979.4" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1023.1" y1="45.6" x2="959.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1023.1" y1="45.6" x2="966.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1030.1" y1="76.0" x2="1010.6" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1030.1" y1="76.0" x2="979.4" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1030.1" y1="76.0" x2="959.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1030.1" y1="76.0" x2="966.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1010.6" y1="100.4" x2="979.4" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1010.6" y1="100.4" x2="959.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1010.6" y1="100.4" x2="966.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="979.4" y1="100.4" x2="959.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="979.4" y1="100.4" x2="966.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="959.9" y1="76.0" x2="966.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="995.0" y1="182" x2="995.0" y2="146.0" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="995.0" y1="182" x2="1023.1" y2="159.6" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="995.0" y1="182" x2="1030.1" y2="190.0" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="995.0" y1="182" x2="1010.6" y2="214.4" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="995.0" y1="182" x2="979.4" y2="214.4" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="995.0" y1="182" x2="959.9" y2="190.0" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="995.0" y1="182" x2="966.9" y2="159.6" stroke="var(--accent)" stroke-width="1.8"/>
  <path d="M266.333 56 L266.333 76" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M513 56 L513 76" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M759.667 56 L759.667 76" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M198.429 188 L198.429 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M303.286 188 L303.286 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M408.143 188 L408.143 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M513 188 L513 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M617.857 188 L617.857 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M722.714 188 L722.714 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M815.571 254 L815.571 188" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M360 452 L360 480" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M868 198 L868 480" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M592 538 L592 558" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M136 558 L136 198" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M884 663 L908 663" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <text x="16" y="20" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <text x="16" y="40" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <text x="16" y="57" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">SoE の窓口（解釈）</text>
  <rect x="150" y="0" width="232.667" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>TypeScript</title><rect x="156.0" y="17.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,20.1) scale(0.65833) translate(-0,-0)"><g fill="#3178C6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g></g></g>
  <text x="280.333" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">社員・店舗・倉庫</text>
  <text x="280.333" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面（TypeScript）</text>
  <rect x="396.667" y="0" width="232.667" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(403.7,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="527" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客</text>
  <text x="527" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">EC・店頭</text>
  <rect x="643.3" y="0.0" width="232.7" height="56.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M649.3,0.0 V56.0 M870.0,0.0 V56.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="759.667" y="15.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部</text>
  <text x="759.667" y="32.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">他社の API（アドオンは</text>
  <text x="759.667" y="49.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化）</text>
  <g transform="translate(352.7,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="16" y="96" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <text x="16" y="116" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務アプリ</text>
  <text x="16" y="134" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（取引の正本）</text>
  <text x="16" y="176" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">取引が起きる場所</text>
  <text x="150" y="96" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">それぞれ自分のデータを持つ（正本はアプリ。D-14）。アプリどうしは直接つながない</text>
  <rect x="150.0" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Python</title><rect x="156.0" y="140.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,143.1) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <text x="212.429" y="138.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="212.429" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Python</text>
  <text x="212.429" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（仮置き）</text>
  <rect x="254.9" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Java</title><rect x="260.9" y="140.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(263.94,143.08) scale(0.66) translate(-0,-0)"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z" fill="#000000"/></g></g>
  <text x="317.286" y="138.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="317.286" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Java</text>
  <text x="317.286" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（仮置き）</text>
  <rect x="359.7" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="408.143" y="155.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理</text>
  <rect x="381.771" y="102" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="417.171" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="464.6" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="513" y="155.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">購買</text>
  <rect x="486.629" y="102" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="522.029" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="569.4" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="617.857" y="147" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HCM</text>
  <text x="617.857" y="164" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存</text>
  <rect x="674.3" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="722.714" y="138" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・</text>
  <text x="722.714" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">明細</text>
  <text x="722.714" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">群は仮</text>
  <rect x="696.343" y="102" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="731.743" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="779.1" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="827.571" y="138.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="827.571" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">イベントで</text>
  <text x="827.571" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受ける</text>
  <rect x="801.2" y="102" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="836.6" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <text x="16" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <text x="16" y="264" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">すぐに要る</text>
  <text x="16" y="282" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の処理</text>
  <text x="16" y="302" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">SoE 側・整理と中継</text>
  <rect x="32.16" y="319" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="64.08" y="332.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N21</text>
  <text x="150" y="244" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通を整理する</text>
  <text x="158" y="270" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">SoE・SCM の共通（在庫まわり。当てはめは案）</text>
  <rect x="158.0" y="276.0" width="127.0" height="40.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="221.5" y="292" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">在庫の照会</text>
  <text x="221.5" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-01</text>
  <rect x="293.0" y="276.0" width="127.0" height="40.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="356.5" y="292" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">引当</text>
  <text x="356.5" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-02</text>
  <rect x="428.0" y="276.0" width="127.0" height="40.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="491.5" y="292" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">在庫の移動</text>
  <text x="491.5" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-03</text>
  <rect x="563.0" y="276.0" width="127.0" height="40.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="626.5" y="292" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ロット</text>
  <text x="626.5" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-04</text>
  <text x="158" y="346" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">取引の共通</text>
  <rect x="158.0" y="352.0" width="172.0" height="40.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="244" y="368" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">与信</text>
  <text x="244" y="385" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-13・候補</text>
  <rect x="338.0" y="352.0" width="172.0" height="40.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="424" y="368" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">採番</text>
  <text x="424" y="385" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-71</text>
  <rect x="518.0" y="352.0" width="172.0" height="40.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="604" y="368" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認の受付</text>
  <text x="604" y="385" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-72・候補</text>
  <rect x="712.0" y="254.0" width="132.0" height="92.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="778" y="278.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳</text>
  <text x="778" y="296.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ゲートウェイ</text>
  <text x="778" y="313.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計へは 1 経路</text>
  <text x="778" y="330.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（構成の規則 1）</text>
  <rect x="712.0" y="354.0" width="132.0" height="44.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>AWS Transfer Family</title><rect x="718.0" y="365.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(721.1,368.1) scale(0.24688) translate(-0,-0)"><g id="A23i0Icon-Architecture/48/Arch_AWS-Transfer-Family_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A23i0Icon-Architecture-BG/48/Migration-Transfer" fill="#01A88D"> <rect id="A23i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M51.924,21.3825 C51.77,21.7565 51.404,21.9995 51,21.9995 L47,21.9995 L47,27.9995 L49,27.9995 C49.553,27.9995 50,28.4475 50,28.9995 L50,51.9995 C50,52.5515 49.553,52.9995 49,52.9995 L15,52.9995 C13.346,52.9995 12,51.6535 12,49.9995 L12,21.9995 C12,21.4475 12.447,20.9995 13,20.9995 L24.076,20.9995 C24.386,20.9995 24.679,21.1435 24.868,21.3885 L26.884,23.9995 L31,23.9995 L31,25.9995 L26.393,25.9995 C26.083,25.9995 25.79,25.8565 25.601,25.6115 L23.585,22.9995 L14,22.9995 L14,49.9995 C14,50.5505 14.448,50.9995 15,50.9995 C15.552,50.9995 16,50.5505 16,49.9995 L16,28.9995 C16,28.4475 16.447,27.9995 17,27.9995 L31,27.9995 L31,29.9995 L18,29.9995 L18,49.9995 C18,50.3525 17.928,50.6855 17.816,50.9995 L48,50.9995 L48,29.9995 L47,29.9995 L45,29.9995 L43,29.9995 L43,27.9995 L45,27.9995 L45,20.9995 C45,20.4475 45.447,19.9995 46,19.9995 L48.586,19.9995 L43,14.4135 L37.414,19.9995 L40,19.9995 C40.553,19.9995 41,20.4475 41,20.9995 L41,25.9995 L41,29.9995 L41,31.9995 L45,31.9995 C45.404,31.9995 45.77,32.2435 45.924,32.6165 C46.079,32.9905 45.993,33.4205 45.707,33.7065 L37.707,41.7065 C37.512,41.9025 37.256,41.9995 37,41.9995 C36.744,41.9995 36.488,41.9025 36.293,41.7065 L28.293,33.7065 C28.007,33.4205 27.921,32.9905 28.076,32.6165 C28.231,32.2435 28.596,31.9995 29,31.9995 L33,31.9995 L33,25.9995 L35,25.9995 L35,32.9995 C35,33.5515 34.553,33.9995 34,33.9995 L31.414,33.9995 L37,39.5855 L42.586,33.9995 L40,33.9995 C39.447,33.9995 39,33.5515 39,32.9995 L39,29.9995 L39,25.9995 L39,21.9995 L35,21.9995 C34.596,21.9995 34.231,21.7565 34.076,21.3825 C33.921,21.0085 34.007,20.5785 34.293,20.2925 L42.293,12.2925 C42.684,11.9025 43.317,11.9025 43.707,12.2925 L51.707,20.2925 C51.993,20.5785 52.079,21.0085 51.924,21.3825" id="A23i0AWS-Transfer-Family_Icon-48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="792" y="372" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取込</text>
  <text x="792" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ファイル・SFTP</text>
  <rect x="154.0" y="406.0" width="332.0" height="40.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="150.0" y="421.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="485.0" y="421.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="320" y="422" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API の受け口</text>
  <text x="320" y="439" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">P2P でつながない線の集約点</text>
  <path d="M514.0,406.0 H836.0 A8.0,20.0 0 0 1 836.0,446.0 H514.0 A8.0,20.0 0 0 1 514.0,406.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M836.0,406.0 A8.0,20.0 0 0 0 836.0,446.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="672" y="422" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベントの中継</text>
  <text x="672" y="439" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリ → アプリの通り道</text>
  <text x="206.429" y="215" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">同期 API</text>
  <text x="809.571" y="215" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳を渡す</text>
  <text x="16" y="493" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">同期</text>
  <text x="16" y="510" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3・L4 → L5</text>
  <text x="16" y="527" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">時間・日次</text>
  <text x="16" y="544" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（分の遅れは別）</text>
  <rect x="300" y="480" width="584" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="592" y="496.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">確定した取引とマスタの変更を送る</text>
  <text x="592" y="513.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">イベント（Outbox）と定時の同期。間隔は時間・日次</text>
  <text x="592" y="530.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伝票の連結 TR-70・操作の記録 TR-73 は分の遅れ（置き場所は §1.0）</text>
  <rect x="368.16" y="471" width="99.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="418.08" y="484.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">間隔は未決 N27</text>
  <text x="368" y="466" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">サービス HUB の結果（引当・移動など）</text>
  <text x="861" y="466" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">アプリの確定した取引</text>
  <text x="16" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L5 データ基盤</text>
  <text x="16" y="598" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ HUB</text>
  <text x="16" y="616" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（唯一の</text>
  <text x="16" y="634" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">正式データ）</text>
  <g><title>Amazon Aurora</title><rect x="16.0" y="646.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(19.1,649.1) scale(0.24688) translate(-0,-0)"><g id="A23i1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A23i1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A23i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A23i1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="42.0" y="646.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(45.1,649.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="150" y="575" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">マスタも取引も、時間または日次で同期した「正式なデータ」を 1 つだけ持つ</text>
  <path d="M150.0,597.0 A87.0,7.0 0 0 1 324.0,597.0 V663.0 A87.0,7.0 0 0 1 150.0,663.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M150.0,597.0 A87.0,7.0 0 0 0 324.0,597.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="237" y="624" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">マスタ（MDM）</text>
  <text x="237" y="641" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 23・</text>
  <text x="237" y="658" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 14</text>
  <rect x="256.16" y="578" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="288.08" y="591.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N26</text>
  <path d="M334.0,597.0 A87.0,7.0 0 0 1 508.0,597.0 V663.0 A87.0,7.0 0 0 1 334.0,663.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M334.0,597.0 A87.0,7.0 0 0 0 508.0,597.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="421" y="624" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">トランザクション</text>
  <text x="421" y="641" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全アプリの確定取引と</text>
  <text x="421" y="658" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス HUB の結果</text>
  <path d="M518.0,597.0 A87.0,7.0 0 0 1 692.0,597.0 V663.0 A87.0,7.0 0 0 1 518.0,663.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M518.0,597.0 A87.0,7.0 0 0 0 692.0,597.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="605" y="624" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">伝票の連結</text>
  <text x="605" y="641" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">元の取引 ↔ 先の取引</text>
  <text x="605" y="658" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（X8）</text>
  <path d="M702.0,597.0 A87.0,7.0 0 0 1 876.0,597.0 V663.0 A87.0,7.0 0 0 1 702.0,663.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M702.0,597.0 A87.0,7.0 0 0 0 876.0,597.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="789" y="624" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">履歴</text>
  <text x="789" y="641" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">追記のみ・基準日で引ける</text>
  <text x="789" y="658" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">訂正・削除の記録</text>
  <text x="150" y="688" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">置き場所（同じ Aurora の別スキーマか別の DB か）は未決（N27）。L5 のほかの区画は図 A-19</text>
  <text x="600" y="553" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">時間・日次で同期</text>
  <text x="143" y="514" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">マスタを配信（読むだけ）</text>
  <text x="995" y="16" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">7 アプリをつなぐ線の数</text>
  <circle cx="995.0" cy="32.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1023.1" cy="45.6" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1030.1" cy="76.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1010.6" cy="100.4" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="979.4" cy="100.4" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="959.9" cy="76.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="966.9" cy="45.6" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="995" y="128" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">直接（P2P）: 21 本</text>
  <circle cx="995.0" cy="146.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1023.1" cy="159.6" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1030.1" cy="190.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1010.6" cy="214.4" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="979.4" cy="214.4" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="959.9" cy="190.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="966.9" cy="159.6" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="995.0" cy="182.0" r="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="995" y="242" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">サービス HUB: 7 本</text>
  <rect x="908" y="290" width="174" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="995" y="315" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">SoE（つながりの系）</text>
  <text x="995" y="332" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者の操作に応える側</text>
  <text x="995" y="349" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">速さ・止まらないこと</text>
  <text x="995" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（呼び方は解釈。未確認）</text>
  <rect x="908" y="540" width="174" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="995" y="559" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">SoR（記録の系）</text>
  <text x="995" y="576" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正式な記録を持つ側</text>
  <text x="995" y="593" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正しさ・1 つであること</text>
  <text x="995" y="610" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（呼び方は解釈。未確認）</text>
  <rect x="908" y="632" width="174" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="995" y="650.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分析・AI・BI</text>
  <text x="995" y="667.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ HUB を</text>
  <text x="995" y="684.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む（L6）</text>
  <text x="16" y="726" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">持つ場所の</text>
  <text x="16" y="744" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">3 区分（中身は案）</text>
  <rect x="150" y="708" width="236.667" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="268.333" y="727" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">サービス HUB だけ</text>
  <text x="268.333" y="744" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L5 のサービス HUB のデータ</text>
  <rect x="398.667" y="708" width="236.667" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="517" y="727" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">両方</text>
  <text x="517" y="744" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">いまの値は L4、正式は L5 の hub</text>
  <rect x="647.333" y="708" width="236.667" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="765.667" y="727" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データ HUB だけ</text>
  <text x="765.667" y="744" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L5 の hub</text>
  <text x="908" y="728" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">各区分の中身は下の表</text>
  <text x="1078" y="776" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="785" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="800.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="785" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="348" y="800.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="785" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="800.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="785" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="545.32" y="800.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="785" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="654.12" y="800.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="714.48" y="785" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="800.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="785" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="800.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="785" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="800.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="785" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="800.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="10" y="838" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="824.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,824.0 V844.0 M70.0,824.0 V844.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="838" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外のシステム</text>
  <rect x="172.0" y="824.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="204" y="838" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ・処理</text>
  <rect x="298.0" y="824.0" width="18.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="294.0" y="830.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="315.0" y="830.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="326" y="838" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">API</text>
  <path d="M369.2,824.0 H386.5 A4.3,10.0 0 0 1 386.5,844.0 H369.2 A4.3,10.0 0 0 1 369.2,824.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M386.5,824.0 A4.3,10.0 0 0 0 386.5,844.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="396.88" y="838" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント</text>
  <path d="M462.9,828.0 A13.0,4.0 0 0 1 488.9,828.0 V840.0 A13.0,4.0 0 0 1 462.9,840.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M462.9,828.0 A13.0,4.0 0 0 0 488.9,828.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="494.88" y="838" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB（データ）</text>
  <rect x="586.8" y="825" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="604.8" y="838.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="628.8" y="838" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <rect x="688.8" y="825" width="22" height="18" rx="3" fill="none" stroke="var(--muted)" stroke-width="1.2"/><path d="M670.8 834 L688.8 834" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA23)"/>
  <text x="716.8" y="838" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠に着く線 = 枠の中の全部が相手</text>
  <path d="M50 858 L84 858" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA23)"/>
  <text x="90" y="862" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">すぐにやり取り（同期 API は図 A-21）</text>
  <path d="M333.6 858 L367.6 858" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <text x="373.6" y="862" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント、または時間・日次で写す</text>
</svg>

<!-- /diagram:a-23 -->

| | サービス HUB | データ HUB |
|---|---|---|
| ねらい | アプリ同士を**直接（P2P）つながない**。つなぐとスパゲッティになる | 正式なデータを**1 つ**にする |
| 系（呼び方は解釈） | SoE（利用者の操作に応える側。速さ・止まらないこと） | SoR（正式な記録の側。正しさ・1 つであること） |
| 持つもの | 複数のアプリが使い、アプリごとに持つと**項目が増える・複雑になる・食い違う**共通（オーナー: 「SCM 系の共通項目とトランザクション系の共通項目」）。**当てはめ（案）**: SCM の共通 = 在庫の照会・引当・在庫の移動・ロット、取引の共通 = 与信・採番・承認の受付 | **マスタ（MDM のゴールデン）と取引の両方**。全アプリの確定した取引と、サービス HUB の結果 |
| アプリとの関係 | アプリは自分のデータを持ったまま、共通の部分だけをサービス HUB に聞く・書く | アプリとサービス HUB から、**時間または日次で同期**して受け取る。マスタは配信する |
| 時間 | 即時（同期 API。[データモデル](04-data.md) §5.3 の線 1）と、アプリ間のイベントの中継 | 時間・日次（同期の間隔は未決。N27） |
| 技術 | 同期 API は §1.6（図 A-21） | Aurora PostgreSQL の想定（仮置き。[インフラ構成](03-infrastructure.md) の DB に合わせた）。同じ DB の別スキーマか、別の DB かは未決（N27） |

**どちらの HUB で持つか — 3 区分**（区分はオーナー方針。各区分の中身は案）

| 区分 | 何を持つか（案） | 理由 |
|---|---|---|
| **サービス HUB だけ** | 採番の連番、冪等キー、流量の制御と認可の状態、イベントの中継の送り状態（Outbox） | 業務の記録ではなく、サービス HUB を動かすための状態。正式なデータとして残す意味が薄い |
| **両方** | 在庫の数・引当・ロット・与信の残り・承認の途中 | **いまの値（即時に読み書きする値）はサービス HUB、正式な記録はデータ HUB**。確定した分を時間または日次でデータ HUB へ同期する |
| **データ HUB だけ** | マスタのゴールデン（[データモデル](04-data.md) の 23 件）・共通コード、個別アプリの確定した取引（受注・出荷・請求・仕訳・給与・勤怠・POS など）、伝票の連結（TR-70）、操作の記録（TR-73）、履歴、残高（アプリが計算した結果） | 即時には要らない正式な記録で、アプリ同士で即時にやりとりしないもの。**業務ロジックの結果だけを残し、計算ロジックと計算途中のデータはアプリに置く（D-15 で決定）** |

「両方」の中身は、[データモデル](04-data.md) §5.5 の共通・共通の候補のうち、在庫の照会・引当・移動・ロット・与信・承認に当たる。採番・伝票の連結・操作の記録は別の区分である。

**「両方」で持つものは、同期の間はサービス HUB の値のほうが新しくなる。**

- 正本は**データ HUB**（D-13 で決定）。正とするのは同期が済んだ時点の値と読んでいる（解釈）
- 食い違ったとき、サービス HUB にあってまだ同期していない値（直近の引当など）をどう扱うかは決めていない。突き合わせの手順（在庫の棚卸しのように差を出して直すか）も決めていない

マスタは「データ HUB だけ」に置き、サービス HUB とアプリへは配信する案にした。ただし、サービス HUB が品目・取引先を即時に引く必要があるため、**写しを持つなら「両方」に移る**（マスタを登録・変更する場所（N26）と一緒に決める）。

**「ハブ」という言葉の対応**: 次の所の「ハブ」「`hub`」は、[インフラ構成](03-infrastructure.md) §4.1 の `hub` スキーマ（今のマスタ管理ハブ）を指す。

- [データモデル](04-data.md) §5.3〜§5.5・§5.6
- サービス HUB 案 A・案 B（図 A-16・A-17）、取引の時間の線引き（図 A-18）、取引テーブルの汎化（図 A-22）

`hub` にはマスタ（本節ではデータ HUB）と在庫の移動・残高（本節では両方）が同居している。本節のイメージではサービス HUB とデータ HUB に分かれるが、どう分けるかは未決である（データ HUB の置き場所。N27）。

**ほかの整理との関係**

1. **サービス HUB に入れる基準**は「**直接つなぐと絡まるかどうか**」で、[データモデル](04-data.md) §5.3 の「即時かどうか」より広い基準だ。
   - データモデル §5.5 の仕分け（共通 6・候補 3）は、両方の基準で同じ結果になると見ている
   - 共通の 6 件はどれも複数のアプリが書くか、途中で読むためである（[確認事項一覧](../verification-items.md) の AR-05-31）
2. **§1.1〜§1.4 の 2 案は、サービス HUB の作り方の比較**である。案 A は「サービス HUB を 1 つのサービスにまとめる」、案 B は「共通ごとにサービスに分け、入口を置く」である
3. **マスタの正式なデータはデータ HUB** に置く。マスタを**登録・変更する場所**（N26）は未決である。候補は、データ HUB で登録して配信する形と、サービス HUB で受けてデータ HUB に同期する形
4. [システム構成](02-system.md) の「マスタはデータ HUB 方式」と同 §4 の L5「データ基盤（hub がデータ HUB）」は、本節のデータ HUB に当たると読んでいる（未確認）。取引の扱いは次のとおり。
   - システム構成も §1・§5 で、確定した取引の結果（受注明細 ID・数量・製造指図 ID・仕訳 ID など）の正規化コピーをハブに持たせている
   - 本節ではそれを**時間・日次で同期した「唯一の正式データ」と位置づけ、全アプリの確定した取引の結果を持たせる**
   - データ HUB に残すのは業務ロジックの結果だけ（D-15 で決定）で、システム構成の「確定した結果の正規化コピー」と考え方は同じ
   - 取引の正本はシステム構成 §1 のとおり各アプリで、データ HUB の取引はそこから同期した写し（D-14 で決定）
5. 伝票の連結（TR-70）と操作の記録（TR-73）は分の遅れでよい共通（[データモデル](04-data.md) §5.3）。**サービス HUB で受けるか、データ HUB に直接送るか**は決めていない（データ HUB の置き場所と同期の間隔。N27）

**なぜ 2 つに分けるのか（解釈）**: SoE は止まらないこと、SoR は正しく 1 つであることが要求の中心で、求めるものが違う。

- 同じ DB に置けば作りは小さい。別に置けば、片方の負荷や障害がもう片方に響きにくくなる
- どちらにするかは未決（データ HUB の置き場所。N27）で、**費用は試算していない**


### 1.1 （サービス HUB の作り方）案 A — 今のハブを広げる

今のハブに共通トランザクションの機能を足す形を示す。案 B の図と同じ並びで描き、太い枠が案 B と違う所である。

<!-- diagram:a-16 -->

<svg viewBox="0 -28 1084 718" role="img" aria-label="案 A 今のハブを広げる。利用者は画面から業務アプリ（販売・生産・店舗・購買・HCM・勤怠・経費・明細・会計）を使う。販売・生産・店舗・購買は同期 API でハブサービスの共通トランザクションのモジュール（在庫の照会・引当・移動・ロット、与信は候補）を呼び、HCM と勤怠・経費・明細はマスタを呼び（発令）、仕訳ゲートウェイはイベントで会計へ仕訳を渡す。ハブには採番・伝票の連結・操作の記録（候補）・承認（候補）・イベントの送り出しもある。デプロイは 1 つで、Aurora の 1 クラスタにハブとアプリのスキーマが同居し、ハブの中は 1 トランザクションにできる。外部向けの入口は未整理。太い枠は案 B と違う所。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA16" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="172" y="232" width="911" height="192" rx="10" fill="var(--bg3)" stroke="var(--accent)" stroke-width="2.4"/>
  <path d="M150 51 L180 51" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA16)"/>
  <path d="M1015.43 250 L1015.43 80" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA16)"/>
  <path d="M240.571 80 L240.571 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA16)"/>
  <path d="M369.714 80 L369.714 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA16)"/>
  <path d="M498.857 80 L498.857 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA16)"/>
  <path d="M628 80 L628 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA16)"/>
  <path d="M757.143 80 L757.143 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA16)"/>
  <path d="M886.286 80 L886.286 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA16)"/>
  <path d="M150 169 L164 169 L164 306 L180 306" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA16)"/>
  <path d="M628 424 L628 444" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA16)"/>
  <text x="180" y="12" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">業務アプリ（正本は各アプリ）</text>
  <rect x="180.0" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="240.571" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="240.571" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ベータ版あり</text>
  <rect x="309.1" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="369.714" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="369.714" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC</text>
  <rect x="438.3" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="498.857" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="498.857" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存は未確認</text>
  <rect x="567.4" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="628" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">購買</text>
  <text x="628" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">対象か未決</text>
  <rect x="613.771" y="10" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="649.171" y="23.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="696.6" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="757.143" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HCM</text>
  <text x="757.143" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ほぼ完成</text>
  <rect x="825.7" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="886.286" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="886.286" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">群は仮</text>
  <rect x="872.057" y="10" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="907.457" y="23.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="954.9" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="1015.43" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="1015.43" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どこに入るか</text>
  <rect x="1001.2" y="10" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1036.6" y="23.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="0" y="22" width="150" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(7.0,41.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="89" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <text x="89" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社員・店舗・倉庫</text>
  <text x="165" y="44" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">画面</text>
  <rect x="0.0" y="138.0" width="150.0" height="62.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M6.0,138.0 V200.0 M144.0,138.0 V200.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="75" y="156.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部</text>
  <text x="75" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客のアドオン・</text>
  <text x="75" y="190.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">他社のシステム</text>
  <text x="75" y="218" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">外部向けの入口は未整理</text>
  <rect x="0" y="268" width="150" height="124" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Cognito</title><rect x="6.0" y="319.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,322.1) scale(0.24688) translate(-0,-0)"><g id="A16i0Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A16i0Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="A16i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="A16i0Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="89" y="283.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API の技術</text>
  <text x="89" y="300.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">HTTPS + JSON</text>
  <text x="89" y="317.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（REST）</text>
  <text x="89" y="334.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">契約は OpenAPI</text>
  <text x="89" y="351.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者の JWT</text>
  <text x="89" y="368.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Cognito）</text>
  <text x="89" y="385.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">候補は図 A-21</text>
  <rect x="954.9" y="250.0" width="121.1" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="1015.43" y="274.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="1015.43" y="291.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確定イベントを</text>
  <text x="1015.43" y="308.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳にして渡す</text>
  <text x="1008.43" y="108" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳（イベント）</text>
  <text x="628" y="414" text-anchor="middle" font-size="14" font-weight="700" fill="var(--accent)">ハブサービス（マスタ管理ハブ）— デプロイは 1 つ・Python + ASGI on ECS Fargate（仮置き）</text>
  <g><title>Python</title><rect x="942.4" y="398.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(945.4,401.1) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <g><title>Amazon ECS</title><rect x="968.4" y="398.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(971.4,401.1) scale(0.24688) translate(-0,-0)"><g id="A16i1Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A16i1Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A16i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A16i1Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="180" y="250" width="508.571" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="434.286" y="274.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通トランザクション（モジュール）</text>
  <text x="434.286" y="291.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の照会・引当・移動・ロット（TR-01〜04）</text>
  <text x="434.286" y="308.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">与信（TR-13・候補）</text>
  <rect x="696.571" y="250" width="250.286" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="821.714" y="274.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">マスタ</text>
  <text x="821.714" y="291.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン・共通コード</text>
  <text x="821.714" y="308.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">発令で所属を更新</text>
  <rect x="180" y="342" width="121.143" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="240.571" y="363" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">採番</text>
  <text x="240.571" y="380" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-71</text>
  <rect x="309.143" y="342" width="121.143" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="369.714" y="363" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">伝票の連結</text>
  <text x="369.714" y="380" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-70</text>
  <rect x="438.286" y="342" width="121.143" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="498.857" y="363" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">操作の記録</text>
  <text x="498.857" y="380" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-73・候補</text>
  <rect x="567.429" y="342" width="121.143" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="628" y="363" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認</text>
  <text x="628" y="380" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-72・候補</text>
  <rect x="696.571" y="342" width="250.286" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="821.714" y="363" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベントの送り出し</text>
  <text x="821.714" y="380" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Outbox → ジョブ表</text>
  <text x="764.143" y="108" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">発令</text>
  <text x="247.571" y="108" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">同期 API</text>
  <path d="M180.0,451.0 A448.0,7.0 0 0 1 1076.0,451.0 V521.0 A448.0,7.0 0 0 1 180.0,521.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><path d="M180.0,451.0 A448.0,7.0 0 0 0 1076.0,451.0" fill="none" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Amazon Aurora</title><rect x="186.0" y="469.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(189.1,472.1) scale(0.24688) translate(-0,-0)"><g id="A16i2Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A16i2Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A16i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A16i2Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="186.0" y="494.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(189.1,497.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="642" y="480" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora PostgreSQL（1 クラスタ）</text>
  <text x="642" y="497" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub・sales・production・hcm・accounting のスキーマ（店舗・購買は未割当。インフラ構成 §4.1）</text>
  <text x="642" y="514" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブの中（在庫・引当・与信）は 1 トランザクションにできる。受注（sales）と引当は別のトランザクション</text>
  <text x="180" y="550" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">動かすもの: ハブサービス 1 つ + 各アプリ（イベントは PostgreSQL のジョブ表で始められる）</text>
  <g><title>PostgreSQL</title><rect x="788.1" y="534.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(791.2,537.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="180" y="570" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">名前・API・サービスの切り方は案。仕訳はイベントで受けて会計へ渡す（システム構成の規則 1）</text>
  <text x="1078" y="588" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="597" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="348" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="597" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="597" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="545.32" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L3 業務アプリ</text>
  <rect x="597.76" y="597" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="654.12" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="714.48" y="597" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="597" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="597" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="10" y="650" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="636.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ・処理</text>
  <rect x="172.0" y="636.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M178.0,636.0 V656.0 M192.0,636.0 V656.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="204" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外のシステム</text>
  <path d="M294.0,640.0 A13.0,4.0 0 0 1 320.0,640.0 V652.0 A13.0,4.0 0 0 1 294.0,652.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M294.0,640.0 A13.0,4.0 0 0 0 320.0,640.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="326" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <rect x="357.92" y="638" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="389.92" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案 A と案 B で違う所</text>
  <rect x="533.6800000000001" y="637" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="551.6800000000001" y="650.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="575.68" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <path d="M617.6800000000001 646 L651.6800000000001 646" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA16)"/>
  <text x="657.68" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">呼び出し（同期 API など）</text>
  <path d="M830.48 646 L864.48 646" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA16)"/>
  <text x="870.48" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント・未整理の経路</text>
</svg>

<!-- /diagram:a-16 -->

マスタ管理ハブ（`hub` スキーマとハブサービス）に、共通トランザクションの API を足す。[システム構成](02-system.md)・[データモデル](04-data.md) が今想定している形の延長。

### 1.2 （サービス HUB の作り方）案 B — 共通ごとにサービスに分け、入口を置く

共通の処理をサービスに分け、手前に API の入口を置く形を示す。案 A の図と同じ並びで描き、太い枠が案 A と違う所である（仕訳ゲートウェイは、案 A ではハブの中、案 B では別のサービス）。止まったときの影響などは §1.3 の表で比べる。

<!-- diagram:a-17 -->

<svg viewBox="0 -28 1084 718" role="img" aria-label="案 B 共通ごとにサービスに分け、入口を置く。業務アプリ（会計はイベントで受けるだけ）と外部は、同期 API で API の入口（認証・認可・流量の制御・操作の記録・API の版）を呼ぶ。入口の後ろに在庫・引当・与信（候補）・承認（候補）の各サービスとハブサービス（MDM）が並び、サービスの間はイベントの通り道でつながる。仕訳ゲートウェイは通り道から受けて会計へ渡す。Aurora はサービスごとにスキーマ（または DB）を分け、サービスをまたいで 1 つのトランザクションにはできない。太い枠は案 A と違う所。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA17" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA17" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M150 51 L180 51" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M1015.43 250 L1015.43 80" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <path d="M240.571 80 L240.571 132" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M369.714 80 L369.714 132" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M498.857 80 L498.857 132" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M628 80 L628 132" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M757.143 80 L757.143 132" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M886.286 80 L886.286 132" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M150 169 L180 169" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M240.571 208 L240.571 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M240.571 324 L240.571 342" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <path d="M369.714 208 L369.714 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M369.714 324 L369.714 342" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <path d="M498.857 208 L498.857 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M498.857 324 L498.857 342" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <path d="M628 208 L628 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M628 324 L628 342" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <path d="M821.714 208 L821.714 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA17)"/>
  <path d="M821.714 324 L821.714 342" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <path d="M1015.43 342 L1015.43 324" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <path d="M628 392 L628 444" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <text x="180" y="12" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">業務アプリ（正本は各アプリ）</text>
  <rect x="180.0" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="240.571" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="240.571" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ベータ版あり</text>
  <rect x="309.1" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="369.714" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="369.714" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC</text>
  <rect x="438.3" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="498.857" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="498.857" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存は未確認</text>
  <rect x="567.4" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="628" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">購買</text>
  <text x="628" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">対象か未決</text>
  <rect x="613.771" y="10" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="649.171" y="23.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="696.6" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="757.143" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HCM</text>
  <text x="757.143" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ほぼ完成</text>
  <rect x="825.7" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="886.286" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="886.286" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">群は仮</text>
  <rect x="872.057" y="10" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="907.457" y="23.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="954.9" y="22.0" width="121.1" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="1015.43" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="1015.43" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どこに入るか</text>
  <rect x="1001.2" y="10" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1036.6" y="23.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="0" y="22" width="150" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(7.0,41.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="89" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <text x="89" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社員・店舗・倉庫</text>
  <text x="165" y="44" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">画面</text>
  <rect x="0.0" y="138.0" width="150.0" height="62.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M6.0,138.0 V200.0 M144.0,138.0 V200.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="75" y="156.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部</text>
  <text x="75" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客のアドオン・</text>
  <text x="75" y="190.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">他社のシステム</text>
  <text x="75" y="218" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">外部向けも同じ入口で</text>
  <rect x="0" y="268" width="150" height="124" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Cognito</title><rect x="6.0" y="319.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,322.1) scale(0.24688) translate(-0,-0)"><g id="A17i0Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A17i0Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="A17i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="A17i0Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="89" y="283.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API の技術</text>
  <text x="89" y="300.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">HTTPS + JSON</text>
  <text x="89" y="317.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（REST）</text>
  <text x="89" y="334.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">契約は OpenAPI</text>
  <text x="89" y="351.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者の JWT</text>
  <text x="89" y="368.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Cognito）</text>
  <text x="89" y="385.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">候補は図 A-21</text>
  <rect x="954.9" y="250.0" width="121.1" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1015.43" y="283" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="1015.43" y="300" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">通り道から受ける</text>
  <text x="1008.43" y="108" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳（イベント）</text>
  <rect x="184.0" y="132.0" width="758.9" height="76.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><rect x="180.0" y="165.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><rect x="941.9" y="165.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Amazon API Gateway</title><rect x="191.0" y="134.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(194.1,137.1) scale(0.24688) translate(-0,-0)"><g id="A17i1Icon-Architecture/48/Arch_Amazon-API-Gateway_48"> <g id="A17i1Icon-Architecture-BG/48/Networking-Content-Delivery"> <rect id="A17i1Rectangle" width="64" height="64" fill="#8C4FFF"/> </g> <g id="A17i1Icon-Service/48/Amazon-API-Gateway_48"> <path id="A17i1Amazon-API-Gateway_Icon_48_Squid" fill-rule="evenodd" clip-rule="evenodd" d="M28 43.9999H31V41.9999H28V43.9999ZM33 43.9999H36V41.9999H33V43.9999ZM28 21.9998H31V19.9998H28V21.9998ZM33 21.9998H36V19.9998H33V21.9998ZM22 12.7408L12 18.5738V46.382L22 51.382V12.7408ZM24 19.9998H26V21.9998H24V41.9999H26V43.9999H24V53C24 53.347 23.82 53.668 23.525 53.851C23.365 53.95 23.183 54 23 54C22.847 54 22.694 53.965 22.553 53.895L10.553 47.895C10.214 47.725 10 47.379 10 47V17.9998C10 17.6448 10.188 17.3148 10.496 17.1358L22.496 10.1358C22.805 9.95575 23.188 9.95475 23.498 10.1328C23.809 10.3108 24 10.6418 24 10.9998V19.9998ZM52 18.5738L42 12.7408V51.382L52 46.382V18.5738ZM54 17.9998V47C54 47.379 53.786 47.725 53.447 47.895L41.447 53.895C41.306 53.965 41.153 54 41 54C40.817 54 40.635 53.95 40.475 53.851C40.18 53.668 40 53.347 40 53V43.9999H38V41.9999H40V21.9998H38V19.9998H40V10.9998C40 10.6418 40.191 10.3108 40.502 10.1328C40.812 9.95575 41.195 9.95575 41.504 10.1358L53.504 17.1358C53.812 17.3148 54 17.6448 54 17.9998ZM34.939 27.3419L33.061 26.6578L29.061 37.6579L30.939 38.3419L34.939 27.3419ZM39.707 32.7069C40.098 32.3159 40.098 31.6839 39.707 31.2929L36.707 28.2929L35.293 29.7069L37.586 31.9999L35.293 34.2929L36.707 35.7069L39.707 32.7069ZM27.293 35.7069L24.293 32.7069C23.902 32.3159 23.902 31.6839 24.293 31.2929L27.293 28.2929L28.707 29.7069L26.414 31.9999L28.707 34.2929L27.293 35.7069Z" fill="white"/> </g> </g></g></g>
  <g><title>Amazon ECS</title><rect x="191.0" y="159.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(194.1,162.1) scale(0.24688) translate(-0,-0)"><g id="A17i2Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A17i2Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A17i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A17i2Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Elastic Load Balancing</title><rect x="191.0" y="184.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(194.1,187.1) scale(0.24688) translate(-0,-0)"><g id="A17i3Icon-Architecture/48/Arch_Elastic-Load-Balancing_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A17i3Icon-Architecture-BG/48/Networking-Content-Delivery" fill="#8C4FFF"> <rect id="A17i3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M23.5,42 C17.71,42 13,37.29 13,31.5 C13,25.71 17.71,21 23.5,21 C29.29,21 34,25.71 34,31.5 C34,37.29 29.29,42 23.5,42 M48,48 C48,49.654 46.654,51 45,51 C43.346,51 42,49.654 42,48 C42,46.346 43.346,45 45,45 C46.654,45 48,46.346 48,48 M45,13 C46.654,13 48,14.346 48,16 C48,17.654 46.654,19 45,19 C43.346,19 42,17.654 42,16 C42,14.346 43.346,13 45,13 M48,29 C49.654,29 51,30.346 51,32 C51,33.654 49.654,35 48,35 C46.346,35 45,33.654 45,32 C45,30.346 46.346,29 48,29 M35.901,33 L43.102,33 C43.565,35.279 45.586,37 48,37 C50.757,37 53,34.757 53,32 C53,29.243 50.757,27 48,27 C45.586,27 43.565,28.721 43.102,31 L35.975,31 C35.916,29.541 35.614,28.146 35.096,26.856 L42.799,20.467 C43.466,20.797 44.206,21 45,21 C47.757,21 50,18.757 50,16 C50,13.243 47.757,11 45,11 C42.243,11 40,13.243 40,16 C40,17.224 40.459,18.331 41.191,19.201 L34.172,25.024 C31.977,21.42 28.021,19 23.5,19 C16.607,19 11,24.607 11,31.5 C11,38.393 16.607,44 23.5,44 C27.743,44 31.493,41.871 33.754,38.629 L41.191,44.799 C40.459,45.669 40,46.776 40,48 C40,50.757 42.243,53 45,53 C47.757,53 50,50.757 50,48 C50,45.243 47.757,43 45,43 C44.206,43 43.466,43.203 42.799,43.533 L34.77,36.873 C35.344,35.673 35.736,34.373 35.901,33" id="A17i3Elastic-Load-Balancing_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="577.429" y="149" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API の入口</text>
  <text x="577.429" y="166" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証・認可・流量の制御・操作の記録・API の版</text>
  <text x="577.429" y="183" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口の候補: 自前の API ゲートウェイ（ECS）／ Amazon API Gateway（HTTP API）／ ALB だけ</text>
  <text x="577.429" y="200" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">後ろのサービスへは ECS Service Connect か内部 ALB（候補）</text>
  <rect x="180.0" y="250.0" width="121.1" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="240.571" y="283" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">在庫サービス</text>
  <text x="240.571" y="300" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">照会・移動・ロット</text>
  <rect x="309.1" y="250.0" width="121.1" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="369.714" y="283" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">引当サービス</text>
  <text x="369.714" y="300" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-02</text>
  <rect x="438.3" y="250.0" width="121.1" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="498.857" y="283" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">与信サービス</text>
  <text x="498.857" y="300" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-13・候補</text>
  <rect x="567.4" y="250.0" width="121.1" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="628" y="283" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認サービス</text>
  <text x="628" y="300" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-72・候補</text>
  <rect x="696.6" y="250.0" width="250.3" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="821.714" y="283" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ハブサービス（MDM）</text>
  <text x="821.714" y="300" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マスタ・採番・連結</text>
  <path d="M188.0,342.0 H1068.0 A8.0,25.0 0 0 1 1068.0,392.0 H188.0 A8.0,25.0 0 0 1 188.0,342.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><path d="M1068.0,342.0 A8.0,25.0 0 0 0 1068.0,392.0" fill="none" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="625" y="363" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベントの通り道（サービスの間・会計へ）</text>
  <text x="625" y="380" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">何を使うかは未決（Q-34）。サービスをまたぐ更新は補償の処理が要る</text>
  <text x="247.571" y="108" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">同期 API</text>
  <path d="M180.0,451.0 A448.0,7.0 0 0 1 1076.0,451.0 V521.0 A448.0,7.0 0 0 1 180.0,521.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><path d="M180.0,451.0 A448.0,7.0 0 0 0 1076.0,451.0" fill="none" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Amazon Aurora</title><rect x="186.0" y="469.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(189.1,472.1) scale(0.24688) translate(-0,-0)"><g id="A17i4Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A17i4Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A17i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A17i4Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="186.0" y="494.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(189.1,497.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="642" y="480" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text>
  <text x="642" y="497" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービスごとにスキーマ（または DB）を分ける。分けるかは未決</text>
  <text x="642" y="514" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービスをまたいで 1 つのトランザクションにはできない</text>
  <text x="180" y="550" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">動かすもの: 入口 1 つ + 共通サービス 5〜6 つ + イベントの通り道 + 各アプリ</text>
  <text x="180" y="570" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">名前・API・サービスの切り方は案。仕訳はイベントで受けて会計へ渡す（システム構成の規則 1）</text>
  <text x="1078" y="588" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="597" width="64" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="348" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">入口バー</text>
  <rect x="384" y="597" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="597" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="545.32" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L3 業務アプリ</text>
  <rect x="597.76" y="597" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="654.12" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="714.48" y="597" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="597" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="597" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="10" y="650" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="636.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ・処理</text>
  <rect x="172.0" y="636.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M178.0,636.0 V656.0 M192.0,636.0 V656.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="204" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外のシステム</text>
  <rect x="298.0" y="636.0" width="18.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="294.0" y="642.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="315.0" y="642.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="326" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">API（入口）</text>
  <path d="M417.2,636.0 H434.5 A4.3,10.0 0 0 1 434.5,656.0 H417.2 A4.3,10.0 0 0 1 417.2,636.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M434.5,636.0 A4.3,10.0 0 0 0 434.5,656.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="444.88" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント</text>
  <path d="M510.9,640.0 A13.0,4.0 0 0 1 536.9,640.0 V652.0 A13.0,4.0 0 0 1 510.9,652.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M510.9,640.0 A13.0,4.0 0 0 0 536.9,640.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="542.88" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <rect x="574.8" y="638" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="606.8" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案 A と案 B で違う所</text>
  <rect x="750.56" y="637" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="768.56" y="650.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="792.56" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <path d="M834.56 646 L868.56 646" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA17)"/>
  <text x="874.56" y="650" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">呼び出し（同期 API など）</text>
  <path d="M50 670 L84 670" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA17)"/>
  <text x="90" y="674" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント</text>
</svg>

<!-- /diagram:a-17 -->

アプリと共通の処理の間に **API の入口**を立て、その後ろに在庫・引当・与信・承認・MDM・仕訳ゲートウェイを**別々のサービス**として置く。ハブサービス（MDM）はマスタに専念する。

### 1.3 比べる

| 観点 | 案 A ハブを広げる（1 つにまとめる） | 案 B サービスに分ける（入口を置く） | 有利 |
|---|---|---|---|
| **規模**（動かすものの数） | ハブサービス 1 つ + 各アプリ | 入口 1 + 共通サービス 5〜6 + イベントの通り道 + 各アプリ | A |
| **初期の開発** | 小さい。ハブにモジュールを足す | 大きい。サービス間の約束（API）・補償の処理・入口の設定が要る | A |
| **運用費**（AWS。**未試算**） | 動かすものが少なく、小さい見込み | サービスごとのコンテナ・入口の課金・監視の対象が増え、大きい見込み | A（見込み） |
| **整合性** | **ハブの中（在庫の移動・引当・ロット・与信）は 1 トランザクションにできる。** 受注と引当は、ハブを API で呼ぶ以上**別のトランザクション**になる | 在庫と引当・与信もサービスが別なら 1 トランザクションにできない。補償の処理（Saga）が要る箇所が A より多い | A（小） |
| **性能**（応答） | 呼び出しは 1 段 | 入口を通る分 1 段多い。サービスをまたぐ呼び出しが増える | A |
| **止まったときの影響** | ハブサービスが止まると、**登録・変更**（採番・引当・移動・与信）が同時に止まる。配信方式の段階 1 では照会は続く | 在庫だけ・与信だけ、と分けられる。ただし**入口が止まると全部止まる** | B |
| **変更のしやすさ**（保守性） | ハブに機能が集まり大きくなる。1 つの変更の確認範囲が広い | サービスごとに変えられる。代わりに API の版の管理が要る | B |
| **チームの分け方** | ハブのチームに集中する | サービスごとに持てる。そのぶん要員が要る | 体制次第（Q-25: 実際の体制） |
| **テナント分離** | 行レベルセキュリティで分ける（両案共通） | サービスごとに分け方を変える余地がある（顧客 A だけ昨日の状態に戻すか。Q-36） | B（小） |
| **既存アプリの組み込み** | ハブの API が、[システム構成](02-system.md) §5 の「サービス HUB で包む（B2）」の窓口を兼ねる | 入口がそのまま窓口になる。既存アプリを差し替えても入口の先は変わらない | B（小） |
| **外部公開・アドオン** | キントーン化（顧客改修の線引き（Q-01）・個社カスタムが本体を侵食しない構造（Q-17））でハブの API を外に出すと、内部向けと外部向けの区別があいまいになる | 入口で外部向けを分け、認可と流量を絞れる | B |
| **監査・セキュリティ** | ハブで記録する。アプリが直接ハブを呼ぶ経路ごとに入れる | 入口で一か所に入れられる | B |
| **AI 駆動開発**（[AI 駆動開発の将来像](06-ai-driven-future.md)） | ハブの知識が 1 つで大きい。生成・検査の範囲が広い | サービスの境界を知識の単位にでき、生成・検査を絞れる | B |
| **後からの変更** | A から B へ切り出せる（モジュールの境界を守っていれば） | B から A に戻すのは難しい | A |
| **未決との関係** | イベント配信基盤に何を使うか（Q-34）を後回しにできる | イベント基盤が最初から要る（Q-34 が先に決まる必要がある） | A |

表の中の補い:

- 運用費（案 A）: イベントはジョブ表で始め、EventBridge・SQS は仮置きである（イベント配信基盤に何を使うか（Q-34）。[システム構成](02-system.md) §3、[インフラ構成](03-infrastructure.md) §5.1）。「運用対象の数がそのまま粗利を削る」（システム構成 §3）に沿う
- 整合性（案 A）: ここでの受注は販売のスキーマを指す（[インフラ構成](03-infrastructure.md) §4.1、[システム構成](02-system.md) §2）。受注と引当の食い違いを直す処理は両案で要る
- 止まったときの影響（案 A）: 配信方式の段階 1（[システム構成](02-system.md) §3）で照会が続くのは、`hub` スキーマを読み取り専用で直接読むためである（§2.4 の 3）

**数えると A が 7、B が 7**（体制次第の 1 件を除く。A の整合性と B の 2 件は差が小さい）。数では決まらない。

- **費用（未試算）と動かすものの少なさを重く見るなら A、外部公開と障害の分け方を重く見るなら B**
- 観点の重みは[事前整理の計画](../pre-project-plan.md)の P1 で合わせ、サービス HUB の形（N21）は費用の試算の後に決める

### 1.4 折衷案（推し）— A で始め、B に切り出せる形にしておく

| やること | 中身 | 何のためか |
|---|---|---|
| モジュールに分ける | ハブサービスは 1 つのまま、中を**モジュール**（マスタ・在庫・与信・承認・連結・採番）に分け、**スキーマもモジュールごと**にする | 後で 1 つだけ外に出すとき、データの持ち主がはっきりしているように |
| API の道筋を分ける | **API の道筋をモジュールごとに分ける**（例: `/inventory/…`・`/master/…`） | 切り出したとき、呼ぶ側を変えずに行き先だけ変えられるように |
| 外部の入口を分ける | **外部向けの入口だけは最初から分ける** | 外部公開（キントーン化）の認可・流量・監査を、内部の呼び出しと混ぜないため |
| またぐ更新を限る | モジュールをまたぐ更新は、**同じ DB のトランザクションの中だけ**で許す | 切り出すモジュールは、その時点で補償の処理に作り直す。どれがまたいでいるかを一覧にしておく |
| 切り出す条件 | **切り出す条件を先に決めておく**（例: 1 モジュールの負荷が全体の半分を超える、外部に単独で出す） | 「いつか分ける」で終わらせない |

**推す理由**: @8,000 円で運用対象の数を抑えることは、**今の決め方（[システム構成](02-system.md) §3）の中心**だ。

- 在庫まわり（移動・引当・ロット・与信）を 1 つのトランザクションで扱える
- イベント配信基盤に何を使うか（Q-34）を後回しにできる
- B の利点のうち外部公開は、入口を分ければ A でも取れる
- 監査は、外部からの呼び出しについては取れる。内部の呼び出しはハブ側で記録することになり、B ほど一か所にはまとまらない
- 止まったときの影響を分ける利点は取れない。ただし**分けるべき負荷や障害が実際に見えてから切り出す**ほうが、先にサービスを分けて運用費を払い続けるより安いと考える

> **この推しは費用を試算する前の比較である。** 費用の差が小さければ B の評価が上がる（試算は[事前整理の計画](../pre-project-plan.md) 1-6）。

### 1.5 決めること

方式の論点は次の 6 つで、[未決事項台帳](../open-questions.md)にある。

- サービス HUB の方式（N21）
- リアルタイムの線（N20）
- 与信・操作の記録（N22）
- ハブが止まったときの受注（N25）
- マスタの登録の場所（N26）
- データ HUB の置き場所（N27）

「両方」で持つデータの正（D-13）と、個別の取引の正本（D-14）は決定済み。

**[システム構成](02-system.md) §3 で捨てた「全部を同期 API」との違い**: [データモデル](04-data.md) §5.3 は同期 API を即時の 7 件に絞っている。ただし在庫の照会を明細の行ごとに呼ぶと、捨てた理由と同じ N+1 になる。**照会 API は複数の品目をまとめて引ける形にする**想定（未確認）。

### 1.6 同期 API の技術（候補）

**図 A-21** 同期 API の技術（候補）

利用者の画面から入口・業務アプリを経て、業務アプリが共通（ハブ）を呼び、データベースに届くまでを 7 段に分け、段ごとに候補を並べた。**太い枠が推しか今の仮置き（[インフラ構成](03-infrastructure.md) §4。どちらかは箱の中に書いた）、破線の枠が候補**である。

<!-- diagram:a-21 -->

<svg viewBox="0 -28 1084 664" role="img" aria-label="同期 API の技術の候補を、呼ぶ側・呼び方・認証・入口・業務アプリ・アプリからハブ・データベースの 7 段に並べた図。太い枠が推しか仮置きの経路で、画面、HTTPS と JSON（REST。推し）、利用者の JWT（推し）、自前の API ゲートウェイ（仮置き）、Python と ASGI（仮置き。生産管理は Java の仮置き）、案 A のハブを直接呼ぶ形（推し）、Aurora PostgreSQL（推し）。破線の枠は候補。どの技術でも決める API の約束は 6 点。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA21" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M0 0 H144 L153 18 L144 36 H0 L9 18 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M155 0 H299 L308 18 L299 36 H155 L164 18 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M310 0 H454 L463 18 L454 36 H310 L319 18 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M465 0 H609 L618 18 L609 36 H465 L474 18 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M620 0 H764 L773 18 L764 36 H620 L629 18 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M775 0 H919 L928 18 L919 36 H775 L784 18 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M930 0 H1074 L1083 18 L1074 36 H930 L939 18 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="462" width="1084" height="76" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M146 70 L158 70" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA21)"/>
  <path d="M301 70 L313 70" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA21)"/>
  <path d="M456 70 L468 70" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA21)"/>
  <path d="M611 70 L623 70" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA21)"/>
  <path d="M766 70 L778 70" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA21)"/>
  <path d="M921 70 L933 70" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA21)"/>
  <text x="78.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">呼ぶ側</text>
  <text x="233.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">呼び方</text>
  <text x="388.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">認証</text>
  <text x="543.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入口</text>
  <text x="698.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">業務アプリ</text>
  <text x="853.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">アプリ → ハブ</text>
  <text x="1008.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データベース</text>
  <rect x="3" y="46" width="143" height="146" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>TypeScript</title><rect x="9.0" y="108.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(12.1,111.1) scale(0.65833) translate(-0,-0)"><g fill="#3178C6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g></g></g>
  <text x="88.5" y="89.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">画面（利用者）</text>
  <text x="88.5" y="106.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し</text>
  <text x="88.5" y="123.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TypeScript</text>
  <text x="88.5" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（枠組みは未決）</text>
  <text x="88.5" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ブラウザから</text>
  <rect x="158" y="46" width="143" height="146" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>GitHub</title><rect x="164.0" y="108.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(167.1,111.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="243.5" y="63.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HTTPS</text>
  <text x="243.5" y="81.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">+ JSON</text>
  <text x="243.5" y="98.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し（REST）</text>
  <text x="243.5" y="115.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">契約は OpenAPI</text>
  <text x="243.5" y="132.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（GitHub に置く）</text>
  <text x="243.5" y="149.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">システム構成の</text>
  <text x="243.5" y="166.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">言語に依存</text>
  <text x="243.5" y="183.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">しない契約</text>
  <rect x="313" y="46" width="143" height="146" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Amazon Cognito</title><rect x="319.0" y="108.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(322.1,111.1) scale(0.24688) translate(-0,-0)"><g id="A21i0Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i0Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="A21i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="A21i0Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="398.5" y="72.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">利用者の JWT</text>
  <text x="398.5" y="89.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し</text>
  <text x="398.5" y="106.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Cognito が発行</text>
  <text x="398.5" y="123.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口で検証し</text>
  <text x="398.5" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">テナントを確定</text>
  <text x="398.5" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（システム構成の</text>
  <text x="398.5" y="174.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 A）</text>
  <rect x="468" y="46" width="143" height="146" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Amazon CloudFront</title><rect x="474.0" y="70.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(477.1,73.6) scale(0.24688) translate(-0,-0)"><g id="A21i1Icon-Architecture/48/Arch_Amazon-CloudFront_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i1Icon-Architecture-BG/48/Networking-Content-Delivery" fill="#8C4FFF"> <rect id="A21i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M41.5,43.5 C40.397,43.5 39.5,42.603 39.5,41.5 C39.5,40.397 40.397,39.5 41.5,39.5 C42.603,39.5 43.5,40.397 43.5,41.5 C43.5,42.603 42.603,43.5 41.5,43.5 L41.5,43.5 Z M41.5,37.5 C39.294,37.5 37.5,39.294 37.5,41.5 C37.5,43.706 39.294,45.5 41.5,45.5 C43.706,45.5 45.5,43.706 45.5,41.5 C45.5,39.294 43.706,37.5 41.5,37.5 L41.5,37.5 Z M22.5,32.5 C21.397,32.5 20.5,31.603 20.5,30.5 C20.5,29.397 21.397,28.5 22.5,28.5 C23.603,28.5 24.5,29.397 24.5,30.5 C24.5,31.603 23.603,32.5 22.5,32.5 L22.5,32.5 Z M22.5,26.5 C20.294,26.5 18.5,28.294 18.5,30.5 C18.5,32.706 20.294,34.5 22.5,34.5 C24.706,34.5 26.5,32.706 26.5,30.5 C26.5,28.294 24.706,26.5 22.5,26.5 L22.5,26.5 Z M45.389,47.124 C45.168,46.607 44.936,46.094 44.685,45.591 L42.896,46.486 C43.17,47.035 43.42,47.599 43.656,48.165 C42.82,48.762 41.943,49.288 41.028,49.74 C41.384,48.865 41.694,47.975 41.974,47.012 L40.054,46.454 C39.564,48.134 38.985,49.581 38.184,51.133 C36.357,51.698 34.452,52 32.5,52 C29.465,52 26.567,51.314 23.871,49.976 C22.503,46.615 21.838,43.534 21.838,40.559 C21.838,39.267 22.063,38.196 22.322,36.956 C22.386,36.652 22.45,36.343 22.514,36.024 L20.551,35.638 C20.49,35.949 20.427,36.25 20.365,36.545 C20.094,37.838 19.838,39.06 19.838,40.559 C19.838,43.074 20.274,45.644 21.154,48.354 C16.072,44.724 13,38.854 13,32.5 C13,32.389 13.01,32.273 13.012,32.161 C14.642,31.799 16.123,31.614 17.854,31.571 L17.804,29.572 C16.169,29.612 14.694,29.779 13.163,30.084 C14.081,22.683 19.212,16.394 26.323,14.019 C27.873,14.818 29.02,15.524 30.135,16.37 L31.344,14.776 C30.646,14.248 29.934,13.771 29.146,13.299 C30.244,13.108 31.363,13 32.5,13 C35.032,13 37.532,13.494 39.849,14.439 C39.342,14.593 38.82,14.763 38.243,14.971 L38.923,16.852 C40.316,16.349 41.408,16.04 42.571,15.821 C48.399,19.341 52,25.667 52,32.5 C52,38.156 49.605,43.416 45.389,47.124 L45.389,47.124 Z M43.008,13.749 C39.826,11.95 36.192,11 32.5,11 C30.392,11 28.324,11.301 26.357,11.895 C17.723,14.464 11.568,22.23 11.045,31.196 C11.01,31.625 11,32.062 11,32.5 C11,40.444 15.352,47.707 22.354,51.455 C25.459,53.12 28.968,54 32.5,54 C34.892,54 37.229,53.61 39.437,52.843 C41.684,52.086 43.773,50.963 45.646,49.507 C50.955,45.399 54,39.2 54,32.5 C54,24.732 49.787,17.546 43.008,13.749 L43.008,13.749 Z M38.384,37.411 L37.003,38.858 C34.022,36.015 31.047,34.146 27.637,32.975 L28.287,31.083 C31.979,32.351 35.188,34.362 38.384,37.411 L38.384,37.411 Z M38.444,22.364 C41.282,26.692 42.88,31.444 43.193,36.488 L41.197,36.612 C40.905,31.919 39.417,27.495 36.772,23.46 L38.444,22.364 Z M26.451,26.797 L24.773,25.708 C26.316,23.332 27.639,21.758 29.336,20.278 L30.65,21.786 C29.103,23.135 27.886,24.587 26.451,26.797 L26.451,26.797 Z M34.5,16.5 C35.603,16.5 36.5,17.397 36.5,18.5 C36.5,19.603 35.603,20.5 34.5,20.5 C33.397,20.5 32.5,19.603 32.5,18.5 C32.5,17.397 33.397,16.5 34.5,16.5 L34.5,16.5 Z M34.5,22.5 C36.706,22.5 38.5,20.706 38.5,18.5 C38.5,16.294 36.706,14.5 34.5,14.5 C32.294,14.5 30.5,16.294 30.5,18.5 C30.5,20.706 32.294,22.5 34.5,22.5 L34.5,22.5 Z" id="A21i1Amazon-CloudFront_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Elastic Load Balancing</title><rect x="474.0" y="95.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(477.1,98.6) scale(0.24688) translate(-0,-0)"><g id="A21i2Icon-Architecture/48/Arch_Elastic-Load-Balancing_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i2Icon-Architecture-BG/48/Networking-Content-Delivery" fill="#8C4FFF"> <rect id="A21i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M23.5,42 C17.71,42 13,37.29 13,31.5 C13,25.71 17.71,21 23.5,21 C29.29,21 34,25.71 34,31.5 C34,37.29 29.29,42 23.5,42 M48,48 C48,49.654 46.654,51 45,51 C43.346,51 42,49.654 42,48 C42,46.346 43.346,45 45,45 C46.654,45 48,46.346 48,48 M45,13 C46.654,13 48,14.346 48,16 C48,17.654 46.654,19 45,19 C43.346,19 42,17.654 42,16 C42,14.346 43.346,13 45,13 M48,29 C49.654,29 51,30.346 51,32 C51,33.654 49.654,35 48,35 C46.346,35 45,33.654 45,32 C45,30.346 46.346,29 48,29 M35.901,33 L43.102,33 C43.565,35.279 45.586,37 48,37 C50.757,37 53,34.757 53,32 C53,29.243 50.757,27 48,27 C45.586,27 43.565,28.721 43.102,31 L35.975,31 C35.916,29.541 35.614,28.146 35.096,26.856 L42.799,20.467 C43.466,20.797 44.206,21 45,21 C47.757,21 50,18.757 50,16 C50,13.243 47.757,11 45,11 C42.243,11 40,13.243 40,16 C40,17.224 40.459,18.331 41.191,19.201 L34.172,25.024 C31.977,21.42 28.021,19 23.5,19 C16.607,19 11,24.607 11,31.5 C11,38.393 16.607,44 23.5,44 C27.743,44 31.493,41.871 33.754,38.629 L41.191,44.799 C40.459,45.669 40,46.776 40,48 C40,50.757 42.243,53 45,53 C47.757,53 50,50.757 50,48 C50,45.243 47.757,43 45,43 C44.206,43 43.466,43.203 42.799,43.533 L34.77,36.873 C35.344,35.673 35.736,34.373 35.901,33" id="A21i2Elastic-Load-Balancing_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon ECS</title><rect x="474.0" y="120.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(477.1,123.6) scale(0.24688) translate(-0,-0)"><g id="A21i3Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i3Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A21i3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A21i3Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Python</title><rect x="474.0" y="145.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(477.1,148.6) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <text x="553.5" y="63.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">自前の API</text>
  <text x="553.5" y="81.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ゲートウェイ</text>
  <text x="553.5" y="98.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仮置き</text>
  <text x="553.5" y="115.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS Fargate・</text>
  <text x="553.5" y="132.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Python</text>
  <text x="553.5" y="149.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（インフラ構成）</text>
  <text x="553.5" y="166.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CloudFront →</text>
  <text x="553.5" y="183.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ALB の後ろ</text>
  <rect x="623" y="46" width="143" height="146" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Python</title><rect x="629.0" y="95.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(632.1,98.6) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <g><title>FastAPI</title><rect x="629.0" y="120.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(632.1,123.6) scale(0.65833) translate(-0,-0)"><g fill="#009688"><path d="M12 .0387C5.3729.0384.0003 5.3931 0 11.9988c-.001 6.6066 5.372 11.9628 12 11.9625 6.628.0003 12.001-5.3559 12-11.9625-.0003-6.6057-5.3729-11.9604-12-11.96m-.829 5.4153h7.55l-7.5805 5.3284h5.1828L5.279 18.5436q2.9466-6.5444 5.892-13.0896"/></g></g></g>
  <text x="708.5" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Python</text>
  <text x="708.5" y="90" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">+ ASGI</text>
  <text x="708.5" y="107" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仮置き</text>
  <text x="708.5" y="124" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（インフラ構成</text>
  <text x="708.5" y="141" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">§4）</text>
  <text x="708.5" y="158" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">販売・新規</text>
  <text x="708.5" y="175" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（FastAPI など）</text>
  <rect x="778" y="46" width="143" height="146" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="849.5" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">案 A: ハブを</text>
  <text x="849.5" y="90" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">直接呼ぶ</text>
  <text x="849.5" y="107" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し</text>
  <text x="849.5" y="124" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口を通らない</text>
  <text x="849.5" y="141" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（図 A-16）</text>
  <text x="849.5" y="158" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブの中は</text>
  <text x="849.5" y="175" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">モジュール呼び出し</text>
  <rect x="933" y="46" width="143" height="146" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Amazon Aurora</title><rect x="939.0" y="95.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(942.1,98.6) scale(0.24688) translate(-0,-0)"><g id="A21i4Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i4Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A21i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A21i4Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="939.0" y="120.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(942.1,123.6) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="1018.5" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora</text>
  <text x="1018.5" y="90" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PostgreSQL</text>
  <text x="1018.5" y="107" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し</text>
  <text x="1018.5" y="124" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブの中は 1</text>
  <text x="1018.5" y="141" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">トランザクション</text>
  <text x="1018.5" y="158" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS でテナントを</text>
  <text x="1018.5" y="175" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">分ける</text>
  <rect x="3" y="200" width="143" height="142" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="74.5" y="250" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部</text>
  <text x="74.5" y="267" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客のアドオン・他社</text>
  <text x="74.5" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外部向けの入口は</text>
  <text x="74.5" y="301" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">分ける（§1.4）</text>
  <rect x="158" y="200" width="143" height="142" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="229.5" y="241.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">gRPC</text>
  <text x="229.5" y="258.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">内部だけの候補</text>
  <text x="229.5" y="275.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">型は厳密</text>
  <text x="229.5" y="292.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ブラウザからは</text>
  <text x="229.5" y="309.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使いにくい</text>
  <rect x="313" y="200" width="143" height="142" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon Cognito</title><rect x="319.0" y="260.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(322.1,263.1) scale(0.24688) translate(-0,-0)"><g id="A21i5Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i5Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="A21i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="A21i5Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="398.5" y="241.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">OAuth 2.0</text>
  <text x="398.5" y="258.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス間の候補</text>
  <text x="398.5" y="275.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">client</text>
  <text x="398.5" y="292.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">credentials</text>
  <text x="398.5" y="309.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Cognito で発行</text>
  <rect x="468" y="200" width="143" height="142" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon API Gateway</title><rect x="474.0" y="260.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(477.1,263.1) scale(0.24688) translate(-0,-0)"><g id="A21i6Icon-Architecture/48/Arch_Amazon-API-Gateway_48"> <g id="A21i6Icon-Architecture-BG/48/Networking-Content-Delivery"> <rect id="A21i6Rectangle" width="64" height="64" fill="#8C4FFF"/> </g> <g id="A21i6Icon-Service/48/Amazon-API-Gateway_48"> <path id="A21i6Amazon-API-Gateway_Icon_48_Squid" fill-rule="evenodd" clip-rule="evenodd" d="M28 43.9999H31V41.9999H28V43.9999ZM33 43.9999H36V41.9999H33V43.9999ZM28 21.9998H31V19.9998H28V21.9998ZM33 21.9998H36V19.9998H33V21.9998ZM22 12.7408L12 18.5738V46.382L22 51.382V12.7408ZM24 19.9998H26V21.9998H24V41.9999H26V43.9999H24V53C24 53.347 23.82 53.668 23.525 53.851C23.365 53.95 23.183 54 23 54C22.847 54 22.694 53.965 22.553 53.895L10.553 47.895C10.214 47.725 10 47.379 10 47V17.9998C10 17.6448 10.188 17.3148 10.496 17.1358L22.496 10.1358C22.805 9.95575 23.188 9.95475 23.498 10.1328C23.809 10.3108 24 10.6418 24 10.9998V19.9998ZM52 18.5738L42 12.7408V51.382L52 46.382V18.5738ZM54 17.9998V47C54 47.379 53.786 47.725 53.447 47.895L41.447 53.895C41.306 53.965 41.153 54 41 54C40.817 54 40.635 53.95 40.475 53.851C40.18 53.668 40 53.347 40 53V43.9999H38V41.9999H40V21.9998H38V19.9998H40V10.9998C40 10.6418 40.191 10.3108 40.502 10.1328C40.812 9.95575 41.195 9.95575 41.504 10.1358L53.504 17.1358C53.812 17.3148 54 17.6448 54 17.9998ZM34.939 27.3419L33.061 26.6578L29.061 37.6579L30.939 38.3419L34.939 27.3419ZM39.707 32.7069C40.098 32.3159 40.098 31.6839 39.707 31.2929L36.707 28.2929L35.293 29.7069L37.586 31.9999L35.293 34.2929L36.707 35.7069L39.707 32.7069ZM27.293 35.7069L24.293 32.7069C23.902 32.3159 23.902 31.6839 24.293 31.2929L27.293 28.2929L28.707 29.7069L26.414 31.9999L28.707 34.2929L27.293 35.7069Z" fill="white"/> </g> </g></g></g>
  <text x="553.5" y="215.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon</text>
  <text x="553.5" y="233.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API Gateway</text>
  <text x="553.5" y="250.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">HTTP API</text>
  <text x="553.5" y="267.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">インフラ構成 §9</text>
  <text x="553.5" y="284.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">で一度不採用。</text>
  <text x="553.5" y="301.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見直す条件:</text>
  <text x="553.5" y="318.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">従量課金・</text>
  <text x="553.5" y="335.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">公開 API</text>
  <rect x="623" y="200" width="143" height="142" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Java</title><rect x="629.0" y="260.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(632.08,263.08) scale(0.66) translate(-0,-0)"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z" fill="#000000"/></g></g>
  <text x="708.5" y="250" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Java</text>
  <text x="708.5" y="267" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">生産管理の仮置き</text>
  <text x="708.5" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Q-38）</text>
  <text x="708.5" y="301" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Spring Boot など</text>
  <rect x="691.2" y="188" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="726.6" y="201.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-38</text>
  <rect x="778" y="200" width="143" height="142" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="849.5" y="232.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">案 B: 入口を</text>
  <text x="849.5" y="250.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">通して呼ぶ</text>
  <text x="849.5" y="267.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通サービスの前の</text>
  <text x="849.5" y="284.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口（図 A-17）</text>
  <text x="849.5" y="301.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">監査を 1 か所に</text>
  <text x="849.5" y="318.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入れられる</text>
  <rect x="933" y="200" width="143" height="142" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon RDS</title><rect x="939.0" y="260.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(942.1,263.1) scale(0.24688) translate(-0,-0)"><g id="A21i7Icon-Architecture/48/Arch_Amazon-RDS_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i7Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A21i7Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M54,11 L54,19 L52,19 L52,13.414 L45.707,19.707 L44.293,18.293 L50.586,12 L45.125,12 L45.125,10 L53,10 C53.553,10 54,10.448 54,11 L54,11 Z M12,18.875 L10,18.875 L10,11 C10,10.448 10.447,10 11,10 L19,10 L19,12 L13.414,12 L19.707,18.293 L18.293,19.707 L12,13.414 L12,18.875 Z M19.707,45.707 L13.414,52 L18.875,52 L18.875,54 L11,54 C10.447,54 10,53.552 10,53 L10,45 L12,45 L12,50.586 L18.293,44.293 L19.707,45.707 Z M51.5,31.781 C51.5,29.352 48.634,26.932 43.833,25.307 L44.474,23.413 C50.21,25.354 53.5,28.404 53.5,31.781 C53.5,35.158 50.21,38.208 44.474,40.15 L43.833,38.255 C48.634,36.631 51.5,34.21 51.5,31.781 L51.5,31.781 Z M12.543,31.781 C12.543,34.105 15.224,36.46 19.715,38.081 L19.035,39.961 C13.639,38.014 10.543,35.033 10.543,31.781 C10.543,28.53 13.639,25.548 19.035,23.601 L19.715,25.482 C15.224,27.103 12.543,29.458 12.543,31.781 L12.543,31.781 Z M52,45.125 L54,45.125 L54,53 C54,53.552 53.553,54 53,54 L45,54 L45,52 L50.586,52 L44.293,45.707 L45.707,44.293 L52,50.586 L52,45.125 Z M32.022,31.402 C26.999,31.402 24.126,30.059 24,29.483 L24,26.257 C26.159,27.266 29.609,27.593 32,27.593 C34.391,27.593 37.841,27.266 40,26.257 L40,29.483 C39.894,30.057 37.051,31.402 32.022,31.402 L32.022,31.402 Z M32.022,37.13 C26.999,37.13 24.126,35.786 24,35.21 L24,31.956 C25.953,32.937 29.055,33.402 32.022,33.402 C34.973,33.402 38.055,32.938 40,31.96 L40,35.21 C39.894,35.785 37.052,37.13 32.022,37.13 L32.022,37.13 Z M32,42.268 C26.95,42.268 24.104,40.917 24,40.346 L24,37.683 C25.953,38.665 29.055,39.13 32.022,39.13 C34.973,39.13 38.055,38.666 40,37.687 L40,40.342 C39.896,40.917 37.05,42.268 32,42.268 L32,42.268 Z M32,22.193 C36.971,22.193 39.642,23.37 39.982,23.894 C39.642,24.417 36.971,25.593 32,25.593 C26.909,25.593 24.233,24.361 24,23.949 L24,23.93 C24.233,23.426 26.909,22.193 32,22.193 L32,22.193 Z M32,20.193 C28.286,20.193 22,20.973 22,23.894 L22,40.346 C22,43.041 27.184,44.268 32,44.268 C36.816,44.268 42,43.041 42,40.346 L42,23.894 C42,20.973 35.714,20.193 32,20.193 L32,20.193 Z" id="A21i7Amazon-RDS_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1018.5" y="233" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">RDS Proxy</text>
  <text x="1018.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">接続をまとめる</text>
  <text x="1018.5" y="267" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（候補）</text>
  <text x="1018.5" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS との相性は</text>
  <text x="1018.5" y="301" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <text x="1018.5" y="318" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（インフラ構成）</text>
  <rect x="3" y="350" width="143" height="100" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="74.5" y="387.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">定時の処理</text>
  <text x="74.5" y="404.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者のいない呼び出し</text>
  <text x="74.5" y="421.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス間の認証が要る</text>
  <rect x="158" y="350" width="143" height="100" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="229.5" y="379" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GraphQL</text>
  <text x="229.5" y="396" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面の集約の候補</text>
  <text x="229.5" y="413" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">権限・キャッシュが</text>
  <text x="229.5" y="430" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">複雑になる</text>
  <rect x="313" y="350" width="143" height="100" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS IAM</title><rect x="319.0" y="376.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(322.1,379.6) scale(0.24688) translate(-0,-0)"><g id="A21i8Icon-Architecture/48/Arch_AWS-Identity-and-Access-Management_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i8Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="A21i8Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M12,47 L52,47 L52,18 L12,18 L12,47 Z M54,17 L54,48 C54,48.552 53.553,49 53,49 L11,49 C10.447,49 10,48.552 10,48 L10,17 C10,16.448 10.447,16 11,16 L53,16 C53.553,16 54,16.448 54,17 L54,17 Z M35,39 L47,39 L47,37 L35,37 L35,39 Z M45,35 L49,35 L49,33 L45,33 L45,35 Z M35,35 L41,35 L41,33 L35,33 L35,35 Z M22.5,37.5 C22.5,37.776 22.725,38 23,38 C23.275,38 23.5,37.776 23.5,37.5 C23.5,37.224 23.275,37 23,37 C22.725,37 22.5,37.224 22.5,37.5 L22.5,37.5 Z M25.5,37.5 C25.5,38.522 24.882,39.401 24,39.788 L24,42 L22,42 L22,39.788 C21.118,39.401 20.5,38.522 20.5,37.5 C20.5,36.122 21.621,35 23,35 C24.379,35 25.5,36.122 25.5,37.5 L25.5,37.5 Z M16,42.995 L29.995,43 L29.996,41 L27,41 L27,39 L29.997,39 L29.998,37 L27,37 L27,35 L29.999,35 L30,33.005 L16.005,33 L16,42.995 Z M18,31.001 L28.001,31.004 L28.002,26 C28.002,24.976 27.2,24.273 26.722,23.945 C25.847,23.345 24.174,23 23.002,23 L23,23 C20.873,23 18.003,24.232 18.002,26 L18,31.001 Z M14.293,44.701 C14.105,44.513 14,44.259 14,43.994 L14.005,32 C14.005,31.447 14.453,31 15.005,31 L16,31 L16.002,26 C16.003,22.911 19.876,21 23,21 L23.002,21 C24.567,21 26.653,21.473 27.854,22.295 C29.239,23.246 30.003,24.562 30.002,26 L30.001,31.005 L31,31.006 C31.266,31.006 31.52,31.111 31.707,31.299 C31.895,31.487 32,31.741 32,32.006 L31.995,44 C31.995,44.553 31.547,45 30.995,45 L15,44.994 C14.734,44.994 14.48,44.889 14.293,44.701 L14.293,44.701 Z M47,30 L49,30 L49,28 L47,28 L47,30 Z M35,30 L44,30 L44,28 L35,28 L35,30 Z" id="A21i8AWS-Identity-and-Access-Management_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon API Gateway</title><rect x="319.0" y="401.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(322.1,404.6) scale(0.24688) translate(-0,-0)"><g id="A21i9Icon-Architecture/48/Arch_Amazon-API-Gateway_48"> <g id="A21i9Icon-Architecture-BG/48/Networking-Content-Delivery"> <rect id="A21i9Rectangle" width="64" height="64" fill="#8C4FFF"/> </g> <g id="A21i9Icon-Service/48/Amazon-API-Gateway_48"> <path id="A21i9Amazon-API-Gateway_Icon_48_Squid" fill-rule="evenodd" clip-rule="evenodd" d="M28 43.9999H31V41.9999H28V43.9999ZM33 43.9999H36V41.9999H33V43.9999ZM28 21.9998H31V19.9998H28V21.9998ZM33 21.9998H36V19.9998H33V21.9998ZM22 12.7408L12 18.5738V46.382L22 51.382V12.7408ZM24 19.9998H26V21.9998H24V41.9999H26V43.9999H24V53C24 53.347 23.82 53.668 23.525 53.851C23.365 53.95 23.183 54 23 54C22.847 54 22.694 53.965 22.553 53.895L10.553 47.895C10.214 47.725 10 47.379 10 47V17.9998C10 17.6448 10.188 17.3148 10.496 17.1358L22.496 10.1358C22.805 9.95575 23.188 9.95475 23.498 10.1328C23.809 10.3108 24 10.6418 24 10.9998V19.9998ZM52 18.5738L42 12.7408V51.382L52 46.382V18.5738ZM54 17.9998V47C54 47.379 53.786 47.725 53.447 47.895L41.447 53.895C41.306 53.965 41.153 54 41 54C40.817 54 40.635 53.95 40.475 53.851C40.18 53.668 40 53.347 40 53V43.9999H38V41.9999H40V21.9998H38V19.9998H40V10.9998C40 10.6418 40.191 10.3108 40.502 10.1328C40.812 9.95575 41.195 9.95575 41.504 10.1358L53.504 17.1358C53.812 17.3148 54 17.6448 54 17.9998ZM34.939 27.3419L33.061 26.6578L29.061 37.6579L30.939 38.3419L34.939 27.3419ZM39.707 32.7069C40.098 32.3159 40.098 31.6839 39.707 31.2929L36.707 28.2929L35.293 29.7069L37.586 31.9999L35.293 34.2929L36.707 35.7069L39.707 32.7069ZM27.293 35.7069L24.293 32.7069C23.902 32.3159 23.902 31.6839 24.293 31.2929L27.293 28.2929L28.707 29.7069L26.414 31.9999L28.707 34.2929L27.293 35.7069Z" fill="white"/> </g> </g></g></g>
  <text x="398.5" y="370.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">IAM 署名</text>
  <text x="398.5" y="387.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス間の候補</text>
  <text x="398.5" y="404.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SigV4</text>
  <text x="398.5" y="421.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">API Gateway を</text>
  <text x="398.5" y="438.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使う場合の候補</text>
  <rect x="468" y="350" width="143" height="100" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Elastic Load Balancing</title><rect x="474.0" y="376.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(477.1,379.6) scale(0.24688) translate(-0,-0)"><g id="A21i10Icon-Architecture/48/Arch_Elastic-Load-Balancing_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i10Icon-Architecture-BG/48/Networking-Content-Delivery" fill="#8C4FFF"> <rect id="A21i10Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M23.5,42 C17.71,42 13,37.29 13,31.5 C13,25.71 17.71,21 23.5,21 C29.29,21 34,25.71 34,31.5 C34,37.29 29.29,42 23.5,42 M48,48 C48,49.654 46.654,51 45,51 C43.346,51 42,49.654 42,48 C42,46.346 43.346,45 45,45 C46.654,45 48,46.346 48,48 M45,13 C46.654,13 48,14.346 48,16 C48,17.654 46.654,19 45,19 C43.346,19 42,17.654 42,16 C42,14.346 43.346,13 45,13 M48,29 C49.654,29 51,30.346 51,32 C51,33.654 49.654,35 48,35 C46.346,35 45,33.654 45,32 C45,30.346 46.346,29 48,29 M35.901,33 L43.102,33 C43.565,35.279 45.586,37 48,37 C50.757,37 53,34.757 53,32 C53,29.243 50.757,27 48,27 C45.586,27 43.565,28.721 43.102,31 L35.975,31 C35.916,29.541 35.614,28.146 35.096,26.856 L42.799,20.467 C43.466,20.797 44.206,21 45,21 C47.757,21 50,18.757 50,16 C50,13.243 47.757,11 45,11 C42.243,11 40,13.243 40,16 C40,17.224 40.459,18.331 41.191,19.201 L34.172,25.024 C31.977,21.42 28.021,19 23.5,19 C16.607,19 11,24.607 11,31.5 C11,38.393 16.607,44 23.5,44 C27.743,44 31.493,41.871 33.754,38.629 L41.191,44.799 C40.459,45.669 40,46.776 40,48 C40,50.757 42.243,53 45,53 C47.757,53 50,50.757 50,48 C50,45.243 47.757,43 45,43 C44.206,43 43.466,43.203 42.799,43.533 L34.77,36.873 C35.344,35.673 35.736,34.373 35.901,33" id="A21i10Elastic-Load-Balancing_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>OpenID Connect</title><rect x="474.0" y="401.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(477.1,404.6) scale(0.65833) translate(-0,-0)"><g fill="#F78C40"><path d="M14.54.889l-3.63 1.773v18.17c-4.15-.52-7.27-2.78-7.27-5.5 0-2.58 2.8-4.75 6.63-5.41v-2.31C4.42 8.322 0 11.502 0 15.332c0 3.96 4.74 7.24 10.91 7.78l3.63-1.71V.888m.64 6.724v2.31c1.43.25 2.71.7 3.76 1.31l-1.97 1.11 7.03 1.53-.5-5.21-1.87 1.06c-1.74-1.06-3.96-1.81-6.45-2.11z"/></g></g></g>
  <text x="553.5" y="370.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ALB だけ</text>
  <text x="553.5" y="387.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証（OIDC）は</text>
  <text x="553.5" y="404.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ALB で</text>
  <text x="553.5" y="421.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">監査・課金計測は</text>
  <text x="553.5" y="438.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">各サービスで</text>
  <rect x="778" y="350" width="143" height="100" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon ECS</title><rect x="784.0" y="376.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(787.1,379.6) scale(0.24688) translate(-0,-0)"><g id="A21i11Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i11Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A21i11Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A21i11Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Elastic Load Balancing</title><rect x="784.0" y="401.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(787.1,404.6) scale(0.24688) translate(-0,-0)"><g id="A21i12Icon-Architecture/48/Arch_Elastic-Load-Balancing_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A21i12Icon-Architecture-BG/48/Networking-Content-Delivery" fill="#8C4FFF"> <rect id="A21i12Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M23.5,42 C17.71,42 13,37.29 13,31.5 C13,25.71 17.71,21 23.5,21 C29.29,21 34,25.71 34,31.5 C34,37.29 29.29,42 23.5,42 M48,48 C48,49.654 46.654,51 45,51 C43.346,51 42,49.654 42,48 C42,46.346 43.346,45 45,45 C46.654,45 48,46.346 48,48 M45,13 C46.654,13 48,14.346 48,16 C48,17.654 46.654,19 45,19 C43.346,19 42,17.654 42,16 C42,14.346 43.346,13 45,13 M48,29 C49.654,29 51,30.346 51,32 C51,33.654 49.654,35 48,35 C46.346,35 45,33.654 45,32 C45,30.346 46.346,29 48,29 M35.901,33 L43.102,33 C43.565,35.279 45.586,37 48,37 C50.757,37 53,34.757 53,32 C53,29.243 50.757,27 48,27 C45.586,27 43.565,28.721 43.102,31 L35.975,31 C35.916,29.541 35.614,28.146 35.096,26.856 L42.799,20.467 C43.466,20.797 44.206,21 45,21 C47.757,21 50,18.757 50,16 C50,13.243 47.757,11 45,11 C42.243,11 40,13.243 40,16 C40,17.224 40.459,18.331 41.191,19.201 L34.172,25.024 C31.977,21.42 28.021,19 23.5,19 C16.607,19 11,24.607 11,31.5 C11,38.393 16.607,44 23.5,44 C27.743,44 31.493,41.871 33.754,38.629 L41.191,44.799 C40.459,45.669 40,46.776 40,48 C40,50.757 42.243,53 45,53 C47.757,53 50,50.757 50,48 C50,45.243 47.757,43 45,43 C44.206,43 43.466,43.203 42.799,43.533 L34.77,36.873 C35.344,35.673 35.736,34.373 35.901,33" id="A21i12Elastic-Load-Balancing_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="863.5" y="370" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ネットワーク</text>
  <text x="863.5" y="388" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">の経路</text>
  <text x="863.5" y="405" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS Service</text>
  <text x="863.5" y="422" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Connect か</text>
  <text x="863.5" y="439" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">内部 ALB（候補）</text>
  <text x="10" y="482" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">どの技術を採っても決めておく API の約束 6 点（中身は下の表）</text>
  <rect x="10" y="494" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="95.3333" y="515.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">版</text>
  <rect x="188.667" y="494" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="274" y="515.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">冪等キー</text>
  <rect x="367.333" y="494" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="452.667" y="515.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">時間切れと再試行</text>
  <rect x="546" y="494" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="631.333" y="515.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">基準日</text>
  <rect x="724.667" y="494" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="810" y="515.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">相関 ID</text>
  <rect x="903.333" y="494" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="988.667" y="515.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">エラーの形</text>
  <text x="0" y="556" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">AWS の各機能の仕様と費用は公式で確かめていない（未確認）。アプリ → ハブは、画面からの呼び出しを受けた業務アプリが共通を呼ぶ段</text>
  <text x="1078" y="576" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="585" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="263.56" y="600.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L1 利用者接点</text>
  <rect x="316" y="585" width="64" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="348" y="600.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">入口バー</text>
  <rect x="384" y="585" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="600.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="585" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="545.32" y="600.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L3 業務アプリ</text>
  <rect x="597.76" y="585" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="654.12" y="600.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="714.48" y="585" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="600.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="585" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="600.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="585" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="600.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="585" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="600.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="10" y="628" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="616" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="628" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">推し・仮置き（太い枠の上の段は、案 A で始める場合の経路）</text>
  <rect x="444.88" y="616" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="476.88" y="628" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">候補（どれを採るかは未決）</text>
  <rect x="650.88" y="615" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="668.88" y="628.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="692.88" y="628" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <path d="M734.88 624 L768.88 624" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA21)"/>
  <text x="774.88" y="628" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">推し・仮置きの経路</text>
</svg>

<!-- /diagram:a-21 -->

| 段 | 推し・仮置き | ほかの候補 | 推す理由 / 候補を推さない理由 |
|---|---|---|---|
| 呼び方 | **HTTPS + JSON（REST）。契約は OpenAPI で書き、GitHub に置く** | gRPC（内部だけ）・GraphQL（画面の集約） | 下の「呼び方」 |
| 認証 | **利用者の JWT（Cognito が発行）を入口で検証し、テナントを確定**（システム構成 §4 の横断 A） | サービス間は OAuth 2.0 の client credentials、または IAM の署名（SigV4） | 利用者の呼び出しは JWT で揃う。サービス間（バッチなど利用者のいない呼び出し）の方式は未決 |
| 入口 | **自前の API ゲートウェイ（ECS on Fargate・Python。[インフラ構成](03-infrastructure.md) の仮置き）** | Amazon API Gateway（HTTP API）・ALB だけ | 下の「入口」 |
| 業務アプリ（受ける側） | **Python + ASGI（FastAPI など。枠組みは未決）**（[インフラ構成](03-infrastructure.md) §4 の仮置き）。生産管理は **Java**（仮置き。Q-38: 言語を Python に統一するか） | — | 入口（インフラ構成 §2 の流れ 3: CloudFront → ALB → API ゲートウェイ → 業務アプリ）の先で、画面からの呼び出しを受ける |
| アプリ → ハブ | **案 A（折衷案）: 業務アプリがハブを直接呼ぶ**（入口を通らない。サービス HUB 案 A（図 A-16））。ハブの中ではモジュール同士の呼び出しで、ネットワークを通らない | 案 B: 入口を通して共通サービスを呼ぶ（サービス HUB 案 B（図 A-17））。経路は ECS Service Connect か内部 ALB（候補） | 案 A は入口を通らない分、監査はアプリがハブを呼ぶ経路ごとに入れる（§1.3）。ハブを Python にするか Java に揃えるかは、言語の統一（Q-38）と一緒に決める |
| データベース | **Aurora PostgreSQL。ハブの中は 1 トランザクション、RLS でテナントを分ける** | RDS Proxy（接続をまとめる） | RDS Proxy と RLS（セッション変数でテナントを渡す）の相性は確かめていない（[インフラ構成](03-infrastructure.md)） |

**呼び方**（REST を推す理由）:

- [システム構成](02-system.md) §4 の L4 の「言語に依存しない契約」に沿い、Python と Java（生産・仮置き）の両方から呼べる
- gRPC はブラウザから呼びにくく、内部と外部で 2 通りの契約を持つことになる
- GraphQL は画面の集約には向くが、権限とキャッシュが複雑になる

**入口**（自前を仮置きにする理由と、ほかの候補）:

- 自前は監査・課金計測（従量課金の根拠）を自分で持てる
- API Gateway は JWT の検証と流量の制御を任せられるが、呼び出し単位で課金される（**費用は未試算**）
- ALB だけは安いが、監査と計測を各サービスに散らすことになる
- **API Gateway は インフラ構成 §9 で一度採らなかった案**で、見直す条件は「利用量に応じた課金や公開 API が要るとき」である。外部公開（キントーン化。顧客改修の線引き（Q-01）・個社カスタムが本体を侵食しない構造（Q-17））と従量課金を目指すなら、この条件に当たる可能性がある（[確認事項一覧](../verification-items.md) の AR-05-21）

**どの技術を採っても決めておくこと（API の約束）**

| 決めること | 中身 |
|---|---|
| 版 | URL に `/v1` |
| 冪等キー | 再送しても二重に引き当てない |
| 時間切れと再試行 | 呼ぶ側の待ち時間と、再試行の上限 |
| 基準日 | マスタを引くときの基準日。必須の引数にする（[システム構成](02-system.md) §2.1 の規則 3） |
| 相関 ID | 操作の記録（TR-73）と結ぶ |
| エラーの形 | RFC 9457 などで揃える |

> 上の比較は一般的な理解に基づく。AWS の各機能の仕様と費用は未確認（[確認事項一覧](../verification-items.md) の AR-05-27）。

---
## 2. アーキテクチャに当てはめる（マスタのスキーマと読み書きの経路）

本節の `hub` は今のマスタ管理ハブ（[インフラ構成](03-infrastructure.md) §4.1）を指す。2 つの HUB（§1.0）との関係は、データ HUB の置き場所（N27）で決める。

### 2.1 スキーマとの対応

[インフラ構成](03-infrastructure.md) §4.1 のスキーマ割り当てに、[データモデル](04-data.md) の区分を当てはめると次のようになる。

| 区分 | スキーマ | 読み方 | 書き方 |
|---|---|---|---|
| ゴールデンマスタ | `hub` | 各アプリが読み取り専用のロールで直接読む（配信方式の段階 1。**配信方式は未決（Q-33: マスタの配信方式）**。[システム構成](02-system.md) §3 の配信方式の段階案に従った） | ハブの API 経由。取引先・品目は申請と承認 |
| 共通コード（テナント設定） | `hub` | 同上 | 管理画面からハブの API 経由 |
| 共通コード（製品共通） | **未定**（§2.4 の食い違い 1） | 全テナントが読む | 製品のリリースでのみ更新 |
| 共通トランザクション | `hub`（仮。Q-40: MDM にどこまで上げるか） | 同上 | 各アプリがハブの API で記録 |
| 個別アプリ | `sales` / `production` / `hcm` / `accounting` ほか | そのアプリだけ | そのアプリだけ |
| 顧客の拡張項目 | `ext` | 拡張機構 | 拡張機構 |

**同じ DB の中なので、アプリのテーブルからハブの ID 台帳へ外部キーを張れる。** 版のテーブルではなく ID 台帳を指すのは、版が有効期間ごとに増えて一意にならないためだ（[データモデル](04-data.md) §2.2）。
ただし、アプリが別のクラスタに分かれる段階（[システム構成](02-system.md) §3 の配信方式の段階 2、論理レプリケーションで射影する）では、外部キーはハブ本体ではなく**射影した写し**に張ることになる。そのときの整合の取り方は未検討（[確認事項一覧](../verification-items.md) の AR-04-6）。

### 2.2 読み書きの経路

| 経路 | データモデルの整理での扱い | 根拠 |
|---|---|---|
| ゴールデンマスタの照会 | **基準日を必ず付ける**。ハブは「ある日時点の版」を返すビューまたは関数を用意する | [システム構成](02-system.md) §2.1 規則 3 |
| 基準日の強制 | 直接読む経路で基準日を強制する方法は**未定**。ビューを経由させても、ロールが表を読めれば迂回できる | [インフラ構成](03-infrastructure.md) §2 の 4 |
| ゴールデンマスタの登録・変更 | ハブの API だけ（現行の案。マスタを登録・変更する場所（N26）は未決）。取引先・品目は申請 → 承認を通す | [システム構成](02-system.md) §1 |
| 変更の通知 | **配信方式の段階 1 では通知しない**（各アプリが `hub` スキーマを直接読むので要らない。配信方式は未決。Q-33） | [システム構成](02-system.md) §3 の配信方式 |
| 伝票を確定したとき | 宛名・住所・税率・品名・単価は**確定時の値を伝票に写す**（スナップショット） | [システム構成](02-system.md) §2 の 3、[ERP 入門「マスタと履歴」](../basics/03-master-rireki.md) §3.3 |

変更の通知について、Outbox → EventBridge は配信方式の段階 3（PostgreSQL 以外のアプリが出たとき）で使う。**マスタ変更のイベントは、[インフラ構成](03-infrastructure.md) §2 の 6 の「確定した事実」にまだ入っていない。**

### 2.3 履歴の持ち方（Q-05）

| 対象 | 持ち方 | 理由 |
|---|---|---|
| ゴールデンマスタ全般 | 有効期間（いつからいつまで） | 過去の伝票を当時の値で説明するため |
| 組織・組織の階層・所属 | **有効期間 + 記録した日時**（遡及訂正に備える） | 4/1 付の異動を 6/15 に登録する、といった訂正で、部門別の損益が過去に遡って変わるため（[ERP 入門「マスタと履歴」](../basics/03-master-rireki.md) §2.3） |
| 税率 | 有効期間（必須） | 法令の改定日で切り替わる |
| 共通トランザクション | 追記のみ。訂正も新しい記録として足す | 在庫と会計の数字を後から説明できるようにするため |

**どこまでを「有効期間 + 記録した日時」にするかは、マスタの履歴の持ち方（Q-05）の判断。** 上の表は推奨で、決まっていない。

### 2.4 既存の文書と食い違う点

[データモデル](04-data.md) の整理と、システム構成・インフラ構成で、次の 5 点が食い違っていた。5 は解消し、揃っていないのは 1〜4 の 4 点だ。

| # | 食い違い | データモデルの整理での扱い | 揃えるには |
|---|---|---|---|
| 1 | [インフラ構成](03-infrastructure.md) §4.1 は「**全テーブルに `tenant_id`**」としている。しかし税率・通貨・祝日のような**全テナント共通のコード**はどのテナントにも属さない | 置き場所を**未定**とし、案を 2 つ挙げた（下の表） | 全テナント共通のコードの置き場所（候補 N1）を決めて、インフラ構成 §4.1 にスキーマを足す |
| 2 | [システム構成](02-system.md) と[インフラ構成](03-infrastructure.md) で、ハブが持つ取引の範囲が違う（下の 2） | インフラ構成に合わせ、**ハブには伝票の連結（ID・数量・関係）だけ**を置いた（P15・I15・X8） | MDM にどこまで上げるか（Q-40）で決め、システム構成の §1 と §5 の両方を直す |
| 3 | （配信方式の段階 1 を前提にした指摘。配信方式は Q-33 で未決）[システム構成](02-system.md) §2 の 1 はマスタの**ローカルコピー**を持たせるとしているが、配信方式の段階 1 は**同じ DB の `hub` スキーマを直接読む** | 段階 1 では**ローカルコピーは要らない**と判断した。止まるのは登録・変更だけ | システム構成 §2 の 1 を「配信方式の段階 2 以降」と限定する。各アプリにマスタのローカルコピーを持たせるか（N6）で決める |
| 4 | [システム構成](02-system.md) §5 は「勘定科目・税区分の真の持ち主はハブ」。データモデルでは税区分・税率を**製品共通**とした | 税率は法令で決まり全テナント共通なので、テナントの中のハブとは分けた | 食い違い 1 と一緒に決める |
| 5 | 顧客が足した項目の置き場所が、[システム構成](02-system.md) §5 では「**ハブの拡張格納域**」、[インフラ構成](03-infrastructure.md) §4.1 では独立した **`ext` スキーマ**（持ち主は拡張機構） | インフラ構成に合わせ `ext` とした（[データモデル](04-data.md) §4.1、ゴールデンマスタの共通の型（図 A-05）） | 解消（システム構成 §5 も `ext`）。拡張の線引きは、顧客改修の線引き（Q-01）で決める |

表の中の補い:

- 2: システム構成 §5 は「受注・出荷・請求／製造指示・原価は**正規化コピーをハブへ**」とし、§1 の詳細表はハブが受注明細 ID・数量・確定と取消の履歴、製造指図 ID・完了数量、**仕訳 ID・計上日・金額・計上ステータス**まで持つとする。インフラ構成 §4.1 のハブは「伝票どうしの連結」と在庫だけ
- 3: システム構成 §2 の 1 は「ハブが止まっても続けられるよう、各アプリに承認済みマスタのローカルコピーを持たせる」とする。配信方式の段階 1 ではハブサービスが止まっても DB が動いていれば読める。これは**システム構成の「本番で先に決める 3 点」を覆す**ので、N6 で決める
- 4: 勘定科目は製品が標準の体系を配り、テナントが足す（製品共通 + ハブ。X6・[データモデル](04-data.md) §1.3）

食い違い 1 の案:

| 案 | 中身 | 長所 | 短所 |
|---|---|---|---|
| **a 別のスキーマ** | 製品共通用のスキーマを別に置く。例えば `ref`。`tenant_id` を持たず、全テナントが読み取り専用で読む | 行レベルセキュリティに例外を作らない。税率の改定を 1 回の更新で全テナントへ配れる | スキーマが 1 つ増える。[インフラ構成](03-infrastructure.md) §4.1 の「全テーブルに `tenant_id`」の例外になる |
| b ハブの中に置く | `tenant_id` を空にし、行レベルセキュリティに「空なら全員が読める」規則を足す | スキーマが増えない | **セキュリティの規則に例外が入る。** 規則を誤ると、他社のデータが読める事故につながる |

**推奨は a**（決まっていない）。

### 2.5 既存アプリとの関係（B2）

[システム構成](02-system.md) §5 の推奨 B2（サービス HUB で包み、マスタの所有権を先にハブへ移す）を取る場合、ゴールデンマスタ 23 件の扱いは次のようになる。

| 今の持ち主（想定） | ゴールデンマスタ | 移すときに起きること |
|---|---|---|
| HCM（ほぼ完成） | 組織・組織の階層・所属・従業員（O6・O7・O12・O13） | **HCM がいま正本を持っていると想定される。** 人事の画面は HCM のまま残し、保存先をハブに変える形になる。HCM の改修が要る（既存アプリの組み込み方を決める Q-37 の「所有権をハブへ移す合意」） |
| 販売管理（ベータ版） | 取引先・取引先の拠点・品目（P3・P4・I3） | 販売管理の得意先・商品のコードを、コード対応表（X7）で全社 ID に結ぶ |
| 生産管理（PoC） | 品目・倉庫（I3・O8） | これから作るので、最初からハブの全社 ID を使える |
| どこにも無い | 会社・原価センタ・取引口座・取引条件ほか | 新しく作る |

**「想定」は、既存アプリの中身（Q-29）と既存 DB の 6 項目（Q-35）を見ていない箇所**。

### 2.6 分析基盤との関係（Q-32）

**ゴールデンマスタの全社 ID が、分析の共通の軸になる。** 分析基盤は、ハブから品目・取引先・組織の版を取り込み、各アプリのトランザクションと全社 ID で結ぶ。

逆に言えば、**分析で横断して見たいだけのデータは、MDM に上げなくても分析基盤で結べる。** [データモデル](04-data.md) §3.2 の判定で「分析だけで使うものは数えない」としたのはこのためだ。

---
## 3. 全体のブループリントへの影響

| 文書・図 | 案 A・折衷案で変わること | 案 B で変わること |
|---|---|---|
| [アーキテクチャ全体像](00-overview.md) のシステムアーキテクチャ全体図（図 A-01） | ハブの中に「共通トランザクションの API」と「外部向けの入口」（折衷案）を書き足す | ハブのところを、**入口と共通サービス群**（サービス HUB をサービスに分けた形）に描き替える。MDM はその後ろの 1 サービスになる |
| [システム構成](02-system.md) §2 連携のしかた | 同期 API の用途に「共通トランザクション（即時）」を足す | 「各モジュールはハブを直接呼ばない。入口を通す」を規則に足す |
| [インフラ構成](03-infrastructure.md) | ハブのコンテナの中身が増える。外部向けの入口（折衷案）を足す | 入口（API Gateway か ALB か未定）と、サービスごとのコンテナ、イベントの通り道を足す |
| [データモデル](04-data.md) §3.3 | 与信・操作の記録を足すか（N22）、承認経路を共通にして承認を足すか（N3） | 同じ。加えて、置き場所の列を「ハブ」から「各サービス」に分ける |
| [AI 駆動開発の将来像](06-ai-driven-future.md) | 変わらない | 知識（K5 アーキ標準）に、サービスの境界の決まりを足す |

**取引の正本は [システム構成](02-system.md) §1 のとおり各アプリ（D-14 で決定）。** 変わるのは、ハブが持つ取引の範囲である。

- システム構成 §1・§5 は確定した結果の正規化コピー。データ HUB は業務ロジックの結果だけ（D-15 で決定）で考え方は同じだが、対象は全アプリの確定取引に広がる
- どこまでを「結果」とするか（明細の全項目か、ID・数量・金額だけか）は決まっていない
- [インフラ構成](03-infrastructure.md) は、データ HUB の置き場所（N27）が決まってから直す

**システムアーキテクチャ全体図（図 A-01）**（[アーキテクチャ全体像](00-overview.md) §1.2）は、サービス HUB に「未決 N21」の札を付け、両案に共通する機能（同期 API・共通トランザクション・イベント・仕訳ゲートウェイ）だけを並べている。

- **サービスの切り方・入口の位置・MDM と同じサービスか別か（案 A / B / 折衷）は、サービス HUB の形（N21）が決まってから描き足す**
- インフラ構成もあわせて、N21 の後に描き足す

---
## 4. 言葉の整理

### 4.1 MDM とメタデータ管理

| | MDM（マスタデータ管理） | メタデータ管理 |
|---|---|---|
| 扱うもの | **値**。取引先・品目・従業員の 1 件ずつ | **意味**。テーブル・列・指標が何を表すか |
| 問い | この取引先の正式名称は何か。同じ相手はどれか | 「純売上」とは何か。どのテーブルを使えば正しいか |
| 正本 | ハブ（`hub` スキーマ。[データモデル](04-data.md) §3） | **未定**（本書の提案は GitHub。§8.1。N7: 定義の原本を GitHub に置くか） |
| 決める人 | マスタ管理・人事・経理など（データモデルの「決める」の列） | データスチュワード（業務に詳しい人） |
| 失敗すると | 名称や税区分がアプリごとにずれる | **同じ「売上」が画面と帳票で違う数字になる**（メタデータドリフト） |

re:Invent 2026 のセッション（ANT313）は、ツールごとに定義を持つうちに「売上」の意味がずれていく状態を**メタデータドリフト**と呼んでいた（§11 の記事 2）。

### 4.2 メタデータの 4 種類

| 種類 | 中身 | GrowthNow での例 |
|---|---|---|
| テクニカル | テーブル・列・型・制約 | `hub` スキーマの品目のテーブルの列と、行レベルセキュリティの設定 |
| ビジネス | 業務上の名前・定義・所有者・使ってよい用途 | 「このテーブルはゴールデンマスタ。決めるのはマスタ管理。照会は基準日を付ける」 |
| リネージ | どの入力からどの処理で作られたか | 受注 → 仕訳ゲートウェイ → 仕訳。分析基盤の売上の列がどの列から来たか |
| 参照リンク | 定義や集計手順を書いた文書の場所 | [データモデル](04-data.md) §4.1、純売上を出す見本の SQL |

分け方は ANT313 の説明に従った。

---
## 5. 将来像の全体図

定義の原本、意味の台帳、値の正本をどこに置き、誰が使うかを示す。左の GitHub の定義が、Actions を通って右の Glue Data Catalog と下の DB へ渡る。どれも決定ではなく、層ごとの役割は図の下の表にある。

<!-- diagram:a-07 -->

<svg viewBox="0 -28 1084 588" role="img" aria-label="データ管理の将来像。定義の原本は GitHub（用語集・データの約束ごと・スキーマの定義。PR で承認）。GitHub Actions が検査して、AWS Glue Data Catalog（意味の台帳）へ書き込み、Aurora へスキーマを適用する。カタログは Aurora と分析基盤を自動検出し、参照リンクは GitHub の文書を指す。使う側は人（スチュワード・分析者）、Claude Code と Skill、AWS Context（東京は未提供）。名寄せの AWS Entity Resolution と製品の画面（顧客向け）は候補か別の仕組み。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA07" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="26" width="226" height="268" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="446" y="26" width="366" height="268" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <rect x="0" y="320" width="1084" height="128" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M218 145 L248 145" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M218 83 L240 83 L240 145" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M218 207 L240 207 L240 145" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M390 143 L446 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M536 26 L536 12 L114 12 L114 26" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA07)"/>
  <path d="M812 74 L842 74" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M812 161 L842 161" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M812 258 L842 258" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA07)"/>
  <path d="M332 176 L332 352.598" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M448 352.863 L448 294" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M630 352 L630 294" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M224 396 L254 396" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA07)"/>
  <text x="10" y="46" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GitHub — 定義の原本</text>
  <g><title>GitHub</title><rect x="196.0" y="30.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(199.1,33.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="8" y="56" width="210" height="54" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="113" y="70.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">用語集</text>
  <text x="113" y="87.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Markdown</text>
  <text x="113" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（純売上・ゴールデンマスタ…）</text>
  <rect x="8" y="118" width="210" height="54" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="113" y="132.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データの約束ごと</text>
  <text x="113" y="149.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">YAML（データモデルの</text>
  <text x="113" y="166.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">区分・決める人・正本）</text>
  <rect x="8" y="180" width="210" height="54" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="113" y="203" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">スキーマの定義</text>
  <text x="113" y="220" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マイグレーション</text>
  <rect x="8" y="242" width="210" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="113" y="261" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PR で承認</text>
  <text x="113" y="278" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS = スチュワード</text>
  <rect x="248" y="110" width="142" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="254.0" y="132.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(257.1,135.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="333" y="130" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="333" y="148" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <text x="333" y="165" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検査して反映する</text>
  <g><title>AWS Glue</title><rect x="454.0" y="32.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(457.1,35.1) scale(0.24688) translate(-0,-0)"><g id="A07i0Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A07i0Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A07i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A07i0AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="482" y="48" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AWS Glue Data Catalog — 意味の台帳</text>
  <text x="456" y="68" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">業務文脈・検索は一般提供（32 リージョン。東京は未確認）</text>
  <rect x="454" y="78" width="171" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Aurora</title><rect x="460.0" y="99.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(463.1,102.1) scale(0.24688) translate(-0,-0)"><g id="A07i1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A07i1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A07i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A07i1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="553.5" y="97.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">資産（自動検出）</text>
  <text x="553.5" y="114.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Aurora の列・制約は</text>
  <text x="553.5" y="131.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー</text>
  <rect x="633" y="78" width="171" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="718.5" y="106" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">用語集</text>
  <text x="718.5" y="123" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の言葉と定義</text>
  <rect x="454" y="149" width="171" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="539.5" y="177" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">フォーム</text>
  <text x="539.5" y="194" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">区分・決める人・正本</text>
  <rect x="633" y="149" width="171" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="718.5" y="168.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">参照リンク</text>
  <text x="718.5" y="185.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Git の 04-data.md</text>
  <text x="718.5" y="202.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL</text>
  <rect x="454" y="220" width="171" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="539.5" y="248" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">リネージ</text>
  <text x="539.5" y="265" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どこから作られたか</text>
  <rect x="633" y="220" width="171" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="718.5" y="248" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">システムテーブル</text>
  <text x="718.5" y="265" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SQL で登録漏れを点検</text>
  <text x="418" y="136" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">書き込む</text>
  <text x="340" y="8" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">参照リンクは GitHub の文書を指す</text>
  <text x="842" y="36" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">使う側</text>
  <rect x="842" y="46" width="240" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Athena</title><rect x="848.0" y="63.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(851.1,66.1) scale(0.24688) translate(-0,-0)"><g id="A07i2Icon-Architecture/48/Arch_Amazon-Athena_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A07i2Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A07i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M30.6919231,23.1561559 C33.6551407,23.1561559 35.5337621,23.7464926 36.1138949,24.1516646 C35.5337621,24.5568366 33.6551407,25.1471732 30.6919231,25.1471732 C27.7287055,25.1471732 25.8500841,24.5568366 25.2699512,24.1516646 C25.8500841,23.7464926 27.7287055,23.1561559 30.6919231,23.1561559 L30.6919231,23.1561559 Z M29.9624691,28.6672918 C29.9624691,28.3208547 30.2479954,28.0401213 30.597084,28.0401213 C30.6999945,28.0401213 30.7928158,28.0699866 30.8785745,28.1117979 L30.3166024,29.2217901 C30.1097724,29.1182572 29.9624691,28.9111914 29.9624691,28.6672918 L29.9624691,28.6672918 Z M34.7689957,35.2237116 C34.4047732,35.496481 33.2364361,36.0977682 31.1963864,36.0977682 C28.7386411,36.0977682 27.0870281,35.617933 26.6279665,35.320276 L25.4505491,26.4174422 C26.924591,26.9261472 28.8849354,27.1381905 30.6919231,27.1381905 C32.4989107,27.1381905 34.4592552,26.9261472 35.9332971,26.4174422 L35.4974407,29.7185489 C34.4199071,29.3143724 33.1304988,28.7608696 31.8844744,28.174515 C31.6816801,27.6648146 31.1832704,27.3024494 30.597084,27.3024494 C29.8343354,27.3024494 29.2148545,27.9146872 29.2148545,28.6672918 C29.2148545,29.4198963 29.8343354,30.0311386 30.597084,30.0311386 C30.7373248,30.0311386 30.871512,30.0042599 30.9986368,29.965435 C32.7864548,30.8205769 34.1757468,31.4029495 35.2260395,31.7643191 L34.7689957,35.2237116 Z M23.1340535,24.2800852 L24.640381,35.6826411 C24.7725504,38.0210909 30.5335216,38.0887855 31.1963864,38.0887855 C34.3472644,38.0887855 36.5790101,36.8702829 36.7364027,35.7284345 L37.1924375,32.2770061 C37.3942229,32.3038848 37.5778475,32.321804 37.7332222,32.321804 C38.5433903,32.321804 38.768381,31.9823355 38.9429253,31.7185257 C39.1174696,31.4547159 39.1689248,31.1321711 39.0882107,30.8086308 C38.9409074,30.2163032 38.2064088,29.499537 37.6242581,29.0107422 L38.2497927,24.2800852 L38.2437391,24.2790897 C38.2467659,24.2362828 38.258873,24.1964625 38.258873,24.1516646 C38.258873,21.9476085 34.1828093,21.1651387 30.6919231,21.1651387 C27.2010369,21.1651387 23.1249732,21.9476085 23.1249732,24.1516646 C23.1249732,24.1964625 23.1370803,24.2362828 23.1401071,24.2790897 L23.1340535,24.2800852 Z M30.4669324,17.0785757 C37.4214639,17.0785757 43.0785156,22.6603926 43.0785156,29.5224337 C43.0785156,36.3834792 37.4214639,41.9662916 30.4669324,41.9662916 C23.5134099,41.9662916 17.8553493,36.3834792 17.8553493,29.5224337 C17.8553493,22.6603926 23.5134099,17.0785757 30.4669324,17.0785757 L30.4669324,17.0785757 Z M12.02678,33.1112423 L12.02678,35.1022596 L16.9765741,35.1022596 C19.1941949,40.2988147 24.4053011,43.9573089 30.4669324,43.9573089 C38.5333011,43.9573089 45.0963689,37.4815252 45.0963689,29.5224337 C45.0963689,21.5623466 38.5333011,15.0875585 30.4669324,15.0875585 C23.9462395,15.0875585 18.4122768,19.3204612 16.5296196,25.1471732 L12.02678,25.1471732 L12.02678,27.1381905 L16.0544152,27.1381905 C15.9444422,27.7892531 15.8758352,28.4522619 15.8576745,29.1292078 L9,29.1292078 L9,31.120225 L15.932335,31.120225 C16.0090135,31.8011529 16.1452186,32.4621707 16.3147183,33.1112423 L12.02678,33.1112423 Z M52.3424802,51.3788258 C51.5222228,52.1881743 50.1006452,52.1941473 49.2813967,51.3857943 L41.9434731,44.14546 C43.0986942,43.2624439 44.1510047,42.2569801 45.068119,41.1370329 L52.3515605,48.3584526 C52.7591669,48.7606381 52.9831486,49.2972172 52.9821431,49.8676437 C52.9811308,50.4390656 52.7541223,50.9746493 52.3424802,51.3788258 L52.3424802,51.3788258 Z M53.7802007,46.9517989 L46.2606703,39.4954392 C48.136265,36.6124462 49.2390218,33.194865 49.2390218,29.5224337 C49.2390218,19.3085151 40.817511,11 30.4669324,11 C23.155241,11 16.4579858,15.2378803 13.4029559,21.7962912 L15.2361757,22.6275409 C17.9622955,16.7729546 23.9411948,12.9910173 30.4669324,12.9910173 C39.7056738,12.9910173 47.2211685,20.4065611 47.2211685,29.5224337 C47.2211685,38.6373107 39.7056738,46.0528546 30.4669324,46.0528546 C24.4143814,46.0528546 18.8128206,42.814465 15.8465763,37.5999907 L14.0870082,38.5745937 C17.4094037,44.4152429 23.6859364,48.0438718 30.4669324,48.0438718 C34.0566935,48.0438718 37.4012853,47.0274575 40.2555389,45.296268 L47.8557833,52.794439 C48.6437551,53.5719313 49.6910209,54 50.804876,54 C51.9237756,54 52.977095,53.5689448 53.7660757,52.788466 C54.559092,52.0119693 54.9979751,50.9756448 55,49.8706302 C55.0020108,48.7676066 54.5681724,47.7302866 53.7802007,46.9517989 L53.7802007,46.9517989 Z" id="A07i2Amazon-Athena_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="976" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人（スチュワード・分析者）</text>
  <text x="976" y="87" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">コンソール・Athena の SQL</text>
  <rect x="842" y="116" width="240" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="848.0" y="150.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(851.1,153.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="976" y="131.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code + Skill</text>
  <text x="976" y="148.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SearchAssets → GetAsset</text>
  <text x="976" y="165.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ 照会</text>
  <text x="976" y="182.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">re:Invent のデモの形</text>
  <text x="976" y="199.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（東京は未確認）</text>
  <rect x="842" y="228" width="240" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS</title><rect x="848.0" y="247.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(851.1,250.1) scale(0.395) translate(-0,-0)"><g id="A07i3Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A07i3Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A07i3Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="976" y="254" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS Context（MCP）</text>
  <text x="976" y="271" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">コンテキストグラフ・出典つきの答え</text>
  <rect x="994" y="216" width="84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1036" y="229.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">東京は未提供</text>
  <text x="10" y="340" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ — 値の正本（AWS・東京を想定）</text>
  <g><title>AWS</title><rect x="274.7" y="324.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(277.7,327.1) scale(0.395) translate(-0,-0)"><g id="A07i4Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A07i4Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A07i4Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="8" y="352" width="216" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="116" y="375" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Entity Resolution</text>
  <text x="116" y="392" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">　名寄せの候補を出す</text>
  <text x="116" y="409" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">　承認してからハブへ</text>
  <text x="116" y="426" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">　（東京は未確認）</text>
  <g><title>AWS Entity Resolution</title><rect x="14.0" y="385.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(17.08,388.08) scale(0.2475) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M49 42c-1.654 0-3-1.346-3-3s1.346-3 3-3 3 1.346 3 3-1.346 3-3 3m-13.125 2.923 5.419-11.46 3.28 3.261A4.9 4.9 0 0 0 44 39c0 .676.138 1.319.382 1.908l-7.489 4.993a5 5 0 0 0-1.018-.978M33 52c-1.654 0-3-1.346-3-3s1.346-3 3-3 3 1.346 3 3-1.346 3-3 3M12 30c0-1.654 1.346-3 3-3s3 1.346 3 3-1.346 3-3 3-3-1.346-3-3m19.517-6.26 8.272 8.226-5.744 12.148A5 5 0 0 0 33 44c-.825 0-1.593.22-2.28.576l-11.61-11.74c.559-.807.89-1.783.89-2.836a5 5 0 0 0-.153-1.17zM27.576 17a5 5 0 0 0 .323-1h16.202c.005.022.014.042.018.063l-12.155 5.301zM23 18c-1.654 0-3-1.346-3-3s1.346-3 3-3 3 1.346 3 3-1.346 3-3 3m26-6c1.654 0 3 1.346 3 3s-1.346 3-3 3-3-1.346-3-3 1.346-3 3-3m-8.304 18.048-7.207-7.167 11.445-4.992c.284.399.631.745 1.017 1.045zM49 34c-1.206 0-2.299.447-3.163 1.16l-3.636-3.616 5.543-11.724c.404.106.82.18 1.256.18 2.757 0 5-2.243 5-5s-2.243-5-5-5a5.01 5.01 0 0 0-4.899 4H27.899A5.01 5.01 0 0 0 23 10c-2.757 0-5 2.243-5 5s2.243 5 5 5c1.314 0 2.503-.52 3.396-1.352l3.596 3.576-11 4.797C18.079 25.802 16.637 25 15 25c-2.757 0-5 2.243-5 5s2.243 5 5 5c.981 0 1.89-.294 2.663-.784L29.158 45.84C28.446 46.704 28 47.796 28 49c0 2.757 2.243 5 5 5s5-2.243 5-5c0-.454-.08-.886-.194-1.304l7.697-5.132A4.98 4.98 0 0 0 49 44c2.757 0 5-2.243 5-5s-2.243-5-5-5" fill="#fff"/></g></g>
  <path d="M254.0,359.0 A131.0,7.0 0 0 1 516.0,359.0 V433.0 A131.0,7.0 0 0 1 254.0,433.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M254.0,359.0 A131.0,7.0 0 0 0 516.0,359.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon Aurora</title><rect x="260.0" y="379.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(263.1,382.1) scale(0.24688) translate(-0,-0)"><g id="A07i5Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A07i5Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A07i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A07i5Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="260.0" y="404.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(263.1,407.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="399" y="381.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text>
  <text x="399" y="398.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub / sales / production</text>
  <text x="399" y="415.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">/ hcm / ext</text>
  <text x="399" y="432.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データモデルの仕分けどおり</text>
  <path d="M546.0,358.0 V440.0 H806.0 V358.0 H655.2 L639.6,352.0 H549.0 L546.0,358.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon S3</title><rect x="552.0" y="375.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(555.1,378.6) scale(0.24688) translate(-0,-0)"><g id="A07i6Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A07i6Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A07i6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A07i6Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A07i6Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>Amazon Redshift</title><rect x="552.0" y="400.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(555.08,403.58) scale(0.2475) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M40.419 28.025c-.7 0-1.271-.569-1.271-1.269a1.271 1.271 0 0 1 2.542 0c0 .7-.571 1.269-1.271 1.269m-3.784 9.063c-.7 0-1.27-.569-1.27-1.268a1.27 1.27 0 0 1 2.54 0 1.27 1.27 0 0 1-1.27 1.268m-9.081-1.511c-.7 0-1.27-.568-1.27-1.268a1.27 1.27 0 0 1 2.54 0c0 .7-.57 1.268-1.27 1.268m-3.783 8.308a1.27 1.27 0 0 1-1.271-1.267 1.271 1.271 0 0 1 2.541 0 1.27 1.27 0 0 1-1.27 1.267m16.648-20.392a3.27 3.27 0 0 0-3.271 3.263c0 1.04.499 1.957 1.259 2.555l-1.301 3.293c-.155-.023-.31-.047-.471-.047a3.27 3.27 0 0 0-3.022 2.026l-2.826-.642a3.26 3.26 0 0 0-6.503.368c0 .79.293 1.504.762 2.07l-1.273 2.974h-.002a3.27 3.27 0 0 0-3.271 3.265 3.27 3.27 0 0 0 6.541 0c0-1.087-.54-2.045-1.36-2.638l1.075-2.516c.257.064.521.109.798.109 1.222 0 2.278-.68 2.839-1.674l3.076.698a3.27 3.27 0 0 0 3.166 2.487 3.27 3.27 0 0 0 3.27-3.264c0-.917-.383-1.744-.996-2.337l1.373-3.476c.046.002.09.014.137.014a3.27 3.27 0 0 0 3.271-3.265 3.27 3.27 0 0 0-3.271-3.263M32 52.004c-8.055 0-13-2.376-13-4.08V19.354c2.768 1.946 7.991 2.972 13 2.972s10.232-1.026 13-2.972v28.568c0 1.705-4.945 4.081-13 4.081m0-40.008c8.055 0 13 2.428 13 4.168s-4.945 4.167-13 4.167-13-2.427-13-4.167 4.945-4.168 13-4.168m15 4.168C47 12.16 39.272 10 32 10c-7.271 0-15 2.16-15 6.164l.002.02H17v31.74C17 51.87 24.729 54 32 54c7.272 0 15-2.13 15-6.077v-31.74h-.002z" fill="#fff"/></g></g>
  <text x="690" y="378" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3・Iceberg・Redshift</text>
  <text x="690" y="395" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">分析基盤（Q-32）</text>
  <text x="690" y="412" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Lake Formation で権限</text>
  <text x="690" y="429" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Data Quality で検査</text>
  <rect x="731.2" y="340" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="766.6" y="353.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-32</text>
  <rect x="836" y="352" width="240" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="956" y="383.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">製品の画面（顧客向け）</text>
  <text x="956" y="400.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">テナントごとの用語・指標</text>
  <text x="956" y="417.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">カタログとは別（Q-06・N8）</text>
  <text x="340" y="312" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">スキーマを適用</text>
  <text x="456" y="312" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">自動検出</text>
  <text x="638" y="312" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">自動検出</text>
  <text x="0" y="468" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">どれも決定ではない。データ管理の段階 1（GitHub と Claude Code）は AWS の環境（D-12）を待たずに始められる</text>
  <text x="1078" y="484" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="493" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="508.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="493" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="348" y="508.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="493" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="508.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="493" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="545.32" y="508.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="493" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="654.12" y="508.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="714.48" y="493" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="508.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="493" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="863.8" y="508.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L6 分析・活用</text>
  <rect x="916.24" y="493" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="508.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="493" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="508.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="10" y="546" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,536.0 A13.0,4.0 0 0 1 76.0,536.0 V548.0 A13.0,4.0 0 0 1 50.0,548.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M50.0,536.0 A13.0,4.0 0 0 0 76.0,536.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="546" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <path d="M113.9,536.0 V552.0 H139.9 V536.0 H124.8 L123.3,532.0 H116.9 L113.9,536.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="145.92" y="546" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイル</text>
  <rect x="211.92000000000002" y="534" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="243.92" y="546" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">意味の台帳</text>
  <rect x="321.92" y="534" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="353.92" y="546" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">候補・未提供・別の仕組み</text>
  <rect x="515.9200000000001" y="533" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="533.9200000000001" y="546.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="557.92" y="546" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決・未提供の印</text>
  <path d="M671.9200000000001 542 L705.9200000000001 542" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA07)"/>
  <text x="711.92" y="546" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">渡す・読み書き</text>
  <path d="M813.9200000000001 542 L847.9200000000001 542" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA07)"/>
  <text x="853.92" y="546" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照・候補の経路</text>
</svg>

<!-- /diagram:a-07 -->

| 層 | 置くもの | 役割 |
|---|---|---|
| **原本**（GitHub） | 用語集（Markdown）、データの約束ごと（YAML。[データモデル](04-data.md) の区分・決める人・正本）、スキーマの定義 | 定義を変えるときは PR を出し、スチュワードが承認する |
| **反映**（GitHub Actions） | 検査と書き込みの処理 | 原本を検査し、Glue へ用語・フォーム・参照リンクを書き込む。DB へはスキーマを適用する |
| **データ**（AWS） | Aurora（`hub` ほか）、S3・Iceberg・Redshift（分析） | 値の正本。データモデルの仕分けどおり |
| **カタログ**（Glue Data Catalog） | 自動で取り込まれた資産、用語集、フォーム、参照リンク、リネージ、システムテーブル | 人と AI が「どのデータを、どの意味で使うか」を探す場所 |
| **使う側** | スチュワード・分析者、Claude Code、AWS Context（将来） | 同じカタログを見る |

---
## 6. 使える製品・サービスの一覧

**「確認」の列**: ◎ = 公式ドキュメントまたは発表を原文で読んだ ／ ○ = 紹介記事だけで確認 ／ △ = 一般的な知識で、最新の仕様を確かめていない。
**「判断」の列は案である。**

### 6.1 AWS

| 製品・機能 | 何をするか | GrowthNow での使い道 | 状態 | 確認 | 判断（案） |
|---|---|---|---|---|---|
| **Glue 自動検出** | アカウント・リージョン単位で有効にすると、対象サービスのリソースを資産として取り込む。**Aurora はテーブル単位で、列・キー・制約・インデックス・行レベルセキュリティの設定を含む** | `hub`・`sales` などのスキーマのテーブルを、手で登録せずにカタログへ載せる | 一般提供（2026-11-29、32 リージョン）。**ただし Aurora PostgreSQL のスキーマ情報（テーブル・列など）はプレビュー**（東京を含む 9 リージョン） | ◎ | **試す**（データ管理の段階 2。一般提供を待つ） |
| **Glue 業務文脈** | 資産に業務の用語（用語集）・定型の項目（フォーム）・手順書へのリンク（参照リンク）を付ける | [データモデル](04-data.md) の区分・決める人・正本をフォームに、用語を用語集に、データモデルの本文を参照リンクにする（§7） | 同上 | ◎ | **試す**（データ管理の段階 2） |
| **Glue セマンティック検索** | 物理名でなく業務の言葉で資産を探す | 「品目の正式名称」で `hub` の版のテーブルが見つかるようにする | 同上 | ◎ | 試す（データ管理の段階 2） |
| **Glue リネージ** | ジョブ・テーブル・列のつながりをグラフにする。OpenLineage 形式で dbt・Airflow なども取り込める | 分析基盤の売上がどの伝票から来たかを追う（Q-32 で選ぶ DWH・クエリ基盤の道具しだい） | 記事 2 で説明あり。一般提供かは未確認（リネージのシステムテーブルがあることは公式で確認） | ○（記事 2） | 待つ（分析基盤の道具選び（Q-32）の後） |
| **Glue システムテーブル** | カタログの登録内容とリネージを、読み取り専用の Iceberg テーブルとして SQL で読める | **「フォームが付いていないテーブル」をSQL で抜き出し、スチュワードの作業リストにする** | 一般提供 | ◎ | 試す（データ管理の段階 2） |
| **AWS Context** | Glue・S3・Aurora などを束ねた「コンテキストグラフ」を作り、エージェントへ MCP で渡す。答えに出典を付け、利用者の権限の範囲だけを見せる | 社内の AI エージェントが、データモデルの定義どおりに照会・集計する | 一般提供（2026-12-01）。**us-east-1 / us-west-2 / eu-west-1 のみ** | ◎ | **待つ**（東京での提供と、データを国外に出してよいかの判断が先） |
| **Bedrock ナレッジベース** | S3 の文書を検索できるようにする。AWS Context は文書をこれ経由で取り込む | 用語集の Markdown をエージェントに読ませる | 一般提供（提供状況は公式で確かめていない） | ◎（AWS Context からの接続手順のみ） | AWS Context と一緒に判断 |
| **Entity Resolution** | ルール・機械学習・外部データ事業者で、別々に登録された同じ相手を結ぶ。店舗ごとに違う商品コードも結べるとされる | 移行時と運用中の**名寄せ候補**を出す。承認してからハブに登録する | 一般提供 | ◎（概要のみ） | 試す（データ管理の段階 3。**東京で使えるかは未確認**） |
| **Lake Formation** | 分析側のデータへの権限を、タグで付ける | 分析基盤で個人情報の列を見せる人を絞る | 一般提供 | ◎（概要のみ） | DWH・クエリ基盤（Q-32）と一緒に判断 |
| **Glue Data Quality** | データに検査の規則をかけ、結果を残す | 「全社 ID が空の行が無いか」「有効期間が重なっていないか」を定期的に検査する | 一般提供 | ◎（概要のみ） | 待つ（対象は分析側のデータ。Aurora に直接かけられるかは未確認） |
| DataZone・SageMaker | Amazon DataZone / SageMaker のカタログ。データの公開・購読・承認の仕組みを持つ | Glue の業務文脈と役割が重なる | 一般提供 | ◎（DataZone の概要のみ） | **保留**。Glue の新機能との使い分けを確かめていない |
| EventBridge スキーマ | スキーマレジストリ。イベントの形を登録する | 送るイベント（受注確定など）の形を管理する | 一般提供 | ◎（概要のみ） | 待つ（マスタの配信方式（Q-33）とイベント配信基盤（Q-34）が決まった後） |

### 6.2 GitHub

| 機能 | 何をするか | GrowthNow での使い道 | 確認 | 判断（案） |
|---|---|---|---|---|
| **リポジトリ** | ファイルとして版を残す | 定義の原本。用語集・データの約束ごと（YAML）・スキーマの定義を置く。**誰がいつ何を変えたかが残る** | △ | **採る**（データ管理の段階 1） |
| **PR と CODEOWNERS** | 変更を承認する人を、ファイルの場所ごとに決める | **定義の変更をスチュワードの承認にする**。例: 取引先の定義は営業とマスタ管理、勘定科目は経理 | △ | **採る**（データ管理の段階 1） |
| **Actions** | PR やマージをきっかけに処理を動かす | 原本を検査する（[データモデル](04-data.md) の区分の値が正しいか、決める人が空でないか）。マージ後に Glue へ書き込む | △ | 採る（データ管理の段階で、検査は 1、Glue への書き込みは 2） |
| **Issues / Projects** | 依頼と進み具合を管理する | マスタの追加・変更の申請を受け付ける（[データモデル](04-data.md) の「申請 → 承認」）。**製品の画面で受けるかと比べる必要がある** | △ | 保留 |

本リポジトリの運用（PR・レビュー・Actions での検査）が、そのまま下敷きになる。

### 6.3 Claude

| 機能 | 何をするか | GrowthNow での使い道 | 確認 | 判断（案） |
|---|---|---|---|---|
| **Claude Code + Skills** | 手順を書いたファイルを読み込ませ、その手順で道具を使わせる | 「カタログの引き方」を Skill にする。re:Invent のデモも、Claude Code が Skill を読んでから Glue の検索 API を呼んでいた | ○（記事 2） | **試す**（データ管理の段階 1 から） |
| **MCP** | 外部の道具を Claude につなぐ共通の手順 | AWS Context や GitHub をつなぐ。**AWS Context の応答が Claude Code の出力上限を超えた例がある**（記事 1。63,625 字） | ○（記事 1） | AWS Context と一緒に判断 |
| **hooks** | 決まった操作の前後に検査を差し込む | 用語集にない言葉を設計書に書いたら警告する、など | △ | 試す |
| **Claude Agent SDK** | 自前のエージェントを組む | スチュワードの手伝い役（テーブルの説明の下書き、名寄せ候補の確認、フォームの空欄探し） | △ | データ管理の段階 3 |
| **Claude（Bedrock 経由）** | AWS の中から Claude を呼ぶ | 製品に組み込む AI がデータを AWS の外に出さずに済む | △ | **東京で必要なモデルが使えるかは未確認**（[確認事項一覧](../verification-items.md) の AR-03-4） |

---
## 7. データモデルの整理をカタログに載せるとどう見えるか

データモデルの表の列は、そのままカタログのフォームと用語になる、という対応を品目（I3）の例で示す。左の 1 項目から線の先が、右のカタログの置き場所である。

<!-- diagram:a-08 -->

<svg viewBox="0 -28 1084 628" role="img" aria-label="データモデルの 1 行がカタログでどう見えるか。品目 I3 を例に、データモデルの区分・決める人・正本・使うアプリ・履歴・範囲を、Glue Data Catalog の資産 hub.item_version（名前は仮）のフォーム「MDM 台帳」の項目に写す。用語は用語集に、判定の理由と照会の規則は参照リンクにする。列・型・キー・制約・行レベルセキュリティの設定は自動で入る（プレビュー）。リネージはハブの API、hub.item_version、分析基盤の品目の順。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA08" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="360" y="0" width="723" height="562" rx="10" fill="var(--bg4)" stroke="var(--accent)" stroke-width="1.8"/>
  <path d="M286 116 L374 116" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M286 160 L374 160" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M286 204 L374 204" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M286 248 L374 248" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M286 292 L374 292" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M286 336 L374 336" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M286 384 L440 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M286 455 L374 455" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M286 506 L374 506" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M604 544 L634 544" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <path d="M814 544 L844 544" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA08)"/>
  <text x="0" y="16" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データモデル §3.3 の 1 行（I3 品目）</text>
  <g><title>AWS Glue</title><rect x="374.0" y="8.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(377.1,11.1) scale(0.24688) translate(-0,-0)"><g id="A08i0Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A08i0Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A08i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A08i0AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="402" y="24" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">hub.item_version（テーブル名は仮）</text>
  <text x="374" y="45" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">資産の種類 amazon.rds::Table（Aurora から自動検出。プレビュー）</text>
  <text x="374" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">説明: 全社品目の属性。有効期間つきの版。販売価格・部品表はここに無い（各アプリ）</text>
  <text x="374" y="88" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">フォーム「MDM 台帳」（スチュワードが入れる）</text>
  <rect x="0" y="96" width="286" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="112" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">区分</text>
  <text x="10" y="130" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ゴールデン</text>
  <rect x="374" y="100" width="316" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="384" y="121" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">区分</text>
  <text x="484" y="121" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ゴールデンマスタ</text>
  <rect x="0" y="140" width="286" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="156" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">決める（業務）</text>
  <text x="10" y="174" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">マスタ管理が採番</text>
  <rect x="374" y="144" width="316" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="384" y="165" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">スチュワード</text>
  <text x="484" y="165" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">マスタ管理</text>
  <rect x="0" y="184" width="286" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="200" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">正本</text>
  <text x="10" y="218" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ハブ</text>
  <rect x="374" y="188" width="316" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="384" y="209" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">正本</text>
  <text x="484" y="209" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ハブ（hub スキーマ）</text>
  <rect x="0" y="228" width="286" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">使うアプリ</text>
  <text x="10" y="262" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全アプリ</text>
  <rect x="374" y="232" width="316" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="384" y="253" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">使うアプリ</text>
  <text x="484" y="253" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全アプリ</text>
  <rect x="0" y="272" width="286" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="288" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">履歴</text>
  <text x="10" y="306" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">有効期間</text>
  <rect x="374" y="276" width="316" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="384" y="297" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">履歴</text>
  <text x="484" y="297" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">有効期間</text>
  <rect x="0" y="316" width="286" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="332" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">範囲</text>
  <text x="10" y="350" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">テナント</text>
  <rect x="374" y="320" width="316" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="384" y="341" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">範囲</text>
  <text x="484" y="341" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">テナント</text>
  <text x="730" y="116" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">自動で入るもの（プレビュー）</text>
  <text x="730" y="138" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">列・型・主キー・外部キー</text>
  <text x="730" y="158" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">制約・インデックス</text>
  <text x="730" y="178" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">行レベルセキュリティの設定</text>
  <text x="374" y="376" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">用語集</text>
  <rect x="0" y="364" width="286" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="380" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">用語（データモデル §7）</text>
  <text x="10" y="398" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ゴールデンマスタ・全社 ID</text>
  <rect x="440" y="368" width="140" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="510" y="388.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ゴールデンマスタ</text>
  <rect x="590" y="368" width="80" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="630" y="388.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">全社 ID</text>
  <rect x="680" y="368" width="60" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="710" y="388.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">品目</text>
  <rect x="750" y="368" width="84" height="32" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="792" y="388.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">有効期間</text>
  <text x="374" y="424" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">参照リンク（AI エージェントが読む）</text>
  <rect x="0" y="432" width="286" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="451" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">判定の理由（§3.2・§4）</text>
  <text x="10" y="469" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">本文</text>
  <rect x="0" y="486" width="286" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="502" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">照会の規則（§2.2）</text>
  <text x="10" y="520" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">基準日を付ける</text>
  <rect x="374" y="432" width="696" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="380.0" y="444.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(383.1,447.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="736" y="451" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub の docs/erp/architecture/04-data.md</text>
  <text x="736" y="468" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">§3.2 判定の理由・§4.1 属性の割り振り</text>
  <rect x="374" y="486" width="696" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="722" y="510.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">基準日を付けて版を引く見本の SQL</text>
  <text x="374" y="549" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">リネージ</text>
  <rect x="454" y="531" width="150" height="26" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="529" y="548.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ハブの API</text>
  <rect x="634" y="531" width="180" height="26" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="724" y="548.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">hub.item_version</text>
  <rect x="844" y="531" width="140" height="26" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="914" y="548.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分析基盤の品目</text>
  <rect x="997.2" y="535" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1032.6" y="548.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-32</text>
  <text x="10" y="588" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="575" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="68" y="588.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="92" y="588" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">取り込みの方式が未決</text>
  <path d="M230.0 584 L264.0 584" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA08)"/>
  <text x="270" y="588" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">データモデルの項目が入る所・データの流れ</text>
</svg>

<!-- /diagram:a-08 -->

| データモデルの項目 | カタログでの表現 | 補足 |
|---|---|---|
| 区分 | **フォーム**「MDM 台帳」の項目 | 選択肢（ゴールデン / 共通コード / 共通トランザクション / 個別）を固定する |
| 決める（業務） | フォームの項目（スチュワード） | ANT313 のデモでは「所有者」をフォームに入れていた |
| 正本・使うアプリ・履歴・範囲 | フォームの項目 | 履歴は[データモデル](04-data.md) §3.3 の値に揃える（「有効期間 / 有効期間 + 遡及訂正 / 追記のみ」など） |
| 用語 | **用語集** | ゴールデンマスタ・名寄せ・全社 ID など。データモデル §7 が元になる。業務用語は ERP 入門の用語集（例: [ERP 入門「生産管理の用語集」](../basics/33-seisan-yogo.md)）も使える |
| 判定の理由・属性の割り振り | **参照リンク**（GitHub 上のデータモデルの文書を指す） | データモデル §3.2・§4。文書を写さず、リンクで指す |
| 間違えやすいテーブル | 資産の**説明**に「使ってよい用途」を書く | ANT313 では、間違えて使いそうなデータにも説明を書いていた |
| 照会の規則（基準日を付ける） | 参照リンク（見本の SQL） | エージェントが規則どおりに SQL を組めるようにする |
| 登録漏れの点検 | **システムテーブルへの SQL** | フォームが付いていない `hub` のテーブルを一覧にする |

**テーブル名は例である。** `hub` スキーマの物理設計はまだない。

---
## 8. データ管理の段階 — いつ何を使うか

データ管理の段階ごとに、GitHub・AWS・Claude で何を足すかを示す。段階 1 は GitHub と Claude Code だけで始められ、AWS の製品は段階 2 から使う。

<!-- diagram:a-09 -->

<svg viewBox="0 -28 1084 452" role="img" aria-label="データ管理の段階。段階 1（事前整理中）は GitHub に用語集と約束ごとの YAML を置き、Actions で検査し、Claude Code の Skill で読む。AWS は使わない。段階 2（検証環境）は Actions から Glue へ書き込み、自動検出と業務文脈、システムテーブルでの点検を使い、Skill で Glue の検索 API を呼ぶ。段階 3（本番・製品機能）は条件つきで、申請の受付、名寄せ、AWS Context、補助のエージェント、顧客向けの用語・指標を足す。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA09" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA09" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M124 0 H433 L442 22 L433 44 H124 L133 22 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M444 0 H753 L762 22 L753 44 H444 L453 22 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M764 0 H1073 L1082 22 L1073 44 H764 L773 22 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="56" width="1084" height="100" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="56" width="116" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="160" width="1084" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="160" width="116" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="264" width="1084" height="100" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="264" width="116" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <text x="285" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データ管理の段階 1</text>
  <text x="285" y="36" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">事前整理中（〜1 月）</text>
  <text x="605" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データ管理の段階 2</text>
  <text x="605" y="36" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検証環境（AWS の環境ができてから。D-12）</text>
  <text x="925" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データ管理の段階 3</text>
  <text x="925" y="36" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">本番・製品機能</text>
  <text x="10" y="27" text-anchor="start" font-size="14" font-weight="700" fill="var(--muted)">足す物</text>
  <text x="9" y="111" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <g><title>GitHub</title><rect x="76.0" y="95.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(79.1,98.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="129" y="63" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="283" y="87.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">用語集・約束ごとの YAML</text>
  <rect x="129" y="109" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="135.0" y="118.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(138.1,121.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="297" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PR + CODEOWNERS で承認</text>
  <text x="297" y="142" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Actions で検査</text>
  <rect x="449" y="63" width="308" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="455.0" y="64.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(458.1,67.6) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>AWS Glue</title><rect x="455.0" y="89.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(458.1,92.6) scale(0.24688) translate(-0,-0)"><g id="A09i0Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A09i0Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A09i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A09i0AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="617" y="92.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Actions から Glue へ書き込み</text>
  <rect x="769" y="63" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="923" y="87.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">申請の受付を Issues か画面か</text>
  <text x="9" y="215" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AWS</text>
  <g><title>AWS</title><rect x="76.0" y="199.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(79.1,202.1) scale(0.395) translate(-0,-0)"><g id="A09i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A09i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A09i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="449" y="167" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS Glue</title><rect x="455.0" y="176.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(458.1,179.1) scale(0.24688) translate(-0,-0)"><g id="A09i2Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A09i2Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A09i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A09i2AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="617" y="191.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Glue 自動検出・業務文脈</text>
  <rect x="449" y="213" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="603" y="237.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">システムテーブルで点検</text>
  <rect x="769" y="167" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="923" y="191.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Entity Resolution で名寄せ</text>
  <g><title>AWS Entity Resolution</title><rect x="775.0" y="176.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(778.08,179.08) scale(0.2475) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M49 42c-1.654 0-3-1.346-3-3s1.346-3 3-3 3 1.346 3 3-1.346 3-3 3m-13.125 2.923 5.419-11.46 3.28 3.261A4.9 4.9 0 0 0 44 39c0 .676.138 1.319.382 1.908l-7.489 4.993a5 5 0 0 0-1.018-.978M33 52c-1.654 0-3-1.346-3-3s1.346-3 3-3 3 1.346 3 3-1.346 3-3 3M12 30c0-1.654 1.346-3 3-3s3 1.346 3 3-1.346 3-3 3-3-1.346-3-3m19.517-6.26 8.272 8.226-5.744 12.148A5 5 0 0 0 33 44c-.825 0-1.593.22-2.28.576l-11.61-11.74c.559-.807.89-1.783.89-2.836a5 5 0 0 0-.153-1.17zM27.576 17a5 5 0 0 0 .323-1h16.202c.005.022.014.042.018.063l-12.155 5.301zM23 18c-1.654 0-3-1.346-3-3s1.346-3 3-3 3 1.346 3 3-1.346 3-3 3m26-6c1.654 0 3 1.346 3 3s-1.346 3-3 3-3-1.346-3-3 1.346-3 3-3m-8.304 18.048-7.207-7.167 11.445-4.992c.284.399.631.745 1.017 1.045zM49 34c-1.206 0-2.299.447-3.163 1.16l-3.636-3.616 5.543-11.724c.404.106.82.18 1.256.18 2.757 0 5-2.243 5-5s-2.243-5-5-5a5.01 5.01 0 0 0-4.899 4H27.899A5.01 5.01 0 0 0 23 10c-2.757 0-5 2.243-5 5s2.243 5 5 5c1.314 0 2.503-.52 3.396-1.352l3.596 3.576-11 4.797C18.079 25.802 16.637 25 15 25c-2.757 0-5 2.243-5 5s2.243 5 5 5c.981 0 1.89-.294 2.663-.784L29.158 45.84C28.446 46.704 28 47.796 28 49c0 2.757 2.243 5 5 5s5-2.243 5-5c0-.454-.08-.886-.194-1.304l7.697-5.132A4.98 4.98 0 0 0 49 44c2.757 0 5-2.243 5-5s-2.243-5-5-5" fill="#fff"/></g></g>
  <rect x="769" y="213" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS</title><rect x="775.0" y="222.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(778.1,225.1) scale(0.395) translate(-0,-0)"><g id="A09i3Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A09i3Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A09i3Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="937" y="237.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS Context（東京提供後）</text>
  <text x="9" y="319" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Claude</text>
  <g><title>Claude</title><rect x="76.0" y="303.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(79.1,306.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="129" y="271" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="135.0" y="280.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(138.1,283.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="297" y="295.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code の Skill で YAML を読む</text>
  <rect x="449" y="271" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS Glue</title><rect x="455.0" y="280.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(458.1,283.1) scale(0.24688) translate(-0,-0)"><g id="A09i4Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A09i4Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A09i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A09i4AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="617" y="295.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Skill で Glue の検索 API</text>
  <rect x="769" y="271" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="923" y="295.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">スチュワード補助のエージェント</text>
  <rect x="769" y="317" width="308" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="923" y="341.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客向けの用語・指標（Q-06）</text>
  <text x="284" y="215" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使わない</text>
  <text x="0" y="388" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">段階 1 は GitHub と Claude Code だけで始められる。AWS の製品は段階 2 から</text>
  <text x="10" y="414" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="402" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="82" y="414" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">条件つき（東京での提供・費用の試算・Q-06 などが先）。段階の時期はすべて案で、合意していない</text>
</svg>

<!-- /diagram:a-09 -->

| データ管理の段階 | 時期（案） | やること | 前提 |
|---|---|---|---|
| **1** | 事前整理中（〜1 月）。1 月は任意の試行（事前整理の計画 3-3） | [データモデル](04-data.md) の表を YAML にして GitHub に置く。PR と CODEOWNERS で承認し、Actions で検査する。Claude Code の Skill から読む | **N7**（定義の原本を GitHub に置くか。12/26）。クラウド（D-12: 本番は AWS）の環境は要らない |
| **2** | 検証環境 | Glue の自動検出を有効にし、Actions からフォーム・用語・参照リンクを書き込む。システムテーブルで登録漏れを点検する | AWS の検証環境（D-12 で本番は AWS と決定）、Glue の業務文脈・検索が東京で使えること（未確認）、**Aurora のスキーマ情報の一般提供**（いまはプレビュー） |
| **3** | 本番・製品機能 | Entity Resolution で名寄せ候補を出す。AWS Context でエージェントに渡す。顧客向けの用語集・指標定義を製品に載せる | 東京での提供、費用の試算、Q-06（「BI ツール不要」の水準と指標定義の持ち主） |

**データ管理の段階 1 は AWS の環境（D-12: 本番は AWS）を待たずに始められる**（定義の原本を GitHub にすると決めれば。N7）。原本が GitHub にあれば、後でどのカタログを選んでも書き込み先を変えるだけで済む。

### 8.1 定義の原本をどこに置くか（N7）

**判断の行は案である。** N7（定義の原本を GitHub に置くか）で決める。

| 観点 | **A GitHub を原本にする** | B Glue Data Catalog を原本にする | C 製品の DB を原本にする |
|---|---|---|---|
| 承認の履歴 | **PR とレビューで残る**。差分が読める | 変更の記録は残るが、承認の流れは別に作る必要がある（未確認） | 自前で作る |
| AWS の環境（D-12）への依存 | **無い**。データ管理の段階 1 から始められる | 本番は AWS と決まった（D-12）が、AWS の環境ができるまで始められない | 製品の設計が固まるまで始められない |
| AI から読めるか | Claude Code がファイルを直接読める。Glue へは参照リンクで渡せる | 検索 API・AWS Context から読める | 読む仕組みを自前で作る |
| 業務の人が直せるか | **Markdown・YAML を直す必要がある**。人を選ぶ | コンソールの画面で直せる | 画面を作れば直せる |
| テナントごとの拡張 | 向かない（製品共通の定義用） | 向かないと想定（§9.2） | **向く**（`ext` と並べられる） |
| 判断 | **推奨（製品共通の定義）** | 採らない。原本にすると AWS の環境ができるまで待つことになり、承認の流れも作り直しになる。**写し（台帳）として使う** | 採らない（製品共通の定義には）。**顧客ごとの用語・指標の原本としては有力**（N8: 顧客向けの用語集・指標定義を製品の機能にするか） |

**A の弱点は「業務の人が直しにくい」ことだ。** スチュワードが Markdown を直せない場合は、画面で受けて PR を作る仕組みが要る（§6.2 の Issues の行と同じ論点）。

---
## 9. 注意点

### 9.1 リージョンとデータの置き場所

| 製品 | 提供リージョン | 確認 |
|---|---|---|
| Glue 業務文脈など | 商用 32 リージョン（業務文脈・自動検出・セマンティック検索） | 発表で確認。**東京が含まれるかは一覧を見ていない** |
| Glue の Aurora 情報 | Aurora PostgreSQL のスキーマ情報（テーブル・列など）は**プレビュー**。米国東部 2・米国西部（オレゴン）・アジア太平洋 4（**東京を含む**）・欧州 2 の 9 リージョン | 公式ドキュメント（Asset types for AWS services）で確認。一般提供の時期は未確認 |
| Glue の外部連携 | Snowflake・Databricks との連携は、Glue Data Catalog のある全リージョン | 発表で確認 |
| AWS Context | **us-east-1 / us-west-2 / eu-west-1** | 発表で確認。**東京なし** |
| Entity Resolution | 未確認 | — |

**AWS Context を使うと、カタログの中身（テーブルの説明や用語の定義）と、照会の結果が東京の外で扱われる可能性がある。** 顧客のデータを国内に置く約束をするか（契約・SLA）が決まっていないので、判断できない。

### 9.2 マルチテナントとの相性

| 観点 | 開発・運用する側（自社） | 顧客（テナント） |
|---|---|---|
| 何を説明したいか | 製品のスキーマ（全テナント共通） | 自社の業務用語・指標・拡張項目 |
| Glue のカタログで足りるか | **足りると想定** | **足りないと想定**。既定のカタログはアカウント × リージョンに 1 つで、テナントは 1 つの DB を共有している。テナントごとに権限を分けられるかは未確認 |
| 置き場所の案 | Glue Data Catalog | 製品の中（`ext` スキーマの拡張定義と並べる。Q-01: 顧客改修の線引き / Q-06: 指標定義の持ち主） |

AWS Context は「利用者が見てよい情報だけを答える」としているが、**行レベルセキュリティで分けたテナントの境界をそのまま守るかは確認していない。**

### 9.3 費用

| 製品 | 料金の仕組み（公表値） | 試算 |
|---|---|---|
| Glue の業務文脈 | 検索・読み取り・書き込みの回数と、作ったメタデータの保存量 | していない |
| AWS Context | **1 agent-unit あたり 0.04 USD**。AWS のデータから作るグラフの作成・保存は無料。最初の 30 日は 3,750 agent-unit が無料 | していない |

**@8,000 円/月に乗るかは、使い方（社内だけか、製品機能として顧客に開くか）で大きく変わる。** 製品機能にするなら、顧客の質問の数だけ agent-unit がかかる。

### 9.4 記事の検証の規模

AWS Context の記事（記事 1）は、**顧客 40 件・注文 551 件のデータで 3 問**を試し、3 問とも正解と一致した、という結果だ。GrowthNow の規模で同じ精度が出るかは分からない。

---
## 10. 用語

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
| ハブ＆スポーク | 中心（ハブ）を 1 つ置き、各アプリ（スポーク）はハブとだけつなぐ形。n 個のアプリを直接つなぐと最大 n(n−1)/2 本、ハブを通すと n 本 |
| **RLS** | Row Level Security（行レベルセキュリティ）。PostgreSQL の機能で、表ごとに「この利用者が読める・書ける行」の条件（ポリシー）を DB に置く。SQL に条件（WHERE）を書き忘れても、条件に合わない行は返さず、書き込ませない（下の補い） |
| Outbox | 業務の更新と送るイベントを同じトランザクションで保存し、あとで送り出す方法（[システム構成](02-system.md) §2） |
| 補償の処理（Saga） | 複数のサービスをまたぐ更新で、途中で失敗したときに、済んだ分を打ち消す処理を順に行う方法 |
| API の入口 | 外からの呼び出しを最初に受け、認証・認可・流量の制御・記録をしてから後ろのサービスへ渡すもの |
| モジュール | 1 つのサービスの中で、コードとデータの持ち主を分けた単位 |

RLS の補い:

- 本製品では全テーブルに `tenant_id` を持たせ、ほかのテナント（顧客企業）の行を見せない使い方を想定している（方式はマルチテナントの分離水準の論点。Q-03）
- 表の所有者は既定で RLS を素通りするので、`FORCE ROW LEVEL SECURITY` を付ける（[インフラ構成](03-infrastructure.md) §8.2・§10）

---
## 11. 出典

取得日はすべて 2026-12-15。記事は curl で原文を取得した（記事 1: 10,475 字、記事 2: 11,827 字）。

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

- [データモデル](04-data.md) — 何をゴールデンマスタにし、どの取引を共通にするか
- [インフラ構成](03-infrastructure.md) — AWS の構成とスキーマの割り当て
- [AI 駆動開発の将来像](06-ai-driven-future.md) — 同じ知識を Claude Code の入力として使う
- [アーキテクチャ全体像](00-overview.md)
- [未決事項台帳](../open-questions.md)
- [事前整理の計画](../pre-project-plan.md) — §1〜§3 は柱 2 の 2-1
- [システム構成](02-system.md) — 連携の規則・DB の方針
