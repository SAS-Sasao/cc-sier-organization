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

<svg viewBox="0 -28 1084 690" role="img" aria-label="文書の立ち位置。左から、入力と計画、事前整理で作る設計の文書、要件定義から先の文書。下はどの段階でも使う文書。太い枠がこの文書" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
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

1. **63 のエンティティを、5 段 × 4 列の枠に並べた**（§2）。横は自社組織・取引先・品目に「横断」を足した 4 列、縦はリファレンス・リソース・関係・ビジネスルール・トランザクションの 5 段
2. **仕分けは 4 区分にした**（§3）。ゴールデンマスタ **23**、共通コード **14**、共通トランザクション **4**、個別アプリ **21**（ほか MDM の外 1）
3. **ゴールデンマスタはリソースと関係の段に集まり、ビジネスルールの段はほとんど個別アプリに残る。** 価格・部品表・給与規程のように 1 つのアプリの業務処理と一体のものは、MDM に上げると各アプリが身動きできなくなるため
4. **判定の基準は「2 つ以上のアプリが、業務の処理中に同じ値を使うか」。照会・表示や分析だけで使うものは数えない。** 分析は分析基盤（Q-32: DWH を何にするか）で全社 ID を使って結べばよく、そのために MDM へ上げると上げすぎになる
5. **1 つのエンティティを縦に割る**（§4）。品目なら、全社 ID と共通属性はハブ、販売属性は販売管理、部品表は生産管理に置き、全社 ID で結ぶ
6. アーキテクチャに当てはめると、**システム構成・インフラ構成と食い違う点が 5 つ**見つかった（[データの置き場所と管理](05-data-future.md) §2.4）。とくに、全テナントで共通の税率・通貨を置く場所がまだない

**取引（§5）**

7. **取引を 23 件洗い出した**（§5.4）。**7W2H は取引の一覧表の列ではなく、取引テーブルの項目（カラム）を整理する枠に使う**（§5.2・§5.6。オーナー方針）。How much はお金、How はそれ以外の「どのくらい」（数量・時間）
8. **仕分けの結果は、共通 6・共通の候補 3・個別 14**（個別のうち 1 件は他のアプリに出ない）。共通の 6 件は、§3.4 の共通トランザクション 4 件（在庫の移動・引当・ロット・伝票の連結）に、在庫の照会（読む側）と採番（[システム構成](02-system.md) の同期 API）を足したもの。共通の候補は与信・承認・操作の記録で、与信と承認は §3 では個別（P12・O15）だが、複数のアプリが処理の途中で使うため候補にした（§5.5）
9. **リアルタイムかどうかは、許容する遅れの時間で線を引く**（オーナー方針）。「即時（操作の応答の中・目安 1 秒）／分／時間／日次以降」の 4 段に分け、**即時の 7 件だけを同期 API** にする（§5.3。線の位置は案、N20: リアルタイムの線をどこに引くか）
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
- **トランザクションを入れた理由**: D-09（製品の括り方）で「MDM にはトランザクションも含む（例: 在庫）」と決まっている。マスタだけの表にすると、在庫の置き場所（Q-40: MDM にどこまで上げるか）が表から消える
- **D-09 の読み方**: D-09 は「ERP と HCM が共有するものが MDM」と定めている。その例の在庫は ERP の中の 3 アプリ（販売・生産・店舗）が共有するものなので、本書は **ERP の中のアプリどうしで共有するもの（品目など）も MDM に含める**と解釈している（未確認）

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

**ゴールデンマスタはテナントごとに作る。** 名寄せはテナントの中だけで行い、テナントをまたいで「同じ取引先だ」と結ぶことはしない（顧客のデータを他社の処理に使わないため。**推奨で、Q-03（マルチテナントの分離水準）/ Q-36（顧客 A だけ昨日に戻すか）に依存**）。

**製品標準 + テナント追加のコードは 2 か所に分けて置く**（推奨）。標準は製品共通の置き場所（[データの置き場所と管理](05-data-future.md) §2.4 の食い違い 1。案 a なら `ref`）に置き、テナントが足した分だけをハブに置く。テナントを作るときに標準をハブへ写すことはしない（写すと、標準の改定を全テナントへ配り直すことになるため）。§3.3 の「置き場所（正本）」の列で「製品共通 + ハブ」と書いたものがこれに当たる。

---
## 2. 汎化したデータモデル

### 2.1 全体の配置

<!-- diagram:a-04 -->

