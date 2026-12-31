# 04 — データモデル（マスタと取引 — ゴールデンマスタと共通トランザクション）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2026-12-17 |
| ドキュメント種別 | アーキテクチャ（v0.1 叩き台） |
| 文書 ID | **AR-04** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | C-4・D-2・E-1・G-1・G-4 |
| 対象 | **何を持つか**。汎化したデータモデルの枠組みと、MDM でゴールデンマスタとして扱うエンティティ／個別アプリだけで持つエンティティの仕分け（マスタ）。複数のアプリにまたがる取引の洗い出し・仕分け・取引テーブルの汎化（取引）。**どこに置き・どう流すか**（2 つの HUB・スキーマ・読み書きの経路）は [データの置き場所と管理](05-data-future.md) |
| 決めたいこと | **Q-40「MDM にどこまで上げるか」（期限 12/19）**の判断材料。成果物 C-4（概念データモデル）の手前の整理 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [アーキテクチャ全体像](00-overview.md) / [システム構成](02-system.md) / [データの置き場所と管理](05-data-future.md) / [インフラ構成](03-infrastructure.md) / [未決事項台帳](../open-questions.md) / [ERP 入門「マスタと履歴」](../basics/03-master-rireki.md) |

> **To-Be の案。** [システム構成](02-system.md)と同じく「**マスタはデータ HUB 方式**」（Q-02: 「全データ保有」の持ち方、未決）を前提とする。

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
  <rect x="518" y="138" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="157" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データモデル</text>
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

**渡す物**: 要件定義書へ「C-4 概念データモデル」「D-2 マルチテナント要件」、概要設計書へ「G-1 論理データモデル」「G-4 テナント分離方式」。**この文書で受け持つ成果物**: 「E-1 アーキテクチャ方針」。

<!-- /diagram:o-01 -->
## 0. 先に結論

**マスタ（§1〜§4）**

1. **63 のエンティティを、5 段 × 4 列の枠に並べた**（§2）。横は自社組織・取引先・品目に「横断」を足した 4 列。縦はリファレンス・リソース・関係・ビジネスルール・トランザクションの 5 段
2. **仕分けは 4 区分にした**（§3）。ゴールデンマスタ **23**、共通コード **14**、共通トランザクション **4**、個別アプリ **21**（ほか MDM の外 1）
3. **ゴールデンマスタはリソースと関係の段に集まり、ビジネスルールの段はほとんど個別アプリに残る。** 価格・部品表・給与規程のように 1 つのアプリの業務処理と一体のものは、MDM に上げると各アプリが身動きできなくなるためだ
4. **判定の基準は「2 つ以上のアプリが、業務の処理中に同じ値を使うか」**
   - 照会・表示や分析だけで使うものは数えない
   - 分析は分析基盤（DWH を何にするか〈Q-32〉）で全社 ID を使って結べばよい。そのために MDM へ上げると上げすぎになる
5. **1 つのエンティティを縦に割る**（§4）。品目なら、全社 ID と共通属性はハブ、販売属性は販売管理、部品表は生産管理に置き、全社 ID で結ぶ
6. アーキテクチャに当てはめると、**システム構成・インフラ構成と食い違う点が 5 つ**見つかった（[データの置き場所と管理](05-data-future.md) §2.4）。とくに、全テナントで共通の税率・通貨を置く場所がまだない

**取引（§5）**

7. **取引を 23 件洗い出した**（§5.4）
   - **7W2H は取引の一覧表の列ではなく、取引テーブルの項目（カラム）を整理する枠に使う**（§5.2・§5.6。オーナー方針）
   - How much はお金、How はそれ以外の「どのくらい」（数量・時間）
8. **仕分けの結果は、共通 6・共通の候補 3・個別 14**（個別のうち 1 件は他のアプリに出ない）
   - 共通の 6 件は、§3.4 の共通トランザクション 4 件（在庫の移動・引当・ロット・伝票の連結）に、在庫の照会（読む側）と採番（[システム構成](02-system.md) の同期 API）を足したもの
   - 共通の候補は与信・承認・操作の記録。与信と承認は §3 では個別（与信限度 P12・承認経路 O15）だが、複数のアプリが処理の途中で使うため候補にした（§5.5）
9. **リアルタイムかどうかは、許容する遅れの時間で線を引く**（オーナー方針）
   - 「即時（操作の応答の中・目安 1 秒）／分／時間／日次以降」の 4 段に分け、**即時の 7 件だけを同期 API** にする（§5.3）
   - 線の位置は案（リアルタイムの線をどこに引くか〈N20〉）
10. **取引テーブルは「上ほど汎化、下ほど個別」の 3 段で揃える**（§5.6・取引テーブルの汎化〈図 A-22〉）。汎化は列の名前と意味を揃える論理の汎化で、物理の表は各アプリに置く案を推す

---

## 1. 整理の枠組み

### 1.1 縦軸 — データの「層」

| 層 | 何か | 例 | 変わり方 |
|---|---|---|---|
| **リファレンス** | 区分・コードの一覧。他のデータが「どれに当たるか」を指すための値 | 通貨、税区分、品目区分、役職 | ほとんど変わらない。法令や組織の決めごとで変わる |
| **リソース** | 業務の主語・目的語になる実体。1 件ずつ名前と識別子を持つ | 従業員、取引先、品目、倉庫 | 追加・変更がときどき起きる。**名寄せの対象** |
| **関係** | リソースどうしの結びつき。いつからいつまで、が付く | 所属（従業員 × 組織）、取引先の役割、品目 × 倉庫 | 異動・取引開始などで変わる |
| **ビジネスルール** | 業務の計算や判断に使う条件 | 取引条件、価格表、部品表、承認経路 | 業務の見直しで変わる。**アプリの処理と一体** |
| **トランザクション・残高** | 日々増える記録と、その結果としての状態 | 受注、在庫の移動、仕訳 | 毎日増える |

- **関係を独立させた理由**: 「従業員がどの組織にいるか」は従業員の属性でも組織の属性でもなく、有効期間を持つ別のデータだ。リソースの中に入れると、異動の履歴が持てない（[ERP 入門「マスタと履歴」](../basics/03-master-rireki.md) §3.2）
- **トランザクションを入れた理由**: 製品の括り方の決定（D-09）で「MDM にはトランザクションも含む（例: 在庫）」と決まっている。マスタだけの表にすると、在庫の置き場所（MDM にどこまで上げるか〈Q-40〉）が表から消える
- **製品の括り方の決定（D-09）の読み方**: この決定は「ERP と HCM が共有するものが MDM」と定めている。例の在庫は ERP の中の 3 アプリ（販売・生産・店舗）が共有するものだ。そこで本書は、**ERP の中のアプリどうしで共有するもの（品目など）も MDM に含める**と解釈している（未確認）

### 1.2 横軸 — データの「主題」

| 主題 | 何の話か | 中心になるリソース |
|---|---|---|
| **自社組織** | 自分たちの会社の中のこと | 会社、組織（部門）、従業員、拠点、倉庫、店舗 |
| **取引先** | 外の会社・人とのこと | 取引先、取引先の拠点（請求先・納入先）、銀行口座 |
| **品目** | 売り買いし、作る物のこと | 品目、ロット |
| **横断** | 上の 3 つのどれにも属さないこと | 通貨、税率、カレンダー、勘定科目、コード対応表 |

**横断**の列を置くのは、税率や通貨が 3 つの主題すべてから使われ、どれか 1 つに入れると持ち主が分からなくなるためだ。

### 1.3 もう 1 つの軸 — 誰の持ち物か（テナント）

GrowthNow は 1 つの製品を多くの会社（テナント）で使う形だ。そのため、マスタには「製品が配るもの」と「顧客が持つもの」がある。

| 範囲 | 例 | 誰が更新するか |
|---|---|---|
| **製品（全テナント共通）** | 通貨、国、消費税率、祝日 | 製品の提供元。法令の改定などで、全テナントへ一度に配る |
| **製品標準 + テナント追加** | 単位、品目区分、勘定科目の体系（製品が標準を配り、テナントが足す） | 標準は提供元、追加は顧客 |
| **テナント** | 取引先、品目、従業員、組織 | 顧客 |

**ゴールデンマスタはテナントごとに作る。** 名寄せはテナントの中だけで行い、テナントをまたいで「同じ取引先だ」と結ぶことはしない。顧客のデータを他社の処理に使わないためだ。これは**推奨で、マルチテナントの分離水準（Q-03）と、顧客 A だけ昨日に戻すか（Q-36）の決め方に依存する**。

**製品標準 + テナント追加のコードは 2 か所に分けて置く**（推奨）。

- 標準は製品共通の置き場所（[データの置き場所と管理](05-data-future.md) §2.4 の食い違い 1。案 a なら `ref`）に置き、テナントが足した分だけをハブに置く
- テナントを作るときに、標準をハブへ写すことはしない。写すと、標準の改定を全テナントへ配り直すことになる
- §3.3 の「置き場所（正本）」の列で「製品共通 + ハブ」と書いたものがこれに当たる

---
## 2. 汎化したデータモデル

### 2.1 全体の配置

縦の層と横の主題の升目に、エンティティを区分ごとの箱でまとめた図。箱には代表の名前と件数を書き、線はまとまりの間の参照を表す。全社 ID を持つリソースを、関係・ルール・伝票が指す。

<!-- diagram:a-04 -->

<svg viewBox="0 -28 1084 854" role="img" aria-label="汎化したデータモデル。縦はリファレンス・リソース・関係・ビジネスルール・トランザクションと残高の 5 層、横は自社組織・取引先・品目・横断の 4 主題。升目ごとに代表の名前と件数を書き、63 件のうち MDM の外の 1 件を除く 62 件を入れた。区分はゴールデンマスタ 23、共通コード 14、共通トランザクション 4（仮）、個別アプリ 21。線は参照で、鳥の足が多の側。会社と取引先は法人を指す（推奨案。N2 で未決）。所属などの関係は会社・組織の升目を、取引口座は取引先と会社を、品目×拠点は品目と拠点を、取引条件は取引口座を、単位換算と在庫ルールは品目を、在庫の移動は品目×拠点を指す。伝票の連結は各アプリの伝票と在庫を結ぶ。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aDMX" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bDMX" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="114" y="0" width="180" height="28" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="400" y="0" width="180" height="28" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="674" y="0" width="180" height="28" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="890" y="0" width="174" height="28" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="38" width="1084" height="126" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="174" width="1084" height="126" rx="4" fill="var(--bg2)" stroke="none"/>
  <rect x="0" y="310" width="1084" height="126" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="446" width="1084" height="126" rx="4" fill="var(--bg2)" stroke="none"/>
  <rect x="0" y="582" width="1084" height="126" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M764 180 L764 90" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M294 195 L308 195" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M400 195 L370 195" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M490 248 L490 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M764 248 L764 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M114 339 L102 339 L102 203 L114 203" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M580 330 L598 330 L598 203 L580 203" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M400 339 L384 339 L384 237 L230 237 L230 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M674 330 L662 330 L662 214 L674 214" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M674 352 L648 352 L648 305 L384 305" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M674 475 L662 475 L662 330" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M580 475 L616 475 L616 350 L580 350" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M580 611 L632 611 L632 358 L580 358" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M580 543 L632 543" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M854 601 L872 601 L872 339 L854 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M890 620 L854 620" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M882 620 L882 716 L490 716 L490 634" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M764 716 L764 702" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1064 543 L1075 543 L1075 61 L1064 61" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M1064 679 L1075 679 L1075 543" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <text x="204" y="19" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">自社組織</text>
  <text x="490" y="19" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引先</text>
  <text x="764" y="19" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">品目</text>
  <text x="977" y="19" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">横断</text>
  <text x="6" y="72" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">リファレンス</text>
  <text x="6" y="208" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">リソース</text>
  <text x="6" y="344" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">関係</text>
  <text x="6" y="471" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ビジネス</text>
  <text x="6" y="489" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ルール</text>
  <text x="6" y="607" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">トランザク</text>
  <text x="6" y="625" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ション・残高</text>
  <rect x="114" y="44" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="204" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">役職・組織の種別</text>
  <text x="204" y="80" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 2 件</text>
  <rect x="114" y="112" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="204" y="131" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">雇用区分</text>
  <text x="204" y="148" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="400" y="44" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="490" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引先の区分・締め</text>
  <text x="490" y="80" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 2 件</text>
  <rect x="674" y="44" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="764" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">品目区分・分類</text>
  <text x="764" y="80" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 2 件</text>
  <rect x="890" y="44" width="174" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="977" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">通貨・税・勘定科目ほか</text>
  <text x="977" y="80" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 6 件</text>
  <rect x="114" y="180" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="204" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会社・組織・拠点・従業員</text>
  <text x="204" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 7 件</text>
  <rect x="114" y="248" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="204" y="267" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">設備・作業区</text>
  <text x="204" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="308" y="182" width="62" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="339" y="201" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">法人</text>
  <text x="339" y="218" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推奨案</text>
  <rect x="313.12" y="167" width="56.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="341.56" y="180.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N2</text>
  <rect x="400" y="180" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="490" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引先・拠点・口座</text>
  <text x="490" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 3 件</text>
  <rect x="400" y="248" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="490" y="267" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引先の担当者</text>
  <text x="490" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="674" y="180" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="764" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">品目</text>
  <text x="764" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 1 件</text>
  <rect x="674" y="248" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="764" y="267" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ロット・シリアル</text>
  <text x="764" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通トランザクション 1 件</text>
  <rect x="826" y="234" width="24" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="838" y="247.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮</text>
  <rect x="114" y="316" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="204" y="335" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">所属・階層・原価の対応</text>
  <text x="204" y="352" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 3 件</text>
  <rect x="400" y="316" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="490" y="335" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引口座・役割ほか</text>
  <text x="490" y="352" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 3 件</text>
  <rect x="400" y="384" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="490" y="403" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">得意先 × 担当営業</text>
  <text x="490" y="420" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="674" y="316" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="764" y="335" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">品目×拠点・代替品</text>
  <text x="764" y="352" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 2 件</text>
  <rect x="790" y="302" width="60" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="820" y="315.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">拠点は仮</text>
  <rect x="674" y="384" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="764" y="403" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引先の品番</text>
  <text x="764" y="420" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="890" y="316" width="174" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="977" y="335" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">コード対応表</text>
  <text x="977" y="352" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 1 件</text>
  <rect x="114" y="452" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="204" y="471" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認経路・人事の規程</text>
  <text x="204" y="488" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 3 件</text>
  <rect x="206" y="438" width="84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="248" y="451.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">承認は要判断</text>
  <rect x="400" y="452" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="490" y="471" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引条件</text>
  <text x="490" y="488" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 1 件（付帯）</text>
  <rect x="519.12" y="438" width="56.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="547.56" y="451.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N4</text>
  <rect x="400" y="520" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="490" y="539" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">与信・価格・仕入単価</text>
  <text x="490" y="556" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 3 件</text>
  <rect x="674" y="452" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="764" y="471" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">単位換算・在庫ルール</text>
  <text x="764" y="488" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 2 件（付帯）</text>
  <rect x="790" y="438" width="60" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="820" y="451.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">在庫は仮</text>
  <rect x="674" y="520" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="764" y="539" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">価格表・部品表・補充</text>
  <text x="764" y="556" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 3 件</text>
  <rect x="890" y="452" width="174" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="977" y="471" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">採番・端数処理</text>
  <text x="977" y="488" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 2 件</text>
  <rect x="890" y="520" width="174" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="977" y="539" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳の決め方</text>
  <text x="977" y="556" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="114" y="588" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="204" y="607" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・給与・評価の記録</text>
  <text x="204" y="624" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="400" y="588" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="490" y="607" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受注〜請求・発注・受入</text>
  <text x="490" y="624" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 2 件</text>
  <rect x="674" y="588" width="180" height="46" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="764" y="607" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">在庫の移動と残高・引当</text>
  <text x="764" y="624" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通トランザクション 2 件</text>
  <rect x="707.2" y="574" width="142.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="778.6" y="587.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮 Q-40・引当は要判断</text>
  <rect x="674" y="656" width="180" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="764" y="675" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">製造指図・POS の売上</text>
  <text x="764" y="692" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 2 件</text>
  <rect x="890" y="588" width="174" height="46" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="977" y="607" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">伝票の連結</text>
  <text x="977" y="624" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通トランザクション 1 件</text>
  <rect x="1036" y="574" width="24" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1048" y="587.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮</text>
  <rect x="890" y="656" width="174" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="977" y="675" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳・元帳</text>
  <text x="977" y="692" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <path d="M770 180 L764 170 L758 180" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M758 97 L770 97" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M301 201 L301 189" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M301 189 L301 201" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M393 189 L393 201" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M377 201 L377 189" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M496 248 L490 238 L484 248" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M484 233 L496 233" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M770 248 L764 238 L758 248" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M758 233 L770 233" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M114 333 L104 339 L114 345" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M107 197 L107 209" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M580 336 L590 330 L580 324" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M587 209 L587 197" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M400 333 L390 339 L400 345" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M224 233 L236 233" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M674 324 L664 330 L674 336" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M667 208 L667 220" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M674 346 L664 352 L674 358" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M674 469 L664 475 L674 481" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M580 481 L590 475 L580 469" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M587 356 L587 344" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M580 617 L590 611 L580 605" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M587 364 L587 352" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M580 549 L590 543 L580 537" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M854 607 L864 601 L854 595" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M861 345 L861 333" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M890 614 L880 620 L890 626" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M861 626 L861 614" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M484 641 L496 641" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M758 709 L770 709" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1064 549 L1074 543 L1064 537" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1071 67 L1071 55" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1064 685 L1074 679 L1064 673" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="6" y="738" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">法人は推奨案で足した箱で、会社と取引先が法人を指す。63 件には数えない。利用者・権限は MDM の外（1 件。X13）で、升目に入れていない。</text>
  <text x="6" y="756" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">同じ升目の中の参照（拠点 → 会社、引当 → 在庫など）と、個別アプリからの参照の多くは線にしていない。</text>
  <text x="10" y="788" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="776" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="788" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ゴールデンマスタ 23 件</text>
  <rect x="235.84" y="776" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="267.84" y="788" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通コード 14 件</text>
  <rect x="385.68" y="776" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="417.68" y="788" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通トランザクション 4 件（仮）</text>
  <rect x="624.56" y="776" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="656.56" y="788" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別アプリ 21 件</text>
  <rect x="774.4" y="775" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="792.4" y="788.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">札</text>
  <text x="816.4" y="788" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決・仮・要判断</text>
  <path d="M50 810 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M74 804 L64 810 L74 816" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="80" y="814" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照する側（多）</text>
  <path d="M194 810 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M211 804 L211 816" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="224" y="814" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照される側（1）</text>
  <path d="M344.96 810 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <text x="384.96" y="814" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照</text>
  <path d="M426.96 810 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="466.96" y="814" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別アプリからの参照（主なもの）</text>
