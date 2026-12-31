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
  <g transform="translate(157.0,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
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
  <text x="16" y="96" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <text x="16" y="116" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務アプリ</text>
  <text x="16" y="134" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（取引の正本）</text>
  <text x="16" y="176" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">取引が起きる場所</text>
  <text x="150" y="96" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">それぞれ自分のデータを持つ（正本はアプリ。D-14）。アプリどうしは直接つながない</text>
  <rect x="150.0" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="198.429" y="147" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="198.429" y="164" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Python</text>
  <rect x="254.9" y="114.0" width="96.9" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="303.286" y="138.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="303.286" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Java</text>
  <text x="303.286" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（仮置き）</text>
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
  <text x="778" y="372" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取込</text>
  <text x="778" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ファイル・SFTP</text>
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
  <text x="75" y="292" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API の技術</text>
  <text x="75" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">HTTPS + JSON（REST）</text>
  <text x="75" y="326" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">契約は OpenAPI</text>
  <text x="75" y="343" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者の JWT</text>
  <text x="75" y="360" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Cognito）</text>
  <text x="75" y="377" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">候補は図 A-21</text>
  <rect x="954.9" y="250.0" width="121.1" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="1015.43" y="274.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="1015.43" y="291.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確定イベントを</text>
  <text x="1015.43" y="308.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳にして渡す</text>
  <text x="1008.43" y="108" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳（イベント）</text>
  <text x="628" y="414" text-anchor="middle" font-size="14" font-weight="700" fill="var(--accent)">ハブサービス（マスタ管理ハブ）— デプロイは 1 つ・Python + ASGI on ECS Fargate（仮置き）</text>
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
  <text x="628" y="480" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora PostgreSQL（1 クラスタ）</text>
  <text x="628" y="497" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub・sales・production・hcm・accounting のスキーマ（店舗・購買は未割当。インフラ構成 §4.1）</text>
  <text x="628" y="514" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブの中（在庫・引当・与信）は 1 トランザクションにできる。受注（sales）と引当は別のトランザクション</text>
  <g><title>Amazon Aurora</title><rect x="194.0" y="478.0" width="26.0" height="26.0" rx="5.2" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(197.6,481.6) scale(0.29219) translate(-0,-0)"><g id="A16i0Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A16i0Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A16i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A16i0Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="180" y="550" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">動かすもの: ハブサービス 1 つ + 各アプリ（イベントは PostgreSQL のジョブ表で始められる）</text>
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
  <text x="75" y="292" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API の技術</text>
  <text x="75" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">HTTPS + JSON（REST）</text>
  <text x="75" y="326" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">契約は OpenAPI</text>
  <text x="75" y="343" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者の JWT</text>
  <text x="75" y="360" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Cognito）</text>
  <text x="75" y="377" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">候補は図 A-21</text>
  <rect x="954.9" y="250.0" width="121.1" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1015.43" y="283" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="1015.43" y="300" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">通り道から受ける</text>
  <text x="1008.43" y="108" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳（イベント）</text>
  <rect x="184.0" y="132.0" width="758.9" height="76.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><rect x="180.0" y="165.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><rect x="941.9" y="165.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="563.429" y="149" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API の入口</text>
  <text x="563.429" y="166" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証・認可・流量の制御・操作の記録・API の版</text>
  <text x="563.429" y="183" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口の候補: 自前の API ゲートウェイ（ECS）／ Amazon API Gateway（HTTP API）／ ALB だけ</text>
  <text x="563.429" y="200" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">後ろのサービスへは ECS Service Connect か内部 ALB（候補）</text>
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
  <text x="628" y="480" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text>
  <text x="628" y="497" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービスごとにスキーマ（または DB）を分ける。分けるかは未決</text>
  <text x="628" y="514" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービスをまたいで 1 つのトランザクションにはできない</text>
  <g><title>Amazon Aurora</title><rect x="194.0" y="478.0" width="26.0" height="26.0" rx="5.2" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(197.6,481.6) scale(0.29219) translate(-0,-0)"><g id="A17i0Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A17i0Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A17i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A17i0Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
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