<svg viewBox="0 0 1244 532" role="img" aria-label="汎化したデータモデルの全体配置を ER 風に描いた図。横は自社組織・取引先・品目・横断の 4 列、縦はリファレンス・リソース・関係・ビジネスルール・トランザクションと残高の 5 段。63 のエンティティのうち 57 件を 35 の箱にまとめ、参照の向きを矢印で示した（鳥の足が多の側）。会社と取引先はどちらも法人を指す（推奨案 N2）。組織・拠点は会社を、所属は従業員と組織を、組織×原価センタは組織と原価センタを、担当者は取引先を、取引口座は会社と取引先を、取引条件は取引口座を指す。品目×拠点は品目と拠点を、換算・在庫ルールは品目を、在庫の移動は品目×拠点を、引当は在庫を指す。伝票の連結は各アプリの伝票と在庫を結ぶ。ゴールデンマスタはリソースと関係の段に集まり、ビジネスルールの段は多くが個別アプリに残る。" style="width:100%;height:auto;min-width:min(100%,1020px);max-width:1244px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--accent2)">全社 ID を持つリソース（上）を、関係・ルール・伝票（下）が指す。ゴールデンマスタはリソースと関係の段に集まる</text>
  <rect x="119" y="38" width="366" height="26" rx="7" fill="var(--bg3)" stroke="var(--border2)"/><text x="302.0" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">自社組織</text>
  <rect x="491" y="38" width="242" height="26" rx="7" fill="var(--bg3)" stroke="var(--border2)"/><text x="612.0" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">取引先</text>
  <rect x="739" y="38" width="242" height="26" rx="7" fill="var(--bg3)" stroke="var(--border2)"/><text x="860.0" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">品目</text>
  <rect x="987" y="38" width="242" height="26" rx="7" fill="var(--bg3)" stroke="var(--border2)"/><text x="1108.0" y="55" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">横断</text>
  <rect x="14" y="74" width="1218" height="52" rx="8" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="22" y="104.0" font-size="11" font-weight="700" fill="var(--text)">リファレンス</text>
  <rect x="14" y="132" width="1218" height="124" rx="8" fill="none" stroke="var(--border)"/>
  <text x="22" y="198.0" font-size="11" font-weight="700" fill="var(--text)">リソース</text>
  <rect x="14" y="262" width="1218" height="62" rx="8" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="22" y="297.0" font-size="11" font-weight="700" fill="var(--text)">関係</text>
  <rect x="14" y="330" width="1218" height="62" rx="8" fill="none" stroke="var(--border)"/>
  <text x="22" y="358.0" font-size="10.5" font-weight="700" fill="var(--text)">ビジネス</text><text x="22" y="372.0" font-size="10.5" font-weight="700" fill="var(--text)">ルール</text>
  <rect x="14" y="398" width="1218" height="62" rx="8" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="22" y="426.0" font-size="10.5" font-weight="700" fill="var(--text)">トランザク</text><text x="22" y="440.0" font-size="10.5" font-weight="700" fill="var(--text)">ション・残高</text>
  <line x1="480" y1="70" x2="480" y2="464" stroke="var(--border2)" stroke-dasharray="2 5" opacity=".7"/>
  <line x1="728" y1="70" x2="728" y2="464" stroke="var(--border2)" stroke-dasharray="2 5" opacity=".7"/>
  <line x1="976" y1="70" x2="976" y2="464" stroke="var(--border2)" stroke-dasharray="2 5" opacity=".7"/>
  <path d="M348,163 L370,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/>
  <path d="M496,163 L474,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/>
  <path d="M224,163 L246,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="233.0" y1="163.0" x2="224.0" y2="168.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="233.0" y1="163.0" x2="224.0" y2="163.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="233.0" y1="163.0" x2="224.0" y2="158.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M290,206 L290,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="290.0" y1="197.0" x2="295.0" y2="206.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="290.0" y1="197.0" x2="290.0" y2="206.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="290.0" y1="197.0" x2="285.0" y2="206.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M174,274 L174,246" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="174.0" y1="265.0" x2="179.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="174.0" y1="265.0" x2="174.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="174.0" y1="265.0" x2="169.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M124,300 L108,300 L108,172 L122,172" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="115.0" y1="300.0" x2="124.0" y2="295.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="300.0" x2="124.0" y2="300.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="300.0" x2="124.0" y2="305.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M546,274 L546,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="546.0" y1="265.0" x2="551.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="546.0" y1="265.0" x2="546.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="546.0" y1="265.0" x2="541.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M496,300 L484,300 L484,194 L330,194 L330,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="487.0" y1="300.0" x2="496.0" y2="295.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="487.0" y1="300.0" x2="496.0" y2="300.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="487.0" y1="300.0" x2="496.0" y2="305.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M620,163 L598,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="611.0" y1="163.0" x2="620.0" y2="158.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="163.0" x2="620.0" y2="163.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="163.0" x2="620.0" y2="168.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M620,225 L574,225 L574,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="611.0" y1="225.0" x2="620.0" y2="220.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="225.0" x2="620.0" y2="225.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="225.0" x2="620.0" y2="230.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M546,342 L546,314" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/>
  <path d="M670,342 L670,296 L598,296" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><line x1="670.0" y1="333.0" x2="675.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="670.0" y1="333.0" x2="670.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="670.0" y1="333.0" x2="665.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M596,420 L608,420 L608,306 L598,306" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><line x1="605.0" y1="420.0" x2="596.0" y2="425.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="605.0" y1="420.0" x2="596.0" y2="420.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="605.0" y1="420.0" x2="596.0" y2="415.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M794,144 L794,122" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="794.0" y1="135.0" x2="799.0" y2="144.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="794.0" y1="135.0" x2="794.0" y2="144.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="794.0" y1="135.0" x2="789.0" y2="144.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M868,163 L846,163" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="859.0" y1="163.0" x2="868.0" y2="158.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="859.0" y1="163.0" x2="868.0" y2="163.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="859.0" y1="163.0" x2="868.0" y2="168.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M794,274 L794,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="794.0" y1="265.0" x2="799.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="794.0" y1="265.0" x2="794.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="794.0" y1="265.0" x2="789.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M760,274 L760,254 L320,254 L320,246" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="760.0" y1="265.0" x2="765.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="760.0" y1="265.0" x2="760.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="760.0" y1="265.0" x2="755.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M900,274 L900,228 L832,228 L832,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="900.0" y1="265.0" x2="905.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="900.0" y1="265.0" x2="900.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="900.0" y1="265.0" x2="895.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M744,361 L732,361 L732,172 L742,172" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="735.0" y1="361.0" x2="744.0" y2="356.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="735.0" y1="361.0" x2="744.0" y2="361.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="735.0" y1="361.0" x2="744.0" y2="366.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M422,274 L422,246" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="422.0" y1="265.0" x2="427.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="422.0" y1="265.0" x2="422.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="422.0" y1="265.0" x2="417.0" y2="274.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M372,293 L236,293 L236,178 L226,178" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="363.0" y1="293.0" x2="372.0" y2="288.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="363.0" y1="293.0" x2="372.0" y2="293.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="363.0" y1="293.0" x2="372.0" y2="298.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M844,420 L856,420 L856,300 L846,300" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="853.0" y1="420.0" x2="844.0" y2="425.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="853.0" y1="420.0" x2="844.0" y2="420.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="853.0" y1="420.0" x2="844.0" y2="415.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M868,438 L846,438" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="859.0" y1="438.0" x2="868.0" y2="433.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="859.0" y1="438.0" x2="868.0" y2="438.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="859.0" y1="438.0" x2="868.0" y2="443.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M1042,448 L1042,456 L560,456 L560,450" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="1042.0" y1="457.0" x2="1037.0" y2="448.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1042.0" y1="457.0" x2="1042.0" y2="448.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1042.0" y1="457.0" x2="1047.0" y2="448.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M800,456 L800,450" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/>
  <path d="M1166,342 L1166,122" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><line x1="1166.0" y1="333.0" x2="1171.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1166.0" y1="333.0" x2="1166.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1166.0" y1="333.0" x2="1161.0" y2="342.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M1216,429 L1228,429 L1228,101 L1218,101" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><line x1="1225.0" y1="429.0" x2="1216.0" y2="434.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1225.0" y1="429.0" x2="1216.0" y2="429.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="1225.0" y1="429.0" x2="1216.0" y2="424.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M150,144 C150,122 198,122 198,142" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><text x="174" y="118" text-anchor="middle" font-size="8.8" fill="var(--muted)">親子 O12</text>
  <path d="M506,182 C506,204 530,204 530,184" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><text x="518" y="214" text-anchor="middle" font-size="8.8" fill="var(--muted)">P8</text>
  <rect x="248" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="298.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">役職・組織種別</text><text x="298.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">O1・O2</text>
  <rect x="372" y="82" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="422.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">雇用区分</text><text x="422.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">O3（HCM）</text>
  <rect x="496" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="546.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引先区分・締め</text><text x="546.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">P1・P2</text>
  <rect x="744" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="794.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">品目区分・分類</text><text x="794.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">I1・I2</text>
  <rect x="992" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="1042.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">通貨・税・単位・暦</text><text x="1042.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">X1〜X5</text>
  <rect x="1116" y="82" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="1166.0" y="98" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">勘定科目</text><text x="1166.0" y="112" text-anchor="middle" font-size="8.6" fill="var(--muted)">X6</text>
  <rect x="124" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="174.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">組織</text><text x="174.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">O6</text>
  <rect x="248" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="298.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">会社</text><text x="298.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">O4</text>
  <rect x="372" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" stroke-dasharray="5 3"/><text x="422.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">法人</text><text x="422.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">共通の台帳（N2）</text>
  <rect x="496" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="546.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引先</text><text x="546.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">P3</text>
  <rect x="620" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="670.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引先の拠点・口座</text><text x="670.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">P4・P5</text>
  <rect x="744" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="794.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">品目</text><text x="794.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">I3</text>
  <rect x="868" y="144" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="918.0" y="160" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">ロット・シリアル</text><text x="918.0" y="174" text-anchor="middle" font-size="8.6" fill="var(--muted)">I4</text>
  <rect x="124" y="206" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="174.0" y="222" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">従業員</text><text x="174.0" y="236" text-anchor="middle" font-size="8.6" fill="var(--muted)">O7</text>
  <rect x="248" y="206" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="298.0" y="222" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">拠点・倉庫・店舗</text><text x="298.0" y="236" text-anchor="middle" font-size="8.6" fill="var(--muted)">O5・O8・O9</text>
  <rect x="372" y="206" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="422.0" y="222" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">原価センタ</text><text x="422.0" y="236" text-anchor="middle" font-size="8.6" fill="var(--muted)">O10</text>
  <rect x="620" y="206" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="670.0" y="222" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">取引先の担当者</text><text x="670.0" y="236" text-anchor="middle" font-size="8.6" fill="var(--muted)">P6</text>
  <rect x="124" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="174.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">所属</text><text x="174.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">O13 ×組織×役職</text>
  <rect x="372" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="422.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">組織×原価センタ</text><text x="422.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">O14</text>
  <rect x="496" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="546.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引口座・役割</text><text x="546.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">P9 会社×取引先・P7</text>
  <rect x="744" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="794.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">品目×拠点</text><text x="794.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">I5（仮）</text>
  <rect x="868" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="918.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">代替・後継</text><text x="918.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">I6</text>
  <rect x="992" y="274" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="1042.0" y="290" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">コード対応表</text><text x="1042.0" y="304" text-anchor="middle" font-size="8.6" fill="var(--muted)">X7 全社 ID↔各アプリ</text>
  <rect x="124" y="342" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="174.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">承認・人事の規程</text><text x="174.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">O15〜O17 ※</text>
  <rect x="496" y="342" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="546.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">取引条件</text><text x="546.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">P11 付帯</text>
  <rect x="620" y="342" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="670.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">与信・価格・単価</text><text x="670.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">P12〜P14</text>
  <rect x="744" y="342" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="794.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">換算・在庫ルール</text><text x="794.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">I8・I9 付帯</text>
  <rect x="868" y="342" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="918.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">部品表・価格・補充</text><text x="918.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">I10〜I12</text>
  <rect x="992" y="342" width="100" height="38" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="1042.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">採番・端数処理</text><text x="1042.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">X9・X10</text>
  <rect x="1116" y="342" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="1166.0" y="358" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">仕訳の決め方</text><text x="1166.0" y="372" text-anchor="middle" font-size="8.6" fill="var(--muted)">X11</text>
  <rect x="124" y="410" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="174.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">勤怠・給与・評価</text><text x="174.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">O18</text>
  <rect x="496" y="410" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="546.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">各アプリの伝票</text><text x="546.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">P15・P16・I15・I16</text>
  <rect x="744" y="410" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="794.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">在庫の移動・残高</text><text x="794.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">I13（仮）</text>
  <rect x="868" y="410" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="918.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">引当</text><text x="918.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">I14 ※</text>
  <rect x="992" y="410" width="100" height="38" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="1042.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--text)">伝票の連結</text><text x="1042.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">X8</text>
  <rect x="1116" y="410" width="100" height="38" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="1166.0" y="426" text-anchor="middle" font-size="10.2" font-weight="700" fill="var(--muted)">仕訳・元帳</text><text x="1166.0" y="440" text-anchor="middle" font-size="8.6" fill="var(--muted)">X12</text>
  <rect x="20" y="476" width="20" height="14" rx="6" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="27" y="486.6" font-size="10" font-weight="700" fill="var(--text)"></text>
  <text x="46" y="487" font-size="10.5" fill="var(--text)">ゴールデンマスタ（ハブ）</text>
  <rect x="190" y="476" width="20" height="14" rx="6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="197" y="486.6" font-size="10" font-weight="400" fill="var(--text)"></text>
  <text x="216" y="487" font-size="10.5" fill="var(--text)">共通コード</text>
  <rect x="360" y="476" width="20" height="14" rx="6" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="367" y="486.6" font-size="10" font-weight="700" fill="var(--text)"></text>
  <text x="386" y="487" font-size="10.5" fill="var(--text)">共通トランザクション（仮）</text>
  <rect x="530" y="476" width="20" height="14" rx="6" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="537" y="486.6" font-size="10" font-weight="400" fill="var(--muted)"></text>
  <text x="556" y="487" font-size="10.5" fill="var(--text)">個別アプリ</text>
  <line x1="700" y1="483" x2="740" y2="483" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA4)"/><line x1="709.0" y1="483.0" x2="700.0" y2="488.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="709.0" y1="483.0" x2="700.0" y2="483.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="709.0" y1="483.0" x2="700.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><text x="748" y="487" font-size="10.5" fill="var(--text)">参照（鳥の足 = 多、矢印の先 = 1）</text>
  <line x1="960" y1="483" x2="994" y2="483" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#arA4)"/><text x="1002" y="487" font-size="10.5" fill="var(--text)">個別アプリからの参照（主なもの）</text>
  <text x="20" y="510" font-size="10" fill="var(--muted)">63 件のうち 57 件を 35 箱に汎化（ID は §3.3）。O12・P8 は自己参照の線、O11・P10・I7（個別）は省略、X13 は MDM の外。法人は推奨案で未決（N2）。※ 要判断。個別アプリの多くは全社 ID でハブを指すが、矢印は主なものだけ描いた</text>
</svg>

<!-- /diagram:a-04 -->

**図の読み方**: 63 件のうち 57 件を 35 個の箱にまとめ、推奨案の「法人」を 1 箱足している（ID は §3.3）。O12（組織の階層）と P8（取引先どうし）は自己参照の線、O11・P10・I7（個別）は省略、X13 は MDM の外。矢印の先が参照される側（1）、鳥の足の側が参照する側（多）。個別アプリからハブへの線は主なものだけ。**法人**の箱は §2.3 の推奨案 B（未決。N2: 自社の会社と取引先を法人の共通台帳で揃えるか）。

### 2.2 4 列に共通する型

主題が違っても、ゴールデンマスタは同じ型で作れる。

<!-- diagram:a-05 -->