</svg>

<!-- /diagram:a-04 -->

**図の読み方**

- 全件の名前は §3.3 の一覧で引く。升目に入れたのは、63 件のうち MDM の外の利用者・権限（X13）を除く 62 件
- ゴールデンマスタはリソースと関係の段に集まり、ビジネスルールの段は多くが個別アプリに残る
- 線は、鳥の足の側が参照する側（多）、縦棒の側が参照される側（1）。個別アプリからハブへの線は主なものだけ
- 同じ升目の中の参照と、組織の階層（O12）・取引先どうしの関係（P8）のような自分の仲間への参照は線にしていない
- **法人**の箱は §2.3 の推奨案 B で足したもので、63 件には数えない（自社の会社と取引先を法人の共通台帳で揃えるか〈N2〉は未決）

### 2.2 4 列に共通する型

主題が違っても、ゴールデンマスタは同じ型で作れる。次の図は品目を例にしたデータモデル図（ER 図）で、線の端の鳥の足は多、縦棒は 1 を表す。変わらない ID 台帳を中心に置き、変わるもの（版・関係）と区分（共通コード）を外に出す。アプリの表に 1 品目あたり何行あるかは確かめていない（図では「多」で描いた）。

<!-- diagram:a-05 -->

<svg viewBox="0 -28 1084 568" role="img" aria-label="ゴールデンマスタの持ち方の型。品目を例にした ER 図。hub スキーマの中心に全社 ID だけを持つ ID 台帳を置く。版（名称・基準単位・税区分・JAN と有効期間）は ID 台帳を指し、区分は共通コードのコード値で持つ。関係は 2 つの ID と種類と有効期間を持ち、別の ID 台帳と結ぶ。コード対応表は各アプリのコードと全社 ID を結ぶ。付帯ルール（単位換算・在庫の管理ルール）は品目 1 件に付く。販売・生産・拡張の各スキーマの表は、版ではなく ID 台帳を外部キーで指す。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aGPT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bGPT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="1" y="0" width="1082" height="324" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="622" y="32" width="220" height="129" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="616" y="36" width="220" height="129" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <path d="M220 80 L290 80" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M610 80 L540 80" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M830 80 L900 80" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M610 250 L500 250 L500 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M830 236 L900 236" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M240 250 L320 250 L320 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M360 390 L360 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M430 390 L430 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M920 390 L920 345 L470 345 L470 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="14" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">hub スキーマ — ゴールデンマスタ（品目の例）</text>
  <rect x="10" y="40" width="210" height="91" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="11" y="41" width="208" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="10" y1="66" x2="220" y2="66" stroke="var(--accent)" stroke-width="1"/>
  <text x="115" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">コード対応表</text>
  <text x="19" y="84" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">販売の商品コード</text>
  <text x="19" y="103" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID</text>
  <text x="19" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行期は必須</text>
  <rect x="290" y="40" width="250" height="110" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="291" y="41" width="248" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="290" y1="66" x2="540" y2="66" stroke="var(--accent)" stroke-width="1"/>
  <text x="415" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ID 台帳</text>
  <text x="299" y="84" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID</text>
  <text x="299" y="103" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">作った日</text>
  <text x="299" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">廃止した日</text>
  <text x="299" y="141" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">中身は変えない</text>
  <rect x="610" y="40" width="220" height="129" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="611" y="41" width="218" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="610" y1="66" x2="830" y2="66" stroke="var(--accent)" stroke-width="1"/>
  <text x="720" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">版</text>
  <text x="619" y="84" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID</text>
  <text x="619" y="103" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">名称・基準単位</text>
  <text x="619" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">税区分・JAN</text>
  <text x="619" y="141" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">有効期間（4/1〜）</text>
  <text x="619" y="160" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">版を足していく</text>
  <rect x="900" y="40" width="174" height="110" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="901" y="41" width="172" height="25" rx="3" fill="var(--bg2)"/><line x1="900" y1="66" x2="1074" y2="66" stroke="var(--muted)" stroke-width="1"/>
  <text x="987" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通コード</text>
  <text x="909" y="84" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">コード値</text>
  <text x="909" y="103" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">品目区分・単位・税区分</text>
  <text x="909" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">区分の名前が変わっても</text>
  <text x="909" y="141" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">版は直さない</text>
  <rect x="10" y="200" width="230" height="110" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="11" y="201" width="228" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="10" y1="226" x2="240" y2="226" stroke="var(--accent)" stroke-width="1"/>
  <text x="125" y="218" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">付帯ルール</text>
  <text x="19" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID</text>
  <text x="19" y="263" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">単位換算</text>
  <text x="19" y="282" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">在庫の管理ルール</text>
  <text x="19" y="301" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 件に付く値だけハブ（§3.2）</text>
  <rect x="610" y="200" width="220" height="110" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="611" y="201" width="218" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="610" y1="226" x2="830" y2="226" stroke="var(--accent)" stroke-width="1"/>
  <text x="720" y="218" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">関係</text>
  <text x="619" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ID・ID</text>
  <text x="619" y="263" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">種類</text>
  <text x="619" y="282" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">有効期間</text>
  <text x="619" y="301" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">品目 × 拠点、代替品など</text>
  <rect x="900" y="200" width="174" height="72" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="901" y="201" width="172" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="900" y1="226" x2="1074" y2="226" stroke="var(--accent)" stroke-width="1"/>
  <text x="987" y="218" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">別の ID 台帳</text>
  <text x="909" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">拠点・組織・取引先の ID</text>
  <text x="909" y="263" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">同じ型で作る</text>
  <text x="14" y="356" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">各アプリのスキーマ — アプリだけが使う属性</text>
  <rect x="130" y="390" width="260" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/><rect x="131" y="391" width="258" height="25" rx="3" fill="var(--bg2)"/><line x1="130" y1="416" x2="390" y2="416" stroke="var(--muted)" stroke-width="1"/>
  <text x="260" y="408" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売（sales）</text>
  <text x="139" y="434" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID（外部キー）</text>
  <text x="139" y="453" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">販売単位・標準売価</text>
  <text x="139" y="472" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">販売の可否</text>
  <rect x="405" y="390" width="260" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/><rect x="406" y="391" width="258" height="25" rx="3" fill="var(--bg2)"/><line x1="405" y1="416" x2="665" y2="416" stroke="var(--muted)" stroke-width="1"/>
  <text x="535" y="408" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産（production）</text>
  <text x="414" y="434" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID（外部キー）</text>
  <text x="414" y="453" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">部品表・工順</text>
  <text x="414" y="472" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">リードタイム</text>
  <rect x="790" y="390" width="260" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/><rect x="791" y="391" width="258" height="25" rx="3" fill="var(--bg2)"/><line x1="790" y1="416" x2="1050" y2="416" stroke="var(--muted)" stroke-width="1"/>
  <text x="920" y="408" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">拡張（ext）</text>
  <text x="799" y="434" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID（外部キー）</text>
  <text x="799" y="453" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">顧客が足した項目</text>
  <text x="255" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">対応</text>
  <path d="M220 86 L230 80 L220 74" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M283 74 L283 86" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="575" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ID を持つ</text>
  <path d="M610 74 L600 80 L610 86" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M547 86 L547 74" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="873" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">コード値</text>
  <path d="M830 86 L840 80 L830 74" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M893 74 L893 86" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="555" y="243" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ID を持つ</text>
  <path d="M610 244 L600 250 L610 256" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M494 156 L506 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="865" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ID を持つ</text>
  <path d="M830 242 L840 236 L830 230" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M893 230 L893 242" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="280" y="243" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">1 件に付く</text>
  <path d="M240 256 L250 250 L240 244" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M314 156 L326 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M366 390 L360 380 L354 390" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M354 156 L366 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M436 390 L430 380 L424 390" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M424 156 L436 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M926 390 L920 380 L914 390" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M464 156 L476 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="486" y="368" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ID 台帳を指す（版は指さない）</text>
  <text x="10" y="524" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="512" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ハブの表（ゴールデンマスタ）</text>
  <rect x="268" y="512" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="300" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通コード</text>
  <rect x="378" y="512" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="410" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリの表（個別）</text>
  <path d="M536 520 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M560 514 L550 520 L560 526" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="566" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照する側（多）</text>
  <path d="M680 520 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M697 514 L697 526" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="710" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照される側（1）</text>
</svg>

<!-- /diagram:a-05 -->

| 部品 | 中身 | なぜ分けるか |
|---|---|---|
| **ID 台帳** | 全社 ID と、作った日・廃止した日だけを持つ。**中身は変えない** | 他のテーブルが外部キーで指す先を、変わらないものにするため。社名などが変わっても、業務のデータは同じ相手を指し続ける |
| **版** | 名称・住所・区分などの属性と、有効期間 | 社名変更や組織改編のたびに新しい版を足し、過去の版は残す |
| **関係** | 2 つの ID と、関係の種類と、有効期間 | 所属・役割・品目 × 倉庫を同じ形で持てる |
| **区分への参照** | 共通コード（リファレンス）のコード値 | 区分の名前が変わっても、データ側を直さずに済む |
| **アプリの属性** | 各アプリのスキーマに置き、全社 ID で ID 台帳を指す | アプリ固有の項目を増やしても、ハブを変えずに済む |

**ビジネスルールは汎化しない。** 価格表・部品表・取引条件を「対象・条件・値」のような汎用の表 1 つにまとめる設計もあるが、採らない（§6.3）。

### 2.3 自社組織と取引先を「法人」で揃える