<svg viewBox="0 -28 1084 642" role="img" aria-label="同期 API の技術の候補を、呼ぶ側・呼び方・認証・入口・業務アプリ・アプリからハブ・データベースの 7 段に並べた図。太い枠が推しか仮置きの経路で、画面、HTTPS と JSON（REST。推し）、利用者の JWT（推し）、自前の API ゲートウェイ（仮置き）、Python と ASGI（仮置き。生産管理は Java の仮置き）、案 A のハブを直接呼ぶ形（推し）、Aurora PostgreSQL（推し）。破線の枠は候補。どの技術でも決める API の約束は 6 点。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA21" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M0 0 H144 L153 18 L144 36 H0 L9 18 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M155 0 H299 L308 18 L299 36 H155 L164 18 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M310 0 H454 L463 18 L454 36 H310 L319 18 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M465 0 H609 L618 18 L609 36 H465 L474 18 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M620 0 H764 L773 18 L764 36 H620 L629 18 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M775 0 H919 L928 18 L919 36 H775 L784 18 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M930 0 H1074 L1083 18 L1074 36 H930 L939 18 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="440" width="1084" height="76" rx="4" fill="var(--bg4)" stroke="none"/>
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
  <rect x="3" y="48" width="143" height="138" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="74.5" y="87.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">画面（利用者）</text>
  <text x="74.5" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し</text>
  <text x="74.5" y="121.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TypeScript</text>
  <text x="74.5" y="138.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（枠組みは未決）</text>
  <text x="74.5" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ブラウザから</text>
  <rect x="158" y="48" width="143" height="138" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="229.5" y="79" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HTTPS + JSON</text>
  <text x="229.5" y="96" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し（REST）</text>
  <text x="229.5" y="113" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">契約は OpenAPI</text>
  <text x="229.5" y="130" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（GitHub に置く）</text>
  <text x="229.5" y="147" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">システム構成の</text>
  <text x="229.5" y="164" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">言語に依存しない契約</text>
  <rect x="313" y="48" width="143" height="138" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="384.5" y="70.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">利用者の JWT</text>
  <text x="384.5" y="87.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し</text>
  <text x="384.5" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Cognito が発行</text>
  <text x="384.5" y="121.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口で検証し</text>
  <text x="384.5" y="138.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">テナントを確定</text>
  <text x="384.5" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（システム構成の</text>
  <text x="384.5" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 A）</text>
  <rect x="468" y="48" width="143" height="138" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="539.5" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">自前の API</text>
  <text x="539.5" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ゲートウェイ</text>
  <text x="539.5" y="105" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仮置き</text>
  <text x="539.5" y="122" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS Fargate・Python</text>
  <text x="539.5" y="139" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（インフラ構成）</text>
  <text x="539.5" y="156" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CloudFront → ALB</text>
  <text x="539.5" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">の後ろ</text>
  <rect x="623" y="48" width="143" height="138" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="694.5" y="87.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Python + ASGI</text>
  <text x="694.5" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仮置き</text>
  <text x="694.5" y="121.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（インフラ構成 §4）</text>
  <text x="694.5" y="138.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">販売・新規</text>
  <text x="694.5" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（FastAPI など）</text>
  <rect x="778" y="48" width="143" height="138" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="849.5" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">案 A: ハブを</text>
  <text x="849.5" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">直接呼ぶ</text>
  <text x="849.5" y="105" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し</text>
  <text x="849.5" y="122" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口を通らない</text>
  <text x="849.5" y="139" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（図 A-16）</text>
  <text x="849.5" y="156" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブの中は</text>
  <text x="849.5" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">モジュール呼び出し</text>
  <rect x="933" y="48" width="143" height="138" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1004.5" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora</text>
  <text x="1004.5" y="88" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PostgreSQL</text>
  <text x="1004.5" y="105" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推し</text>
  <text x="1004.5" y="122" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブの中は 1</text>
  <text x="1004.5" y="139" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">トランザクション</text>
  <text x="1004.5" y="156" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS でテナントを</text>
  <text x="1004.5" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">分ける</text>
  <rect x="3" y="198" width="143" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="74.5" y="241" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部</text>
  <text x="74.5" y="258" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客のアドオン・他社</text>
  <text x="74.5" y="275" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外部向けの入口は</text>
  <text x="74.5" y="292" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">分ける（§1.4）</text>
  <rect x="158" y="198" width="143" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="229.5" y="232.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">gRPC</text>
  <text x="229.5" y="249.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">内部だけの候補</text>
  <text x="229.5" y="266.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">型は厳密</text>
  <text x="229.5" y="283.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ブラウザからは</text>
  <text x="229.5" y="300.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使いにくい</text>
  <rect x="313" y="198" width="143" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="384.5" y="241" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">OAuth 2.0</text>
  <text x="384.5" y="258" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス間の候補</text>
  <text x="384.5" y="275" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">client credentials</text>
  <text x="384.5" y="292" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Cognito で発行</text>
  <rect x="468" y="198" width="143" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="539.5" y="215" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon</text>
  <text x="539.5" y="233" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API Gateway</text>
  <text x="539.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">HTTP API</text>
  <text x="539.5" y="267" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">インフラ構成 §9 で</text>
  <text x="539.5" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">一度不採用。見直す</text>
  <text x="539.5" y="301" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">条件: 従量課金・</text>
  <text x="539.5" y="318" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">公開 API</text>
  <rect x="623" y="198" width="143" height="128" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="694.5" y="241" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Java</text>
  <text x="694.5" y="258" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">生産管理の仮置き</text>
  <text x="694.5" y="275" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Q-38）</text>
  <text x="694.5" y="292" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Spring Boot など</text>
  <rect x="691.2" y="186" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="726.6" y="199.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-38</text>
  <rect x="778" y="198" width="143" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="849.5" y="223.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">案 B: 入口を</text>
  <text x="849.5" y="241.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">通して呼ぶ</text>
  <text x="849.5" y="258.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通サービスの前の</text>
  <text x="849.5" y="275.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口（図 A-17）</text>
  <text x="849.5" y="292.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">監査を 1 か所に</text>
  <text x="849.5" y="309.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入れられる</text>
  <rect x="933" y="198" width="143" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1004.5" y="241" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">RDS Proxy</text>
  <text x="1004.5" y="258" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">接続をまとめる（候補）</text>
  <text x="1004.5" y="275" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS との相性は未確認</text>
  <text x="1004.5" y="292" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（インフラ構成）</text>
  <rect x="3" y="338" width="143" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="74.5" y="371.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">定時の処理</text>
  <text x="74.5" y="388.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者のいない呼び出し</text>
  <text x="74.5" y="405.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス間の認証が要る</text>
  <rect x="158" y="338" width="143" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="229.5" y="363" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GraphQL</text>
  <text x="229.5" y="380" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面の集約の候補</text>
  <text x="229.5" y="397" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">権限・キャッシュが</text>
  <text x="229.5" y="414" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">複雑になる</text>
  <rect x="313" y="338" width="143" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="384.5" y="354.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">IAM 署名</text>
  <text x="384.5" y="371.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス間の候補</text>
  <text x="384.5" y="388.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SigV4</text>
  <text x="384.5" y="405.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">API Gateway を</text>
  <text x="384.5" y="422.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使う場合の候補</text>
  <rect x="468" y="338" width="143" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="539.5" y="354.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ALB だけ</text>
  <text x="539.5" y="371.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証（OIDC）は</text>
  <text x="539.5" y="388.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ALB で</text>
  <text x="539.5" y="405.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">監査・課金計測は</text>
  <text x="539.5" y="422.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">各サービスで</text>
  <rect x="778" y="338" width="143" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="849.5" y="371.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ネットワークの経路</text>
  <text x="849.5" y="388.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS Service Connect</text>
  <text x="849.5" y="405.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">か内部 ALB（候補）</text>
  <text x="10" y="460" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">どの技術を採っても決めておく API の約束 6 点（中身は下の表）</text>
  <rect x="10" y="472" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="95.3333" y="493.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">版</text>
  <rect x="188.667" y="472" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="274" y="493.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">冪等キー</text>
  <rect x="367.333" y="472" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="452.667" y="493.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">時間切れと再試行</text>
  <rect x="546" y="472" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="631.333" y="493.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">基準日</text>
  <rect x="724.667" y="472" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="810" y="493.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">相関 ID</text>
  <rect x="903.333" y="472" width="170.667" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="988.667" y="493.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">エラーの形</text>
  <text x="0" y="534" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">AWS の各機能の仕様と費用は公式で確かめていない（未確認）。アプリ → ハブは、画面からの呼び出しを受けた業務アプリが共通を呼ぶ段</text>
  <text x="1078" y="554" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="563" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="263.56" y="578.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L1 利用者接点</text>
  <rect x="316" y="563" width="64" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="348" y="578.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">入口バー</text>
  <rect x="384" y="563" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="578.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="563" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="545.32" y="578.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L3 業務アプリ</text>
  <rect x="597.76" y="563" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="654.12" y="578.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="714.48" y="563" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="578.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="563" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="578.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="563" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="578.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="563" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="578.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="10" y="606" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="594" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="606" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">推し・仮置き（太い枠の上の段は、案 A で始める場合の経路）</text>
  <rect x="444.88" y="594" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="476.88" y="606" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">候補（どれを採るかは未決）</text>
  <rect x="650.88" y="593" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="668.88" y="606.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="692.88" y="606" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <path d="M734.88 602 L768.88 602" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA21)"/>
  <text x="774.88" y="606" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">推し・仮置きの経路</text>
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
  <path d="M218 145 L254 145" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M218 83 L240 83 L240 145" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M218 207 L240 207 L240 145" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M382 143 L446 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M536 26 L536 12 L114 12 L114 26" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA07)"/>
  <path d="M812 74 L842 74" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M812 161 L842 161" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
  <path d="M812 258 L842 258" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA07)"/>
  <path d="M332 168 L332 352.598" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA07)"/>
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
  <rect x="254" y="118" width="128" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="318" y="139" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub Actions</text>
  <text x="318" y="156" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検査して反映する</text>
  <g><title>AWS Glue</title><rect x="454.0" y="32.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(457.1,35.1) scale(0.24688) translate(-0,-0)"><g id="A07i0Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A07i0Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A07i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A07i0AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="482" y="48" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AWS Glue Data Catalog — 意味の台帳</text>
  <text x="456" y="68" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">業務文脈・検索は一般提供（32 リージョン。東京は未確認）</text>
  <rect x="454" y="78" width="171" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="539.5" y="97.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">資産（自動検出）</text>
  <text x="539.5" y="114.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Aurora の列・制約は</text>
  <text x="539.5" y="131.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー</text>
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
  <text x="414" y="136" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">書き込む</text>
  <text x="340" y="8" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">参照リンクは GitHub の文書を指す</text>
  <text x="842" y="36" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">使う側</text>
  <rect x="842" y="46" width="240" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="962" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人（スチュワード・分析者）</text>
  <text x="962" y="87" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">コンソール・Athena の SQL</text>
  <rect x="842" y="116" width="240" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="962" y="140" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code + Skill</text>
  <text x="962" y="157" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SearchAssets → GetAsset → 照会</text>
  <text x="962" y="174" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">re:Invent のデモの形</text>
  <text x="962" y="191" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（東京は未確認）</text>
  <rect x="842" y="228" width="240" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="962" y="254" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS Context（MCP）</text>
  <text x="962" y="271" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">コンテキストグラフ・出典つきの答え</text>
  <rect x="994" y="216" width="84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1036" y="229.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">東京は未提供</text>
  <text x="10" y="340" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ — 値の正本（AWS・東京を想定）</text>
  <rect x="8" y="352" width="216" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="116" y="375" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Entity Resolution</text>
  <text x="116" y="392" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">名寄せの候補を出す</text>
  <text x="116" y="409" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認してからハブへ</text>
  <text x="116" y="426" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（東京は未確認）</text>
  <path d="M254.0,359.0 A131.0,7.0 0 0 1 516.0,359.0 V433.0 A131.0,7.0 0 0 1 254.0,433.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M254.0,359.0 A131.0,7.0 0 0 0 516.0,359.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="385" y="381.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text>
  <text x="385" y="398.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub / sales / production</text>
  <text x="385" y="415.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">/ hcm / ext</text>
  <text x="385" y="432.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データモデルの仕分けどおり</text>
  <g><title>Amazon Aurora</title><rect x="262.0" y="388.0" width="24.0" height="24.0" rx="4.8" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(265.4,391.4) scale(0.27031) translate(-0,-0)"><g id="A07i1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A07i1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A07i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A07i1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <path d="M546.0,358.0 V440.0 H806.0 V358.0 H655.2 L639.6,352.0 H549.0 L546.0,358.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="676" y="378" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3・Iceberg・Redshift</text>
  <text x="676" y="395" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">分析基盤（Q-32）</text>
  <text x="676" y="412" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Lake Formation で権限</text>
  <text x="676" y="429" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Data Quality で検査</text>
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
  <text x="722" y="451" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub の docs/erp/architecture/04-data.md</text>
  <text x="722" y="468" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">§3.2 判定の理由・§4.1 属性の割り振り</text>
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
  <rect x="134" y="63" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="283" y="87.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">用語集・約束ごとの YAML</text>
  <rect x="134" y="109" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="283" y="125" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PR + CODEOWNERS で承認</text>
  <text x="283" y="142" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Actions で検査</text>
  <rect x="454" y="63" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="603" y="87.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Actions から Glue へ書き込み</text>
  <rect x="774" y="63" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="923" y="87.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">申請の受付を Issues か画面か</text>
  <text x="9" y="215" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AWS</text>
  <g><title>AWS</title><rect x="76.0" y="199.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(79.1,202.1) scale(0.395) translate(-0,-0)"><g id="A09i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A09i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A09i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="454" y="167" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="603" y="191.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Glue 自動検出・業務文脈</text>
  <rect x="454" y="213" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="603" y="237.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">システムテーブルで点検</text>
  <rect x="774" y="167" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="923" y="191.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Entity Resolution で名寄せ</text>
  <rect x="774" y="213" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="923" y="237.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS Context（東京提供後）</text>
  <text x="9" y="319" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Claude</text>
  <g><title>Claude</title><rect x="76.0" y="303.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(79.1,306.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="134" y="271" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="283" y="295.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code の Skill で YAML を読む</text>
  <rect x="454" y="271" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="603" y="295.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Skill で Glue の検索 API</text>
  <rect x="774" y="271" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="923" y="295.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">スチュワード補助のエージェント</text>
  <rect x="774" y="317" width="298" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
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