<svg viewBox="0 0 1100 488" role="img" aria-label="ゴールデンマスタの共通の型。品目を例に、hub スキーマの中心に全社 ID だけを持つ ID 台帳を置く。名称や税区分などの属性は有効期間つきの版として足していき、版は ID 台帳を指す。版は区分を共通コードのコード値で持つ。関係は 2 つの ID と種類と有効期間を持ち、別の ID 台帳と結ぶ。コード対応表は各アプリのコードと全社 ID を結ぶ。販売・生産・拡張の各スキーマは、アプリだけが使う属性を持ち、版ではなく ID 台帳を外部キーで指す。ハブには品目 1 件に付く付帯ルール（単位換算・在庫の管理ルール）だけを置き、価格表や部品表は各アプリの専用の表にする。" style="width:100%;height:auto;min-width:min(100%,902px);max-width:1100px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <rect x="16" y="44" width="1068" height="262" rx="12" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="30" y="64" font-size="11.5" font-weight="700" fill="var(--accent)">hub スキーマ — ゴールデンマスタ（品目の例）</text>
  <rect x="16" y="326" width="1068" height="146" rx="12" fill="none" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="30" y="346" font-size="11.5" font-weight="700" fill="var(--text)">各アプリのスキーマ — アプリだけが使う属性</text>
  <text x="20" y="28" font-size="12.5" font-weight="700" fill="var(--accent2)">変わらない ID 台帳を中心に置き、変わるもの（版・関係）と区分（共通コード）を外に出す</text>
  <rect x="40" y="92" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="140.0" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">コード対応表</text><text x="140.0" y="135" text-anchor="middle" font-size="10" fill="var(--text)">販売の商品コード ↔ 全社 ID</text><text x="140.0" y="151" text-anchor="middle" font-size="9.5" fill="var(--muted)">移行期は必須</text>
  <rect x="310" y="92" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="410.0" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">ID 台帳</text><text x="410.0" y="135" text-anchor="middle" font-size="10" fill="var(--text)">全社品目 ID・作った日・廃止した日</text><text x="410.0" y="151" text-anchor="middle" font-size="9.5" fill="var(--muted)">中身は変えない</text>
  <rect x="602" y="80" width="200" height="70" rx="10" fill="var(--bg3)" stroke="var(--border2)"/>
  <rect x="596" y="86" width="200" height="70" rx="10" fill="var(--bg3)" stroke="var(--border2)"/>
  <rect x="590" y="92" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="690.0" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">版</text><text x="690.0" y="135" text-anchor="middle" font-size="10" fill="var(--text)">名称・基準単位・税区分・JAN</text><text x="690.0" y="151" text-anchor="middle" font-size="9.5" fill="var(--muted)">有効期間 4/1〜（版を足していく）</text>
  <rect x="860" y="92" width="200" height="70" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1" filter="url(#shA5)"/><text x="960.0" y="116" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">共通コード</text><text x="960.0" y="135" text-anchor="middle" font-size="10" fill="var(--text)">品目区分・単位・税区分</text><text x="960.0" y="151" text-anchor="middle" font-size="9.5" fill="var(--muted)">区分の名前が変わっても版は直さない</text>
  <path d="M240,127 H306" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <text x="273" y="120" text-anchor="middle" font-size="9.5" fill="var(--muted)">対応</text>
  <path d="M590,127 H514" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <text x="552" y="120" text-anchor="middle" font-size="9.5" fill="var(--muted)">ID を持つ</text>
  <path d="M790,127 H856" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <text x="823" y="120" text-anchor="middle" font-size="9.5" fill="var(--muted)">コード値</text>
  <rect x="590" y="206" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="690.0" y="230" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">関係</text><text x="690.0" y="249" text-anchor="middle" font-size="10" fill="var(--text)">ID・ID・種類・有効期間</text><text x="690.0" y="265" text-anchor="middle" font-size="9.5" fill="var(--muted)">品目 × 拠点、代替品など</text>
  <rect x="860" y="206" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="960.0" y="230" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">別の ID 台帳</text><text x="960.0" y="249" text-anchor="middle" font-size="10" fill="var(--text)">拠点・組織・取引先</text><text x="960.0" y="265" text-anchor="middle" font-size="9.5" fill="var(--muted)">同じ型で作る</text>
  <path d="M590,241 H490 V166" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <path d="M790,241 H856" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <rect x="40" y="206" width="200" height="70" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA5)"/><text x="140.0" y="230" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">付帯ルール</text><text x="140.0" y="249" text-anchor="middle" font-size="10" fill="var(--text)">単位換算・在庫の管理ルール</text><text x="140.0" y="265" text-anchor="middle" font-size="9.5" fill="var(--muted)">1 件に付く値だけハブ（§3.2）</text>
  <rect x="40" y="372" width="300" height="70" rx="10" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3" filter="url(#shA5)"/><text x="190.0" y="396" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">販売（sales）</text><text x="190.0" y="415" text-anchor="middle" font-size="10" fill="var(--text)">販売単位・標準売価・販売の可否</text><text x="190.0" y="431" text-anchor="middle" font-size="9.5" fill="var(--muted)">全社品目 ID を外部キーで持つ</text>
  <rect x="390" y="372" width="300" height="70" rx="10" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3" filter="url(#shA5)"/><text x="540.0" y="396" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">生産（production）</text><text x="540.0" y="415" text-anchor="middle" font-size="10" fill="var(--text)">部品表・工順・リードタイム</text><text x="540.0" y="431" text-anchor="middle" font-size="9.5" fill="var(--muted)">全社品目 ID を外部キーで持つ</text>
  <rect x="760" y="372" width="300" height="70" rx="10" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3" filter="url(#shA5)"/><text x="910.0" y="396" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">拡張（ext）</text><text x="910.0" y="415" text-anchor="middle" font-size="10" fill="var(--text)">顧客が足した項目</text><text x="910.0" y="431" text-anchor="middle" font-size="9.5" fill="var(--muted)">全社品目 ID を外部キーで持つ</text>
  <path d="M330,372 V166" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <path d="M410,372 V166" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <path d="M790,372 V318 H455 V166" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA5)"/>
  <text x="322" y="296" text-anchor="end" font-size="9.5" fill="var(--muted)">ID 台帳を指す（版は指さない）</text>
</svg>

<!-- /diagram:a-05 -->

| 部品 | 中身 | なぜ分けるか |
|---|---|---|
| **ID 台帳** | 全社 ID と、作った日・廃止した日だけを持つ。**中身は変えない** | 他のテーブルが外部キーで指す先を、変わらないものにするため |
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

**B は推奨案で、未決**（N2: 法人の共通台帳で揃えるか）。

---
## 3. 仕分け — ゴールデンマスタか、個別アプリか

### 3.1 4 つの区分

| 区分 | 何か | 正本の置き場所 | 更新のしかた |
|---|---|---|---|
| **ゴールデンマスタ** | 2 つ以上のアプリが同じ値を使い、**同じものだと識別する必要がある**リソースと関係。および、その 1 件ごとに付く値で、アプリ間でずれると結果が食い違うもの（**付帯ルール**。§3.2） | ハブ（`hub` スキーマ） | ハブの API 経由（現行の案。登録の場所は N26: マスタを登録・変更する場所 で未決）。取引先・品目は申請と承認を通す |
| **共通コード** | 2 つ以上のアプリが使う区分・コードの一覧と、テナントに 1 つずつの設定値（端数処理・採番など）。名寄せは要らない | 製品共通はハブの外（[データの置き場所と管理](05-data-future.md) §2.4 の食い違い 1）、テナント設定はハブ | 製品共通は提供元のリリース、テナント設定は管理画面 |
| **共通トランザクション** | **2 つ以上のアプリが書く**取引・残高 | 在庫・引当・ロットなど「両方」で持つものは、即時はサービス HUB が受け、正本はデータ HUB（D-13: 両方で持つデータはデータ HUB が完全な正本）。伝票の連結（X8）はデータ HUB だけ（サービス HUB で受けるかは N27）。範囲は**仮置き（Q-40: MDM にどこまで上げるか）** | 各アプリが API で記録する（在庫・ロットはサービス HUB の API） |
| **個別アプリ** | 1 つのアプリの業務処理と一体のもの | そのアプリのスキーマ | そのアプリだけが更新する。**移行後は全社 ID を必ず持つ**（移行期の既存アプリはコード対応表 X7 で結ぶ。§6.2） |

### 3.2 判定のしかた

<!-- diagram:a-06 -->

<svg viewBox="0 0 1010 478" role="img" aria-label="ゴールデンマスタか個別アプリかの判定の流れ。2 つ以上のアプリが業務の処理中に同じ値を使わなければ個別アプリ（照会だけ・分析だけ・アプリごとに別の値は数えない）。使う場合、日々増える記録なら、2 つ以上のアプリが書くときは共通トランザクション、書かないときは個別アプリでハブには伝票の連結だけを置く。記録でない場合、名寄せが要るか、ゴールデンマスタの 1 件に付く値ならゴールデンマスタ。必要がなく、法令や標準で決まるなら製品共通の共通コード、決まらないならテナント設定の共通コード。属性ごとに同じ問いを当てる。" style="width:100%;height:auto;min-width:min(100%,828px);max-width:1010px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA6" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA6" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="28" font-size="12.5" font-weight="700" fill="var(--accent2)">最初の問いで「照会だけ・分析だけ」と「アプリごとに別の値」は数えない。数えると、ほとんどのデータがハブに上がる</text>
  <rect x="30" y="60" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="120" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">2 つ以上のアプリが</text><text x="120" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">処理中に同じ値を使うか</text>
  <rect x="280" y="60" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="370" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">日々増える記録か</text><text x="370" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">受注・在庫の移動など</text>
  <rect x="530" y="60" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="620" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">名寄せが要るか</text><text x="620" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">またはその 1 件に付く値か</text>
  <rect x="780" y="60" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="870" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">法令や標準で</text><text x="870" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">決まるか</text>
  <rect x="280" y="196" width="180" height="70" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA6)"/><text x="370" y="226" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">2 つ以上のアプリが</text><text x="370" y="246" text-anchor="middle" font-size="9.5" fill="var(--muted)">書くか（増減させるか）</text>
  <path d="M210,95 H276" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="222" y="88" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <path d="M460,95 H526" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="472" y="88" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <path d="M710,95 H776" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="722" y="88" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <path d="M370,130 V192" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="378" y="166" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <rect x="30" y="340" width="180" height="66" rx="10" fill="none" stroke="var(--muted)" stroke-width="1.1" stroke-dasharray="4 3"/><text x="120" y="368" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">個別アプリ</text><text x="120" y="387" text-anchor="middle" font-size="9.5" fill="var(--muted)">そのアプリのスキーマ（全社 ID は持つ）</text>
  <rect x="280" y="340" width="180" height="66" rx="10" fill="color-mix(in srgb,var(--warn) 22%,var(--bg2))" stroke="var(--warn)" stroke-width="1.5"/><text x="370" y="368" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">共通トランザクション</text><text x="370" y="387" text-anchor="middle" font-size="9.5" fill="var(--muted)">ハブ（仮。Q-40）例: 在庫</text>
  <rect x="530" y="340" width="180" height="66" rx="10" fill="color-mix(in srgb,var(--accent) 26%,var(--bg2))" stroke="var(--accent)" stroke-width="1.6"/><text x="620" y="368" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ゴールデンマスタ</text><text x="620" y="387" text-anchor="middle" font-size="9.5" fill="var(--muted)">ハブ。申請と承認で更新</text>
  <rect x="780" y="196" width="180" height="66" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="870" y="224" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">共通コード（製品共通）</text><text x="870" y="243" text-anchor="middle" font-size="9.5" fill="var(--muted)">提供元が全テナントへ配る</text>
  <rect x="780" y="340" width="180" height="66" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.1"/><text x="870" y="368" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">共通コード（テナント設定）</text><text x="870" y="387" text-anchor="middle" font-size="9.5" fill="var(--muted)">ハブ。顧客が管理画面で設定</text>
  <path d="M90,130 V336" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="98" y="240" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <path d="M280,231 H160 V336" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="266" y="224" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <text x="168" y="300" font-size="9" fill="var(--muted)">ハブには伝票の連結だけ</text>
  <path d="M370,266 V336" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="378" y="306" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <path d="M620,130 V336" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="628" y="240" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <path d="M870,130 V192" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="878" y="166" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">はい</text>
  <path d="M960,95 H988 V373 H964" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA6)"/><text x="992" y="240" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent2)">いいえ</text>
  <rect x="20" y="424" width="970" height="38" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="447" font-size="10.5" fill="var(--text)">1 つのエンティティを丸ごと仕分けるのではない。<tspan font-weight="700">属性ごとに同じ問いを当てる</tspan>（品目なら、税区分はゴールデン・部品表は個別。§4）</text>