自社の会社も取引先も、どちらも**法人**だ。グループ会社どうしの取引では、同じ会社が「自社の会社」でも「取引先」でもある。

| 案 | 中身 | 判断 |
|---|---|---|
| A 主題ごとに別の台帳 | 自社の会社と取引先を別々に持つ | グループ会社間の取引で、同じ法人を 2 回登録することになる |
| **B 法人だけ共通の台帳にする** | 法人（法人番号・正式名称・所在地）を 1 つの台帳に持ち、自社の会社・取引先はそれを指す | **推奨**。インボイス登録番号の確認も 1 か所で済む |
| C 当事者を 1 つに | 人と組織（従業員・取引先の担当者も含む）を「当事者」に統合する | 採らない。従業員の個人情報と取引先のデータが同じ台帳に混ざり、権限の切り分けが難しくなる |

**B は推奨案**で、法人の共通台帳で揃えるか（N2）は未決。

---
## 3. 仕分け — ゴールデンマスタか、個別アプリか

### 3.1 4 つの区分

| 区分 | 何か | 正本の置き場所 | 更新のしかた |
|---|---|---|---|
| **ゴールデンマスタ** | 2 つ以上のアプリが同じ値を使い、**同じものだと識別する必要がある**リソースと関係。および、その 1 件ごとに付く値で、アプリ間でずれると結果が食い違うもの（**付帯ルール**。§3.2） | ハブ（`hub` スキーマ） | ハブの API 経由（現行の案。登録・変更する場所〈N26〉は未決）。取引先・品目は申請と承認を通す |
| **共通コード** | 2 つ以上のアプリが使う区分・コードの一覧と、テナントに 1 つずつの設定値（端数処理・採番など）。名寄せは要らない | 製品共通はハブの外（[データの置き場所と管理](05-data-future.md) §2.4 の食い違い 1）、テナント設定はハブ | 製品共通は提供元のリリース、テナント設定は管理画面 |
| **共通トランザクション** | **2 つ以上のアプリが書く**取引・残高 | データ HUB（下の箇条） | 各アプリが API で記録する（在庫・ロットはサービス HUB の API） |
| **個別アプリ** | 1 つのアプリの業務処理と一体のもの | そのアプリのスキーマ | そのアプリだけが更新する。**移行後は全社 ID を必ず持つ**（移行期の既存アプリはコード対応表 X7 で結ぶ。§6.2） |

**共通トランザクションの置き場所**

- 在庫・引当・ロットなど「両方」で持つものは、即時はサービス HUB が受け、正本はデータ HUB（両方で持つデータはデータ HUB が完全な正本〈D-13〉）
- 伝票の連結（X8）はデータ HUB だけに置く（サービス HUB で受けるかは N27）
- 共通トランザクションの範囲は**仮置き**（MDM にどこまで上げるか〈Q-40〉）

### 3.2 判定のしかた

次の図は、問いを順に当てて区分を決める判断の流れ。ひし形が問い、箱が答え。最初の問いで「照会だけ・分析だけ」と「アプリごとに別の値」は数えない。数えると、ほとんどのデータがハブに上がる。

<!-- diagram:a-06 -->

<svg viewBox="0 -28 1084 496" role="img" aria-label="ゴールデンマスタか個別アプリかの判断の流れ。2 つ以上のアプリが業務の処理中に同じ値を使わなければ個別アプリ（照会だけ・分析だけ・アプリごとに別の値は数えない）。使う場合、日々増える記録なら、2 つ以上のアプリが書くときは共通トランザクション、書かないときは個別アプリでハブには伝票の連結だけを置く。記録でない場合、同一と識別するか、ゴールデンマスタの 1 件に付く値ならゴールデンマスタ。違う場合、法令や標準で決まれば製品共通の共通コード、決まらなければテナント設定の共通コード。属性ごとに同じ問いを当てる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aMDC" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bMDC" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M210 84 L250 84" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M450 84 L490 84" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M690 84 L740 84" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M110 116 L110 320" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M350 116 L350 168" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M350 232 L350 320" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M250 200 L170 200 L170 320" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M590 116 L590 320" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M840 116 L840 176" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M940 84 L1064 84 L1064 353 L1044 353" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M110 52 L210 84 L110 116 L10 84 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="110" y="88.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">処理中に共有するか</text>
  <path d="M350 52 L450 84 L350 116 L250 84 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="350" y="88.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">日々増える記録か</text>
  <path d="M590 52 L690 84 L590 116 L490 84 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="590" y="88.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">同一と識別するか</text>
  <path d="M840 52 L940 84 L840 116 L740 84 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="840" y="88.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">法令・標準で決まるか</text>
  <path d="M350 168 L450 200 L350 232 L250 200 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="350" y="204.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">2 つ以上が書くか</text>
  <text x="110" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 つ以上のアプリが</text>
  <text x="110" y="34" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">同じ値を使うか</text>
  <text x="350" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注・在庫の移動など</text>
  <text x="350" y="34" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">増えていく記録</text>
  <text x="590" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">名寄せが要るか、または</text>
  <text x="590" y="34" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">その 1 件に付く値か</text>
  <text x="840" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">法令や標準で</text>
  <text x="840" y="34" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決まる値か</text>
  <text x="118" y="142" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">照会だけ・分析だけ・</text>
  <text x="118" y="159" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">アプリごとに別の値は</text>
  <text x="118" y="176" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">数えない</text>
  <rect x="10" y="320" width="200" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="110" y="340.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">個別アプリ</text>
  <text x="110" y="357.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">そのアプリのスキーマ</text>
  <text x="110" y="374.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（全社 ID は持つ）</text>
  <rect x="250" y="320" width="200" height="66" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="350" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="350" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブ。例: 在庫</text>
  <rect x="387.2" y="306" width="58.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="416.6" y="319.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮 Q-40</text>
  <rect x="490" y="320" width="200" height="66" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="590" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ゴールデンマスタ</text>
  <text x="590" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブ。申請と承認で更新</text>
  <rect x="740" y="176" width="200" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="840" y="201" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通コード（製品共通）</text>
  <text x="840" y="218" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">提供元が全テナントへ配る</text>
  <rect x="830" y="320" width="214" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="937" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通コード（テナント設定）</text>
  <text x="937" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブ。顧客が管理画面で設定</text>
  <text x="230" y="77" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="470" y="77" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="715" y="77" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="102" y="200" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="358" y="146" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="358" y="282" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="244" y="192" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="178" y="272" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ハブには伝票の連結だけ</text>
  <text x="598" y="222" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="848" y="146" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="1058" y="220" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="10" y="414" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">1 つのエンティティを丸ごと仕分けるのではない。属性ごとに同じ問いを当てる（品目なら、税区分はゴールデン・部品表は個別。§4）。</text>
  <text x="10" y="452" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="440" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ゴールデンマスタ</text>
  <rect x="196" y="440" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="228" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通コード</text>
  <rect x="306" y="440" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="338" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通トランザクション</text>
  <rect x="476" y="440" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="508" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別アプリ</text>
  <rect x="586" y="439" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="604" y="452.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">札</text>
  <text x="628" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仮・未決</text>
</svg>

<!-- /diagram:a-06 -->

| 問い | なぜこの問いか |
|---|---|
| **処理中に共有するか** | 2 つ以上のアプリが、業務の処理中に同じ値を使うか。1 つのアプリしか使わないなら、ハブに置く理由が無い |
| 日々増える記録か | マスタとトランザクションで、置き方も更新の頻度も違う |
| 2 つ以上のアプリが書くか | 在庫のように複数のアプリが増減させるものは、どれか 1 つの中に置けない（D-09） |
| **同一と識別するか** | 同じものだと識別する必要があるか。またはその 1 件ごとに付く値か |
| 法令や標準で決まるか | 決まるなら製品が全テナントへ配る。決まらないなら顧客の設定 |

**「処理中に共有する」に数えないもの**

- **照会・表示だけ、分析だけで使うもの。** 照会は持ち主のアプリの API で読めばよく、分析は分析基盤で全社 ID を使って結べる
- **アプリごとに別の値を持つもの**

**「同一と識別する」の例**

- 取引先・品目・従業員は、アプリごとにコードが違っても「同じ相手」と分かる必要がある
- 品目の単位換算のように**ゴールデンマスタの 1 件に付く値**も、同じ値で計算しないと食い違うので一緒に置く
- 区分のコード表やテナントに 1 つの設定値は、分かれば足りる

**2 つ以上のアプリが関わるのに、個別にしたもの（7 件）**

| # | エンティティ | 関わるアプリ | 個別にした理由 |
|---|---|---|---|
| O15 | 承認経路 | 全アプリ | **要判断**。共通の承認の仕組みを作るかで変わる（N3） |
| P6 | 取引先の担当者 | 販売・購買 | 営業の窓口と購買の窓口は別の人で、**同じ値を使わない** |
| P12 | 与信限度 | 販売（会計は照会） | 決めて判定に使うのは販売だけ。会計は**照会するだけ**なので販売の API で読む |
| P14 | 仕入・外注の単価と条件 | 購買・生産 | 購買が対象なら購買が持ち、生産は照会するだけ。対象外なら生産だけが使う（購買・在庫は対象か〈**Q-31**〉次第） |
| I7 | 取引先の品番 | 販売・購買 | 得意先品番は販売、仕入先品番は購買が持ち、**値が別** |
| I10 | 販売価格・価格表 | 販売・店舗 | 販売の価格表と店舗の売価は**別の値**（§4.1） |
| I12 | 生産・補充の条件 | 生産・店舗 | 生産の条件（リードタイム・ロット）と店舗の補充の条件は**別の値** |

**ルールの段で、ゴールデンにしたもの（3 件）**

| # | エンティティ | 付く先 | ゴールデンにした理由 |
|---|---|---|---|
| P11 | 取引条件 | 取引口座（P9） | 販売の請求と会計の債権で締め日・支払日がずれると、入金の予定が合わなくなる（**推奨**。取引条件をハブに置くか〈N4〉は未決） |
| I8 | 単位換算 | 品目（I3） | 販売で 1 箱と数えたものを在庫で何個と数えるかがずれると、在庫が合わなくなる |
| I9 | 在庫の管理ルール | 品目（I3） | 在庫を共通に置く場合（仮）、ロット・期限の扱いは在庫と一体 |

**同じルールの段でも、X9 採番の規則と X10 税の端数処理は共通コード（テナント設定）にした。** 1 件ごとに付く値ではなく、テナントに 1 つの設定だからだ。

### 3.3 どこで何を管理するか — エンティティ一覧（63 件）

**「ハブ」と「ゴールデンマスタ」は別の軸。**

- **ハブは置き場所。** `hub` スキーマと、それを持つハブサービス（MDM）のことで、全アプリが共有する 1 か所（[インフラ構成](03-infrastructure.md) §4.1）
- **ゴールデンマスタは、ハブに入れるものの 1 種類。** 取引先・品目・従業員のように、アプリごとにコードが違っても「同じもの」と分かる必要があるデータを、名寄せして 1 件にしたもの
- **ハブにはほかに 2 種類が入る。** 共通コード（テナント設定）と、共通トランザクション（在庫のように 2 つ以上のアプリが書く記録）
  - 「両方」で持つ在庫・引当・ロットは、即時はサービス HUB が受け、正本はデータ HUB（両方で持つデータはデータ HUB が完全な正本〈D-13〉）
  - 伝票の連結はデータ HUB だけ

下の表の列で言うと、**「置き場所」が「どこで」、「区分」が「何として」**だ。

次の図は、置き場所ごとに、入る区分とエンティティを並べたもの。大きな枠が置き場所、箱の色と破線が区分。矢印は値が渡る向き。

<!-- diagram:a-15 -->