</svg>

<!-- /diagram:a-06 -->

| 問い | なぜこの問いか |
|---|---|
| **処理中に共有するか** | 2 つ以上のアプリが、業務の処理中に同じ値を使うか。1 つのアプリしか使わないなら、ハブに置く理由が無い。**照会・表示だけ、分析だけで使うものは数えない**（照会は持ち主のアプリの API で読めばよく、分析は分析基盤で全社 ID を使って結べる）。**アプリごとに別の値を持つものも数えない** |
| 日々増える記録か | マスタとトランザクションで、置き方も更新の頻度も違う |
| 2 つ以上のアプリが書くか | 在庫のように複数のアプリが増減させるものは、どれか 1 つの中に置けない（D-09） |
| **同一と識別するか** | 同じものだと識別する必要があるか。またはその 1 件ごとに付く値か。取引先・品目・従業員は、アプリごとにコードが違っても「同じ相手」と分かる必要がある。品目の単位換算のように**ゴールデンマスタの 1 件に付く値**も、同じ値で計算しないと食い違うので一緒に置く。区分のコード表やテナントに 1 つの設定値は、分かれば足りる |
| 法令や標準で決まるか | 決まるなら製品が全テナントへ配る。決まらないなら顧客の設定 |

**2 つ以上のアプリが関わるのに、個別にしたもの（7 件）**

| # | エンティティ | 関わるアプリ | 個別にした理由 |
|---|---|---|---|
| O15 | 承認経路 | 全アプリ | **要判断**。共通の承認の仕組みを作るかで変わる（N3） |
| P6 | 取引先の担当者 | 販売・購買 | 営業の窓口と購買の窓口は別の人で、**同じ値を使わない** |
| P12 | 与信限度 | 販売（会計は照会） | 決めて判定に使うのは販売だけ。会計は**照会するだけ**なので販売の API で読む |
| P14 | 仕入・外注の単価と条件 | 購買・生産 | 購買が対象なら購買が持ち、生産は照会するだけ。対象外なら生産だけが使う（**Q-31 次第**） |
| I7 | 取引先の品番 | 販売・購買 | 得意先品番は販売、仕入先品番は購買が持ち、**値が別** |
| I10 | 販売価格・価格表 | 販売・店舗 | 販売の価格表と店舗の売価は**別の値**（§4.1） |
| I12 | 生産・補充の条件 | 生産・店舗 | 生産の条件（リードタイム・ロット）と店舗の補充の条件は**別の値** |

**ルールの段で、ゴールデンにしたもの（3 件）**

| # | エンティティ | 付く先 | ゴールデンにした理由 |
|---|---|---|---|
| P11 | 取引条件 | 取引口座（P9） | 販売の請求と会計の債権で締め日・支払日がずれると、入金の予定が合わなくなる（**推奨。N4: 取引条件をハブに置くか**） |
| I8 | 単位換算 | 品目（I3） | 販売で 1 箱と数えたものを在庫で何個と数えるかがずれると、在庫が合わなくなる |
| I9 | 在庫の管理ルール | 品目（I3） | 在庫を共通に置く場合（仮）、ロット・期限の扱いは在庫と一体 |

**同じルールの段でも、X9 採番の規則と X10 税の端数処理は共通コード（テナント設定）にした。** 1 件ごとに付く値ではなく、テナントに 1 つの設定だからだ。

### 3.3 どこで何を管理するか — エンティティ一覧（63 件）

**「ハブ」と「ゴールデンマスタ」は別の軸。**

- **ハブは置き場所。** `hub` スキーマと、それを持つハブサービス（MDM）のことで、全アプリが共有する 1 か所（[インフラ構成](03-infrastructure.md) §4.1）
- **ゴールデンマスタは、ハブに入れるものの 1 種類。** 取引先・品目・従業員のように、アプリごとにコードが違っても「同じもの」と分かる必要があるデータを、名寄せして 1 件にしたもの
- **ハブにはほかに 2 種類が入る。** 共通コード（テナント設定）と、共通トランザクション（在庫のように 2 つ以上のアプリが書く記録。「両方」で持つ在庫・引当・ロットは、即時はサービス HUB が受け、正本はデータ HUB。D-13: 両方で持つデータはデータ HUB が完全な正本。伝票の連結はデータ HUB だけ）

下の表の列で言うと、**「置き場所」が「どこで」、「区分」が「何として」**だ。

<!-- diagram:a-15 -->

<svg viewBox="0 0 1360 630" role="img" aria-label="どこで何を管理するか。置き場所は 4 つ。製品共通には法令・標準で決まるコード（通貨・国・税率・祝日）と、標準を配って顧客が足すコードの標準部分。ハブ（hub スキーマ・ハブサービス）にはゴールデンマスタ 23 件（自社組織・取引先・品目・コード対応表）、共通コード（テナント設定）、共通トランザクション（在庫の移動と残高・伝票の連結など）が入る。各アプリのスキーマには個別の 21 件（販売・購買・生産・店舗・HCM・会計）。ハブの外は認証基盤の利用者・権限。各アプリはハブの API で書き、ハブの値は読み取り専用で読む。" style="width:100%;height:auto;min-width:min(100%,1115px);max-width:1360px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA150" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA151" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA15" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">ハブは「置き場所」、ゴールデンマスタは「ハブに入れるものの 1 種類」。ハブにはほかに共通コードと共通トランザクションが入る</text>
  <rect x="20" y="36" width="210" height="516" rx="6.3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="32" y="55.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">製品共通</text>
  <text x="32" y="71.4" text-anchor="start" font-size="9.5" fill="var(--muted)">全テナント共通。当社が配る</text>
  <rect x="250" y="36" width="470" height="516" rx="12" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="262" y="55.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--info)">ハブ（hub スキーマ・ハブサービス）</text>
  <text x="262" y="71.4" text-anchor="start" font-size="9.5" fill="var(--muted)">全アプリが共有する 1 か所</text>
  <rect x="840" y="36" width="360" height="516" rx="10.8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="852" y="55.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">各アプリのスキーマ（個別）</text>
  <text x="852" y="71.4" text-anchor="start" font-size="9.5" fill="var(--muted)">そのアプリだけが書く</text>
  <rect x="1220" y="36" width="120" height="516" rx="3.6" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="1230" y="55.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">ハブの外</text>
  <rect x="32" y="88" width="186" height="120" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="125" y="123.2" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">法令・標準で決まる</text><text x="125" y="137.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">通貨 X1</text><text x="125" y="151.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">国・地域 X2</text><text x="125" y="166.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">税区分・税率 X4</text><text x="125" y="180.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">祝日 X5</text>
  <rect x="32" y="226" width="186" height="160" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="125" y="266.9" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">標準を配り、顧客が足す</text><text x="125" y="281.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">組織の種別 O2</text><text x="125" y="295.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引先の区分 P1</text><text x="125" y="309.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">締め・支払の区分 P2</text><text x="125" y="324.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">品目区分 I1</text><text x="125" y="338.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">単位 X3</text><text x="125" y="352.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">勘定科目 X6</text>
  <text x="32" y="411.4" text-anchor="start" font-size="9.5" fill="var(--muted)">置き場所は未決（N1）</text>
  <text x="32" y="427.4" text-anchor="start" font-size="9.5" fill="var(--muted)">tenant_id を持たない</text>
  <rect x="262" y="84" width="446" height="278" rx="8.34" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="274" y="101.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--info)">ゴールデンマスタ（23 件）— 名寄せして 1 件にする</text>
  <rect x="274" y="112" width="206" height="116" rx="11.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA15)"/><text x="377" y="138.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">自社組織</text><text x="377" y="152.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">会社 O4・事業所 O5</text><text x="377" y="166.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">組織 O6・階層 O12</text><text x="377" y="180.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">従業員 O7・所属 O13</text><text x="377" y="195.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">倉庫 O8・店舗 O9</text><text x="377" y="209.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">原価センタ O10・O14</text>
  <rect x="492" y="112" width="206" height="116" rx="11.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA15)"/><text x="595" y="138.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">取引先</text><text x="595" y="152.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引先 P3・拠点 P4</text><text x="595" y="166.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">銀行口座 P5</text><text x="595" y="180.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">役割 P7・関係 P8</text><text x="595" y="195.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引口座 P9</text><text x="595" y="209.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引条件 P11（付帯）</text>
  <rect x="274" y="236" width="206" height="116" rx="11.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA15)"/><text x="377" y="262.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">品目</text><text x="377" y="276.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">品目 I3</text><text x="377" y="290.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">品目 × 拠点 I5</text><text x="377" y="304.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">代替品・後継品 I6</text><text x="377" y="319.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">単位換算 I8（付帯）</text><text x="377" y="333.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">在庫の管理ルール I9（付帯）</text>
  <rect x="492" y="236" width="206" height="116" rx="11.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA15)"/><text x="595" y="283.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">横断</text><text x="595" y="297.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">コード対応表 X7</text><text x="595" y="312.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">（各アプリのコード ↔ 全社 ID）</text>
  <rect x="262" y="374" width="446" height="76" rx="7.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="485" y="401.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">共通コード（テナント設定）</text><text x="485" y="415.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">役職 O1・品目分類 I2・採番 X9・端数処理 X10・稼働日 X5</text><text x="485" y="430.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">製品標準に顧客が足した分（O2・P1・P2・I1・X3・X6）</text>
  <rect x="262" y="462" width="446" height="76" rx="7.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA15)"/><text x="485" y="489.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">共通トランザクション — 2 つ以上のアプリが書く</text><text x="485" y="503.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">在庫の移動と残高 I13・伝票の連結 X8</text><text x="485" y="518.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">ロット・シリアル I4（仮）・引当 I14（未定）</text>
  <rect x="852" y="88" width="336" height="112" rx="11.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="119.2" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">販売・購買</text><text x="1020" y="133.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">担当者 P6・担当営業 P10・与信 P12</text><text x="1020" y="147.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">価格・値引 P13・価格表 I10</text><text x="1020" y="162.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引先品番 I7・仕入単価 P14（生産も）</text><text x="1020" y="176.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">受注・出荷・請求 P15・発注・受入 P16</text>
  <rect x="852" y="210" width="336" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="236.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">生産</text><text x="1020" y="250.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">設備・作業区 O11・部品表・工順 I11</text><text x="1020" y="265.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">補充の条件 I12（店舗も）・製造指図・実績 I15</text>
  <rect x="852" y="294" width="336" height="56" rx="5.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="318.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">店舗</text><text x="1020" y="332.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">POS の売上 I16・店舗の売価（I10）</text>
  <rect x="852" y="360" width="336" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="386.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">HCM</text><text x="1020" y="400.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">雇用区分 O3・勤務体系 O16</text><text x="1020" y="415.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">給与・評価の規程 O17・勤怠・給与の記録 O18</text>
  <rect x="852" y="444" width="336" height="56" rx="5.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1020" y="468.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">会計</text><text x="1020" y="482.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">仕訳の決め方 X11・仕訳・元帳 X12（Q-39）</text>
  <text x="852" y="520.4" text-anchor="start" font-size="9.5" fill="var(--muted)">承認経路 O15 は各アプリが持つ（要判断）</text>
  <rect x="1230" y="88" width="100" height="70" rx="7" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA15)"/><text x="1280" y="119.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">認証基盤</text><text x="1280" y="133.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">利用者・権限 X13</text>
  <text x="726" y="158.9" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">書く: ハブの API</text>
  <text x="726" y="173.9" text-anchor="start" font-size="9.5" fill="var(--warn)">取引先・品目は</text>
  <text x="726" y="188.9" text-anchor="start" font-size="9.5" fill="var(--warn)">申請 → 承認</text>
  <text x="722" y="43.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--muted)">読む: 読み取り専用</text>
  <text x="20" y="578.6" text-anchor="start" font-size="10" fill="var(--muted)">青 = ゴールデンマスタ（アプリごとにコードが違っても同じものと分かる必要がある）　白 = 共通コード（区分の一覧と設定値。名寄せは要らない）　橙 = 共通トランザクション　灰 = 個別（1 つのアプリだけ）</text>
  <text x="299" y="616.4" text-anchor="middle" font-size="9.5" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置:</text>
  <rect x="586" y="604" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="628" y="616.2" text-anchor="middle" font-size="9" fill="var(--muted)">L1 利用者接点</text>
  <rect x="674" y="604" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="705" y="616.2" text-anchor="middle" font-size="9" fill="var(--muted)">入口バー</text>
  <rect x="740" y="604" width="94" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="787" y="616.2" text-anchor="middle" font-size="9" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="838" y="604" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="880" y="616.2" text-anchor="middle" font-size="9" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="926" y="604" width="96" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="974" y="616.2" text-anchor="middle" font-size="9" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="1026" y="604" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1068" y="616.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L5 データ基盤</text>
  <rect x="1114" y="604" width="82" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1155" y="616.2" text-anchor="middle" font-size="9" fill="var(--muted)">L6 分析・活用</text>
  <rect x="1200" y="604" width="74" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1237" y="616.2" text-anchor="middle" font-size="9" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1278" y="604" width="62" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1309" y="616.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">横断 3 帯</text>
  <path d="M852,140 L780,140 L780,97 L694,97" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA151)"/>
  <path d="M682,51 L852,51" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arA150)"/>
  <path d="M218,376 L240,376 L240,412 L262,412" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA150)"/>
</svg>

<!-- /diagram:a-15 -->

| 置き場所 | 入るもの（区分） | 件数 | 誰が・どう書くか | 誰が読むか |
|---|---|---|---|---|
| 製品共通 | 共通コード（法令・標準で決まる） | 3 件（X1・X2・X4）と X5 の祝日 | 当社がリリースで配る | 全アプリ |
| 製品共通 + ハブ | 共通コード（標準を配り、顧客が足す） | 6 件（O2・P1・P2・I1・X3・X6） | 標準は当社。足した分は顧客が管理画面で | 全アプリ |
| **ハブ** | **ゴールデンマスタ** | **23 件** | マスタ管理・人事・経理などが**ハブの API で**（現行の案。登録の場所は N26: マスタを登録・変更する場所 で未決）。取引先・品目は申請 → 承認 | 全アプリ（読み取り専用） |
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

取引を共通にしたあと、どこで受け・どこに置くか（サービス HUB・データ HUB・同期 API）は [データの置き場所と管理](05-data-future.md) §1 にある。

### 5.1 言葉の定義

| 言葉 | 本書での意味 |
|---|---|
| **共通トランザクション** | 2 つ以上のアプリが**書く**、または処理の途中で**最新の値を読む**取引。正本をどれか 1 つのアプリに置けない。**§3.1 の定義（2 つ以上のアプリが書く）より広く**、在庫の照会（TR-01）のように処理の途中で最新の値が無いと進めないものも含む |
| 個別トランザクション | 正本が発生元のアプリにある取引。他のアプリには、確定したあとで知らせる。[データの置き場所と管理](05-data-future.md) §1.0 のデータ HUB へは確定した取引を同期する（正本はアプリのまま。D-14）。送るのは業務ロジックの結果だけで、計算ロジックはアプリに置く（D-15） |
| **サービス HUB** | アプリ同士を直接つながずに済ませるための**中継点**（ハブ＆スポーク）。**複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通**を整理して持ち、同期 API とアプリ間のイベントの通り道を受ける（オーナー方針）。中身（在庫・引当・ロット・与信・採番・承認）は筆者の当てはめ（[データの置き場所と管理](05-data-future.md) §1.0） |
| **データ HUB** | **唯一の正式データ**（SoR）。マスタも取引も、各アプリとサービス HUB から**時間または日次で同期**して持つ（オーナー方針）。[システム構成](02-system.md) §4 の L5「データ基盤」の `hub`（データ HUB）に当たると読む（未確認） |
| SoE / SoR | System of Engagement（利用者とのやりとりの系）/ System of Record（正式な記録の系）。オーナーの「SOE 系」をこう解釈した（未確認） |
| 同期 API | 呼んだ側が結果を待つ呼び出し。在庫の引当のように、答えが無いと操作が先に進めないもの |
| イベント | 確定した事実を後から知らせる仕組み。送る側は待たない（[システム構成](02-system.md) §2） |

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

<!-- diagram:a-18 -->