<svg viewBox="0 -28 1084 660" role="img" aria-label="どこで何を管理するか。置き場所ごとに区分を分けた図。製品共通には法令・標準で決まる共通コードと、標準を配って顧客が足す共通コードの標準部分。ハブ（hub スキーマ・ハブサービス）にはゴールデンマスタ 23 件、共通コード（テナント設定）、共通トランザクション 4 件（仮）。各アプリのスキーマには個別の 21 件。MDM の外は認証基盤の利用者・権限。各アプリはハブの API で書き、ハブの値は読み取り専用で読む。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aMPL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bMPL" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="216" height="420" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="232" y="0" width="492" height="540" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="826" y="0" width="258" height="540" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="240" y="46" width="476" height="278" rx="4" fill="color-mix(in srgb,var(--accent) 7%,var(--bg2))" stroke="var(--accent)"/>
  <path d="M826 134 L716 134" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMPL)"/>
  <path d="M724 252 L826 252" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMPL)"/>
  <path d="M108 310 L108 371 L240 371" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMPL)"/>
  <text x="10" y="19" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">製品共通</text>
  <text x="10" y="36" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">全テナント共通。当社が配る</text>
  <text x="242" y="19" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ハブ（hub スキーマ・ハブサービス）</text>
  <text x="242" y="36" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">全アプリが共有する 1 か所</text>
  <text x="836" y="19" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">各アプリのスキーマ</text>
  <text x="836" y="36" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">個別 21 件。そのアプリだけが書く</text>
  <rect x="8" y="46" width="200" height="116" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="108" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">法令・標準で決まる</text>
  <text x="108" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">通貨 X1</text>
  <text x="108" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">国・地域 X2</text>
  <text x="108" y="125.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">税区分・税率 X4</text>
  <text x="108" y="142.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">祝日 X5</text>
  <rect x="93.12" y="7" width="116.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="151.56" y="20.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">置き場所は未決 N1</text>
  <rect x="8" y="176" width="200" height="134" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="108" y="205" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">標準を配り、顧客が足す</text>
  <text x="108" y="222" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">組織の種別 O2</text>
  <text x="108" y="239" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先の区分 P1</text>
  <text x="108" y="256" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">締め・支払の区分 P2</text>
  <text x="108" y="273" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">品目区分 I1・単位 X3</text>
  <text x="108" y="290" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">勘定科目 X6</text>
  <text x="16" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">tenant_id を持たない</text>
  <rect x="8" y="440" width="200" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="108" y="466" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">MDM の外: 認証基盤</text>
  <text x="108" y="483" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者・権限 X13</text>
  <text x="250" y="66" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">ゴールデンマスタ 23 件 — 名寄せして 1 件にする</text>
  <rect x="248" y="74" width="226" height="118" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="361" y="95" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">自社組織 10 件</text>
  <text x="361" y="112" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会社 O4・事業所 O5</text>
  <text x="361" y="129" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">組織 O6・階層 O12</text>
  <text x="361" y="146" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">従業員 O7・所属 O13</text>
  <text x="361" y="163" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">倉庫 O8・店舗 O9</text>
  <text x="361" y="180" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原価センタ O10・O14</text>
  <rect x="482" y="74" width="226" height="118" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="595" y="95" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引先 7 件</text>
  <text x="595" y="112" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先 P3・拠点 P4</text>
  <text x="595" y="129" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">銀行口座 P5</text>
  <text x="595" y="146" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">役割 P7・関係 P8</text>
  <text x="595" y="163" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引口座 P9</text>
  <text x="595" y="180" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引条件 P11（付帯。推奨・N4）</text>
  <rect x="248" y="198" width="226" height="118" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="361" y="219" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">品目 5 件</text>
  <text x="361" y="236" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">品目 I3</text>
  <text x="361" y="253" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">品目 × 拠点 I5（仮）</text>
  <text x="361" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">代替品・後継品 I6</text>
  <text x="361" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">単位換算 I8（付帯）</text>
  <text x="361" y="304" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の管理ルール I9（付帯・仮）</text>
  <rect x="482" y="198" width="226" height="118" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="595" y="236" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">横断 1 件</text>
  <text x="595" y="253" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">コード対応表 X7</text>
  <text x="595" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">各アプリのコードと</text>
  <text x="595" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社 ID を結ぶ</text>
  <rect x="240" y="336" width="476" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="478" y="358.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通コード（テナント設定）4 件と稼働日</text>
  <text x="478" y="375.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">役職 O1・品目分類 I2・採番 X9・端数処理 X10、稼働日 X5</text>
  <text x="478" y="392.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製品標準に顧客が足した分（O2・P1・P2・I1・X3・X6）</text>
  <rect x="240" y="420" width="476" height="108" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="478" y="444.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通トランザクション 4 件 — 2 つ以上のアプリが書く</text>
  <text x="478" y="461.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の移動と残高 I13（仮）・伝票の連結 X8</text>
  <text x="478" y="478.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ロット・シリアル I4（仮）・引当 I14（置き場所は未定）</text>
  <text x="478" y="495.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本はデータ HUB（D-13）。在庫・引当・ロットは</text>
  <text x="478" y="512.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">即時はサービス HUB が受ける</text>
  <rect x="653.2" y="406" width="58.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="682.6" y="419.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮 Q-40</text>
  <rect x="834" y="46" width="242" height="130" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="64.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売・購買</text>
  <text x="955" y="81.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">担当者 P6・担当営業 P10・与信 P12</text>
  <text x="955" y="98.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">価格・値引 P13・価格表 I10</text>
  <text x="955" y="115.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先の品番 I7</text>
  <text x="955" y="132.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕入単価 P14（生産も）</text>
  <text x="955" y="149.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注・出荷・請求 P15</text>
  <text x="955" y="166.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">発注・受入 P16</text>
  <rect x="834" y="184" width="242" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="202" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産</text>
  <text x="955" y="219" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">設備・作業区 O11・部品表・工順 I11</text>
  <text x="955" y="236" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">補充の条件 I12（店舗も）</text>
  <text x="955" y="253" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製造指図・実績 I15</text>
  <rect x="834" y="270" width="242" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="289" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗</text>
  <text x="955" y="306" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">POS の売上 I16・店舗の売価（I10）</text>
  <rect x="834" y="324" width="242" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="342" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HCM</text>
  <text x="955" y="359" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">雇用区分 O3・勤務体系 O16</text>
  <text x="955" y="376" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">給与・評価の規程 O17</text>
  <text x="955" y="393" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">勤怠・給与の記録 O18</text>
  <rect x="834" y="410" width="242" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="429.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="955" y="446.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳の決め方 X11</text>
  <text x="955" y="463.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳・元帳 X12（Q-39）</text>
  <text x="836" y="498" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">承認経路 O15 は各アプリが持つ</text>
  <text x="836" y="515" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（要判断）</text>
  <text x="771" y="91" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">書く:</text>
  <text x="771" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ハブの API</text>
  <text x="771" y="125" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">（案・N26）</text>
  <text x="771" y="154" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">取引先・品目は</text>
  <text x="771" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">申請 → 承認</text>
  <text x="775" y="244" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">読む:</text>
  <text x="775" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">読み取り専用</text>
  <text x="10" y="564" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="552" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ゴールデンマスタ</text>
  <rect x="196" y="552" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="228" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通コードほか</text>
  <rect x="330" y="552" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="362" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通トランザクション</text>
  <rect x="500" y="552" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="532" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別アプリ</text>
  <path d="M610 560 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <text x="650" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">矢印 = 値が渡る向き</text>
  <rect x="784.88" y="551" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="802.88" y="564.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">札</text>
  <text x="826.88" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仮・未決</text>
  <text x="1078" y="588" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="597" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="348" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="597" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="545.32" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="597" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="654.12" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="714.48" y="597" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="597" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="597" width="72.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1041.56" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">横断 3 帯</text>
</svg>

<!-- /diagram:a-15 -->

| 置き場所 | 入るもの（区分） | 件数 | 誰が・どう書くか | 誰が読むか |
|---|---|---|---|---|
| 製品共通 | 共通コード（法令・標準で決まる） | 3 件（X1・X2・X4）と X5 の祝日 | 当社がリリースで配る | 全アプリ |
| 製品共通 + ハブ | 共通コード（標準を配り、顧客が足す） | 6 件（O2・P1・P2・I1・X3・X6） | 標準は当社。足した分は顧客が管理画面で | 全アプリ |
| **ハブ** | **ゴールデンマスタ** | **23 件** | マスタ管理・人事・経理などが**ハブの API で**（現行の案。登録・変更する場所〈N26〉は未決）。取引先・品目は申請 → 承認 | 全アプリ（読み取り専用） |
| **ハブ** | 共通コード（テナント設定） | 4 件（O1・I2・X9・X10）と X5 の稼働日 | 顧客が管理画面で | 全アプリ |
| **データ HUB**（在庫・ロットは即時はサービス HUB が受ける。D-13） | 共通トランザクション | 3 件（I13・X8・I4 は仮）。I14 は置き場所が未定 | 各アプリが API で記録する（在庫・ロットはサービス HUB） | 販売・生産・店舗 |
| 各アプリ | 個別 | 21 件 | そのアプリだけ | そのアプリ。他のアプリは API・イベントで受け取る |
| ハブの外 | MDM の外 | 1 件（X13） | 管理者が認証基盤で | 全アプリ |

**見分け方の目安:**
「2 つ以上のアプリが同じ値を使う」だけならハブに置く候補。そのうち「同じものだと突き合わせる必要がある」のがゴールデンマスタ、「区分の一覧や設定値で、分かれば足りる」のが共通コードだ（判定の手順は §3.2）。

「使うアプリ」は To-Be の想定。購買・在庫が対象か（Q-31）、会計が GrowthNow の中にあるか（Q-39）は未決。

#### 自社組織（18 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  O1 | 役職・職位・等級 | ハブ | 共通コード | リファレンス | 人事 | HCM、全アプリ（承認） | 有効期間 | テナント  |
|  O2 | 組織の種別（本部・部・課） | 製品共通 + ハブ | 共通コード | リファレンス | 人事 | 全アプリ | — | 製品標準 + テナント  |
|  O3 | 雇用区分・勤務形態 | HCM | 個別 | リファレンス | 人事 | HCM | 有効期間 | テナント  |
|  O4 | 会社（自社の法人） | ハブ | ゴールデン | リソース | 経営企画・経理 | 全アプリ | 有効期間 | テナント  |
|  O5 | 事業所・拠点 | ハブ | ゴールデン | リソース | 総務 | 全アプリ | 有効期間 | テナント  |
|  O6 | 組織（部門） | ハブ | ゴールデン | リソース | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O7 | 従業員 | ハブ | ゴールデン | リソース | 人事 | 全アプリ | 有効期間 | テナント  |
|  O8 | 倉庫・保管場所 | ハブ | ゴールデン | リソース | 物流・各拠点 | 販売・生産・店舗 | 有効期間 | テナント  |
|  O9 | 店舗 | ハブ（運営の属性は店舗管理） | ゴールデン | リソース | 店舗運営 | 店舗・販売 | 有効期間 | テナント  |
|  O10 | 原価センタ | ハブ | ゴールデン | リソース | 経理 | 会計・生産・HCM | 有効期間 | テナント  |
|  O11 | 設備・作業区 | 生産 | 個別 | リソース | 生産技術 | 生産 | 有効期間 | テナント  |
|  O12 | 組織の階層 | ハブ | ゴールデン | 関係 | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O13 | 所属（従業員 × 組織 × 役職） | ハブ | ゴールデン | 関係 | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O14 | 組織 × 原価センタ | ハブ | ゴールデン | 関係 | 経理 | 会計・生産・HCM | 有効期間 | テナント  |
|  O15 | 承認経路 | 各アプリ | 個別（**要判断**） | ルール | 各部門 | 全アプリ | 有効期間 | テナント  |
|  O16 | 勤務体系・就業規則 | HCM | 個別 | ルール | 人事 | HCM | 有効期間 | テナント  |
|  O17 | 給与・評価の規程 | HCM | 個別 | ルール | 人事 | HCM | 有効期間 | テナント  |
|  O18 | 勤怠・給与・評価の記録 | HCM | 個別 | トランザクション | — | HCM（人件費の仕訳は会計へ） | — | テナント  |

#### 取引先（16 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  P1 | 取引先の区分・業種 | 製品共通 + ハブ | 共通コード | リファレンス | マスタ管理 | 販売・購買 | — | 製品標準 + テナント  |
|  P2 | 締め・支払の区分（月末締め翌月末払いなど） | 製品共通 + ハブ | 共通コード | リファレンス | 経理 | 販売・購買・会計 | — | 製品標準 + テナント  |
|  P3 | 取引先（法人・個人事業主） | ハブ | ゴールデン | リソース | 営業・購買が申請 → マスタ管理が承認 | 販売・購買・生産・会計 | 有効期間 | テナント  |
|  P4 | 取引先の拠点（請求先・納入先・支払先） | ハブ | ゴールデン | リソース | 同上 | 販売・購買・会計 | 有効期間 | テナント  |
|  P5 | 取引先の銀行口座 | ハブ | ゴールデン | リソース | 経理 | 会計・購買・販売（入金の消込） | 有効期間 | テナント  |
|  P6 | 取引先の担当者 | 販売・購買 | 個別 | リソース | 営業・購買 | 販売・購買 | — | テナント  |
|  P7 | 取引先の役割（得意先・仕入先・外注先など） | ハブ | ゴールデン | 関係 | P3 と同じ | 全アプリ | 有効期間 | テナント  |
|  P8 | 取引先どうしの関係（請求先・親会社） | ハブ | ゴールデン | 関係 | P3 と同じ | 販売・購買・会計 | 有効期間 | テナント  |
|  P9 | 自社の会社 × 取引先（取引口座） | ハブ | ゴールデン | 関係 | 営業・購買 + 経理 | 販売・購買・会計 | 有効期間 | テナント  |
|  P10 | 得意先 × 担当営業 | 販売 | 個別 | 関係 | 営業 | 販売 | 有効期間 | テナント  |
|  P11 | 取引条件（締め・支払・支払方法） | ハブ | ゴールデン（付帯。取引口座に付く。**推奨。N4: 取引条件をハブに置くか**） | ルール | 営業・購買が決め、経理が承認 | 販売・購買・会計 | 有効期間 | テナント  |
|  P12 | 与信限度 | 販売 | 個別 | ルール | 営業・経理 | 販売（会計は読むだけ） | 有効期間 | テナント  |
|  P13 | 得意先別の価格・値引 | 販売 | 個別 | ルール | 営業 | 販売 | 有効期間 | テナント  |
|  P14 | 仕入・外注の単価と条件 | 購買（対象かは Q-31）・生産 | 個別 | ルール | 購買 | 購買・生産 | 有効期間 | テナント  |
|  P15 | 受注・出荷・請求 | 販売 | 個別 | トランザクション | — | 販売（ハブには伝票の連結だけ） | — | テナント  |
|  P16 | 発注・受入 | 購買（対象かは Q-31） | 個別 | トランザクション | — | 購買 | — | テナント  |

#### 品目（16 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  I1 | 品目区分（製品・部品・原材料・商品・サービス） | 製品共通 + ハブ | 共通コード | リファレンス | マスタ管理 | 全アプリ | — | 製品標準 + テナント  |
|  I2 | 品目分類（カテゴリの階層） | ハブ | 共通コード | リファレンス | マスタ管理 | 販売・店舗・生産 | 有効期間 | テナント  |
|  I3 | 品目（全社品目 ID・名称・基準単位・税区分・JAN） | ハブ | ゴールデン | リソース | マスタ管理が採番 | 全アプリ | 有効期間 | テナント  |
|  I4 | ロット・シリアル | データ HUB（即時はサービス HUB。D-13。**仮**） | 共通トランザクション（受入・製造のたびに増え、在庫の移動と同じ記録に付くため） | リソース | 受入・製造 | 販売・生産・店舗 | — | テナント  |
|  I5 | 品目 × 拠点（扱うか・在庫を管理するか） | ハブ | ゴールデン（**仮**） | 関係 | 各拠点 | 販売・生産・店舗 | 有効期間 | テナント  |
|  I6 | 代替品・後継品 | ハブ | ゴールデン | 関係 | 営業・生産 | 販売・生産 | 有効期間 | テナント  |
|  I7 | 取引先の品番（得意先品番・仕入先品番） | 販売・購買 | 個別 | 関係 | 営業・購買 | 販売・購買 | 有効期間 | テナント  |
|  I8 | 単位換算（1 箱 = 12 個） | ハブ | ゴールデン（付帯） | ルール | マスタ管理 | 全アプリ | 有効期間 | テナント  |
|  I9 | 在庫の管理ルール（ロット管理・期限管理・引当の順） | ハブ | ゴールデン（付帯。**仮**） | ルール | 物流 | 販売・生産・店舗 | 有効期間 | テナント  |
|  I10 | 販売価格・価格表 | 販売（店舗の売価は店舗管理） | 個別 | ルール | 営業 | 販売・店舗 | 有効期間 | テナント  |
|  I11 | 部品表・工順 | 生産 | 個別 | ルール | 設計・生産技術 | 生産 | 版 + 有効期間 | テナント  |
|  I12 | 生産・補充の条件（リードタイム・ロット・安全在庫・内外製） | 生産・店舗 | 個別 | ルール | 生産管理・店舗 | 生産・店舗 | 有効期間 | テナント  |
|  I13 | 在庫の移動と残高 | データ HUB（即時はサービス HUB。D-13） | 共通トランザクション（**仮。Q-40: MDM にどこまで上げるか**） | トランザクション | — | 販売・生産・店舗 | 追記のみ | テナント  |
|  I14 | 引当 | 未定 | 共通トランザクション（**要判断**） | トランザクション | — | 販売・生産・店舗 | — | テナント  |
|  I15 | 製造指図・実績 | 生産 | 個別 | トランザクション | — | 生産（原価は会計へ） | — | テナント  |
|  I16 | POS の売上 | 店舗 | 個別 | トランザクション | — | 店舗 | — | テナント  |