<svg viewBox="0 0 1320 604" role="img" aria-label="取引を許容する遅れで 4 段に並べた図。即時（操作の応答の中、目安 1 秒）は在庫の照会・引当・移動・ロット、与信（候補）、採番、承認の受付（候補）で、同期 API。分は受注の確定・出荷の確定・伝票の連結・操作の記録（候補）でイベント。時間は請求・発注・受入・POS の売上・仕訳・入金・経費でイベント（会計へは仕訳ゲートウェイの 1 経路）。日次以降は製造原価・所要量計算・勤怠の締め・給与で、定時の処理・ファイルまたは締めのイベント。与信と承認は §3.3 では個別（P12）・要判断（N3）、操作の記録は §3.3 の 63 件に無い候補。線 1〜3 の位置は案。" style="width:100%;height:auto;min-width:min(100%,1082px);max-width:1320px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA180" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA181" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <filter id="shA18" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--info)">どれだけ遅れてよいかで線を引く。操作の中で他アプリの最新の値が要るもの（即時）だけを同期 API にする</text>
  <rect x="20" y="36" width="330" height="52" rx="5.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="2"/><text x="185" y="58.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">即時</text><text x="185" y="73.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">操作の応答の中（目安 1 秒）</text>
  <rect x="360" y="36" width="300" height="52" rx="5.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="510" y="58.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">分</text><text x="510" y="73.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">数分のうちに他で見えればよい</text>
  <rect x="670" y="36" width="300" height="52" rx="5.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="820" y="58.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">時間</text><text x="820" y="73.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">当日のうちに</text>
  <rect x="980" y="36" width="320" height="52" rx="5.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1140" y="58.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">日次以降</text><text x="1140" y="73.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">締め・計画の単位</text>
  <text x="350" y="100.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">線 1（案）</text>
  <text x="660" y="100.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">線 2（案）</text>
  <text x="970" y="100.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">線 3（案）</text>
  <rect x="30" y="110" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="126.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-01 在庫の照会</text><text x="185" y="140.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売・店舗・生産 → ハブ</text>
  <rect x="30" y="156" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="172.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-02 在庫の引当</text><text x="185" y="186.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">二重に約束しない</text>
  <rect x="30" y="202" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="218.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-03 在庫の移動</text><text x="185" y="232.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">出荷・受入・製造・販売</text>
  <rect x="30" y="248" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="264.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-04 ロット・シリアル</text><text x="185" y="278.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">移動と同じ記録に付く</text>
  <rect x="30" y="294" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA18)"/><text x="185" y="310.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-13 与信の確認・消費</text><text x="185" y="324.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">候補（§3.3 では個別 P12）</text>
  <rect x="30" y="340" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="185" y="356.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-71 採番</text><text x="185" y="370.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">全社 ID・伝票番号</text>
  <rect x="30" y="386" width="310" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA18)"/><text x="185" y="402.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-72 承認の受付</text><text x="185" y="416.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">候補（§3.3 では要判断 N3）</text>
  <rect x="370" y="110" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="510" y="126.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-10 受注の確定</text><text x="510" y="140.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売 → 生産・連結</text>
  <rect x="370" y="156" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="510" y="172.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-11 出荷の確定</text><text x="510" y="186.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売 → 会計・連結</text>
  <rect x="370" y="202" width="280" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA18)"/><text x="510" y="218.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-70 伝票の連結</text><text x="510" y="232.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">確定イベントから作る</text>
  <rect x="370" y="248" width="280" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA18)"/><text x="510" y="264.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-73 操作の記録</text><text x="510" y="278.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">共通の候補（§3.3 に無い）</text>
  <rect x="680" y="110" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="126.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-12 請求</text><text x="820" y="140.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">販売 → 会計</text>
  <rect x="680" y="156" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="172.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-20 発注</text><text x="820" y="186.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">購買 → 連結・会計</text>
  <rect x="680" y="202" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="218.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-21 受入</text><text x="820" y="232.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">購買 → 会計</text>
  <rect x="680" y="248" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="264.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-40 POS の売上</text><text x="820" y="278.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">店舗 → 会計（集計）</text>
  <rect x="680" y="294" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="310.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-60 仕訳の計上</text><text x="820" y="324.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">仕訳ゲートウェイ → 会計</text>
  <rect x="680" y="340" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="356.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-61 入金・消込</text><text x="820" y="370.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">会計 → 販売・与信</text>
  <rect x="680" y="386" width="280" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="820" y="402.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-62 経費精算</text><text x="820" y="416.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">経費 → 会計</text>
  <rect x="990" y="110" width="300" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="1140" y="126.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-30 製造の実績（原価）</text><text x="1140" y="140.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">生産 → 会計</text>
  <rect x="990" y="156" width="300" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="1140" y="172.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-31 所要量計算の結果</text><text x="1140" y="186.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">生産 → 購買</text>
  <rect x="990" y="202" width="300" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="1140" y="218.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-50 勤怠の締め</text><text x="1140" y="232.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">HCM の中（勤怠 → 給与）</text>
  <rect x="990" y="248" width="300" height="40" rx="4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA18)"/><text x="1140" y="264.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TR-51 給与の確定</text><text x="1140" y="278.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">HCM → 会計</text>
  <rect x="20" y="472" width="330" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="2.2"/><text x="185" y="494.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">同期 API（参照・更新）</text><text x="185" y="508.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">サービス HUB／ハブが受ける</text>
  <rect x="360" y="472" width="300" height="52" rx="5.2" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.4"/><text x="510" y="494.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">イベント（確定のあと）</text><text x="510" y="508.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">Outbox で送り、受け側で重複を除く</text>
  <rect x="670" y="472" width="300" height="52" rx="5.2" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.4"/><text x="820" y="494.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">イベント</text><text x="820" y="508.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">会計へは仕訳ゲートウェイの 1 経路（システム構成の規則 1）</text>
  <rect x="980" y="472" width="320" height="52" rx="5.2" fill="var(--bg)" stroke="var(--muted)" stroke-width="1.4"/><text x="1140" y="494.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">定時の処理・ファイル／締めのイベント</text><text x="1140" y="508.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">件数と合計を照合する</text>
  <text x="20" y="461.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">方式</text>
  <rect x="20" y="538" width="274" height="24" rx="2.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="157" y="553.6" text-anchor="middle" font-size="10" fill="var(--text)">共通（正本はデータ HUB。D-13）</text>
  <rect x="310" y="538" width="274" height="24" rx="2.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><text x="447" y="553.6" text-anchor="middle" font-size="10" fill="var(--text)">共通の候補（§3.3 では個別・要判断、または無い）</text>
  <rect x="600" y="538" width="274" height="24" rx="2.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="737" y="553.6" text-anchor="middle" font-size="10" fill="var(--text)">個別（正本は発生元のアプリ）</text>
  <text x="900" y="553.4" text-anchor="start" font-size="9.5" fill="var(--muted)">個別のみ（他アプリに出ない）: TR-52 評価。線の位置と各取引の置き場所は案（N20）</text>
  <text x="279" y="590.4" text-anchor="middle" font-size="9.5" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置:</text>
  <rect x="546" y="578" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="588" y="590.2" text-anchor="middle" font-size="9" fill="var(--muted)">L1 利用者接点</text>
  <rect x="634" y="578" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="665" y="590.2" text-anchor="middle" font-size="9" fill="var(--muted)">入口バー</text>
  <rect x="700" y="578" width="94" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="747" y="590.2" text-anchor="middle" font-size="9" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="798" y="578" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="840" y="590.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L3 業務アプリ</text>
  <rect x="886" y="578" width="96" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="934" y="590.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L4 サービス HUB</text>
  <rect x="986" y="578" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1028" y="590.2" text-anchor="middle" font-size="9" fill="var(--muted)">L5 データ基盤</text>
  <rect x="1074" y="578" width="82" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1115" y="590.2" text-anchor="middle" font-size="9" fill="var(--muted)">L6 分析・活用</text>
  <rect x="1160" y="578" width="74" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1197" y="590.2" text-anchor="middle" font-size="9" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1238" y="578" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1269" y="590.2" text-anchor="middle" font-size="9" fill="var(--muted)">横断 3 帯</text>
  <path d="M185,426 L185,472" fill="none" stroke="var(--info)" stroke-width="2.2" marker-end="url(#arA180)"/>
  <path d="M510,288 L510,472" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arA181)"/>
  <path d="M820,426 L820,472" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arA181)"/>
  <path d="M1140,288 L1140,472" fill="none" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arA181)"/>
</svg>

<!-- /diagram:a-18 -->

| 段 | 許容する遅れ | 例 | 方式 |
|---|---|---|---|
| **即時** | **操作の応答の中**（目安 1 秒）。他のアプリの最新の値が無いと、操作が先に進めないか、二重に約束してしまう | 在庫の引当、与信の確認、採番 | **同期 API**（サービス HUB が受ける） |
| 分 | 数分のうちに他で見えればよい | 受注の確定を生産が見る、伝票の連結 | イベント（確定のあと。Outbox で送る） |
| 時間 | 当日のうちに | 請求・仕訳・入金 | イベント（会計へは仕訳ゲートウェイの 1 経路。[システム構成](02-system.md) §2.1 規則 1） |
| 日次以降 | 締め・計画の単位 | 勤怠の締め、給与、製造原価、所要量計算 | 定時の処理・ファイル（件数と合計を照合）、または締めのイベント（会計へは仕訳ゲートウェイ経由） |

**線は 3 本。** 線 1（即時と分の間）が「同期 API にするかどうか」を分け、線 2・線 3 は使うイベントの種類と監視のしかたを分ける。

> **「1 秒」「数分」は案**（画面の応答として待てる長さが目安。N20: リアルタイムの線をどこに引くか）。線 1 を緩める（「数分」も同期 API にする）と、同期 API の数と、ハブが止まったときに止まる操作が増える。

---
### 5.4 取引の一覧

アプリの範囲は [アーキテクチャ全体像](00-overview.md) §3 の製品構成（ERP〈販売・生産・店舗・購買〉/ 会計 / HCM / 勤怠・経費・明細の 4 群と 2 つの HUB）のうち、**購買（Q-31: 購買・在庫は対象か）と、会計の群・勤怠・経費・明細の群（Q-39: 会計・勤怠・経費・明細をどの群に置くか）は仮に入れた**もの。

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

| 区分 | 件数 | ID | 方式 |
|---|---|---|---|
| **共通** | **6** | TR-01〜04、TR-70、TR-71 | 即時の 5 件は同期 API、TR-70 はイベント |
| **共通の候補** | **3** | TR-13 与信、TR-72 承認、TR-73 操作の記録 | 即時の 2 件は同期 API、TR-73 はイベント |
| 個別（連携あり） | 13 | TR-10〜12、TR-20・21、TR-30・31、TR-40、TR-50・51、TR-60〜62 | イベント 11、定時の処理 2 |
| 個別のみ | 1 | TR-52 | — |
| **計** | **23** | | **同期 API 7 / イベント 13 / 定時の処理 2 / なし 1** |

**§3（マスタの仕分け）との違い**

| 取引 | §3 での扱い | §5 での扱い | 理由 |
|---|---|---|---|
| TR-01〜04・70 | 共通トランザクション 4 件（I4・I13・I14・X8） | そのまま共通（TR-02〜04、TR-70）。I13 を「読む」側を TR-01 として分けた | 参照と更新で、API の性質（性能・止まったときの影響）が違うため |
| TR-71 | 採番は [システム構成](02-system.md) §2 の同期 API | 共通（TR-71） | §3.3 の表はエンティティの一覧で、採番は取引の側で拾った |
| TR-13 | P12 与信限度は個別（販売。会計は読むだけ） | **与信の消費（使った額）を共通の候補に**（TR-13） | 限度額（ルール）は販売が決めるが、使った額は受注（販売）で増え、入金（会計）で減る。**会計が「読むだけ」という §3.3 の判定と食い違う**ため、限度と消費を分けて持つかを N22（与信の消費と操作の記録を共通にするか）で決める |
| TR-72 | O15 承認経路は個別（要判断。N3） | 承認の受付を共通の候補に（TR-72） | N3（共通の承認の仕組みを作るか）と同じ問い。**N3 で決める** |
| TR-73 | — | 操作の記録を共通の候補に（TR-73） | §3.3 の 63 件に無い。監査と電子帳簿保存法の訂正削除履歴で、全アプリが書く（共通にするかは N22） |

**会計へ渡す取引はすべてイベント。** 仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路という [システム構成](02-system.md) §2.1 規則 1 を変えていない。

---
### 5.6 取引テーブルの項目と汎化（素案）

#### 5.6.1 なぜ汎化するか

取引は 23 件（§5.4）あり、アプリごとにテーブルを作ると、**同じ意味の列が別の名前・別の型で増えていく**（例: 受注日・発注日・出荷日・計上日）。データ HUB（[データの置き場所と管理](05-data-future.md) §1.0）で全社の取引を 1 か所に集めるとき、列の意味が揃っていないと、集めたあとで読み替えの表が要る。そこで、**7W2H（§5.2）で列の組を決め、上ほど汎化、下ほど個別**の 3 段で揃える。

**図 A-22** 取引テーブルの汎化（素案）

<!-- diagram:a-22 -->