#### 横断（13 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  X1 | 通貨 | 製品共通の置き場所（[データの置き場所と管理](05-data-future.md) §2.4） | 共通コード | リファレンス | 製品 | 全アプリ | — | 製品  |
|  X2 | 国・地域 | 製品共通の置き場所 | 共通コード | リファレンス | 製品 | 全アプリ | — | 製品  |
|  X3 | 単位（個・kg・箱） | 製品共通 + ハブ | 共通コード | リファレンス | 製品が標準、顧客が追加 | 全アプリ | — | 製品標準 + テナント  |
|  X4 | 税区分・税率 | 製品共通の置き場所 | 共通コード | リファレンス | 製品（法令） | 販売・購買・店舗・会計 | **有効期間が必須** | 製品  |
|  X5 | カレンダー（祝日・稼働日） | 祝日は製品共通、稼働日はハブ | 共通コード | リファレンス | 祝日は製品、稼働日は各拠点 | 全アプリ | 年ごと | 製品 + テナント  |
|  X6 | 勘定科目 | 製品共通 + ハブ | 共通コード | リファレンス | 経理 | 会計・仕訳ゲートウェイ・経費 | 有効期間 | 製品標準 + テナント  |
|  X7 | コード対応表（各アプリのコード ↔ 全社 ID） | ハブ | ゴールデン | 関係 | マスタ管理 | 全アプリ（**移行期は必須**） | 有効期間 | テナント  |
|  X8 | 伝票の連結（元の伝票 ↔ 先の伝票） | データ HUB | 共通トランザクション | トランザクション | — | 全アプリ | 追記のみ | テナント  |
|  X9 | 採番の規則 | ハブ | 共通コード（テナント設定） | ルール | マスタ管理 | 全アプリ | — | テナント  |
|  X10 | 税の端数処理 | ハブ | 共通コード | ルール | 経理 | 販売・購買・店舗・会計 | 有効期間 | テナント  |
|  X11 | 仕訳の決め方（どの取引をどの科目へ） | 会計・仕訳ゲートウェイ | 個別 | ルール | 経理 | 会計 | 有効期間 | テナント  |
|  X12 | 仕訳・元帳 | 会計（対象かは Q-39） | 個別 | トランザクション | — | 会計 | 追記のみ | テナント  |
|  X13 | 利用者・権限 | 認証基盤 | **MDM の外**（横断帯 A 認証・認可） | — | 管理者 | 全アプリ | — | テナント  |

### 3.4 集計

| 区分 | 自社組織 | 取引先 | 品目 | 横断 | 計 |
|---|---|---|---|---|---|
| ゴールデンマスタ | 10 | 7 | 5 | 1 | **23** |
| 共通コード | 2 | 2 | 2 | 8 | **14** |
| 共通トランザクション | 0 | 0 | 3 | 1 | **4** |
| 個別アプリ | 6 | 7 | 6 | 2 | **21** |
| MDM の外 | 0 | 0 | 0 | 1 | **1** |
| 計 | 18 | 16 | 16 | 13 | **63** |

| 層 | ゴールデン | 共通コード | 共通トランザクション | 個別 | MDM の外 |
|---|---|---|---|---|---|
| リファレンス | 0 | 12 | 0 | 1 | 0 |
| リソース | 11 | 0 | 1 | 2 | 0 |
| 関係 | 9 | 0 | 0 | 2 | 0 |
| ビジネスルール | 3 | 2 | 0 | 10 | 0 |
| トランザクション・残高 | 0 | 0 | 3 | 6 | 0 |
| （層なし） | 0 | 0 | 0 | 0 | 1 |

**ゴールデンマスタはリソースと関係に集まり、ルールは 15 件中 10 件が個別。** ルールのうちゴールデンにしたのは、取引条件（P11）・単位換算（I8）・在庫の管理ルール（I9）の 3 件。いずれもゴールデンマスタの 1 件（取引口座・品目）に付く値で、2 つ以上のアプリが同じ値で計算しないと結果が食い違う（§3.2）。

---
## 4. 1 つのエンティティを縦に割る

**「品目マスタはどこに置くか」では粗すぎる。** 1 つのエンティティの属性を、決める人と使うアプリで割り振る（[システム構成](02-system.md) §1 の「項目単位で割り当てる」を具体化したもの）。

### 4.1 品目

| 置き場所 | 属性 | 決める | 理由 |
|---|---|---|---|
| **ハブ** | 全社品目 ID、正式名称、基準単位、品目区分、税区分、JAN | マスタ管理 | 全アプリが同じ値で使う。税区分がずれると請求と仕入で税額が食い違う |
| **ハブ** | 単位換算、在庫の管理ルール、品目 × 拠点 | マスタ管理・物流 | 在庫をハブに置く場合（仮）、在庫の数え方と一体 |
| 販売（`sales`） | 販売単位、標準売価、販売の可否 | 営業 | 販売の処理だけが使う |
| 生産（`production`） | 部品表、工順、リードタイム、ロットサイズ、内外製の区分 | 設計・生産技術・生産管理 | 所要量計算と一体 |
| 店舗 | 売場、棚、店舗での売価 | 店舗運営 | 店舗の運営だけが使う |
| 拡張（`ext`） | 顧客が足した項目 | 顧客 | 本体のテーブルに列を足さない（[システム構成](02-system.md) §6） |

### 4.2 取引先

| 置き場所 | 属性 | 決める |
|---|---|---|
| **ハブ** | 全社取引先 ID、法人番号、正式名称、所在地、インボイスの登録番号 | 営業・購買が申請 → マスタ管理が承認 |
| **ハブ** | 役割（得意先・仕入先・外注先）、請求先・納入先・支払先、取引口座、取引条件、銀行口座 | 営業・購買・経理 |
| 販売 | 与信限度、得意先別の価格、担当営業、担当者 | 営業 |
| 購買（対象かは Q-31）・生産 | 仕入単価、外注の条件（取適法の明示事項） | 購買 |

### 4.3 従業員

| 置き場所 | 属性 | 決める |
|---|---|---|
| **ハブ** | 全社従業員 ID、氏名、所属（組織・役職・有効期間）、入社日・退職日 | 人事 |
| **ハブ** | 原価センタとの対応 | 経理 |
| HCM | 給与・評価・勤怠・家族・口座など | 人事 |

**給与や評価をハブに上げない理由**: 使うのは HCM だけで、しかも個人情報として最も厳しく扱うデータだ。ハブに上げると、ハブを読む全アプリの権限設計に影響する。

---
## 5. 取引 — 共通トランザクションの洗い出しと汎化

取引を共通にしたあと、どこで受け・どこに置くか（サービス HUB・データ HUB・同期 API）は [データの置き場所と管理](05-data-future.md) §1 と [サービス HUB の作り方](12-service-hub.md) §4 にある。

### 5.1 言葉の定義

| 言葉 | 本書での意味 |
|---|---|
| **共通トランザクション** | 2 つ以上のアプリが**書く**、または処理の途中で**最新の値を読む**取引。正本をどれか 1 つのアプリに置けない。**§3.1 の定義（2 つ以上のアプリが書く）より広く**、在庫の照会（TR-01）のように処理の途中で最新の値が無いと進めないものも含む |
| 個別トランザクション | 正本が発生元のアプリにある取引。他のアプリには、確定したあとで知らせる |
| **サービス HUB** | アプリ同士を直接つながずに済ませるための**中継点**（ハブ＆スポーク） |
| **データ HUB** | **唯一の正式データ**（SoR） |
| SoE / SoR | System of Engagement（利用者とのやりとりの系）/ System of Record（正式な記録の系）。オーナーの「SOE 系」をこう解釈した（未確認） |
| 同期 API | 呼んだ側が結果を待つ呼び出し。在庫の引当のように、答えが無いと操作が先に進めないもの |
| イベント | 確定した事実を後から知らせる仕組み。送る側は待たない（[システム構成](02-system.md) §2） |

**個別の取引とデータ HUB**

- [データの置き場所と管理](05-data-future.md) §1.0 のデータ HUB へは、確定した取引を同期する（正本はアプリのまま。D-14）
- 送るのは業務ロジックの結果だけで、計算ロジックはアプリに置く（D-15）

**サービス HUB が持つもの**

- **複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通**を整理して持つ。同期 API とアプリ間のイベントの通り道を受ける（オーナー方針）
- 中身（在庫・引当・ロット・与信・採番・承認）は筆者の当てはめ（[データの置き場所と管理](05-data-future.md) §1.0）

**データ HUB が持つもの**

- マスタも取引も、各アプリとサービス HUB から**時間または日次で同期**して持つ（オーナー方針）
- [システム構成](02-system.md) §4 の L5「データ基盤」の `hub`（データ HUB）に当たると読む（未確認）

### 5.2 7W2H — 取引テーブルの項目（カラム）を整理する枠

7W2H は取引の一覧表の列ではなく、**取引テーブルが持つ項目（カラム）の整理**に使う（オーナー方針）。**How much はお金（金額）、How はそれ以外の「どのくらい」（数量・時間・件数）**。

| 項目 | 何の列か | 列の例 | 汎化した列（§5.6 の取引ヘッダ・明細） |
|---|---|---|---|
| Who | 誰が・誰と | 起票者・承認者・取引先・担当 | 当事者と役割（ヘッダ） |
| What | 何の | 品目・サービス・取引の種類 | 品目（明細）・種類（ヘッダ） |
| When | いつ | 発生日時・計上日・納期・基準日 | 日付の組（ヘッダ） |
| Where | どこで | 拠点・倉庫・店舗・チャネル | 場所（ヘッダ） |
| Why | なぜ | 取引の区分・理由・元の取引 | 事由と元の取引（ヘッダ。連結は X8） |
| **FromWhere** | どこから | 移動元の場所・支払元の口座・売り手 | 移動元（明細） |
| **ToWhere** | どこへ | 移動先の場所・入金先の口座・買い手 | 移動先（明細） |
| **How** | **どのくらい（お金以外）** | 数量・単位・時間（勤怠）・件数 | 量と単位（明細） |
| **How much** | **いくら（お金）** | 単価・金額・税・通貨 | 金額の組（明細） |

§5.4 の取引の一覧は、この枠を使わず「起こす人・対象・きっかけ・場所・目的・発生元・連携先・頻度」の言葉で書く。

---
### 5.3 時間で線を引く（案）

取引を、どれだけ遅れてよいかの 4 段に左から並べた図。段ごとに、区分ごとの取引と件数を置き、下に方式を示す。取引ごとの起こす人や連携先は §5.4 の表で読める。

<!-- diagram:a-18 -->

<svg viewBox="0 -28 1084 584" role="img" aria-label="取引を許容する遅れで 4 段に並べた図。即時（操作の応答の中、目安 1 秒）の 7 件は在庫の照会・引当・移動・ロット、採番、与信の確認と消費（候補）、承認の受付（候補）で、同期 API。分の 4 件は伝票の連結、操作の記録（候補）、受注の確定、出荷の確定でイベント。時間の 7 件は請求・発注・受入・POS の売上・仕訳・入金と消込・経費精算でイベント（会計へは仕訳ゲートウェイの 1 経路）。日次以降の 4 件は製造の実績・所要量計算の結果・勤怠の締め・給与の確定で、定時の処理・ファイルか締めのイベント。評価は他のアプリに出ないので段に入れていない。線 1〜3 の位置は案。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aLAT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bLAT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M0 0 H255 L264 23 L255 46 H0 L9 23 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M276 0 H531 L540 23 L531 46 H276 L285 23 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M552 0 H807 L816 23 L807 46 H552 L561 23 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M828 0 H1075 L1084 23 L1075 46 H828 L837 23 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="76" width="256" height="246" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="276" y="76" width="256" height="246" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="552" y="76" width="256" height="246" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="828" y="76" width="256" height="246" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <line x1="266" y1="72" x2="266" y2="326" stroke="var(--warn)" stroke-width="2.4"/>
  <line x1="542" y1="72" x2="542" y2="326" stroke="var(--warn)" stroke-width="2.4"/>
  <line x1="818" y1="72" x2="818" y2="326" stroke="var(--warn)" stroke-width="2.4"/>
  <path d="M128 322 L128 356" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aLAT)"/>
  <path d="M404 322 L404 356" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aLAT)"/>
  <path d="M680 322 L680 356" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aLAT)"/>
  <path d="M956 322 L956 356" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aLAT)"/>
  <text x="134" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">即時 7 件</text>
  <text x="134" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">操作の応答の中（目安 1 秒）</text>
  <text x="410" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分 4 件</text>
  <text x="410" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">数分のうちに他で見えればよい</text>
  <text x="686" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">時間 7 件</text>
  <text x="686" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">当日のうちに</text>
  <text x="958" y="21" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">日次以降 4 件</text>
  <text x="958" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">締め・計画の単位</text>
  <text x="266" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">線 1（案）</text>
  <text x="542" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">線 2（案）</text>
  <text x="818" y="66" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">線 3（案）</text>
  <rect x="6" y="82" width="244" height="80" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="14" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通 5 件</text>
  <text x="14" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">在庫の照会・引当・移動（TR-01〜03）</text>
  <text x="14" y="135" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ロット・シリアルの記録（TR-04）</text>
  <text x="14" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">採番（TR-71）</text>
  <rect x="6" y="170" width="244" height="98" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="14" y="188" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の候補 2 件</text>
  <text x="14" y="206" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">与信の確認・消費（TR-13）</text>
  <text x="14" y="223" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">　§3.3 では個別（P12）</text>
  <text x="14" y="240" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">承認の受付（TR-72）</text>
  <text x="14" y="257" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">　§3.3 では要判断（N3）</text>
  <rect x="282" y="82" width="244" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="290" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通 1 件</text>
  <text x="290" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">伝票の連結（TR-70）</text>
  <rect x="282" y="136" width="244" height="64" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="290" y="154" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の候補 1 件</text>
  <text x="290" y="172" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">操作の記録（TR-73）</text>
  <text x="290" y="189" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">　§3.3 の 63 件に無い</text>
  <rect x="282" y="208" width="244" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="290" y="226" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">個別 2 件</text>
  <text x="290" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">受注の確定（TR-10）</text>
  <text x="290" y="261" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">出荷の確定（TR-11）</text>
  <rect x="558" y="82" width="244" height="132" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="566" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">個別 7 件</text>
  <text x="566" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">請求（TR-12）</text>
  <text x="566" y="135" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">発注・受入（TR-20・21）</text>
  <text x="566" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">POS の売上（TR-40）</text>
  <text x="566" y="169" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仕訳の計上（TR-60）</text>
  <text x="566" y="186" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">入金・消込（TR-61）</text>
  <text x="566" y="203" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">経費精算（TR-62）</text>
  <rect x="834" y="82" width="244" height="98" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="842" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">個別 4 件</text>
  <text x="842" y="118" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">製造の実績（TR-30）</text>
  <text x="842" y="135" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">所要量計算の結果（TR-31）</text>
  <text x="842" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">勤怠の締め（TR-50）</text>
  <text x="842" y="169" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">給与の確定（TR-51）</text>
  <rect x="0" y="356" width="256" height="70" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="128" y="387" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API（参照・更新）</text>
  <text x="128" y="404" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス HUB／ハブが受ける</text>
  <rect x="276" y="356" width="256" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="404" y="378.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベント（確定のあと）</text>
  <text x="404" y="395.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Outbox で送り、</text>
  <text x="404" y="412.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受け側で重複を除く</text>
  <rect x="552" y="356" width="256" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="680" y="378.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベント</text>
  <text x="680" y="395.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計へは仕訳ゲートウェイの</text>
  <text x="680" y="412.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 経路（システム構成の規則 1）</text>
  <rect x="828" y="356" width="256" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="956" y="378.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">定時の処理・締めのイベント</text>
  <text x="956" y="395.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">定時の処理・ファイル 2 件</text>
  <text x="956" y="412.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">締めのイベント 2 件。件数と合計を照合</text>
  <text x="6" y="450" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">段に入れていないのは 1 件: 評価（TR-52。他のアプリに出ない）。線の位置と各取引の置き場所は案。</text>
  <rect x="756.16" y="437" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="788.08" y="450.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N20</text>
  <text x="10" y="482" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="470" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通（正本はデータ HUB。D-13）</text>
  <rect x="287.68" y="470" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="319.68" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通の候補（§3.3 では個別・要判断、または無い）</text>
  <rect x="624.48" y="470" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="656.48" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別（正本は発生元のアプリ）</text>
  <path d="M50 504 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <text x="90" y="508" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">すぐ（操作の中で呼ぶ）</text>
  <path d="M240 504 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="280" y="508" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">後で（確定のあと・定時）</text>
  <text x="442" y="508" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠に着く線 = 枠の中の全部が相手</text>
  <text x="1078" y="520" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="529" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="529" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="348" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="529" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="529" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="545.32" y="544.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L3 業務アプリ</text>
  <rect x="597.76" y="529" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="654.12" y="544.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="714.48" y="529" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="762.92" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L5 データ基盤</text>
  <rect x="815.36" y="529" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="529" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="529" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="544.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
</svg>

<!-- /diagram:a-18 -->

| 段 | 許容する遅れ | 例 | 方式 |
|---|---|---|---|
| **即時** | **操作の応答の中**（目安 1 秒）。他のアプリの最新の値が無いと、操作が先に進めないか、二重に約束してしまう | 在庫の引当、与信の確認、採番 | **同期 API**（サービス HUB が受ける） |
| 分 | 数分のうちに他で見えればよい | 受注の確定を生産が見る、伝票の連結 | イベント（確定のあと。Outbox で送る） |
| 時間 | 当日のうちに | 請求・仕訳・入金 | イベント（会計へは仕訳ゲートウェイの 1 経路。[システム構成](02-system.md) §2.1 規則 1） |
| 日次以降 | 締め・計画の単位 | 勤怠の締め、給与、製造原価、所要量計算 | 定時の処理・ファイル（件数と合計を照合）、または締めのイベント（会計へは仕訳ゲートウェイ経由） |

**線は 3 本。** 線 1（即時と分の間）が「同期 API にするかどうか」を分け、線 2・線 3 は使うイベントの種類と監視のしかたを分ける。

> **「1 秒」「数分」は案**（画面の応答として待てる長さが目安。リアルタイムの線をどこに引くか〈N20〉は未決）。線 1 を緩める（「数分」も同期 API にする）と、同期 API の数と、ハブが止まったときに止まる操作が増える。

---
### 5.4 取引の一覧

アプリの範囲は [アーキテクチャ全体像](00-overview.md) §3 の製品構成（ERP〈販売・生産・店舗・購買〉/ 会計 / HCM / 勤怠・経費・明細の 4 群と 2 つの HUB）による。このうち次の 2 つは**仮に入れた**ものだ。

- 購買（購買・在庫は対象か〈Q-31〉）
- 会計の群と、勤怠・経費・明細の群（会計・勤怠・経費・明細をどの群に置くか〈Q-39〉）

#### 5.4.1 起こす人・対象・きっかけ・場所・目的

| ID | 取引 | 起こす人 | 対象 | きっかけ | 場所 | 目的 |
|---|---|---|---|---|---|---|
| TR-01 | 在庫の照会 | 営業・店舗スタッフ・生産計画 | 品目 × 場所の利用できる数（在庫 − 引当） | 受注入力・接客・計画のたび | 本社・店舗・EC（想定） | 約束できる数を知る |
| TR-02 | 在庫の引当 | 営業・店舗スタッフ・生産計画 | 受注・取り置き・製造指図に在庫を割り当てる | 受注・指図の確定時 | 本社・店舗・工場 | 同じ在庫を二重に約束しない |
| TR-03 | 在庫の移動 | 倉庫・店舗・製造現場 | 入庫・出庫・移動・棚卸の差異 | 出荷・受入・製造・販売・棚卸のたび | 倉庫・店舗・工場 | 残高を 1 つに保つ |
| TR-04 | ロット・シリアルの記録 | 倉庫・製造現場 | 受入・製造で付く番号と、どの移動に付いたか | 受入・製造のたび | 倉庫・工場 | 回収・品質問題で辿る |
| TR-10 | 受注の確定 | 営業・顧客（EC） | 受注明細 | 受注のたび | 本社・EC | 売る約束を記録する |
| TR-11 | 出荷の確定 | 倉庫 | 出荷明細 | 出荷のたび | 倉庫 | 売上計上の起点 |
| TR-12 | 請求 | 経理・営業事務 | 請求書・売掛 | 締め日 | 本社 | 代金を受け取る |
| TR-13 | 与信の確認・消費 | 営業 | 取引先ごとの与信枠の残り | 受注のたび（入金で戻る） | 本社 | 枠を超えて売らない |
| TR-20 | 発注 | 購買担当 | 発注明細 | 所要・補充のたび | 本社 | 仕入先に頼む |
| TR-21 | 受入 | 倉庫 | 受入明細 | 入荷のたび | 倉庫 | 受け取りと検収 |
| TR-30 | 製造の実績（原価） | 製造現場 | 指図ごとの完成数・使った部材 | 工程の完了のたび（原価は締め） | 工場 | 原価と在庫を確定する |
| TR-31 | 所要量計算の結果 | 生産計画 | 発注・製造の提案 | 日次・週次 | 本社 | 足りない部材を先に手当てする |
| TR-40 | POS の売上 | 店舗スタッフ・顧客 | レシートの明細 | レジのたび | 店舗 | 店舗の売上を記録する |
| TR-50 | 勤怠の締め | 従業員・労務担当 | 勤務実績・残業・休暇 | 月次の締め | 全拠点 | 給与を計算する |
| TR-51 | 給与の確定 | 労務担当 | 給与・法定福利費 | 月次 | 本社 | 人件費を会計に載せる |
| TR-52 | 評価 | 上長・人事 | 評価結果 | 期ごと | 全拠点 | 処遇を決める |
| TR-60 | 仕訳の計上 | 会計（自動）・経理 | 仕訳 | 各アプリの確定を受けて | 本社 | 帳簿をつける |
| TR-61 | 入金・消込 | 経理 | 入金と請求の突き合わせ | 入金のたび | 本社 | 売掛を消す |
| TR-62 | 経費精算 | 従業員 | 経費の申請・精算 | 随時 | 全拠点 | 立替を払う |
| TR-70 | 伝票の連結 | 自動 | 元の伝票 ↔ 先の伝票 | 確定イベントのたび | — | 受注から仕訳まで辿る |
| TR-71 | 採番 | 自動 | 全社 ID・伝票番号 | 登録のたび | — | 番号を重複させない |
| TR-72 | 承認の受付 | 申請者・承認者 | 申請と承認経路（組織から決まる） | 申請のたび | 全拠点 | 職務分離・統制 |
| TR-73 | 操作の記録 | 自動 | 誰が・いつ・何をしたか | 操作のたび | — | 監査・電子帳簿保存法の訂正削除履歴 |

#### 5.4.2 発生元・連携先・頻度と判定

| ID | 発生元 | 連携先 | 記録と連携のしかた | 頻度 | 許容する遅れ | 区分 | 方式 |
|---|---|---|---|---|---|---|---|
| TR-01 | 販売・店舗・生産 | ハブ（在庫） | 参照 | 多い（書き込みより多い） | **即時** | 共通（§3.3 の I13 を読む） | **同期 API（参照）**。[システム構成](02-system.md) §3 の配信方式の段階 1 では `hub` スキーマの直接読みでもよい（どちらにするかは Q-33: 配信方式） |
| TR-02 | 販売・店舗・生産 | ハブ（在庫） | 更新 | 多い。人気の品目に同時に集中 | **即時** | 共通（I14。置き場所は未決〈N5: 引当をどのサービスが行うか〉。ここではハブに置く前提） | **同期 API（更新）** |
| TR-03 | 販売・購買・生産・店舗 | ハブ（在庫） | 追記のみ（データの置き場所と管理 §2.3） | 多い | **即時** | 共通（I13） | **同期 API（記録）** |
| TR-04 | 購買・生産 | ハブ（在庫） | 追記（TR-03 と同じ記録に付ける） | 中 | **即時** | 共通（I4・仮） | **同期 API（記録）** |
| TR-10 | 販売 | 生産（計画）・ハブ（連結） | 販売に記録し、確定をイベントで出す | 多い | 分 | 個別（P15） | イベント |
| TR-11 | 販売 | 会計・ハブ（連結）。在庫は TR-03 | 同上 | 多い | 分 | 個別（P15） | イベント |
| TR-12 | 販売 | 会計 | 仕訳ゲートウェイ経由 | 中 | 時間 | 個別（P15） | イベント |
| TR-13 | 販売（使う）・会計（入金で戻す。TR-61） | ハブ（与信） | 使うときは同期で更新、戻すときは入金のイベント | 中 | **即時**（使うとき） | **共通の候補**（§3.3 では P12 与信限度が個別・販売） | **同期 API（更新）** |
| TR-20 | 購買 | ハブ（連結）・会計 | 購買に記録し、確定をイベントで出す | 中 | 時間 | 個別（P16） | イベント |
| TR-21 | 購買 | 会計。在庫は TR-03 | 同上 | 中 | 時間 | 個別（P16） | イベント |
| TR-30 | 生産 | 会計。引当・在庫は TR-02・TR-03 | 原価は締めでイベント | 中 | 日次以降 | 個別（I15） | イベント（締め） |
| TR-31 | 生産 | 購買 | 定時の処理で渡す | 少（まとめて） | 日次以降 | 個別 | 定時の処理 |
| TR-40 | 店舗 | 会計（集計）。在庫は TR-03 | 店舗に記録し、集計をイベントで出す | 多い | 時間 | 個別（I16） | イベント |
| TR-50 | HCM（勤怠。群の扱いは Q-39 で未決） | HCM（給与） | 締めで渡す | 中 | 日次以降 | 個別（O18。HCM の中） | 定時の処理 |
| TR-51 | HCM | 会計 | 仕訳ゲートウェイ経由 | 少 | 日次以降 | 個別（O18） | イベント |
| TR-52 | HCM | 出ない | HCM の中 | 少 | — | 個別のみ | — |
| TR-60 | 仕訳ゲートウェイ | 会計 | イベントを受けて記録（システム構成 §2.1 規則 1） | 多い | 時間 | 個別（X12） | イベント |
| TR-61 | 会計 | 販売（請求の状態）・ハブ（与信を戻す） | 確定をイベントで出す | 中 | 時間 | 個別 | イベント |
| TR-62 | 経費（群の分け方は Q-39） | 会計 | 仕訳ゲートウェイ経由 | 中 | 時間 | 個別 | イベント |
| TR-70 | 全アプリ | ハブ（連結） | 確定イベントから作る（追記のみ） | 多い | 分 | 共通（X8） | イベント |
| TR-71 | 全アプリ | ハブ | 更新 | 多い | **即時** | 共通（システム構成 §2） | **同期 API** |
| TR-72 | 全アプリ | ハブ（承認） | 更新 | 中 | **即時**（受付） | **共通の候補**（§3.3 では O15 承認経路が要判断。N3: 承認を共通の仕組みにするか） | **同期 API** |
| TR-73 | 全アプリ | ハブ（記録） | 追記 | 多い | 分 | **共通の候補（§3.3 の 63 件に無い）** | イベント |