<svg viewBox="0 0 1486 834" role="img" aria-label="取引テーブルの汎化の素案。上の段は汎化した取引で、取引ヘッダ（取引 ID・テナント・種類・Who・When・Where・Why・状態、追記のみ）と取引明細（What・FromWhere・ToWhere・How は数量などお金以外・How much はお金）。残高は明細の集計、伝票の連結は元と先の取引を結ぶ。中の段は 4 つの種類で、約定・移動・金銭・記録がそれぞれ上の列を引き継ぎ固有の列を足す。下の段は各アプリの個別テーブルで、約定は受注・発注・引当・与信の消費、移動は在庫の移動・出荷・受入・製造の実績、金銭は請求・入金と消込・経費精算・給与・仕訳・POS の売上、記録は勤怠・承認・操作の記録・評価。右に受注のテーブルへ 7W2H を当てた例。汎化は列の名前と意味を揃える論理の汎化で、物理の表は各アプリに置く。" style="width:100%;height:auto;min-width:min(100%,1218px);max-width:1486px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA220" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA221" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA222" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA223" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA22" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">A-22 取引テーブルの汎化（素案）— 上ほど汎化（共通の型）、下ほど個別（各アプリのテーブル）。列は 7W2H で揃える</text>
  <rect x="20" y="36" width="130" height="206" rx="12" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.8"/><g transform="translate(74,43) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--accent2)"><path d="M4 2.5h13.5a2 2 0 0 1 2 2V19H6.2A2.2 2.2 0 0 1 4 16.8z"/><path d="M6 20h14v1.8H6z"/></g><text x="85" y="204.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">汎化</text><text x="85" y="218.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">共通の型</text><text x="85" y="232.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">（論理）</text>
  <rect x="170" y="36" width="976" height="206" rx="6.18" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="180" y="55.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">取引 — すべての取引が持つ列の組（7W2H）</text>
  <rect x="180" y="66" width="470" height="138" rx="12" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA22)"/><g transform="translate(187,73) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="216" y="81.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">取引ヘッダ（1 件の取引に 1 行）</text><text x="216" y="94.4" text-anchor="start" font-size="8.7" fill="var(--muted)">取引 ID（全社 ID）・テナント・取引の種類</text><text x="216" y="107.3" text-anchor="start" font-size="8.7" fill="var(--muted)">Who 当事者（起票者・承認者・取引先）と役割</text><text x="216" y="120.3" text-anchor="start" font-size="8.7" fill="var(--muted)">When 発生日時・計上日・基準日</text><text x="216" y="133.2" text-anchor="start" font-size="8.7" fill="var(--muted)">Where 拠点・倉庫・店舗・チャネル</text><text x="216" y="146.1" text-anchor="start" font-size="8.7" fill="var(--muted)">Why 事由（区分・理由）・元の取引</text><text x="216" y="159.0" text-anchor="start" font-size="8.7" fill="var(--muted)">状態（未確定 → 確定 → 取消）。直さず追記</text>
  <rect x="666" y="66" width="470" height="138" rx="12" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA22)"/><g transform="translate(673,73) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="702" y="81.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">取引明細（1 件の取引に複数行）</text><text x="702" y="94.4" text-anchor="start" font-size="8.7" fill="var(--muted)">What 品目・サービス</text><text x="702" y="107.3" text-anchor="start" font-size="8.7" fill="var(--muted)">FromWhere 移動元（場所・口座・相手）</text><text x="702" y="120.3" text-anchor="start" font-size="8.7" fill="var(--muted)">ToWhere 移動先（場所・口座・相手）</text><text x="702" y="133.2" text-anchor="start" font-size="8.7" fill="var(--muted)">How 数量・単位・時間（お金以外の量）</text><text x="702" y="146.1" text-anchor="start" font-size="8.7" fill="var(--muted)">How much 金額・単価・税・通貨（お金）</text>
  <text x="658" y="227.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">下の 4 種は、この列の組をそのまま引き継ぎ、種類に固有の列だけを足す</text>
  <rect x="1166" y="66" width="300" height="66" rx="6.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA22)"/><g transform="translate(1173,89) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1200" y="89.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">残高（取引の集計）</text><text x="1200" y="102.4" text-anchor="start" font-size="8.7" fill="var(--muted)">在庫・売掛・与信の残り・休暇の残</text><text x="1200" y="115.3" text-anchor="start" font-size="8.7" fill="var(--muted)">取引から計算し、直接は書かない</text>
  <rect x="1166" y="142" width="300" height="66" rx="6.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA22)"/><g transform="translate(1173,165) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="1200" y="165.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">伝票の連結（X8）</text><text x="1200" y="178.4" text-anchor="start" font-size="8.7" fill="var(--muted)">元の取引 ↔ 先の取引</text><text x="1200" y="191.3" text-anchor="start" font-size="8.7" fill="var(--muted)">受注 → 出荷 → 請求 → 仕訳を辿る</text>
  <text x="1148" y="90.2" text-anchor="start" font-size="9" fill="var(--warn)">集計</text>
  <rect x="20" y="282" width="130" height="112" rx="11.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.8"/><g transform="translate(74,289) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="85" y="356.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">種類</text><text x="85" y="370.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">振る舞いで</text><text x="85" y="384.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">4 つに分ける</text>
  <rect x="170" y="282" width="233" height="112" rx="11.2" fill="var(--bg)" stroke="var(--info)" stroke-width="2" filter="url(#shA22)"/><text x="286.5" y="322.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">約定（約束）</text><text x="286.5" y="335.0" text-anchor="middle" font-size="8.7" fill="var(--muted)">相手との約束。状態が進む</text><text x="286.5" y="347.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">主な列: Who・What・How・How much</text><text x="286.5" y="360.8" text-anchor="middle" font-size="8.7" fill="var(--muted)">足す列: 納期・有効期限</text>
  <rect x="417" y="282" width="233" height="112" rx="11.2" fill="var(--bg)" stroke="var(--ok)" stroke-width="2" filter="url(#shA22)"/><text x="533.5" y="322.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">移動（物の動き）</text><text x="533.5" y="335.0" text-anchor="middle" font-size="8.7" fill="var(--muted)">From / To が場所</text><text x="533.5" y="347.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">主な列: What・How（数量）</text><text x="533.5" y="360.8" text-anchor="middle" font-size="8.7" fill="var(--muted)">足す列: ロット（I4）</text>
  <rect x="664" y="282" width="233" height="112" rx="11.2" fill="var(--bg)" stroke="var(--warn)" stroke-width="2" filter="url(#shA22)"/><text x="780.5" y="322.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">金銭（お金の動き）</text><text x="780.5" y="335.0" text-anchor="middle" font-size="8.7" fill="var(--muted)">From / To が勘定・口座・相手</text><text x="780.5" y="347.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">主な列: How much</text><text x="780.5" y="360.8" text-anchor="middle" font-size="8.7" fill="var(--muted)">足す列: 支払期日・税区分</text>
  <rect x="911" y="282" width="233" height="112" rx="11.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="2" filter="url(#shA22)"/><text x="1027.5" y="322.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">記録（実績・申請）</text><text x="1027.5" y="335.0" text-anchor="middle" font-size="8.7" fill="var(--muted)">物もお金も動かない事実</text><text x="1027.5" y="347.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">主な列: Who・When・How（時間）</text><text x="1027.5" y="360.8" text-anchor="middle" font-size="8.7" fill="var(--muted)">足す列: 承認の段階</text>
  <rect x="20" y="434" width="130" height="312" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.8"/><g transform="translate(74,441) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--info)"><path d="M12 2c-4.4 0-8 1.3-8 3v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3z"/></g><text x="85" y="708.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">個別</text><text x="85" y="722.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">各アプリの</text><text x="85" y="736.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">テーブル（物理）</text>
  <rect x="170" y="434" width="233" height="312" rx="6.99" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="286.5" y="450.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--info)">個別のテーブル（スキーマ）</text>
  <path d="M178,467 A108.5,5 0 0 1 395,467 V497 A108.5,5 0 0 1 178,497 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M178,467 A108.5,5 0 0 0 395,467" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="286.5" y="479.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">受注</text><text x="286.5" y="491.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">sales・P15・TR-10</text>
  <path d="M178,513 A108.5,5 0 0 1 395,513 V543 A108.5,5 0 0 1 178,543 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M178,513 A108.5,5 0 0 0 395,513" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="286.5" y="525.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">発注</text><text x="286.5" y="537.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">未割当（Q-31）・P16・TR-20</text>
  <path d="M178,559 A108.5,5 0 0 1 395,559 V589 A108.5,5 0 0 1 178,589 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M178,559 A108.5,5 0 0 0 395,559" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="286.5" y="571.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">引当</text><text x="286.5" y="583.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub・I14・TR-02</text>
  <path d="M178,605 A108.5,5 0 0 1 395,605 V635 A108.5,5 0 0 1 178,635 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M178,605 A108.5,5 0 0 0 395,605" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="286.5" y="617.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">与信の消費</text><text x="286.5" y="629.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub（候補）・TR-13</text>
  <rect x="417" y="434" width="233" height="312" rx="6.99" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="533.5" y="450.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">個別のテーブル（スキーマ）</text>
  <path d="M425,467 A108.5,5 0 0 1 642,467 V497 A108.5,5 0 0 1 425,497 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><path d="M425,467 A108.5,5 0 0 0 642,467" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="533.5" y="479.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">在庫の移動</text><text x="533.5" y="491.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub・I13・TR-03</text>
  <path d="M425,513 A108.5,5 0 0 1 642,513 V543 A108.5,5 0 0 1 425,543 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M425,513 A108.5,5 0 0 0 642,513" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="533.5" y="525.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">出荷</text><text x="533.5" y="537.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">sales・P15・TR-11</text>
  <path d="M425,559 A108.5,5 0 0 1 642,559 V589 A108.5,5 0 0 1 425,589 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M425,559 A108.5,5 0 0 0 642,559" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="533.5" y="571.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">受入</text><text x="533.5" y="583.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">未割当（Q-31）・P16・TR-21</text>
  <path d="M425,605 A108.5,5 0 0 1 642,605 V635 A108.5,5 0 0 1 425,635 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M425,605 A108.5,5 0 0 0 642,605" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="533.5" y="617.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">製造の実績</text><text x="533.5" y="629.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">production・I15・TR-30</text>
  <rect x="664" y="434" width="233" height="312" rx="6.99" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="780.5" y="450.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">個別のテーブル（スキーマ）</text>
  <path d="M672,467 A108.5,5 0 0 1 889,467 V497 A108.5,5 0 0 1 672,497 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M672,467 A108.5,5 0 0 0 889,467" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="479.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">請求</text><text x="780.5" y="491.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">sales・P15・TR-12</text>
  <path d="M672,513 A108.5,5 0 0 1 889,513 V543 A108.5,5 0 0 1 672,543 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M672,513 A108.5,5 0 0 0 889,513" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="525.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">入金・消込</text><text x="780.5" y="537.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">accounting・TR-61</text>
  <path d="M672,559 A108.5,5 0 0 1 889,559 V589 A108.5,5 0 0 1 672,589 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M672,559 A108.5,5 0 0 0 889,559" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="571.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">経費精算</text><text x="780.5" y="583.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">未割当（Q-39）・TR-62</text>
  <path d="M672,605 A108.5,5 0 0 1 889,605 V635 A108.5,5 0 0 1 672,635 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M672,605 A108.5,5 0 0 0 889,605" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="617.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">給与</text><text x="780.5" y="629.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hcm・O18・TR-51</text>
  <path d="M672,651 A108.5,5 0 0 1 889,651 V681 A108.5,5 0 0 1 672,681 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M672,651 A108.5,5 0 0 0 889,651" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="663.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">仕訳</text><text x="780.5" y="675.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">accounting・X12・TR-60</text>
  <path d="M672,697 A108.5,5 0 0 1 889,697 V727 A108.5,5 0 0 1 672,727 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M672,697 A108.5,5 0 0 0 889,697" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="780.5" y="709.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">POS の売上</text><text x="780.5" y="721.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">未割当（Q-31）・I16・TR-40</text>
  <rect x="911" y="434" width="233" height="312" rx="6.99" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="1027.5" y="450.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">個別のテーブル（スキーマ）</text>
  <path d="M919,467 A108.5,5 0 0 1 1136,467 V497 A108.5,5 0 0 1 919,497 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M919,467 A108.5,5 0 0 0 1136,467" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="1027.5" y="479.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">勤怠</text><text x="1027.5" y="491.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hcm・O18・TR-50</text>
  <path d="M919,513 A108.5,5 0 0 1 1136,513 V543 A108.5,5 0 0 1 919,543 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M919,513 A108.5,5 0 0 0 1136,513" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="1027.5" y="525.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">承認</text><text x="1027.5" y="537.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub（候補）・TR-72</text>
  <path d="M919,559 A108.5,5 0 0 1 1136,559 V589 A108.5,5 0 0 1 919,589 Z" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M919,559 A108.5,5 0 0 0 1136,559" fill="none" stroke="var(--info)" stroke-width="1.3"/><text x="1027.5" y="571.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">操作の記録</text><text x="1027.5" y="583.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hub（候補）・TR-73</text>
  <path d="M919,605 A108.5,5 0 0 1 1136,605 V635 A108.5,5 0 0 1 919,635 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--border2)" stroke-width="1.3"/><path d="M919,605 A108.5,5 0 0 0 1136,605" fill="none" stroke="var(--border2)" stroke-width="1.3"/><text x="1027.5" y="617.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">評価</text><text x="1027.5" y="629.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">hcm・TR-52</text>
  <rect x="1166" y="282" width="300" height="464" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="1176" y="300.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">例: 受注のテーブルに当てると</text>
  <rect x="1176" y="312" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="326.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Who</text><text x="1186" y="338.9" text-anchor="start" font-size="8.7" fill="var(--muted)">得意先（P3）・担当営業</text>
  <rect x="1176" y="352" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="366.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">What</text><text x="1186" y="378.9" text-anchor="start" font-size="8.7" fill="var(--muted)">品目（I3）</text>
  <rect x="1176" y="392" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="406.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">When</text><text x="1186" y="418.9" text-anchor="start" font-size="8.7" fill="var(--muted)">受注日・納期・基準日</text>
  <rect x="1176" y="432" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="446.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Where</text><text x="1186" y="458.9" text-anchor="start" font-size="8.7" fill="var(--muted)">出荷する拠点（O5）・EC</text>
  <rect x="1176" y="472" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="486.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Why</text><text x="1186" y="498.9" text-anchor="start" font-size="8.7" fill="var(--muted)">受注の区分（通常・返品）</text>
  <rect x="1176" y="512" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="526.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">From → To</text><text x="1186" y="538.9" text-anchor="start" font-size="8.7" fill="var(--muted)">自社 → 得意先の納入先（P4）</text>
  <rect x="1176" y="552" width="280" height="34" rx="3.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3"/><text x="1186" y="566.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">How</text><text x="1186" y="578.9" text-anchor="start" font-size="8.7" fill="var(--muted)">数量・単位（I8 で換算）</text>
  <rect x="1176" y="592" width="280" height="34" rx="3.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3"/><text x="1186" y="606.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">How much</text><text x="1186" y="618.9" text-anchor="start" font-size="8.7" fill="var(--muted)">単価・金額・消費税・通貨</text>
  <rect x="1176" y="632" width="280" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="1186" y="646.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">固有の列</text><text x="1186" y="658.9" text-anchor="start" font-size="8.7" fill="var(--muted)">納期・与信の確認結果</text>
  <text x="20" y="770.6" text-anchor="start" font-size="10" fill="var(--muted)">上向きの矢印 = 汎化（下の段は上の段の列をすべて持つ）　円柱 = 物理のテーブル（青い円柱はハブ）　点線 = スキーマ未割当・候補　｜　スキーマ名はインフラ構成 §4.1（hub は今のマスタ管理ハブ。サービス HUB・データ HUB への分け方は N27）。番号はデータモデル §3.3・§5.4</text>
  <text x="20" y="790.6" text-anchor="start" font-size="10" fill="var(--muted)">汎化は「列の名前と意味を揃える」論理の汎化で、物理の表は各アプリに置く（§5.6.3 の案 2）。1 つの汎用の表にまとめる案は採らない</text>
  <text x="404" y="820.4" text-anchor="middle" font-size="9.5" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置:</text>
  <rect x="712" y="808" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="754" y="820.2" text-anchor="middle" font-size="9" fill="var(--muted)">L1 利用者接点</text>
  <rect x="800" y="808" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="831" y="820.2" text-anchor="middle" font-size="9" fill="var(--muted)">入口バー</text>
  <rect x="866" y="808" width="94" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="913" y="820.2" text-anchor="middle" font-size="9" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="964" y="808" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1006" y="820.2" text-anchor="middle" font-size="9" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="1052" y="808" width="96" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1100" y="820.2" text-anchor="middle" font-size="9" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="1152" y="808" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1194" y="820.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L5 データ基盤</text>
  <rect x="1240" y="808" width="82" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1281" y="820.2" text-anchor="middle" font-size="9" fill="var(--muted)">L6 分析・活用</text>
  <rect x="1326" y="808" width="74" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1363" y="820.2" text-anchor="middle" font-size="9" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1404" y="808" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1435" y="820.2" text-anchor="middle" font-size="9" fill="var(--muted)">横断 3 帯</text>
  <path d="M650,135 L666,135" fill="none" stroke="var(--accent2)" stroke-width="1.6" marker-end="url(#arA220)"/>
  <path d="M1136,99 L1166,99" fill="none" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA223)"/>
  <path d="M286.5,282 L286.5,234" fill="none" stroke="var(--info)" stroke-width="2" marker-end="url(#arA221)"/>
  <path d="M533.5,282 L533.5,234" fill="none" stroke="var(--ok)" stroke-width="2" marker-end="url(#arA222)"/>
  <path d="M780.5,282 L780.5,234" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA223)"/>
  <path d="M1027.5,282 L1027.5,234" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arA220)"/>
  <path d="M286.5,438 L286.5,394" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arA221)"/>
  <path d="M533.5,438 L533.5,394" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA222)"/>
  <path d="M780.5,438 L780.5,394" fill="none" stroke="var(--warn)" stroke-width="1.6" marker-end="url(#arA223)"/>
  <path d="M1027.5,438 L1027.5,394" fill="none" stroke="var(--accent2)" stroke-width="1.6" marker-end="url(#arA220)"/>