> **「頻度」は業務の性質からの想定**（[確認事項一覧](../verification-items.md) の AR-05-16）。同期 API の性能の要求は、テナントあたりの件数とピーク時の同時実行数で決まる。

---
### 5.5 仕分けの結果

| 区分 | 件数 | 取引（ID） | 方式 |
|---|---|---|---|
| **共通** | **6** | 在庫の照会・引当・移動・ロット（TR-01〜04）、伝票の連結（TR-70）、採番（TR-71） | 即時の 5 件は同期 API、TR-70 はイベント |
| **共通の候補** | **3** | TR-13 与信、TR-72 承認、TR-73 操作の記録 | 即時の 2 件は同期 API、TR-73 はイベント |
| 個別（連携あり） | 13 | TR-10〜12、TR-20・21、TR-30・31、TR-40、TR-50・51、TR-60〜62 | イベント 11、定時の処理 2 |
| 個別のみ | 1 | TR-52 | — |
| **計** | **23** | | **同期 API 7 / イベント 13 / 定時の処理 2 / なし 1** |

**§3（マスタの仕分け）との違い**

| 取引 | §3 での扱い | §5 での扱い | 理由 |
|---|---|---|---|
| TR-01〜04・70 | 共通トランザクション 4 件（I4・I13・I14・X8） | そのまま共通（TR-02〜04、TR-70）。I13 を「読む」側を TR-01 として分けた | 参照と更新で、API の性質（性能・止まったときの影響）が違うため |
| TR-71 | 採番は [システム構成](02-system.md) §2 の同期 API | 共通（TR-71） | §3.3 の表はエンティティの一覧で、採番は取引の側で拾った |
| TR-13 | P12 与信限度は個別（販売。会計は読むだけ） | **与信の消費（使った額）を共通の候補に**（TR-13） | 限度額（ルール）と使った額で、書くアプリが違う（下の箇条） |
| TR-72 | O15 承認経路は個別（要判断。N3） | 承認の受付を共通の候補に（TR-72） | N3（共通の承認の仕組みを作るか）と同じ問い。**N3 で決める** |
| TR-73 | — | 操作の記録を共通の候補に（TR-73） | §3.3 の 63 件に無い。監査と電子帳簿保存法の訂正削除履歴で、全アプリが書く（共通にするかは N22） |

**与信を共通の候補にした理由**

- 限度額（ルール）は販売が決めるが、使った額は受注（販売）で増え、入金（会計）で減る
- **会計が「読むだけ」という §3.3 の判定と食い違う**ため、限度と消費を分けて持つかを、与信の消費と操作の記録を共通にするか（N22）で決める

**会計へ渡す取引はすべてイベント。** 仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路という [システム構成](02-system.md) §2.1 規則 1 を変えていない。

---
### 5.6 取引テーブルの項目と汎化（素案）

#### 5.6.1 なぜ汎化するか

取引は 23 件（§5.4）あり、アプリごとにテーブルを作ると、**同じ意味の列が別の名前・別の型で増えていく**（例: 受注日・発注日・出荷日・計上日）。データ HUB（[データの置き場所と管理](05-data-future.md) §1.0）で全社の取引を 1 か所に集めるとき、列の意味が揃っていないと、集めたあとで読み替えの表が要る。そこで、**7W2H（§5.2）で列の組を決め、上ほど汎化、下ほど個別**の 3 段で揃える。

**図 A-22** 取引テーブルの汎化（素案）

上から、共通の取引ヘッダ・明細、4 つの種類、各アプリの個別の表の順に読むデータモデル図（ER 図）。三角の付いた線は「下の表は上の表の列をすべて持つ」、鳥の足は 1 対 多を表す。

<!-- diagram:a-22 -->

<svg viewBox="0 -28 1084 902" role="img" aria-label="取引テーブルの汎化の素案の ER 図。上は汎化した取引で、取引ヘッダ（取引 ID・テナント・種類・Who・When・Where・Why・状態。直さず追記）と取引明細（What・FromWhere・ToWhere・How はお金以外の量・How much はお金）が 1 対 多。残高は取引の集計、伝票の連結は元と先の取引を結ぶ。中の段は約定・移動・金銭・記録の 4 種で、上の列を引き継ぎ固有の列を足す。下は各アプリの個別の表 18 件で、約定は受注・発注・引当・与信の消費、移動は在庫の移動・出荷・受入・製造の実績、金銭は請求・入金と消込・経費精算・給与・仕訳・POS の売上、記録は勤怠・承認・操作の記録・評価。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aTXM" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bTXM" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="834" height="204" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="0" y="376" width="256" height="268" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="276" y="376" width="256" height="268" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="552" y="376" width="256" height="384" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <rect x="828" y="376" width="256" height="268" rx="4" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1.2"/>
  <path d="M380 92 L470 92" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M824 60 L868 60" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aTXM)"/>
  <path d="M128 248 L128 226 L417 226 L417 204" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M404 248 L404 226 L417 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M680 248 L680 226 L417 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M956 248 L956 226 L417 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M128 376 L128 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M404 376 L404 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M680 376 L680 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M956 376 L956 339" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="12" y="21" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">取引 — すべての取引が持つ列の組（7W2H）。汎化（共通の型・論理）の素案</text>
  <rect x="10" y="32" width="370" height="148" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="11" y="33" width="368" height="25" rx="3" fill="var(--bg2)"/><line x1="10" y1="58" x2="380" y2="58" stroke="var(--muted)" stroke-width="1"/>
  <text x="195" y="50" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引ヘッダ（1 件の取引に 1 行）</text>
  <text x="19" y="76" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">取引 ID（全社 ID）・テナント・取引の種類</text>
  <text x="19" y="95" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Who 当事者（起票者・承認者・取引先）と役割</text>
  <text x="19" y="114" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">When 発生日時・計上日・基準日</text>
  <text x="19" y="133" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Where 拠点・倉庫・店舗・チャネル</text>
  <text x="19" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Why 事由（区分・理由）・元の取引</text>
  <text x="19" y="171" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">状態（未確定 → 確定 → 取消）。直さず追記</text>
  <rect x="470" y="32" width="354" height="129" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="471" y="33" width="352" height="25" rx="3" fill="var(--bg2)"/><line x1="470" y1="58" x2="824" y2="58" stroke="var(--muted)" stroke-width="1"/>
  <text x="647" y="50" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取引明細（1 件の取引に複数行）</text>
  <text x="479" y="76" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">What 品目・サービス</text>
  <text x="479" y="95" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">FromWhere 移動元（場所・口座・相手）</text>
  <text x="479" y="114" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ToWhere 移動先（場所・口座・相手）</text>
  <text x="479" y="133" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">How 数量・単位・時間（お金以外の量）</text>
  <text x="479" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">How much 金額・単価・税・通貨（お金）</text>
  <text x="425" y="85" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">1 対 多</text>
  <path d="M387 98 L387 86" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M470 86 L460 92 L470 98" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="868" y="32" width="216" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="976" y="61.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">残高（取引の集計）</text>
  <text x="976" y="78.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫・売掛・与信の残り・休暇の残</text>
  <text x="976" y="95.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引から計算し、直接は書かない</text>
  <rect x="868" y="126" width="216" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="976" y="152.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">伝票の連結（X8）</text>
  <text x="976" y="169.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">元の取引 ↔ 先の取引</text>
  <text x="976" y="186.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注 → 出荷 → 請求 → 仕訳を辿る</text>
  <text x="851" y="53" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">集計</text>
  <text x="417" y="196" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">下の 4 種は、この列の組をそのまま引き継ぎ、種類に固有の列だけを足す</text>
  <rect x="0" y="248" width="256" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1" y="249" width="254" height="25" rx="3" fill="var(--bg2)"/><line x1="0" y1="274" x2="256" y2="274" stroke="var(--muted)" stroke-width="1"/>
  <text x="128" y="266" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">約定（約束）</text>
  <text x="9" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">相手との約束。状態が進む</text>
  <text x="9" y="311" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">主な列: Who・What・How・How much</text>
  <text x="9" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">足す列: 納期・有効期限</text>
  <rect x="276" y="248" width="256" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="277" y="249" width="254" height="25" rx="3" fill="var(--bg2)"/><line x1="276" y1="274" x2="532" y2="274" stroke="var(--muted)" stroke-width="1"/>
  <text x="404" y="266" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">移動（物の動き）</text>
  <text x="285" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">From / To が場所</text>
  <text x="285" y="311" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">主な列: What・How（数量）</text>
  <text x="285" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">足す列: ロット（I4）</text>
  <rect x="552" y="248" width="256" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="553" y="249" width="254" height="25" rx="3" fill="var(--bg2)"/><line x1="552" y1="274" x2="808" y2="274" stroke="var(--muted)" stroke-width="1"/>
  <text x="680" y="266" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">金銭（お金の動き）</text>
  <text x="561" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">From / To が勘定・口座・相手</text>
  <text x="561" y="311" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">主な列: How much</text>
  <text x="561" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">足す列: 支払期日・税区分</text>
  <rect x="828" y="248" width="256" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="829" y="249" width="254" height="25" rx="3" fill="var(--bg2)"/><line x1="828" y1="274" x2="1084" y2="274" stroke="var(--muted)" stroke-width="1"/>
  <text x="956" y="266" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">記録（実績・申請）</text>
  <text x="837" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">物もお金も動かない事実</text>
  <text x="837" y="311" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">主な列: Who・When・How（時間）</text>
  <text x="837" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">足す列: 承認の段階</text>
  <path d="M417 204 L409 216 L425 216 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="128" y="396" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">個別の表（スキーマ）</text>
  <path d="M8.0,413.0 A120.0,7.0 0 0 1 248.0,413.0 V451.0 A120.0,7.0 0 0 1 8.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M8.0,413.0 A120.0,7.0 0 0 0 248.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="128" y="434.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受注</text>
  <text x="128" y="451.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">sales・P15・TR-10</text>
  <path d="M8.0,471.0 A120.0,7.0 0 0 1 248.0,471.0 V509.0 A120.0,7.0 0 0 1 8.0,509.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M8.0,471.0 A120.0,7.0 0 0 0 248.0,471.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="128" y="492.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">発注</text>
  <text x="128" y="509.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割当（Q-31）・P16・TR-20</text>
  <path d="M8.0,529.0 A120.0,7.0 0 0 1 248.0,529.0 V567.0 A120.0,7.0 0 0 1 8.0,567.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M8.0,529.0 A120.0,7.0 0 0 0 248.0,529.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="128" y="550.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">引当</text>
  <text x="128" y="567.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub（仮。N5）・I14・TR-02</text>
  <path d="M8.0,587.0 A120.0,7.0 0 0 1 248.0,587.0 V625.0 A120.0,7.0 0 0 1 8.0,625.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M8.0,587.0 A120.0,7.0 0 0 0 248.0,587.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="128" y="608.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">与信の消費</text>
  <text x="128" y="625.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub（候補）・TR-13</text>
  <path d="M128 339 L120 351 L136 351 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="404" y="396" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">個別の表（スキーマ）</text>
  <path d="M284.0,413.0 A120.0,7.0 0 0 1 524.0,413.0 V451.0 A120.0,7.0 0 0 1 284.0,451.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M284.0,413.0 A120.0,7.0 0 0 0 524.0,413.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="404" y="434.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">在庫の移動</text>
  <text x="404" y="451.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub・I13・TR-03</text>
  <path d="M284.0,471.0 A120.0,7.0 0 0 1 524.0,471.0 V509.0 A120.0,7.0 0 0 1 284.0,509.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M284.0,471.0 A120.0,7.0 0 0 0 524.0,471.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="404" y="492.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出荷</text>
  <text x="404" y="509.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">sales・P15・TR-11</text>
  <path d="M284.0,529.0 A120.0,7.0 0 0 1 524.0,529.0 V567.0 A120.0,7.0 0 0 1 284.0,567.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M284.0,529.0 A120.0,7.0 0 0 0 524.0,529.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="404" y="550.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受入</text>
  <text x="404" y="567.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割当（Q-31）・P16・TR-21</text>
  <path d="M284.0,587.0 A120.0,7.0 0 0 1 524.0,587.0 V625.0 A120.0,7.0 0 0 1 284.0,625.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M284.0,587.0 A120.0,7.0 0 0 0 524.0,587.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="404" y="608.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">製造の実績</text>
  <text x="404" y="625.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">production・I15・TR-30</text>
  <path d="M404 339 L396 351 L412 351 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="680" y="396" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">個別の表（スキーマ）</text>
  <path d="M560.0,413.0 A120.0,7.0 0 0 1 800.0,413.0 V451.0 A120.0,7.0 0 0 1 560.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M560.0,413.0 A120.0,7.0 0 0 0 800.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="680" y="434.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">請求</text>
  <text x="680" y="451.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">sales・P15・TR-12</text>
  <path d="M560.0,471.0 A120.0,7.0 0 0 1 800.0,471.0 V509.0 A120.0,7.0 0 0 1 560.0,509.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M560.0,471.0 A120.0,7.0 0 0 0 800.0,471.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="680" y="492.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入金・消込</text>
  <text x="680" y="509.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">accounting・TR-61</text>
  <path d="M560.0,529.0 A120.0,7.0 0 0 1 800.0,529.0 V567.0 A120.0,7.0 0 0 1 560.0,567.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M560.0,529.0 A120.0,7.0 0 0 0 800.0,529.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="680" y="550.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">経費精算</text>
  <text x="680" y="567.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割当（Q-39）・TR-62</text>
  <path d="M560.0,587.0 A120.0,7.0 0 0 1 800.0,587.0 V625.0 A120.0,7.0 0 0 1 560.0,625.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M560.0,587.0 A120.0,7.0 0 0 0 800.0,587.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="680" y="608.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">給与</text>
  <text x="680" y="625.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hcm・O18・TR-51</text>
  <path d="M560.0,645.0 A120.0,7.0 0 0 1 800.0,645.0 V683.0 A120.0,7.0 0 0 1 560.0,683.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M560.0,645.0 A120.0,7.0 0 0 0 800.0,645.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="680" y="666.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳</text>
  <text x="680" y="683.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">accounting・X12・TR-60</text>
  <path d="M560.0,703.0 A120.0,7.0 0 0 1 800.0,703.0 V741.0 A120.0,7.0 0 0 1 560.0,741.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M560.0,703.0 A120.0,7.0 0 0 0 800.0,703.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="680" y="724.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">POS の売上</text>
  <text x="680" y="741.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未割当（Q-31）・I16・TR-40</text>
  <path d="M680 339 L672 351 L688 351 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="956" y="396" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">個別の表（スキーマ）</text>
  <path d="M836.0,413.0 A120.0,7.0 0 0 1 1076.0,413.0 V451.0 A120.0,7.0 0 0 1 836.0,451.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M836.0,413.0 A120.0,7.0 0 0 0 1076.0,413.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="956" y="434.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠</text>
  <text x="956" y="451.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hcm・O18・TR-50</text>
  <path d="M836.0,471.0 A120.0,7.0 0 0 1 1076.0,471.0 V509.0 A120.0,7.0 0 0 1 836.0,509.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M836.0,471.0 A120.0,7.0 0 0 0 1076.0,471.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="956" y="492.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認</text>
  <text x="956" y="509.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub（候補）・TR-72</text>
  <path d="M836.0,529.0 A120.0,7.0 0 0 1 1076.0,529.0 V567.0 A120.0,7.0 0 0 1 836.0,567.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M836.0,529.0 A120.0,7.0 0 0 0 1076.0,529.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="956" y="550.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">操作の記録</text>
  <text x="956" y="567.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub（候補）・TR-73</text>
  <path d="M836.0,587.0 A120.0,7.0 0 0 1 1076.0,587.0 V625.0 A120.0,7.0 0 0 1 836.0,625.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><path d="M836.0,587.0 A120.0,7.0 0 0 0 1076.0,587.0" fill="none" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="956" y="608.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">評価</text>
  <text x="956" y="625.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hcm・TR-52</text>
  <path d="M956 339 L948 351 L964 351 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="6" y="778" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">スキーマ名はインフラ構成 §4.1（hub は今のマスタ管理ハブ。サービス HUB・データ HUB への分け方は N27）。番号は §3.3 と §5.4。</text>
  <text x="6" y="796" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">汎化は列の名前と意味を揃える論理の汎化で、物理の表は各アプリに置く案（§5.6.3 の案 2）。1 つの汎用の表にまとめる案は採らない。</text>
  <text x="10" y="826" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50 822 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M74 822 L62 814 L62 830 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.4"/>
  <text x="80" y="826" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">汎化（下は上の列を持つ）</text>
  <path d="M242 822 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M249 828 L249 816" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M276 816 L266 822 L276 828" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="282" y="826" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">1 対 多</text>
  <path d="M344.9,816.0 A13.0,4.0 0 0 1 370.9,816.0 V828.0 A13.0,4.0 0 0 1 344.9,828.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M344.9,816.0 A13.0,4.0 0 0 0 370.9,816.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="376.88" y="826" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ハブ（hub）の表</text>
  <path d="M487.8,816.0 A13.0,4.0 0 0 1 513.8,816.0 V828.0 A13.0,4.0 0 0 1 487.8,828.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><path d="M487.8,816.0 A13.0,4.0 0 0 0 513.8,816.0" fill="none" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="519.76" y="826" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">各アプリの表</text>
  <path d="M609.8,816.0 A13.0,4.0 0 0 1 635.8,816.0 V828.0 A13.0,4.0 0 0 1 609.8,828.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="5 4"/><path d="M609.8,816.0 A13.0,4.0 0 0 0 635.8,816.0" fill="none" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="5 4"/>
  <text x="641.76" y="826" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未割当・候補</text>
  <path d="M731.76 822 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="771.76" y="826" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">集計する</text>
  <text x="1078" y="842" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="851" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="866.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="851" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="348" y="866.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="851" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="866.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="851" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="545.32" y="866.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="851" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="654.12" y="866.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="714.48" y="851" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="866.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="851" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="866.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="851" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="866.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="851" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1041.56" y="866.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
</svg>

<!-- /diagram:a-22 -->

**例: 受注の表に列の組を当てると**

| 項目 | 列の中身 |
|---|---|
| Who | 得意先（P3）・担当営業 |
| What | 品目（I3） |
| When | 受注日・納期・基準日 |
| Where | 出荷する拠点（O5）・EC |
| Why | 受注の区分（通常・返品） |
| From → To | 自社 → 得意先の納入先（P4） |
| How | 数量・単位（単位換算 I8 で換算） |
| How much | 単価・金額・消費税・通貨 |
| 固有の列 | 納期・与信の確認結果 |

#### 5.6.2 3 つの段

| 段 | 中身 | 持つ列 |
|---|---|---|
| **汎化（取引）** | すべての取引が持つ列の組。**取引ヘッダ**（1 件に 1 行）と**取引明細**（1 件に複数行） | ヘッダ: 取引 ID（全社 ID）・テナント・種類・Who・When・Where・Why・状態。明細: What・FromWhere・ToWhere・How・How much |
| **種類（4 つ）** | 振る舞いで分ける。**約定**（相手との約束。状態が進む）・**移動**（物の動き）・**金銭**（お金の動き）・**記録**（物もお金も動かない事実） | 上の列をすべて引き継ぎ、種類に固有の列だけを足す（約定: 納期・有効期限、移動: ロット、金銭: 支払期日・税区分、記録: 承認の段階） |
| **個別（各アプリのテーブル）** | 物理のテーブル。スキーマは [インフラ構成](03-infrastructure.md) §4.1 | 種類の列をすべて持ち、業務に固有の列を足す |

| 種類 | 取引（§5.4 の ID） |
|---|---|
| 約定 | 受注 TR-10・発注 TR-20・引当 TR-02・与信の消費 TR-13 |
| 移動 | 在庫の移動 TR-03・出荷 TR-11・受入 TR-21・製造の実績 TR-30 |
| 金銭 | 請求 TR-12・入金と消込 TR-61・経費精算 TR-62・給与 TR-51・仕訳 TR-60・POS の売上 TR-40 |
| 記録 | 勤怠 TR-50・承認 TR-72・操作の記録 TR-73・評価 TR-52 |

- **残高**（在庫・売掛・与信の残り・休暇の残）は**取引の集計**として計算し、直接は書かない
- **伝票の連結**（X8・TR-70）は取引どうしを結ぶ表で、取引そのものではないため 4 種に入れていない

**図に入れた取引は 18 件**で、§5.4 の 23 件のうち次の 5 件は入れていない。

- 伝票の連結（TR-70）: 上のとおり
- 在庫の照会（TR-01）と採番（TR-71）: 取引の行を作らない
- ロット・シリアルの記録（TR-04）: 移動の明細の列「ロット」として持つ
- 所要量計算の結果（TR-31）: 計画の計算結果で、約束も移動も起きていない

**迷うところが 2 つある。** 引当（TR-02）と与信の消費（TR-13）は、物は動かない「押さえ」なので約定としたが、在庫の側から見れば移動の一種とも読める。POS の売上（TR-40）はお金と物の両方が動くが、お金の受け取りを主として金銭に入れ、物の動きは在庫の移動（TR-03。§5.4.2）として別に記録する前提だ（[確認事項一覧](../verification-items.md) の AR-05-29）。

#### 5.6.3 汎化をどこまで物理に反映するか

| 案 | 中身 | 長所 | 短所 | 判定 |
|---|---|---|---|---|
| 1. 汎用の表を 1 つ | すべての取引を 1 つの表に入れ、固有の列は JSON などで持つ | 表が少ない。データ HUB に集めやすい | 固有の列の型と制約が DB で守れない（誤った値を DB で止められない）。各アプリの所有がなくなる | 採らない |
| **2. 論理で汎化・物理は個別** | 列の**名前と意味**を上の段に揃えるが、表は各アプリが持つ | アプリの所有を保てる。データ HUB には列の意味が揃った形で集まる | 揃っているかを機械で確かめる仕組みが要る（AI 駆動開発の知識 K に載せる想定） | **推す** |
| 3. 共通ヘッダ + 個別明細 | ヘッダだけを共通の表にし、明細は各アプリ | 取引の一覧と連結を 1 か所で引ける | ヘッダの表に全アプリが書くため、共通トランザクションが増える | データ HUB の側で使う候補 |

**案 1 で所有がなくなる理由**: §3.1 の個別アプリ「そのアプリだけが更新する」と、[システム構成](02-system.md) §4 の「各アプリが読み書きするのは自分のスキーマだけ」に合わない。

**推す理由**: 各アプリは自分のデータを持つ（[データの置き場所と管理](05-data-future.md) §1.0。オーナー方針）ので、物理の表は各アプリに置くのが筋だ。**データ HUB は案 3 の形（共通ヘッダ + 種類ごとの明細）で集めると、全社の取引の一覧と連結が引きやすい**と見ている（[確認事項一覧](../verification-items.md) の AR-05-30）。

---
## 6. 選択肢と、採らなかった案

### 6.1 MDM にどこまで上げるか（Q-40 の本体）

| 案 | ハブに置くもの | 長所 | 短所 | 判断 |
|---|---|---|---|---|
| 最小（ID と対応だけ） | 全社 ID とコード対応表だけ。名称や属性は各アプリ | 既存アプリの改修が最も少ない | **名称や税区分がアプリごとにずれたまま残る。** D-09（在庫を共通化）を満たせない | 採らない |
| **中（本書の案）** | ゴールデンマスタ 23 件の共通属性、共通コード、在庫と伝票の連結 | 統合の 3 要素（マスタ共有・伝票の連結・参照の整合）を満たし、アプリ固有の属性はアプリに残る | 在庫をハブに置くと、引当（I14）がどのサービスの仕事か決める必要がある | **推奨** |
| 最大（アプリの属性まで） | 品目の販売属性・生産属性、価格、部品表まで | 1 か所を見ればすべて分かる | ハブの変更がすべてのアプリに波及し、**各アプリが身動きできなくなる**（Q-40 の「上げすぎ」） | 採らない |

### 6.2 MDM の方式

一般に、MDM には「ID の対応だけを持つ」型から「すべての登録を MDM で行う」型まで、いくつかの方式があるとされる（**出典は未取得**。[確認事項一覧](../verification-items.md) の AR-04-5）。本書の案はそのうちの 2 つに当たる。

| 時期 | 方式 | 中身 |
|---|---|---|
| 移行期（B2） | **共存に近い形**: マスタの所有権は先にハブへ移す（[システム構成](02-system.md) §5）。既存アプリは自分のコードを持ち続け、コード対応表（X7）で全社 ID に結ぶ | 登録・変更はハブ経由に切り替える。既存アプリの画面からの登録をどう回すかは Q-37（既存アプリの組み込み方） |
| 移行後 | **集中**: 登録・変更はハブだけ。アプリは読む | [システム構成](02-system.md) §2.1 規則 2「マスタはハブが真」 |

### 6.3 ビジネスルールを汎用の表にするか

| 案 | 中身 | 判断 |
|---|---|---|
| 汎用の表 | 「対象・条件・値・有効期間」の 1 つの表に、価格も取引条件も部品表も入れる | **採らない。** 型と制約が DB で守れない（単価も員数も同じ文字列の列になる）。所要量計算のような重い処理が遅くなる。AI に作業させるとき、表の構造から意味が読み取れない |
| **ルールごとの専用の表** | 価格表・部品表・取引条件をそれぞれの表にする | **推奨**。汎化するのはリソースと関係だけ（§2.2） |

---
## 7. 用語

| 用語 | 本書での意味 |
|---|---|
| ゴールデンマスタ | テナントの中で「これが正しい」とする 1 件。全社 ID を持ち、ハブが正本。その 1 件に付く付帯ルール（取引条件・単位換算など。§3.1）も含める |
| MDM | マスタデータ管理。GrowthNow では、ERP と HCM が共有するデータ基盤の名前でもある（D-09） |
| ハブ | MDM の実体。`hub` スキーマとハブサービス |
| 全社 ID | ゴールデンマスタの識別子。アプリごとのコードとは別に持つ |
| 名寄せ | 別々に登録された同じ相手を、1 つの全社 ID にまとめること |
| ID 台帳 / 版 | 変わらない識別子の表 / 有効期間つきの属性の表（§2.2） |
| 共通コード | 区分・コードの一覧。名寄せは要らない |
| 共通トランザクション | 2 つ以上のアプリが書く取引・残高（在庫など）。§5.1 では、処理の途中で最新の値を読む取引も含める（§3.4 の 4 件と §5.5 の 6 件の違いはこのため） |
| 正本 | そのデータの正しい値を持つ場所。ほかの場所の値は写し |
| 7W2H | 本書では FromWhere・ToWhere と 5W2H（Who・What・When・Where・Why・How・How much）。**取引テーブルの項目（カラム）を整理する枠**（§5.2）。How much はお金、How はそれ以外の量 |
| 汎化 | 複数のテーブルに共通する列の組を、上位の型としてまとめること。下位のテーブルは上位の列をすべて持つ |
| 引当 | 受注や製造指図のために、在庫を先に押さえておくこと |
| 与信 | 取引先ごとに、代金を後払いで受けてよい上限 |

「ハブ」と「データ HUB」「サービス HUB」の対応は、[データの置き場所と管理](05-data-future.md) §1.0 にある。

---
## 関連

- [アーキテクチャ全体像](00-overview.md) — 製品構成（業務アプリと 2 つの HUB）
- [システム構成](02-system.md) — 正本・連携の規則・既存アプリの組み込み方
- [インフラ構成](03-infrastructure.md) — スキーマの割り当て
- [未決事項台帳](../open-questions.md) — Q-40 ほか
- [ERP 入門「マスタと履歴」](../basics/03-master-rireki.md)
- [成果物一覧](../requirements-deliverables.md) — C-4 概念データモデル
- [データの置き場所と管理](05-data-future.md) — 2 つの HUB・スキーマ・読み書きの経路
- [データの意味の管理](13-data-meaning.md) — 本書の仕分けをカタログ（意味の台帳）にどう載せるか