</svg>

<!-- /diagram:a-22 -->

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

**残高**（在庫・売掛・与信の残り・休暇の残）は**取引の集計**として計算し、直接は書かない。**伝票の連結**（X8・TR-70）は取引どうしを結ぶ表で、取引そのものではないため 4 種に入れていない。**図に入れた取引は 18 件で、§5.4 の 23 件のうち次の 5 件は入れていない**: 伝票の連結 TR-70（上のとおり）、在庫の照会 TR-01 と採番 TR-71（取引の行を作らない）、ロット・シリアルの記録 TR-04（移動の明細の列「ロット」として持つ）、所要量計算の結果 TR-31（計画の計算結果で、約束も移動も起きていない）。

**迷うところが 2 つある。** 引当（TR-02）と与信の消費（TR-13）は、物は動かない「押さえ」なので約定としたが、在庫の側から見れば移動の一種とも読める。POS の売上（TR-40）はお金と物の両方が動くが、お金の受け取りを主として金銭に入れ、物の動きは在庫の移動（TR-03。§5.4.2）として別に記録する前提だ（[確認事項一覧](../verification-items.md) の AR-05-29）。

#### 5.6.3 汎化をどこまで物理に反映するか

| 案 | 中身 | 長所 | 短所 | 判定 |
|---|---|---|---|---|
| 1. 汎用の表を 1 つ | すべての取引を 1 つの表に入れ、固有の列は JSON などで持つ | 表が少ない。データ HUB に集めやすい | 固有の列の型と制約が DB で守れない。各アプリの所有がなくなる（§3.1 の個別アプリ「そのアプリだけが更新する」と、[システム構成](02-system.md) §4 の「各アプリが読み書きするのは自分のスキーマだけ」に合わない） | 採らない |
| **2. 論理で汎化・物理は個別** | 列の**名前と意味**を上の段に揃えるが、表は各アプリが持つ | アプリの所有を保てる。データ HUB には列の意味が揃った形で集まる | 揃っているかを機械で確かめる仕組みが要る（AI 駆動開発の知識 K に載せる想定） | **推す** |
| 3. 共通ヘッダ + 個別明細 | ヘッダだけを共通の表にし、明細は各アプリ | 取引の一覧と連結を 1 か所で引ける | ヘッダの表に全アプリが書くため、共通トランザクションが増える | データ HUB の側で使う候補 |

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

---
## 関連

- [アーキテクチャ全体像](00-overview.md) — 製品構成（業務アプリと 2 つの HUB）
- [システム構成](02-system.md) — 正本・連携の規則・既存アプリの組み込み方
- [インフラ構成](03-infrastructure.md) — スキーマの割り当て
- [未決事項台帳](../open-questions.md) — Q-40 ほか
- [ERP 入門「マスタと履歴」](../basics/03-master-rireki.md)
- [成果物一覧](../requirements-deliverables.md) — C-4 概念データモデル
- [データの置き場所と管理](05-data-future.md) — 2 つの HUB・スキーマ・読み書きの経路と、本書の仕分けをカタログ（意味の台帳）にどう載せるか
