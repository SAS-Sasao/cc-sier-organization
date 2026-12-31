# 03 — インフラ構成（システム全体構成・仮案）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| 更新日 | 2026-12-17 |
| ドキュメント種別 | アーキテクチャ（v0.2 仮案） |
| 文書 ID | **AR-03** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | D-2・E-2・E-7・G-3 |
| 対象 | 使う技術とサービス、外部とのつなぎ方、ファイルのやり取り、データの流れ、Aurora・Glue への導入と反映 |
| 位置づけ | [アーキテクチャ全体像](00-overview.md)の全体図を **AWS のサービス単位まで**落としたもの |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [アーキテクチャ全体像](00-overview.md) / [システム構成](02-system.md) / [ビジネスアーキテクチャ](01-business.md) / [未決事項台帳](../open-questions.md) |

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
  <rect x="518" y="106" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="125" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">インフラ構成</text>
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

**渡す物**: 要件定義書へ「D-2 マルチテナント要件」、概要設計書へ「G-3 アーキテクチャ方針・確定版」。**この文書で受け持つ成果物**: 「E-2 技術スタック前提」「E-7 クラウド標準」。

<!-- /diagram:o-01 -->

## 0. この文書の前提 — 仮置きしたもの

**未決の点は推奨案を仮置きして描いた。下の 8 つが変わると、図は描き直しになる。**

| 仮置き | 置いた内容 | 台帳 | 変わるとどうなるか |
|---|---|---|---|
| クラウド | **本番は AWS、PoC 段階は Vercel も使う**。§5 の PoC 段階は AWS の構成で、Vercel で PoC をするときの構成は書いていない（アーキテクチャ全体像 §1.3） | D-12（決定済み） | PoC から本番へ移すときの扱い |
| テナント分離 | 1 つの DB を共有し、行レベルセキュリティで分ける | Q-03 / Q-36 | DB の数・バックアップ単位が変わる |
| イベント配信 | Outbox + EventBridge + SQS | Q-33 / Q-34 | サービス HUB の作りが変わる |
| 分析基盤 | S3（Iceberg）+ Redshift Serverless | Q-32 | 右下の破線枠が丸ごと変わる |
| 言語 | 販売管理・新規は Python、生産管理は Java | Q-38 | コンテナの中身が変わる。構成は変わらない |
| コンテナの土台 | Ubuntu（オーナー方針）。開発環境は Docker | D-21（開発は Ubuntu と Docker）。本番のイメージの土台は台帳なし | イメージの更新手順・サイズが変わる。構成は変わらない |
| 会計 | GrowthNow の中にある | Q-39 | 仕訳ゲートウェイの相手が外部になる |
| 既存アプリの載せ方 | 販売管理・生産管理・HCM を同じ実行基盤・同じ DB に載せた**移行後の形** | Q-30 / Q-37 / Q-02 | 連携だけにとどめるなら、既存アプリは図の外に出て、間にアダプタが入る |

**移行期の部品**（既存アプリを包む層、移行期限定の CDC。[システム構成](02-system.md) §5）**は図の外。**

---

## 1. システム全体構成

<!-- diagram:e-01 -->

<svg viewBox="0 0 1412 914" role="img" aria-label="GrowthNow のシステム全体構成（AWS サービスレベルの仮案）。左に利用者と外部システム、入口に CloudFront と WAF、Cognito、Transfer Family、S3 の取込・出力バケット。業務アプリは ECS on Fargate（コンテナの土台は Ubuntu と仮置き）で動き、ALB と自作の API ゲートウェイを通る。生産管理は Java と仮置き、製品の中の AI は Claude（D-11、経路は未決）。サービス HUB（SoE、方式は N21）にハブサービス（実行のみ。データはデータ HUB）、仕訳ゲートウェイ、EventBridge と SQS、Outbox リレー。データは Aurora PostgreSQL に 7 つのスキーマで置き、行レベルセキュリティでテナントを分離する。そのうち hub スキーマがデータ HUB（SoR）で、両方で持つデータの正本（D-13）とアプリの業務ロジックの結果（D-14・D-15）を持つ。取引の正本は各アプリのスキーマ。置き場所は N27 で未決。ファイルは取込ワーカーと出力・外部連携ワーカーが扱う。右に証憑用の S3 Object Lock、横断サービス、未決の分析基盤。データの流れを 13 本の番号つきの線で示している。下段の開発・リリースは Docker（開発環境）→ GitHub → GitHub Actions → ECR → ECS。AWS は本番で、PoC 段階の Vercel は図の外（D-12）。" style="width:100%;height:auto;min-width:min(100%,1157px);max-width:1412px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="mapiE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker>
  <marker id="mevtE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="mfileE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="manaE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="msqlE1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <filter id="shE1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="16" y="26" font-size="15" font-weight="700" fill="var(--text)">システム全体構成（AWS サービスレベル・仮案）</text>
  <text x="16" y="46" font-size="11" fill="var(--muted)">番号は本文 §2 の「データの流れ」と対応する。破線の箱は未確認・未着手・未決</text>
  <rect x="222" y="60" width="1184" height="762" rx="16" fill="none" stroke="var(--border2)" stroke-width="1.6" stroke-dasharray="8 6"/>
  <text x="236" y="80" font-size="11.5" font-weight="700" fill="var(--muted)">AWS（東京リージョンを想定・単一リージョン）— 本番（D-12）。PoC 段階の Vercel はこの図の外</text>
  <rect x="12" y="88" width="184" height="666" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="24" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">利用者・外部<tspan font-weight="400" fill="var(--muted)" font-size="10">　</tspan></text>
  <rect x="20" y="119" width="168" height="46" rx="10" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <circle cx="44" cy="142" r="14" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.6"/><g fill="none" stroke="var(--muted)" stroke-width="1.91" stroke-linecap="round"><circle cx="44" cy="138.3544" r="2.9512"/><path d="M38.6184,148.2496 a5.3816,5.0344 0 0 1 10.7632,0"/></g>
  <text x="66" y="140" font-size="11.5" font-weight="700" fill="var(--text)">利用者</text>
  <text x="66" y="154" font-size="9.5" fill="var(--muted)">ブラウザ</text>
  <rect x="20" y="187" width="168" height="46" rx="10" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <circle cx="44" cy="210" r="14" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.6"/><g fill="none" stroke="var(--muted)" stroke-width="1.56" stroke-linejoin="round"><path d="M44,203.056 l5.3816,2.2568 v4.34 a7.812,7.812 0 0 1 -5.3816,7.2912 a7.812,7.812 0 0 1 -5.3816,-7.2912 v-4.34 Z"/></g>
  <text x="66" y="208" font-size="11.5" font-weight="700" fill="var(--text)">顧客の ID 基盤</text>
  <text x="66" y="222" font-size="9.5" fill="var(--muted)">SAML / OIDC</text>
  <rect x="20" y="250" width="168" height="196" rx="10" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="30" y="270" font-size="10.5" font-weight="700" fill="var(--text)">API でつなぐ相手</text>
  <circle cx="33" cy="290" r="2.2" fill="var(--muted)"/>
  <text x="41" y="294" font-size="10" fill="var(--text)">決済代行</text>
  <circle cx="33" cy="312" r="2.2" fill="var(--muted)"/>
  <text x="41" y="316" font-size="10" fill="var(--text)">電子インボイス（Peppol）</text>
  <circle cx="33" cy="334" r="2.2" fill="var(--muted)"/>
  <text x="41" y="338" font-size="10" fill="var(--text)">行政の電子申請（将来）</text>
  <circle cx="33" cy="356" r="2.2" fill="var(--muted)"/>
  <text x="41" y="360" font-size="10" fill="var(--text)">銀行 API（将来）</text>
  <rect x="20" y="560" width="168" height="188" rx="10" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="30" y="580" font-size="10.5" font-weight="700" fill="var(--text)">ファイルでつなぐ相手</text>
  <circle cx="33" cy="600" r="2.2" fill="var(--muted)"/>
  <text x="41" y="604" font-size="10" fill="var(--text)">顧客の現行システム（移行）</text>
  <circle cx="33" cy="622" r="2.2" fill="var(--muted)"/>
  <text x="41" y="626" font-size="10" fill="var(--text)">銀行（振込・入金明細）</text>
  <circle cx="33" cy="644" r="2.2" fill="var(--muted)"/>
  <text x="41" y="648" font-size="10" fill="var(--text)">行政（e-Tax・eLTAX・e-Gov）</text>
  <circle cx="33" cy="666" r="2.2" fill="var(--muted)"/>
  <text x="41" y="670" font-size="10" fill="var(--text)">会計事務所（仕訳）</text>
  <circle cx="33" cy="688" r="2.2" fill="var(--muted)"/>
  <text x="41" y="692" font-size="10" fill="var(--text)">取引先（EDI）</text>
  <rect x="228" y="88" width="188" height="666" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="240" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">入口<tspan font-weight="400" fill="var(--muted)" font-size="10">　VPC の外</tspan></text>
  <path d="M253,119.0 H391 L404,142.0 L391,165.0 H253 L240,142.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <g transform="translate(249,133) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M41.5 43.5c-1.103 0-2-.897-2-2s.897-2 2-2 2 .897 2 2-.897 2-2 2m0-6c-2.206 0-4 1.794-4 4s1.794 4 4 4 4-1.794 4-4-1.794-4-4-4m-19-5c-1.103 0-2-.897-2-2s.897-2 2-2 2 .897 2 2-.897 2-2 2m0-6c-2.206 0-4 1.794-4 4s1.794 4 4 4 4-1.794 4-4-1.794-4-4-4m22.889 20.624a29 29 0 0 0-.704-1.533l-1.789.895c.274.549.524 1.113.76 1.679a19 19 0 0 1-2.628 1.575c.356-.875.666-1.765.946-2.728l-1.92-.558a25.2 25.2 0 0 1-1.87 4.679A19.2 19.2 0 0 1 32.5 52c-3.035 0-5.933-.686-8.629-2.024-1.368-3.361-2.033-6.442-2.033-9.417 0-1.292.225-2.363.484-3.603q.096-.455.192-.932l-1.963-.386q-.092.465-.186.907c-.271 1.293-.527 2.515-.527 4.014 0 2.515.436 5.085 1.316 7.795A19.46 19.46 0 0 1 13 32.5c0-.111.01-.227.012-.339a24 24 0 0 1 4.842-.59l-.05-1.999c-1.635.04-3.11.207-4.641.512.918-7.401 6.049-13.69 13.16-16.065 1.55.799 2.697 1.505 3.812 2.351l1.209-1.594a24 24 0 0 0-2.198-1.477A19.6 19.6 0 0 1 32.5 13c2.532 0 5.032.494 7.349 1.439a33 33 0 0 0-1.606.532l.68 1.881c1.393-.503 2.485-.812 3.648-1.031C48.399 19.341 52 25.667 52 32.5a19.36 19.36 0 0 1-6.611 14.624m-2.381-33.375A21.4 21.4 0 0 0 32.5 11c-2.108 0-4.176.301-6.143.895-8.634 2.569-14.789 10.335-15.312 19.301-.035.429-.045.866-.045 1.304a21.47 21.47 0 0 0 11.354 18.955A21.54 21.54 0 0 0 32.5 54a21.1 21.1 0 0 0 6.937-1.157 21 21 0 0 0 6.209-3.336C50.955 45.399 54 39.2 54 32.5a21.52 21.52 0 0 0-10.992-18.751m-4.624 23.662-1.381 1.447c-2.981-2.843-5.956-4.712-9.366-5.883l.65-1.892c3.692 1.268 6.901 3.279 10.097 6.328m.06-15.047c2.838 4.328 4.436 9.08 4.749 14.124l-1.996.124c-.292-4.693-1.78-9.117-4.425-13.152zm-11.993 4.433-1.678-1.089c1.543-2.376 2.866-3.95 4.563-5.43l1.314 1.508c-1.547 1.349-2.764 2.801-4.199 5.011M34.5 16.5c1.103 0 2 .897 2 2s-.897 2-2 2-2-.897-2-2 .897-2 2-2m0 6c2.206 0 4-1.794 4-4s-1.794-4-4-4-4 1.794-4 4 1.794 4 4 4" fill="#fff"/></g>
  <text x="332.0" y="140" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">CloudFront + AWS WAF</text>
  <text x="332.0" y="153" text-anchor="middle" font-size="9.5" fill="var(--muted)">画面の配信・防御</text>
  <circle cx="399" cy="122.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="240" y="187.0" width="164" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <g transform="translate(249,201) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#dd344c"/><path d="M48.385 21.006v-5.303c0-.922-.618-1.702-1.35-1.702H13.37c-.733 0-1.35.78-1.35 1.702v5.303h15.151v-4.002c0-.553.452-1.001 1.01-1.001h17.173c.558 0 1.01.448 1.01 1v4.003zm-4.04-3.002H29.193v12.384a8.6 8.6 0 0 1 4.533-3.985 4.42 4.42 0 0 1-.954-2.737c0-2.467 2.039-4.474 4.546-4.474 2.506 0 4.546 2.007 4.546 4.474a4.42 4.42 0 0 1-1.08 2.88 8.7 8.7 0 0 1 3.56 2.845zm-4.502 5.662c0-1.364-1.132-2.472-2.525-2.472s-2.525 1.108-2.525 2.472c0 .897.498 1.723 1.3 2.158a2.59 2.59 0 0 0 2.445-.001 2.46 2.46 0 0 0 1.305-2.157m8.543 9.349V23.008h-2.021v7.005h-1.713l-1.646.985a6.7 6.7 0 0 0-3.755-2.894 5.42 5.42 0 0 1-4.336 0 6.58 6.58 0 0 0-4.68 5.912h6.029v2.001h-8.082c-.558 0-1.01-.448-1.01-1v-12.01H12.02v14.31c0 .923.618 1.702 1.35 1.702h19.863v2.002H13.371c-1.859 0-3.371-1.662-3.371-3.703V15.703C10 13.66 11.512 12 13.37 12h33.665c1.858 0 3.37 1.661 3.37 3.703v17.312zm-5.08 13.979 5.626-5.574-1.429-1.415-4.912 4.866-2.115-2.095-1.429 1.415 2.83 2.803a1.014 1.014 0 0 0 1.428 0m2.011-11.031a7.58 7.58 0 0 1 5.833 4.057c.69 1.34.957 2.843.773 4.344a7.5 7.5 0 0 1-1.765 3.997 7.65 7.65 0 0 1-2.526 1.918 7.56 7.56 0 0 1-4.143.665 7.6 7.6 0 0 1-3.78-1.567 7.48 7.48 0 0 1-2.825-6.834 7.55 7.55 0 0 1 4.064-5.806 7.55 7.55 0 0 1 4.37-.774m3.181 16.124a9.7 9.7 0 0 0 3.196-2.426 9.5 9.5 0 0 0 2.235-5.056 9.46 9.46 0 0 0-.98-5.495 9.6 9.6 0 0 0-7.387-5.133 9.57 9.57 0 0 0-5.542.983 9.55 9.55 0 0 0-5.142 7.341c-.406 3.329.93 6.56 3.574 8.643A9.6 9.6 0 0 0 44.41 53c1.413 0 2.807-.31 4.088-.913M21.111 33.015h3.03v-2.002h-3.03zm-7.07 0h6.06v-2.002h-6.06zm0-5.004h9.09V26.01h-9.09z" fill="#fff"/></g>
  <text x="332.0" y="208" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Amazon Cognito</text>
  <text x="332.0" y="221" text-anchor="middle" font-size="9.5" fill="var(--muted)">利用者認証・企業 SSO</text>
  <circle cx="399" cy="190.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M253,583.0 H391 L404,606.0 L391,629.0 H253 L240,606.0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <g transform="translate(249,597) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#01a88d"/><path d="M51.924 21.383A1 1 0 0 1 51 22h-4v6h2a1 1 0 0 1 1 1v23a1 1 0 0 1-1 1H15c-1.654 0-3-1.346-3-3V22a1 1 0 0 1 1-1h11.076c.31 0 .603.143.792.389l2.016 2.61H31v2h-4.607a1 1 0 0 1-.792-.387L23.585 23H14v27a1.001 1.001 0 0 0 2 0V29a1 1 0 0 1 1-1h14v2H18v20c0 .352-.072.685-.184 1H48V30h-5v-2h2v-7a1 1 0 0 1 1-1h2.586L43 14.414 37.414 20H40a1 1 0 0 1 1 1v11h4a1 1 0 0 1 .707 1.706l-8 8A1 1 0 0 1 37 42a1 1 0 0 1-.707-.293l-8-8A1 1 0 0 1 29 32h4v-6h2v7a1 1 0 0 1-1 1h-2.586L37 39.587l5.586-5.587H40a1 1 0 0 1-1-1V22h-4a1 1 0 0 1-.707-1.706l8-8a1 1 0 0 1 1.414 0l8 8a1 1 0 0 1 .217 1.09" fill="#fff"/></g>
  <text x="332.0" y="604" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">AWS Transfer Family</text>
  <text x="332.0" y="617" text-anchor="middle" font-size="9.5" fill="var(--muted)">SFTP の受け口</text>
  <circle cx="399" cy="586.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M240,652.0 a82.0,9 0 0 1 164,0 l-14.8,28 a67.2,7.6 0 0 1 -134.5,0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/><ellipse cx="322.0" cy="652.0" rx="82.0" ry="9" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <g transform="translate(249,661.5) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g>
  <text x="332.0" y="679" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">S3 取込バケット</text>
  <circle cx="399" cy="646.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M240,708.0 a82.0,9 0 0 1 164,0 l-14.8,28 a67.2,7.6 0 0 1 -134.5,0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/><ellipse cx="322.0" cy="708.0" rx="82.0" ry="9" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <g transform="translate(249,717.5) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g>
  <text x="332.0" y="735" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">S3 出力バケット</text>
  <circle cx="399" cy="702.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="322" y="284" text-anchor="middle" font-size="9.5" fill="var(--muted)">画面の静的ファイルは</text>
  <text x="322" y="298" text-anchor="middle" font-size="9.5" fill="var(--muted)">S3 から CloudFront で配信</text>
  <rect x="440" y="88" width="390" height="358" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="452" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">業務アプリ<tspan font-weight="400" fill="var(--muted)" font-size="10">　ECS on Fargate・コンテナの土台は Ubuntu（仮）</tspan></text>
  <rect x="450" y="119.0" width="106" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="503.0" y="140" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">ALB</text>
  <text x="503.0" y="153" text-anchor="middle" font-size="9.5" fill="var(--muted)">負荷分散</text>
  <circle cx="551" cy="122.0" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <rect x="450" y="323.0" width="106" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="503.0" y="344" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">NAT Gateway</text>
  <text x="503.0" y="357" text-anchor="middle" font-size="9.5" fill="var(--muted)">外向きの通信</text>
  <circle cx="551" cy="326.0" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <path d="M585,119.0 H805 L818,142.0 L805,165.0 H585 L572,142.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="695.0" y="140" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">API ゲートウェイ（自作の薄い層）</text>
  <text x="695.0" y="153" text-anchor="middle" font-size="9.5" fill="var(--muted)">認証の検証・テナント確定・監査・計測</text>
  <circle cx="813" cy="122.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M582,187.0 H680 A10,10 0 0 1 690,197.0 V223.0 A10,10 0 0 1 680,233.0 H582 A10,10 0 0 1 572,223.0 V197.0 A10,10 0 0 1 582,187.0 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M572,201.0 H690" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="583" cy="194.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="592" cy="194.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="631.0" y="215" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="631.0" y="228" text-anchor="middle" font-size="9.5" fill="var(--muted)">Python・ベータ版</text>
  <circle cx="685" cy="190.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M710,187.0 H808 A10,10 0 0 1 818,197.0 V223.0 A10,10 0 0 1 808,233.0 H710 A10,10 0 0 1 700,223.0 V197.0 A10,10 0 0 1 710,187.0 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M700,201.0 H818" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="711" cy="194.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="720" cy="194.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="759.0" y="215" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="759.0" y="228" text-anchor="middle" font-size="9.5" fill="var(--muted)">PoC・Java と仮置き</text>
  <circle cx="813" cy="190.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M582,255.0 H680 A10,10 0 0 1 690,265.0 V291.0 A10,10 0 0 1 680,301.0 H582 A10,10 0 0 1 572,291.0 V265.0 A10,10 0 0 1 582,255.0 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M572,269.0 H690" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="583" cy="262.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="592" cy="262.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <text x="631.0" y="283" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">HCM</text>
  <text x="631.0" y="296" text-anchor="middle" font-size="9.5" fill="var(--muted)">ほぼ完成・言語未確認</text>
  <circle cx="685" cy="258.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M710,255.0 H808 A10,10 0 0 1 818,265.0 V291.0 A10,10 0 0 1 808,301.0 H710 A10,10 0 0 1 700,291.0 V265.0 A10,10 0 0 1 710,255.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M700,269.0 H818" stroke="var(--muted)" stroke-width="1.2" opacity=".55"/><circle cx="711" cy="262.5" r="2.4" fill="var(--muted)" opacity=".7"/><circle cx="720" cy="262.5" r="2.4" fill="var(--muted)" opacity=".45"/>
  <text x="759.0" y="283" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">会計・勤怠ほか</text>
  <text x="759.0" y="296" text-anchor="middle" font-size="9.5" fill="var(--muted)">経費・明細も。群は Q-39</text>
  <circle cx="813" cy="258.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M582,323.0 H680 A10,10 0 0 1 690,333.0 V359.0 A10,10 0 0 1 680,369.0 H582 A10,10 0 0 1 572,359.0 V333.0 A10,10 0 0 1 582,323.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 4"/><path d="M572,337.0 H690" stroke="var(--muted)" stroke-width="1.2" opacity=".55"/><circle cx="583" cy="330.5" r="2.4" fill="var(--muted)" opacity=".7"/><circle cx="592" cy="330.5" r="2.4" fill="var(--muted)" opacity=".45"/>
  <text x="631.0" y="351" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">店舗管理・購買</text>
  <text x="631.0" y="364" text-anchor="middle" font-size="9.5" fill="var(--muted)">有無が未確認 Q-31</text>
  <circle cx="685" cy="326.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M710,323.0 H808 A10,10 0 0 1 818,333.0 V359.0 A10,10 0 0 1 808,369.0 H710 A10,10 0 0 1 700,359.0 V333.0 A10,10 0 0 1 710,323.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><path d="M700,337.0 H818" stroke="var(--accent)" stroke-width="1.2" opacity=".55"/><circle cx="711" cy="330.5" r="2.4" fill="var(--accent)" opacity=".7"/><circle cx="720" cy="330.5" r="2.4" fill="var(--accent)" opacity=".45"/>
  <text x="759.0" y="351" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">拡張・AI</text>
  <text x="759.0" y="364" text-anchor="middle" font-size="9.5" fill="var(--muted)">顧客改修・Claude</text>
  <circle cx="813" cy="326.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="700" y="391" width="118" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <circle cx="813" cy="394" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="759" y="411" text-anchor="middle" font-size="9.8" font-weight="700" fill="var(--text)">AWS Lambda（拡張実行）</text>
  <text x="759" y="426" text-anchor="middle" font-size="9.8" font-weight="700" fill="var(--text)">Claude（経路は未決）</text>
  <rect x="846" y="88" width="214" height="358" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="858" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">サービス HUB<tspan font-weight="400" fill="var(--muted)" font-size="10">　SoE・方式 N21</tspan></text>
  <path d="M872,187.0 H1038 A10,10 0 0 1 1048,197.0 V223.0 A10,10 0 0 1 1038,233.0 H872 A10,10 0 0 1 862,223.0 V197.0 A10,10 0 0 1 872,187.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><path d="M862,201.0 H1048" stroke="var(--accent)" stroke-width="1.2" opacity=".55"/><circle cx="873" cy="194.5" r="2.4" fill="var(--accent)" opacity=".7"/><circle cx="882" cy="194.5" r="2.4" fill="var(--accent)" opacity=".45"/>
  <text x="955.0" y="215" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">ハブサービス（MDM）</text>
  <text x="955.0" y="228" text-anchor="middle" font-size="9.5" fill="var(--muted)">実行はここ・データはデータ HUB</text>
  <circle cx="1043" cy="190.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M875,255.0 H1035 L1048,278.0 L1035,301.0 H875 L862,278.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="955.0" y="276" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="955.0" y="289" text-anchor="middle" font-size="9.5" fill="var(--muted)">仕訳の唯一の経路</text>
  <circle cx="1043" cy="258.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="870" y="315.0" width="178" height="46" rx="8" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.1" opacity=".55"/><rect x="866" y="319.0" width="178" height="46" rx="8" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.1" opacity=".55"/><rect x="862" y="323.0" width="178" height="46" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <g transform="translate(871,337) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#e7157b"/><path d="M43.262 52c-1.566 0-2.84-1.264-2.84-2.818s1.274-2.818 2.84-2.818 2.839 1.264 2.839 2.818S44.827 52 43.26 52m-6.718-13H28.4l-4.072-7 4.072-7h8.144l4.072 7zM22.746 17.636c-1.566 0-2.84-1.264-2.84-2.818S21.18 12 22.746 12s2.84 1.264 2.84 2.818-1.275 2.818-2.84 2.818m20.516 26.728c-.542 0-1.055.109-1.543.272l-3.103-5.198 4.036-6.938c.18-.31.18-.69 0-1l-4.654-8c-.18-.31-.512-.5-.873-.5h-8.324l-2.777-4.651c.963-.881 1.576-2.132 1.576-3.531 0-2.656-2.177-4.818-4.854-4.818s-4.855 2.162-4.855 4.818c0 2.657 2.177 4.818 4.855 4.818.542 0 1.055-.109 1.542-.272l2.566 4.295-4.561 7.841c-.18.31-.18.69 0 1l4.653 8c.18.31.512.5.873.5h9.306c.026 0 .05-.008.075-.01l2.783 4.661c-.962.881-1.575 2.132-1.575 3.531 0 2.656 2.177 4.818 4.854 4.818s4.854-2.162 4.854-4.818c0-2.657-2.177-4.818-4.854-4.818m4.672-18.728c-1.566 0-2.84-1.264-2.84-2.818S46.367 20 47.933 20c1.564 0 2.839 1.264 2.839 2.818s-1.275 2.818-2.84 2.818m3.045.903c1.094-.884 1.809-2.214 1.809-3.721 0-2.656-2.177-4.818-4.854-4.818a4.8 4.8 0 0 0-1.8.353l-2.73-3.921c-.189-.27-.499-.432-.83-.432h-9.067v2h8.54l2.41 3.466a4.78 4.78 0 0 0-1.379 3.352c0 2.657 2.178 4.818 4.856 4.818.434 0 .848-.075 1.25-.182L51.83 32l-3.85 6.616 1.746 1 4.139-7.116c.18-.31.18-.69 0-1zM17.71 43.636c-1.566 0-2.84-1.264-2.84-2.818S16.142 38 17.708 38c1.564 0 2.839 1.264 2.839 2.818s-1.275 2.818-2.84 2.818m2.913 1.011c1.17-.88 1.94-2.261 1.94-3.829 0-2.656-2.177-4.818-4.854-4.818-.7 0-1.364.155-1.965.421L13.17 32l4.472-7.689-1.745-1-4.763 8.189c-.18.31-.18.69 0 1l2.974 5.114c-.771.854-1.256 1.969-1.256 3.204 0 2.657 2.178 4.818 4.855 4.818.368 0 .723-.048 1.066-.125l2.821 4.057c.189.27.498.432.83.432h9.067v-2h-8.537z" fill="#fff"/></g>
  <text x="965.0" y="344" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">EventBridge → SQS</text>
  <text x="965.0" y="357" text-anchor="middle" font-size="9.5" fill="var(--muted)">イベントバス・購読ごとのキュー</text>
  <circle cx="1043" cy="326.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="862" y="391.0" width="186" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="955.0" y="412" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Outbox リレー</text>
  <text x="955.0" y="425" text-anchor="middle" font-size="9.5" fill="var(--muted)">未送信イベントを取り出して送る</text>
  <circle cx="1043" cy="394.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="440" y="454" width="620" height="152" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="452" y="473" font-size="11.5" font-weight="700" fill="var(--accent2)">データ<tspan font-weight="400" fill="var(--muted)" font-size="10">　隔離サブネット。hub スキーマ = データ HUB（SoR）、他は各アプリ（N27）</tspan></text>
  <path d="M572,493 a238.0,11 0 0 1 476,0 v94 a238.0,11 0 0 1 -476,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="810.0" cy="493" rx="238.0" ry="11" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <circle cx="1043" cy="493" r="5" fill="var(--ng)" stroke="var(--ng)" stroke-width="1.6"/>
  <text x="810" y="524" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">Amazon Aurora PostgreSQL</text>
  <text x="810" y="541" text-anchor="middle" font-size="10" fill="var(--muted)">書き込み 1 + 読み取り 1（複数 AZ）／行レベルセキュリティでテナントを分離</text>
  <rect x="583" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="613" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">hub</text>
  <rect x="648" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="678" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">sales</text>
  <rect x="713" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="743" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">production</text>
  <rect x="778" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="808" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">hcm</text>
  <rect x="843" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="873" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">accounting</text>
  <rect x="908" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="938" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">integration</text>
  <rect x="973" y="552" width="60" height="22" rx="6" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1003" y="567" text-anchor="middle" font-size="9.5" fill="var(--text)">ext</text>
  <text x="506" y="561" text-anchor="middle" font-size="9.5" fill="var(--muted)">スキーマ</text>
  <text x="506" y="575" text-anchor="middle" font-size="9.5" fill="var(--muted)">（7 つ・仮）</text>
  <rect x="440" y="614" width="620" height="140" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="452" y="633" font-size="11.5" font-weight="700" fill="var(--accent2)">ワーカー<tspan font-weight="400" fill="var(--muted)" font-size="10">　ECS on Fargate</tspan></text>
  <rect x="572" y="643.0" width="180" height="46" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="662.0" y="664" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">取込ワーカー</text>
  <text x="662.0" y="677" text-anchor="middle" font-size="9.5" fill="var(--muted)">件数・合計を照合して登録</text>
  <circle cx="747" cy="646.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="868" y="643.0" width="180" height="46" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="958.0" y="664" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">ジョブワーカー</text>
  <text x="958.0" y="677" text-anchor="middle" font-size="9.5" fill="var(--muted)">締め・集計などの非同期処理</text>
  <circle cx="1043" cy="646.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="700" y="699.0" width="210" height="46" rx="10" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="805.0" y="720" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">出力・外部連携ワーカー</text>
  <text x="805.0" y="733" text-anchor="middle" font-size="9.5" fill="var(--muted)">ファイル生成・外部 API 呼び出し</text>
  <circle cx="905" cy="702.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="1076" y="88" width="324" height="666" rx="12" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1088" y="107" font-size="11.5" font-weight="700" fill="var(--accent2)">保存・横断・分析<tspan font-weight="400" fill="var(--muted)" font-size="10">　</tspan></text>
  <path d="M1092,128.0 a148.0,9 0 0 1 296,0 l-26.6,28 a121.4,7.6 0 0 1 -242.7,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="1240.0" cy="128.0" rx="148.0" ry="9" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <g transform="translate(1101,137.5) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g>
  <text x="1250.0" y="155" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">S3 証憑・帳票バケット（Object Lock）</text>
  <circle cx="1383" cy="122.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="1088" y="176" width="300" height="270" rx="10" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="1100" y="196" font-size="10.5" font-weight="700" fill="var(--text)">横断（全体にかかる）</text>
  <rect x="1098" y="206" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1166" y="226" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AWS CloudTrail</text>
  <text x="1166" y="241" text-anchor="middle" font-size="9.5" fill="var(--muted)">操作の記録</text>
  <rect x="1242" y="206" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1310" y="226" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Amazon CloudWatch</text>
  <text x="1310" y="241" text-anchor="middle" font-size="9.5" fill="var(--muted)">監視・ログ</text>
  <rect x="1098" y="264" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1166" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AWS KMS</text>
  <text x="1166" y="299" text-anchor="middle" font-size="9.5" fill="var(--muted)">暗号鍵</text>
  <rect x="1242" y="264" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1310" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Secrets Manager</text>
  <text x="1310" y="299" text-anchor="middle" font-size="9.5" fill="var(--muted)">接続情報</text>
  <rect x="1098" y="322" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1166" y="342" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AWS Backup</text>
  <text x="1166" y="357" text-anchor="middle" font-size="9.5" fill="var(--muted)">復元は全テナント単位</text>
  <rect x="1242" y="322" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1310" y="342" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Amazon GuardDuty</text>
  <text x="1310" y="357" text-anchor="middle" font-size="9.5" fill="var(--muted)">脅威の検知</text>
  <rect x="1098" y="380" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1166" y="400" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">EventBridge Scheduler</text>
  <text x="1166" y="415" text-anchor="middle" font-size="9.5" fill="var(--muted)">定期ジョブの起動</text>
  <rect x="1242" y="380" width="136" height="46" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1310" y="400" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Amazon SES</text>
  <text x="1310" y="415" text-anchor="middle" font-size="9.5" fill="var(--muted)">メール送信</text>
  <rect x="1088" y="462" width="300" height="284" rx="10" fill="none" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="6 5"/>
  <text x="1100" y="482" font-size="10.5" font-weight="700" fill="var(--info)">分析基盤（Q-32 未決）</text>
  <path d="M1100,506.0 a138.0,9 0 0 1 276,0 l-24.8,28 a113.2,7.6 0 0 1 -226.3,0 Z" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="5 4"/><ellipse cx="1238.0" cy="506.0" rx="138.0" ry="9" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <g transform="translate(1109,515.5) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M26.99 18.043h1v-1.006h-1zm-1.997 1.005v-3.016c0-.555.447-1.005.999-1.005h2.997c.552 0 .998.45.998 1.005v3.016c0 .555-.446 1.005-.998 1.005h-2.997c-.552 0-.999-.45-.999-1.005m7.99-6.032h1v-1.005h-1zm-1.997 1.005v-3.016c0-.555.447-1.005 1-1.005h2.996c.552 0 .999.45.999 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.552 0-.999-.45-.999-1.006m3.996 7.038h.999v-1.006h-1zm-1-3.016h2.997c.553 0 1 .45 1 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.553 0-1-.45-1-1.006v-3.016c0-.555.447-1.005 1-1.005m-10.361 8.436c-.339-.055-.644-.111-.94-.168l8.137 12.286c.11.165.168.36.168.558v2.283c1.047.286 2.024.29 2.997.015v-2.298c0-.199.059-.394.169-.559l8.163-12.286c-.3.057-.61.114-.95.169-2.446.388-5.681.61-8.88.61-3.198 0-6.43-.222-8.864-.61m-4.112-1.33c-.341-.305-.509-.653-.509-1.067 0-1.285 2.112-2.838 12.172-2.948l.021 2.01c-4.632.051-7.763.514-9.3.929 1.763.477 5.517 1.005 10.592 1.005 4.813 0 8.443-.473 10.317-.929-.827-.192-2.056-.413-3.798-.627l.243-1.996c6.245.768 6.753 1.612 6.753 2.556 0 .413-.169.76-.51 1.065L35.98 39.46v2.71c0 .41-.247.78-.626.933a7.4 7.4 0 0 1-2.813.563c-.943 0-1.905-.184-2.9-.553a1.01 1.01 0 0 1-.652-.943V39.46zm18.387 22.656c.158.369.083.796-.19 1.089l-4.494 4.791a1 1 0 0 1-1.455 0l-4.494-4.791a1.01 1.01 0 0 1-.19-1.089 1 1 0 0 1 .917-.607h1.997v-2.01h1.998v3.015c0 .555-.446 1.006-.999 1.006h-.68l2.179 2.322 2.178-2.322h-.68c-.553 0-1-.45-1-1.006v-3.016h1.999v2.01h1.997c.399 0 .76.24.917.608" fill="#fff"/></g>
  <text x="1248.0" y="533" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">S3 データレイク（Iceberg）＋ AWS Glue</text>
  <circle cx="1371" cy="500.0" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1100,587.0 a138.0,11 0 0 1 276,0 v46 a138.0,11 0 0 1 -276,0 Z" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="5 4"/><ellipse cx="1238.0" cy="587.0" rx="138.0" ry="11" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <g transform="translate(1109,608.5) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M40.419 28.025c-.7 0-1.271-.569-1.271-1.269a1.271 1.271 0 0 1 2.542 0c0 .7-.571 1.269-1.271 1.269m-3.784 9.063c-.7 0-1.27-.569-1.27-1.268a1.27 1.27 0 0 1 2.54 0 1.27 1.27 0 0 1-1.27 1.268m-9.081-1.511c-.7 0-1.27-.568-1.27-1.268a1.27 1.27 0 0 1 2.54 0c0 .7-.57 1.268-1.27 1.268m-3.783 8.308a1.27 1.27 0 0 1-1.271-1.267 1.271 1.271 0 0 1 2.541 0 1.27 1.27 0 0 1-1.27 1.267m16.648-20.392a3.27 3.27 0 0 0-3.271 3.263c0 1.04.499 1.957 1.259 2.555l-1.301 3.293c-.155-.023-.31-.047-.471-.047a3.27 3.27 0 0 0-3.022 2.026l-2.826-.642a3.26 3.26 0 0 0-6.503.368c0 .79.293 1.504.762 2.07l-1.273 2.974h-.002a3.27 3.27 0 0 0-3.271 3.265 3.27 3.27 0 0 0 6.541 0c0-1.087-.54-2.045-1.36-2.638l1.075-2.516c.257.064.521.109.798.109 1.222 0 2.278-.68 2.839-1.674l3.076.698a3.27 3.27 0 0 0 3.166 2.487 3.27 3.27 0 0 0 3.27-3.264c0-.917-.383-1.744-.996-2.337l1.373-3.476c.046.002.09.014.137.014a3.27 3.27 0 0 0 3.271-3.265 3.27 3.27 0 0 0-3.271-3.263M32 52.004c-8.055 0-13-2.376-13-4.08V19.354c2.768 1.946 7.991 2.972 13 2.972s10.232-1.026 13-2.972v28.568c0 1.705-4.945 4.081-13 4.081m0-40.008c8.055 0 13 2.428 13 4.168s-4.945 4.167-13 4.167-13-2.427-13-4.167 4.945-4.168 13-4.168m15 4.168C47 12.16 39.272 10 32 10c-7.271 0-15 2.16-15 6.164l.002.02H17v31.74C17 51.87 24.729 54 32 54c7.272 0 15-2.13 15-6.077v-31.74h-.002z" fill="#fff"/></g>
  <text x="1248.0" y="623" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Amazon Redshift Serverless</text>
  <text x="1248.0" y="636" text-anchor="middle" font-size="9.5" fill="var(--muted)">集計済みのデータ</text>
  <circle cx="1371" cy="579.0" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M1238,545 L1238,573" fill="none" stroke="var(--info)" stroke-width="2.2" stroke-dasharray="2 4" marker-end="url(#manaE1)"/>
  <text x="1238" y="676" text-anchor="middle" font-size="10" fill="var(--text)">組み込み分析の画面は</text>
  <text x="1238" y="692" text-anchor="middle" font-size="10" fill="var(--text)">API ゲートウェイ経由でここを照会する</text>
  <text x="1238" y="718" text-anchor="middle" font-size="9.5" fill="var(--muted)">BI ツールを別に持たない前提</text>
  <path d="M190,142 L238,142" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <circle cx="214" cy="142" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="214" y="145.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">1</text>
  <path d="M190,210 L238,210" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)" marker-start="url(#mapiE1)"/>
  <circle cx="214" cy="210" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="214" y="213.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">2</text>
  <path d="M406,142 L448,142" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <circle cx="427" cy="142" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="427" y="145.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">3</text>
  <path d="M558,142 L570,142" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <path d="M695,167 L695,183" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <path d="M820,210 L860,210" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)" marker-start="url(#mapiE1)"/>
  <circle cx="840" cy="210" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="840" y="213.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">4</text>
  <path d="M631,371 L631,480" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <circle cx="631" cy="436" r="10" fill="var(--muted)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="631" y="439.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">5</text>
  <path d="M955,480 L955,439" fill="none" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#mevtE1)"/>
  <circle cx="955" cy="460" r="10" fill="var(--accent2)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="955" y="463.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">6</text>
  <path d="M955,389 L955,371" fill="none" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#mevtE1)"/>
  <path d="M955,313 L955,303" fill="none" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 4" marker-end="url(#mevtE1)"/>
  <path d="M860,278 L820,278" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <circle cx="840" cy="278" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="840" y="281.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">7</text>
  <path d="M759,371 L759,389" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <path d="M190,606 L238,606" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <circle cx="214" cy="606" r="10" fill="var(--warn)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="214" y="609.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">8</text>
  <path d="M322,631 L322,641" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <path d="M406,666 L570,666" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <circle cx="492" cy="666" r="10" fill="var(--warn)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="492" y="669.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">9</text>
  <path d="M662,641 L662,600" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <path d="M958,641 L958,600" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)" marker-start="url(#msqlE1)"/>
  <path d="M810,600 L810,697" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <path d="M698,722 L406,722" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <circle cx="556" cy="722" r="10" fill="var(--warn)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="556" y="725.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">10</text>
  <path d="M238,722 L190,722" fill="none" stroke="var(--warn)" stroke-width="2.8" marker-end="url(#mfileE1)"/>
  <path d="M448,346 L190,346" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)" marker-start="url(#mapiE1)"/>
  <circle cx="214" cy="346" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="214" y="349.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">11</text>
  <path d="M820,142 L1090,142" fill="none" stroke="var(--accent)" stroke-width="2.0" marker-end="url(#mapiE1)"/>
  <circle cx="955" cy="142" r="10" fill="var(--accent)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="955" y="145.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">12</text>
  <path d="M1050,520 L1098,520" fill="none" stroke="var(--info)" stroke-width="2.2" stroke-dasharray="2 4" marker-end="url(#manaE1)"/>
  <circle cx="1070" cy="520" r="10" fill="var(--info)" stroke="var(--bg3)" stroke-width="2"/>
  <text x="1070" y="523.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">13</text>
  <rect x="12" y="770" width="1388" height="44" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="28" y="797" font-size="11.5" font-weight="700" fill="var(--accent2)">開発・リリース</text>
  <rect x="128" y="779" width="176" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="216.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">Docker（開発環境・Ubuntu）</text>
  <rect x="318" y="779" width="130" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="383.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">GitHub（原本）</text>
  <path d="M308,792 L314,792" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <rect x="464" y="779" width="252" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="590.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">GitHub Actions（OIDC で AWS に入る）</text>
  <path d="M452,792 L460,792" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <rect x="732" y="779" width="212" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="838.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">Amazon ECR（コンテナイメージ）</text>
  <path d="M720,792 L728,792" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <rect x="960" y="779" width="168" height="26" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="1044.0" y="796" text-anchor="middle" font-size="10.5" fill="var(--text)">ECS on Fargate へ配置</text>
  <path d="M948,792 L956,792" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#msqlE1)"/>
  <text x="1146" y="796" font-size="10.5" fill="var(--muted)">構成のコード化（IaC）は未決</text>
  <path d="M16,848 L50,848" stroke="var(--accent)" stroke-width="2.0"/>
  <text x="58" y="852" font-size="10.5" fill="var(--text)">同期 API（HTTPS）</text>
  <path d="M206.5,848 L240.5,848" stroke="var(--accent2)" stroke-width="2.0" stroke-dasharray="6 4"/>
  <text x="248.5" y="852" font-size="10.5" fill="var(--text)">非同期イベント</text>
  <path d="M334.0,848 L368.0,848" stroke="var(--warn)" stroke-width="2.8"/>
  <text x="376.0" y="852" font-size="10.5" fill="var(--text)">ファイル</text>
  <path d="M430.0,848 L464.0,848" stroke="var(--info)" stroke-width="2.2" stroke-dasharray="2 4"/>
  <text x="472.0" y="852" font-size="10.5" fill="var(--text)">分析への抽出</text>
  <path d="M547.0,848 L581.0,848" stroke="var(--muted)" stroke-width="1.5"/>
  <text x="589.0" y="852" font-size="10.5" fill="var(--text)">SQL</text>
  <text x="652.5" y="852" font-size="10.5" font-weight="700" fill="var(--muted)">右上の点 = 置き場所</text>
  <circle cx="784.5" cy="848" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="794.5" y="852" font-size="10.5" fill="var(--text)">公開サブネット</text>
  <circle cx="884.0" cy="848" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="894.0" y="852" font-size="10.5" fill="var(--text)">プライベートサブネット</text>
  <circle cx="1025.5" cy="848" r="5" fill="var(--ng)" stroke="var(--ng)" stroke-width="1.6"/>
  <text x="1035.5" y="852" font-size="10.5" fill="var(--text)">隔離サブネット</text>
  <circle cx="1125.0" cy="848" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="1135.0" y="852" font-size="10.5" fill="var(--text)">VPC の外</text>
<text x="630.0" y="901.0" text-anchor="end" font-size="9.5" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置:</text><rect x="638.0" y="888.0" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="680" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L1 利用者接点</text><rect x="726.0" y="888.0" width="62" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="757" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">入口バー</text><rect x="792.0" y="888.0" width="94" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="839" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L2 拡張・自動化</text><rect x="890.0" y="888.0" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="932" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L3 業務アプリ</text><rect x="978.0" y="888.0" width="96" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="1026" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L4 サービス HUB</text><rect x="1078.0" y="888.0" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="1120" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L5 データ基盤</text><rect x="1166.0" y="888.0" width="82" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="1207" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L6 分析・活用</text><rect x="1252.0" y="888.0" width="74" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="1289" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L7 実行基盤</text><rect x="1330.0" y="888.0" width="62" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="1361" y="900.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">横断 3 帯</text>
</svg>

<!-- /diagram:e-01 -->

**細かい図なので、右上の「拡大」で開いて見ること。**

### 1.1 読み方

| 見るところ | 意味 |
|---|---|
| **列** | 左から、利用者・外部 → 入口 → 業務アプリ → サービス HUB → 保存・分析。業務アプリの下の帯がデータで、そのうち **`hub` スキーマがデータ HUB**（他のスキーマは各アプリの取引の正本。D-14）。データは左から右へ入り、ファイルは下段を通る |
| **2 つの HUB** | **サービス HUB**（SoE・リアルタイムの中継点）と**データ HUB**（SoR・唯一の正式データ）は [データの置き場所と管理](05-data-future.md) §1.0 の分け方。ハブサービス（MDM）は**動く場所**がサービス HUB の列、**持つデータ**はデータ HUB（同書 §1.0 からの解釈。マスタを登録・変更する場所は N26 で未決）。データ HUB を同じ Aurora に置くか別にするかは N27 で未決 |
| **最下段** | 開発・リリース。手元の Docker（Ubuntu。D-21）→ GitHub → Actions → ECR → ECS。**AWS は本番**で、PoC 段階の Vercel はこの図の外（D-12） |
| **線の種類** | 青の実線＝同期 API ／ 紫の破線＝非同期イベント ／ 橙の太線＝ファイル ／ 水色の点線＝分析への抽出 |
| **箱の右上の点** | 置き場所。橙＝公開サブネット ／ 青＝プライベートサブネット ／ 赤＝隔離サブネット ／ 白抜き＝VPC の外（AWS が運用する） |
| **破線の箱** | 未確認・未着手・未決 |

### 1.2 この構成で仮に置いていること

図を描くために置いた前提で、決定ではない。

| # | 置いたこと | 理由 | 依存する未決 |
|---|---|---|---|
| 1 | **サーバ（EC2）を 1 台も持たない** | ホスト OS の更新を自分の仕事にしない（**コンテナイメージの中の更新は残る**）。@8,000 円/月では運用対象の数がそのまま粗利を削る | — |
| 2 | **入口は画面・API とファイルの 2 系統だけ** | 入口が増えるほど、認証・監査・課金計測の取りこぼしが増える | — |
| 3 | **ファイルは必ず S3 に一度置く** | 受け取った原本を残し、取込の失敗をやり直せるようにする | — |
| 4 | **DB は 1 つ。スキーマで所有者を分ける** | 伝票登録とマスタ整合の検査を同じトランザクションでできる（[システム構成](02-system.md) §3） | Q-03 / Q-36 / Q-30 |
| 5 | **分析だけは最初から外に出す** | 会計データは消せず増え続けるので、後から剥がすのが最も高くつく | Q-32 |

---

## 2. データの流れ（13 本）

図の番号と対応する。

| # | 経路 | 方式・形式 | 流れるもの |
|---|---|---|---|
| 1 | 利用者 → CloudFront + WAF | HTTPS | 画面の表示、API 呼び出し |
| 2 | 顧客の ID 基盤 ⇔ Cognito | SAML 2.0 / OIDC | 企業のアカウントでのサインイン |
| 3 | CloudFront → ALB → API ゲートウェイ → 業務アプリ | HTTPS・JSON | 画面からの照会と更新。**ここでテナントを確定する** |
| 4 | 業務アプリ ⇔ ハブサービス（MDM） | 内部 API・JSON | 採番、マスタの登録・更新。**照会は当面、`hub` スキーマを読み取り専用で直接読む**（[システム構成](02-system.md) §3 の配信方式の段階 1）。どちらの経路でも基準日を付ける（**直接読む経路でそれを強制する手段は未定**） |
| 5 | 業務アプリ → Aurora | SQL | 業務データの更新。**送るイベントも同じトランザクションで書く** |
| 6 | Aurora → Outbox リレー → EventBridge → SQS | JSON イベント | 受注確定・出荷確定・給与確定などの「確定した事実」 |
| 7 | 仕訳ゲートウェイ → 会計 | 内部 API・JSON | 仕訳。**会計へ書く経路はここだけ** |
| 8 | ファイルの相手 → Transfer Family → S3 取込バケット | SFTP | 移行データ、取引先からの受発注（入金明細は画面から上げる。下の表） |
| 9 | S3 取込バケット → 取込ワーカー → Aurora | ファイル読み込み → SQL | **件数と合計を照合してから**登録する |
| 10 | Aurora → 出力・外部連携ワーカー → S3 出力バケット → 相手 | ファイル | 振込データ、仕訳データ、行政への提出ファイル |
| 11 | 出力・外部連携ワーカー ⇔ NAT Gateway ⇔ API の相手 | HTTPS | 決済、電子インボイスの送受信（行政の電子申請と銀行の API 接続は将来） |
| 12 | 業務アプリ → S3 証憑・帳票バケット | HTTPS（AWS の API） | 請求書・領収書などの証憑、発行した帳票。**利用者はアプリ経由で上げ下ろしする**（ブラウザと S3 を直接つなぐかは未定） |
| 13 | Aurora の hub（データ HUB）→ S3 データレイク → Redshift Serverless | 抽出（**方式は未決**） | 分析用のデータ。全社の参照・集計はデータ HUB から（D-14） |

> **図に線を引いていない経路が 4 つある**（読みやすさのため表で補う）。
>
> | 経路 | 中身 |
> |---|---|
> | SQS → 各業務アプリ | イベントを受け取るのは仕訳ゲートウェイだけではない（在庫引当など） |
> | 各サービス → Aurora | ハブサービス・ワーカーを含め、すべてのサービスが Aurora に接続する |
> | 画面 → S3 取込・出力 | SFTP を使わず、画面から上げ下ろしする経路（入金明細・仕訳データなど）。1 と同じ入口を通り、アプリが S3 取込バケット / S3 出力バケットに置く |
> | 外部の通知 → ALB | 決済などの相手から呼ばれる経路（Webhook）。1 と同じ入口を通す |

---

## 3. 外部とのつなぎ方と、ファイルのやり取り

[プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)の外部 IF（B1〜B11）を、上の構成のどこで受けるかに割り当てた。

**ファイル形式の列は想定**（仕様書は未確認。[確認事項一覧](../verification-items.md) の AR-03-3）、**「いつから」の列は案**。

| ID | 相手 | 向き | つなぎ方 | ファイル形式（想定） | 受け口 | いつから |
|---|---|---|---|---|---|---|
| B1 | 銀行（振込） | 出 | 振込ファイルを出力し、**利用者が自分でネットバンキングへ上げる** | 全銀フォーマット（固定長テキスト） | S3 出力バケット | 検証段階 |
| B1 | 銀行（入金明細） | 入 | 明細ファイルを画面から上げる | 全銀フォーマット / CSV | S3 取込バケット | 検証段階 |
| B2 | 電子インボイス | 双方向 | **接続事業者の API を呼ぶ**（自社では接続点にならない） | JP PINT（XML） | 出力・外部連携ワーカー | 本番段階（対応水準は Q-04） |
| B3 | 電子帳簿保存法 | 保存 | — | PDF・画像・XML | S3 証憑・帳票バケット | 検証段階（対応水準は Q-04。**Object Lock で保存要件を満たせるかは未確認**） |
| B4 | e-Tax / eLTAX | 出 | 提出用ファイルを出力し、利用者が提出する | 各システムの取込形式（CSV / XML） | S3 出力バケット | 本番段階 |
| B5 | e-Gov | 出 | 同上。API 接続は後回し | 同上 | S3 出力バケット | 本番段階 |
| B6 | 会計事務所・税理士 | 双方向 | 仕訳データの出力と取込 | CSV | S3 取込 / 出力バケット | 検証段階 |
| B7 | 販売・購買 EDI | 双方向 | **未確認**。SFTP を仮に置いたが、業種の標準手順に従う | 業種ごとの標準 | Transfer Family | **未定** |
| B8 | 決済 | 双方向 | 決済代行の API と通知 | JSON | ALB / NAT Gateway | **未定** |
| B9 | 現行システムからの移行 | 入 | 抽出ファイルを SFTP か画面で受ける | CSV / データベースの書き出し | Transfer Family / S3 取込バケット | 検証段階（PoC 段階では試験データを S3 に直接置く） |
| B10 | 企業の ID 基盤 | 入 | SAML 2.0 / OIDC | — | Cognito | 検証段階 |
| B11 | GitHub | 入 | GitHub Actions から OIDC で AWS に入る | コンテナイメージ | ECR | PoC 段階 |

### 3.1 最初は「人が運ぶ」で始める

**B1・B4・B5 は、相手のシステムに直接つながない形から始める。** GrowthNow はファイルを作るまでを受け持ち、銀行や行政への提出は利用者が行う。

| | 直接つなぐ | **ファイルを作って人が運ぶ** |
|---|---|---|
| 相手ごとの接続契約・審査 | 要る | **要らない** |
| 障害時の切り分け | 相手との間で難しい | 手元のファイルを見れば分かる |
| 利用者の手間 | 無い | 1 回の上げ下ろしが残る |

[ビジネスアーキテクチャ](01-business.md) §8 の「二重入力をなくす」には反しない。打ち直しは無くなり、**残るのはファイルを 1 つ運ぶ操作だけ**だ。

### 3.2 ファイル取込で守ること

| # | 決まり | 破るとどうなる |
|---|---|---|
| 1 | **受け取った原本を S3 に残す**（上書きしない） | 取込の不具合を後から検証できない |
| 2 | **件数と合計金額を照合してから登録する** | 途中で切れたファイルが気づかれずに入る |
| 3 | **同じファイルを 2 回入れても結果が変わらない**ようにする | 再実行のたびに二重登録が起きる |
| 4 | **1 ファイルは全部入るか、全部入らないか** | 半分だけ入った状態が残り、手で直すことになる |
| 5 | 取込の結果（成功・失敗・件数）を**利用者に返す** | 入ったかどうかを問い合わせる仕事が生まれる |

---

## 4. 使う技術 — OS / ミドルウェア / ソフトウェア

**ホストの OS は持たない。** 持つのはコンテナイメージの中身（土台の Linux・ミドルウェア・載せるもの）で、**イメージの中の更新は自分の仕事として残る。**

| 部品 | 動かす場所 | OS | ミドルウェア・実行環境 | 載せるもの |
|---|---|---|---|---|
| 画面 | S3 + CloudFront | 持たない | — | 画面のプログラム（TypeScript。**枠組みは未決**） |
| API ゲートウェイ（自作） | ECS on Fargate | コンテナ内の Linux（**土台は Ubuntu と仮置き**） | Python 3 系 + ASGI サーバ | 認証の検証、テナント確定、監査、利用量の計測 |
| 販売管理 | ECS on Fargate | 同上 | Python 3 系（**既存。枠組みは未確認**） | 既存のベータ版 |
| 生産管理 | ECS on Fargate | 同上 | **Java と仮置き**（オーナー方針。実物は未確認） | 既存の PoC |
| HCM / 会計 / 店舗管理 | ECS on Fargate | 同上 | **Python か Java（既存の言語が未確認）** | 既存または新規 |
| ハブサービス（MDM）・仕訳・ワーカー | ECS on Fargate | 同上 | Python 3 系 | ハブサービス・仕訳ゲートウェイ・各ワーカー（新規） |
| 拡張の実行 | AWS Lambda | 持たない | Lambda の実行環境（Python） | 顧客が定義した処理。**時間制限とテナント別の上限をかける** |
| AI エージェント | Claude を呼ぶ（Bedrock か Anthropic の API かは未決。D-11 は経路を決めていない） | 持たない | — | エージェントの定義。**Claude Code と Claude に寄せる**（D-11）。Bedrock 経由か Anthropic の API か、製品の中で Claude Code をどう動かすかは未決で、構成には反映していない |
| データベース | Aurora PostgreSQL | 持たない | PostgreSQL 互換（**版は未決**） | スキーマ 7 つ、行レベルセキュリティの定義 |
| イベント | EventBridge / SQS | 持たない | — | イベントの定義（JSON） |
| 分析 | S3 / Glue / Redshift Serverless | 持たない | Apache Iceberg / SQL | 変換の定義（**道具は未決**） |
| リリース | GitHub Actions | GitHub が用意する実行環境 | Docker | ワークフロー |
| 開発環境 | 開発者の手元 | 手元の OS | **Docker**（オーナー方針） | 本番と同じ土台（Ubuntu）のコンテナで動かす想定。Dev Container か Compose かは未決 |

### 4.1 スキーマの割り当て（仮）

| スキーマ | 持ち主 | 中身 | 他からの扱い |
|---|---|---|---|
| `hub` | ハブサービス | 取引先・品目・組織・従業員、コードの対応、伝票どうしの連結、**共通トランザクション（在庫の移動と残高。範囲は Q-40）**。在庫は「両方」の区分とする案（[データの置き場所と管理](05-data-future.md) §1.0）。両方で持つデータはデータ HUB が完全な正本（D-13）。いまの値をサービス HUB 側に分けるかは N27（データ HUB の置き場所と同期の間隔） | 読み取り専用で直接参照。書き込みは API 経由 |
| `sales` | 販売管理 | 見積・受注・出荷・請求 | 触らない |
| `production` | 生産管理 | 製造指示・実績 | 触らない |
| `hcm` | HCM | 人事・勤怠・給与・評価（勤怠をここに置くかは Q-39 で未決。仮の 4 群では勤怠・経費・明細は HCM と別の群で、その群のスキーマは未割り当て） | 触らない |
| `accounting` | 会計 | 仕訳・元帳・会計期間 | 触らない。**書くのは仕訳ゲートウェイ経由のみ** |
| `integration` | サービス HUB | 送信待ちイベント（Outbox）、ジョブテーブル、取込の履歴。在庫などのいまの値・採番の連番・冪等キーをここに置くかは N27 | 各アプリは自分のイベントを書くだけ |
| `ext` | 拡張機構 | 顧客が足した項目 | 本体のテーブルに列を足さない |

- **在庫は仮に `hub` へ置いた。** 販売・生産・店舗の 3 つが見るため、1 つのアプリの中には置けない（D-09: 製品の括り方 / [アーキテクチャ全体像](00-overview.md) §3）。どこまで共通側に上げるかは Q-40 で決まる
- **在庫を `hub` に置くと、引当は受注登録と別のトランザクションになる。** どのサービスが引当を行うかは Q-40（MDM にどこまで上げるか）と合わせて決める
- スキーマの呼び名は `hub` / `integration` で、システムアーキテクチャ全体図（図 A-01）・[システム構成](02-system.md)と同じ

**全テーブルに `tenant_id` を持たせ、行レベルセキュリティ（RLS。§10）で絞る。** 既存アプリのテーブルに `tenant_id` があるかは未確認（Q-35: 既存 DB の 6 項目）。

---

## 5. AWS のサービス一覧

「段階」は §7 の 3 つの段階。**PoC 段階（最小）／ 検証段階 ／ 本番段階**。

| 区分 | サービス | 役割 | 置き場所 | 段階 |
|---|---|---|---|---|
| 入口 | Amazon Route 53 | 名前解決 | VPC の外 | 検証 |
| 入口 | Amazon CloudFront | 画面の配信、API の前段 | VPC の外 | 検証 |
| 入口 | AWS WAF | 不正なアクセスの遮断 | VPC の外 | 本番 |
| 入口 | Amazon Cognito | 利用者認証、企業 SSO | VPC の外 | 検証 |
| 入口 | Application Load Balancer | コンテナへの振り分け | 公開サブネット | **PoC** |
| 入口 | AWS Transfer Family | SFTP の受け口 | VPC の外 | 検証 |
| 実行 | Amazon ECS on AWS Fargate | 業務アプリ・サービス HUB・ワーカー | プライベートサブネット（**PoC 段階だけ公開サブネット**） | **PoC** |
| 実行 | Amazon ECR | コンテナイメージの置き場 | VPC の外 | **PoC** |
| 実行 | AWS Lambda | 顧客の拡張の実行 | VPC の外 | 本番 |
| 実行 | Amazon Bedrock | 生成 AI の呼び出し | VPC の外 | 本番 |
| データ | Amazon Aurora PostgreSQL | 業務データとマスタ | 隔離サブネット | **PoC**（最小は単一 AZ の RDS でよい） |
| データ | Amazon S3 | 取込・出力・証憑・データレイク | VPC の外 | **PoC**（最小は 1 本） |
| データ | S3 Object Lock | 証憑を消せない形で保存 | — | 検証 |
| 統合 | Amazon EventBridge | イベントの配り先を決める | VPC の外 | 検証 |
| 統合 | Amazon SQS | イベントの受け手ごとのキュー、失敗の退避（**ジョブには使わない**） | VPC の外 | 検証 |
| 統合 | Amazon EventBridge Scheduler | 定期ジョブの起動 | VPC の外 | 検証 |
| 分析 | AWS Glue | 業務の意味の目録（§8.1 の ③）、データレイクの目録と変換 | VPC の外 | 業務の意味の目録は検証、データレイクは本番。目録を持つ環境は未決（N18） |
| 分析 | Amazon Redshift Serverless | 集計済みデータの照会 | プライベートサブネット | 本番 |
| 通信 | NAT Gateway | 外部 API を呼ぶ出口 | 公開サブネット | 検証 |
| 通信 | VPC エンドポイント | S3 などへ外に出ずにつなぐ | プライベートサブネット | 検証 |
| 横断 | AWS CloudTrail | AWS 上の操作の記録 | — | 検証 |
| 横断 | Amazon CloudWatch | 監視・ログ・警報 | — | **PoC** |
| 横断 | AWS KMS | 暗号鍵 | — | 検証 |
| 横断 | AWS Secrets Manager | DB の接続情報 | — | **PoC** |
| 横断 | AWS Backup | バックアップと復元 | — | 検証 |
| 横断 | Amazon GuardDuty | 脅威の検知 | — | 本番 |
| 横断 | Amazon SES | メールの送信 | — | 検証 |
| 横断 | AWS Organizations / IAM Identity Center | アカウントの分離と入り方 | — | 検証 |

**PoC 段階で使うのは 7 つ**（ALB / ECS on Fargate / ECR / PostgreSQL / S3 / CloudWatch / Secrets Manager）。**本節の 7 つは AWS で PoC をする場合の構成。PoC 段階は Vercel（D-12: 本番は AWS、PoC 段階は Vercel）。**確かめるのは **行レベルセキュリティでテナントが本当に分かれるか** の 1 点だ。

**PoC 段階だけは、コンテナを公開サブネットに置いてパブリック IP を付ける。** プライベートのコンテナが ECR からイメージを取るための NAT Gateway・VPC エンドポイントを検証段階に回しているためだ。ALB からの通信だけを受ける設定にし、検証段階でプライベートへ移す。

### 5.1 キューとイベントの使い分け

| 用途 | 使うもの | 理由 |
|---|---|---|
| ジョブ（締め・集計・取込） | **PostgreSQL のジョブテーブル**（`integration` スキーマ） | [システム構成](02-system.md) §3 のとおり。テナントごとの順番の制御を自分で書ける |
| モジュール間のイベント | Outbox → EventBridge → SQS（**仮置き。Q-34: イベント配信基盤に何を使うか**） | 失敗の退避と再送を自作しないため |

**イベントも PostgreSQL だけで済ませる案とは比べていない**（§9）。

---

## 6. ネットワークとアカウント

### 6.1 ネットワーク

| 区画 | 置くもの | 外との通信 |
|---|---|---|
| 公開サブネット | ALB、NAT Gateway | 外から入れる |
| プライベートサブネット | コンテナ（業務アプリ・サービス HUB・ワーカー）、Redshift Serverless（本番段階） | 外からは入れない。外へは NAT Gateway 経由 |
| 隔離サブネット | Aurora | **外と通信しない**。コンテナからのみ |

複数の AZ にまたがって同じ区画を作る。S3 など AWS のサービスへは VPC エンドポイントでつなぎ、NAT Gateway を通る通信を外部 API の呼び出しだけに絞る。PoC 段階だけはコンテナも公開サブネットに置く（§5）。

ALB は公開サブネットに置くため、**CloudFront を通らない直接のアクセスを塞ぐ設定**が別に要る（方法は未確認）。

### 6.2 アカウント

| アカウント | 用途 | 段階 |
|---|---|---|
| 開発 | 日々の開発と PoC | PoC |
| 検証 | 本番と同じ構成での確認 | 検証 |
| 本番 | 顧客のデータ | 本番 |
| ログ保管 | 操作の記録を別の場所に集める | 検証 |

**本番のデータを開発に持ち込まない**ために分ける。開発者が本番アカウントに常時入れる形にはしない。

---

## 7. クラウド配置の方針 — 本番は AWS

`cloud-engineer` の結論。

| | 推奨 |
|---|---|
| 配置 | **本番は AWS 一本化。** PoC 段階は Vercel（D-12: 本番は AWS、PoC 段階は Vercel）。本番で Vercel を使うかは、画面層の高速反復が明確に必要になった時点で再検討 |
| テナント分離 | **インフラ層（RLS）で強制し、アプリ層はそれに乗る。** ベースはプール方式 |
| 最初の一歩 | **「RLS によるテナント分離 PoC」。インフラ選択より先に検証する価値がある** |

理由は 3 つ。

1. 会計・監査証跡を持つ基幹は、法令対応機能（WORM・RLS・CloudTrail）がネイティブで揃う側に置くべき。Vercel 単独では DB・WORM ストレージ・テナント別ジョブ分離のいずれも満たせず、**AWS 相当を外付けすることになって併用の利点が消える**
2. 本リポジトリに **Vercel の標準が 0 件**で、1 月のスケジュールへの影響が大きい
3. Python / Java はいずれも AWS との親和性が高い

> **@8,000 円/月で成立するかは未試算。** AWS は固定費を 18 万ライセンスで希釈できる可能性がある一方、Vercel の使用量課金はトラフィック増で跳ねやすい、という理解にとどまる（出典未確認）。

<details>
<summary>詳細: バックアップ・復元で「できないこと」</summary>

プール方式を選ぶと、**構造的にできないことがある**。

| 要求 | 答え |
|---|---|
| インフラ障害からの復旧 | PITR 等。**復元単位は全テナント。1 社だけの切り出し復元はできない** |
| 1 テナントの誤入力を戻す | **インフラの復元では対応しない。** 会計は追記専用なので、**アプリ機能として「訂正」を用意**する（戻すのではなく訂正を追記する運用に倒す） |
| 1 テナントの過去状態を見たい | `tenant_id` でフィルタした論理エクスポート（**本番への書き戻しではない**） |

**「顧客 A だけ昨日の状態に戻す」には、インフラのバックアップ機能だけでは応えられない。** 契約・SLA に関わるので、関係者に先に明示しておく必要がある（Q-36）。

</details>

<details>
<summary>詳細: 段階的に始める順序</summary>

| 段階 | 構成 | 検証すること |
|---|---|---|
| **PoC 段階（最小）** | 単一 AWS アカウント / RDS PostgreSQL（Single-AZ）/ ECS Fargate 1 サービス / S3 1 本 | **RLS が実際に機能するか。Q-03（テナント分離の水準）の判断材料にする** |
| 検証段階 | Multi-AZ / 環境分離（dev・staging アカウント）/ S3 Object Lock / CloudTrail | 電帳法・インボイス対応を**機能として**満たせるか |
| 本番段階 | 本番アカウント / WAF / テナント別ジョブキュー分離 / 監視強化 | 830 社・18 万ライセンス規模への移行 |

</details>

## 8. Aurora・Glue への導入と反映（素案）

**素案（1 つも動かしていない）。** 何を・どこから・どの経路で Aurora と Glue Data Catalog に入れるかを、承認の順番まで書く。
[AI 駆動開発の将来像](06-ai-driven-future.md) の ⑥ 反映（AI 駆動開発のブループリント（図 A-10）の下段）と、[インプリメント設計「クラウド」](../implementation/04-cloud.md) §3「AI 駆動開発で AWS を使うところ」の中身だ。AI 駆動開発の将来像の生成の段階 G3 は「AI が作った DDL をこの経路に乗せる」段階で、**経路そのものは製品の開発で PoC 段階から使う**（AI が作ったかどうかで経路を変えない）。
この章の未決は N15〜N19（移行ツール、② と ④ の境目、本番適用の承認者、Glue のカタログを持つ環境、自動検出を待つか。[未決事項台帳](../open-questions.md)）。前提として [データの置き場所と管理](05-data-future.md) の N7（定義の原本を GitHub に置くか）が要る。

<!-- diagram:a-13 -->

<svg viewBox="0 0 1360 730" role="img" aria-label="Aurora と Glue Data Catalog への入口と経路（素案）。入口は 5 つ。① 構造（版番号つき SQL）・② リファレンス値・③ 意味（用語集・フォーム・参照リンク）はGitHub が原本で、同じ PR で審査し、マージ後に Actions の deploy-db と sync-catalog が OIDC で環境ごとの IAM ロールを引き受ける。Aurora は隔離サブネットにあり外と通信しないため、deploy-db は ECS の 1 回実行タスクを動かし、タスクが DDL を当ててからリファレンス値を upsert する。Glue は VPC の外の API なので sync-catalog が直接書く。技術メタは Glue が Aurora から自動検出する（プレビュー、破線）。④ 業務の値は画面・API から業務アプリとハブサービスを通って、⑤ 初期移行は S3 取込バケットと取込ワーカーを通って Aurora に入る。④⑤ は GitHub を通さない。" style="width:100%;height:auto;min-width:min(100%,1115px);max-width:1360px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA130" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA131" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA132" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA13" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">定義（①②③）は GitHub から Actions で、業務の値（④⑤）は製品の入口から。Aurora へは VPC の中のタスクが、Glue へは API で書く</text>
  <rect x="20" y="30" width="240" height="640" rx="7.2" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="32" y="49.3" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">入口（何を入れるか）</text>
  <rect x="280" y="30" width="340" height="640" rx="10.2" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6"/>
  <text x="292" y="49.3" text-anchor="start" font-size="12" font-weight="700" fill="var(--ok)">GitHub（定義の原本と承認）</text>
  <rect x="640" y="30" width="700" height="640" rx="12" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="652" y="49.3" text-anchor="start" font-size="12" font-weight="700" fill="var(--info)">AWS（環境ごとのアカウント: 開発・検証・本番）</text>
  <rect x="32" y="84" width="216" height="58" rx="5.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA13)"/><text x="140" y="102.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">① 構造</text><text x="140" y="116.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">db/migrations/（版番号つき SQL）</text><text x="140" y="131.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">表・列・制約・RLS・権限</text>
  <rect x="32" y="150" width="216" height="58" rx="5.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA13)"/><text x="140" y="168.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">② リファレンス値</text><text x="140" y="182.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">db/reference/*.yaml</text><text x="140" y="197.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">区分・コード体系・税率</text>
  <rect x="32" y="216" width="216" height="58" rx="5.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA13)"/><text x="140" y="234.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">③ 意味（カタログ）</text><text x="140" y="248.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">catalog/*.yaml</text><text x="140" y="263.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">用語集・フォーム・参照リンク</text>
  <rect x="32" y="326" width="216" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA13)"/><text x="140" y="344.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">④ 業務の値</text><text x="140" y="358.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">取引先・品目・従業員・伝票</text><text x="140" y="373.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">利用者・外部システム</text>
  <rect x="32" y="596" width="216" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA13)"/><text x="140" y="614.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">⑤ 初期移行</text><text x="140" y="628.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">既存アプリ・顧客の旧システム</text><text x="140" y="643.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">一括のファイル</text>
  <rect x="296" y="84" width="170" height="190" rx="12" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA13)"/><text x="381" y="147.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Pull Request</text><text x="381" y="161.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">①②③ を同じ PR で審査</text><text x="381" y="175.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">Actions validate:</text><text x="381" y="189.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">使い捨て PostgreSQL に当てる</text><text x="381" y="204.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">V1〜V8・SQL の静的検査</text><text x="381" y="218.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">CODEOWNERS が承認</text>
  <rect x="486" y="84" width="120" height="66" rx="6.6" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA13)"/><text x="546" y="113.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">deploy-db</text><text x="546" y="127.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">マージ後・①②</text>
  <rect x="486" y="180" width="120" height="66" rx="6.6" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA13)"/><text x="546" y="209.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">sync-catalog</text><text x="546" y="223.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">deploy-db の後・③</text>
  <text x="292" y="293.4" text-anchor="start" font-size="9.5" fill="var(--muted)">検証・本番は GitHub Environments の承認後に動く</text>
  <text x="292" y="309.4" text-anchor="start" font-size="9.5" fill="var(--muted)">OIDC のトークンに環境名が入り、ロールを環境ごとに絞る</text>
  <text x="292" y="431.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--warn)">④⑤ は GitHub を通さない</text>
  <text x="292" y="449.6" text-anchor="start" font-size="10" fill="var(--warn)">顧客の値を GitHub に置かない（§6.2）</text>
  <rect x="1120" y="84" width="204" height="66" rx="6.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA13)"/><text x="1222" y="106.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">IAM ロール</text><text x="1222" y="120.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">GitHub の OIDC で引き受ける</text><text x="1222" y="135.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">環境ごとに別ロール</text>
  <rect x="1120" y="300" width="204" height="170" rx="12" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA13)"/><g transform="translate(1127,375) scale(0.3125,0.3125) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M26.99 18.043h1v-1.006h-1zm-1.997 1.005v-3.016c0-.555.447-1.005.999-1.005h2.997c.552 0 .998.45.998 1.005v3.016c0 .555-.446 1.005-.998 1.005h-2.997c-.552 0-.999-.45-.999-1.005m7.99-6.032h1v-1.005h-1zm-1.997 1.005v-3.016c0-.555.447-1.005 1-1.005h2.996c.552 0 .999.45.999 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.552 0-.999-.45-.999-1.006m3.996 7.038h.999v-1.006h-1zm-1-3.016h2.997c.553 0 1 .45 1 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.553 0-1-.45-1-1.006v-3.016c0-.555.447-1.005 1-1.005m-10.361 8.436c-.339-.055-.644-.111-.94-.168l8.137 12.286c.11.165.168.36.168.558v2.283c1.047.286 2.024.29 2.997.015v-2.298c0-.199.059-.394.169-.559l8.163-12.286c-.3.057-.61.114-.95.169-2.446.388-5.681.61-8.88.61-3.198 0-6.43-.222-8.864-.61m-4.112-1.33c-.341-.305-.509-.653-.509-1.067 0-1.285 2.112-2.838 12.172-2.948l.021 2.01c-4.632.051-7.763.514-9.3.929 1.763.477 5.517 1.005 10.592 1.005 4.813 0 8.443-.473 10.317-.929-.827-.192-2.056-.413-3.798-.627l.243-1.996c6.245.768 6.753 1.612 6.753 2.556 0 .413-.169.76-.51 1.065L35.98 39.46v2.71c0 .41-.247.78-.626.933a7.4 7.4 0 0 1-2.813.563c-.943 0-1.905-.184-2.9-.553a1.01 1.01 0 0 1-.652-.943V39.46zm18.387 22.656c.158.369.083.796-.19 1.089l-4.494 4.791a1 1 0 0 1-1.455 0l-4.494-4.791a1.01 1.01 0 0 1-.19-1.089 1 1 0 0 1 .917-.607h1.997v-2.01h1.998v3.015c0 .555-.446 1.006-.999 1.006h-.68l2.179 2.322 2.178-2.322h-.68c-.553 0-1-.45-1-1.006v-3.016h1.999v2.01h1.997c.399 0 .76.24.917.608" fill="#fff"/></g><text x="1154" y="345.9" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">AWS Glue Data Catalog</text><text x="1154" y="360.2" text-anchor="start" font-size="9.7" fill="var(--muted)">VPC の外（API で書く）</text><text x="1154" y="374.5" text-anchor="start" font-size="9.7" fill="var(--muted)">技術メタ: Aurora から自動検出</text><text x="1154" y="388.8" text-anchor="start" font-size="9.7" fill="var(--muted)">（Aurora の取り込みはプレビュー）</text><text x="1154" y="403.1" text-anchor="start" font-size="9.7" fill="var(--muted)">業務文脈: 用語集・フォーム・</text><text x="1154" y="417.3" text-anchor="start" font-size="9.7" fill="var(--muted)">参照リンク（③ で書く）</text><text x="1154" y="431.6" text-anchor="start" font-size="9.7" fill="var(--muted)">アカウント × リージョンに 1 つ</text>
  <rect x="652" y="150" width="448" height="430" rx="12" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="660" y="163.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--info)">VPC（環境ごと）</text>
  <rect x="664" y="174" width="220" height="396" rx="6.6" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="672" y="187.4" text-anchor="start" font-size="9.5" fill="var(--muted)">プライベートサブネット</text>
  <rect x="892" y="260" width="200" height="310" rx="6" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="900" y="559.4" text-anchor="start" font-size="9.5" fill="var(--muted)">隔離サブネット（外と通信しない）</text>
  <rect x="676" y="200" width="196" height="76" rx="7.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA13)"/><text x="774" y="227.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">マイグレーション用タスク</text><text x="774" y="241.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">ECS Fargate・1 回だけ動く</text><text x="774" y="256.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">接続情報は Secrets Manager</text>
  <rect x="676" y="322" width="196" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA13)"/><text x="774" y="351.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">業務アプリ・ハブサービス</text><text x="774" y="365.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">ECS（§1 の図）</text>
  <rect x="676" y="440" width="196" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA13)"/><text x="774" y="469.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">取込ワーカー</text><text x="774" y="483.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">件数と合計を照合してから登録</text>
  <rect x="904" y="290" width="176" height="240" rx="12" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="2" filter="url(#shA13)"/><g transform="translate(911,400) scale(0.3125,0.3125) translate(-0,-0)" fill="#c925d1" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#c925d1"/><path d="M36.213 16.011h-2.016v-2.005h2.016V12h2.017v2.006h2.016v2.005H38.23v2.006h-2.017zm9.074 8.023h-2.016v-2.006h2.016v-2.005h2.016v2.005h2.017v2.006h-2.017v2.006h-2.016v-2.006m-3.434 22.64c-1.495-3.292-4.482-6.263-7.792-7.75 3.31-1.487 6.297-4.459 7.792-7.75 1.494 3.291 4.482 6.263 7.791 7.75-3.31 1.487-6.297 4.458-7.79 7.75m12.139-8.753c-5.202 0-11.13-5.898-11.13-11.071 0-.555-.452-1.003-1.009-1.003s-1.008.448-1.008 1.003c0 5.173-5.93 11.071-11.13 11.071-.558 0-1.009.448-1.009 1.003s.45 1.003 1.008 1.003c5.202 0 11.13 5.898 11.13 11.07 0 .554.452 1.003 1.01 1.003.556 0 1.007-.45 1.007-1.003 0-5.172 5.93-11.07 11.13-11.07.558 0 1.009-.45 1.009-1.003 0-.555-.45-1.003-1.008-1.003m-31.39-19.904c6.85 0 10.587 1.988 10.587 3.008s-3.737 3.009-10.586 3.009-10.587-1.988-10.587-3.009 3.737-3.008 10.587-3.008m-.35 15.15c-5.012 0-8.62-1.063-10.236-2.19v-7.113c2.367 1.433 6.487 2.176 10.587 2.176s8.22-.743 10.586-2.176v6.484c-1.016 1.406-5.247 2.819-10.936 2.819M33.19 45.975c0 1.435-4.126 3.52-10.59 3.52-6.46 0-10.583-2.085-10.583-3.52v-4.407c2.258 1.354 6.014 2.192 10.276 2.192 2.942 0 5.786-.413 8.01-1.166l-.651-1.898c-2.019.682-4.633 1.058-7.359 1.058-5.39 0-9.252-1.402-10.276-2.76v-5.707c2.411 1.176 6.113 1.885 10.237 1.885 3.92 0 8.34-.725 10.936-2.269v2.162h2.016v-14.04c0-3.292-6.34-5.014-12.602-5.014S10 17.733 10 21.025v24.95c0 3.59 6.49 5.526 12.598 5.526 6.112 0 12.607-1.937 12.607-5.526v-2.887h-2.016z" fill="#fff"/></g><text x="938" y="378.1" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Amazon Aurora</text><text x="938" y="392.4" text-anchor="start" font-size="9.7" fill="var(--muted)">PostgreSQL</text><text x="938" y="406.6" text-anchor="start" font-size="9.7" fill="var(--muted)">hub / sales / production</text><text x="938" y="420.9" text-anchor="start" font-size="9.7" fill="var(--muted)">hcm / accounting</text><text x="938" y="435.2" text-anchor="start" font-size="9.7" fill="var(--muted)">integration / ext</text><text x="938" y="449.5" text-anchor="start" font-size="9.7" fill="var(--muted)">ロール: 所有者・アプリ・読み取り</text>
  <rect x="676" y="600" width="196" height="52" rx="5.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA13)"/><g transform="translate(683,616) scale(0.3125,0.3125) translate(-0,-0)" fill="#7aa116" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g><text x="710" y="622.6" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">S3 取込バケット</text><text x="710" y="636.9" text-anchor="start" font-size="9.7" fill="var(--muted)">VPC エンドポイント経由</text>
  <text x="760" y="97.4" text-anchor="start" font-size="9.5" fill="var(--ok)">OIDC で引き受け</text>
  <text x="1000" y="217.4" text-anchor="start" font-size="9.5" fill="var(--info)">ecs:RunTask</text>
  <text x="878" y="269.4" text-anchor="start" font-size="9.5" fill="var(--info)">①DDL → ②upsert</text>
  <text x="1268" y="231.4" text-anchor="start" font-size="9.5" fill="var(--info)">③ API</text>
  <text x="380" y="347.4" text-anchor="start" font-size="9.5" fill="var(--warn)">画面・API（CloudFront → ALB）</text>
  <text x="420" y="617.4" text-anchor="start" font-size="9.5" fill="var(--warn)">ファイル（一括）</text>
  <text x="1082" y="432.2" text-anchor="start" font-size="9" fill="var(--info)">自動検出</text>
  <text x="20" y="688.6" text-anchor="start" font-size="10" fill="var(--muted)">緑 = 定義（GitHub が原本）　橙 = 業務の値（製品が正本）　青 = AWS の中の経路　破線 = プレビュー・未確認　④ の線は §2 の 3〜5、⑤ は §2 の 9 と同じ経路</text>
  <text x="299" y="716.4" text-anchor="middle" font-size="9.5" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置:</text>
  <rect x="586" y="704" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="628" y="716.2" text-anchor="middle" font-size="9" fill="var(--muted)">L1 利用者接点</text>
  <rect x="674" y="704" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="705" y="716.2" text-anchor="middle" font-size="9" fill="var(--muted)">入口バー</text>
  <rect x="740" y="704" width="94" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="787" y="716.2" text-anchor="middle" font-size="9" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="838" y="704" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="880" y="716.2" text-anchor="middle" font-size="9" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="926" y="704" width="96" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="974" y="716.2" text-anchor="middle" font-size="9" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="1026" y="704" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1068" y="716.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L5 データ基盤</text>
  <rect x="1114" y="704" width="82" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1155" y="716.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L6 分析・活用</text>
  <rect x="1200" y="704" width="74" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1237" y="716.2" text-anchor="middle" font-size="9" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1278" y="704" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1309" y="716.2" text-anchor="middle" font-size="9" fill="var(--muted)">横断 3 帯</text>
  <path d="M248,113 L296,113" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA131)"/>
  <path d="M248,179 L296,179" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA131)"/>
  <path d="M248,245 L296,245" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA131)"/>
  <path d="M466,117 L486,117" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA131)"/>
  <path d="M466,213 L486,213" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA131)"/>
  <path d="M606,104 L1120,104" fill="none" stroke="var(--ok)" stroke-width="2" marker-end="url(#arA131)"/>
  <path d="M606,213 L630,213 L630,138 L1120,138" fill="none" stroke="var(--ok)" stroke-width="2" marker-end="url(#arA131)"/>
  <path d="M1140,150 L1140,222 L872,222" fill="none" stroke="var(--info)" stroke-width="2" marker-end="url(#arA130)"/>
  <path d="M1262,150 L1262,300" fill="none" stroke="var(--info)" stroke-width="2" marker-end="url(#arA130)"/>
  <path d="M872,254 L992,254 L992,290" fill="none" stroke="var(--info)" stroke-width="2" marker-end="url(#arA130)"/>
  <path d="M1080,410 L1120,410" fill="none" stroke="var(--info)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA130)"/>
  <path d="M248,355 L676,355" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA132)"/>
  <path d="M872,355 L904,355" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA132)"/>
  <path d="M248,626 L676,626" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA132)"/>
  <path d="M774,600 L774,506" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA132)"/>
  <path d="M872,473 L904,473" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA132)"/>
</svg>

<!-- /diagram:a-13 -->

### 8.1 入口は 5 つ

| 入口 | 入れるもの | 原本 | 通り道 | 入れる先 | 段階（§7） |
|---|---|---|---|---|---|
| ① 構造 | 表・列・制約・索引、RLS のポリシー、ロールと権限 | GitHub `db/migrations/`（版番号つきの SQL） | PR → Actions `deploy-db` → OIDC → ECS の 1 回実行タスク | Aurora の全スキーマ（PoC 段階は RDS PostgreSQL。§7） | PoC |
| ② リファレンス値 | 区分・コード体系・税率・通貨・祝日など、製品として持つ値 | GitHub `db/reference/*.yaml` | ① と同じタスクの後半で upsert | Aurora（置き場所は [データモデル](04-data.md) の N1 で未決） | PoC |
| ③ 意味 | 用語集、フォーム（データモデルの区分・決める人・正本・履歴）、参照リンク | GitHub `catalog/*.yaml`（**定義の原本を GitHub に置く前提。[データの置き場所と管理](05-data-future.md) §8.1 の N7 で未決**） | PR → Actions `sync-catalog` → OIDC → Glue の API | Glue Data Catalog | 検証 |
| ④ 業務の値 | 取引先・品目・組織・従業員・伝票 | 製品（Aurora が正本） | 画面・API・ファイル取込（§2 の 3〜5） | Aurora | PoC |
| ⑤ 初期移行 | 既存アプリ・顧客の旧システムの値 | 移行元 | S3 取込バケット → 取込ワーカー（§2 の 9。件数と合計を照合） | Aurora | 検証〜本番 |

PR の検査 V1〜V8 は [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §5 の機械検査だ。

**GitHub を通すのは定義（①②③）だけで、業務の値（④⑤）は置かない。** 理由は 3 つ。

- 顧客のデータを開発の道具に持ち込まない（§6.2「本番のデータを開発に持ち込まない」）
- 量と頻度が違う。定義は月に数回の PR、業務の値は毎日の入力
- 承認する人が違う。定義はアーキ担当・スチュワード、業務の値は各業務の担当（[データモデル](04-data.md) §3.3「決める（業務）」）

**② と ④ の境目は未決（N16。[データモデル](04-data.md) の N1（全テナント共通のコードを置くスキーマ）と一緒に決める）。** 本書では「全テナントに共通、または製品として出荷する値（税率・通貨など）」を ②、「テナントごとに顧客が決める値（勘定科目の追加・品目分類など）」を ④ と置いた。

### 8.2 Aurora に構造を入れる（①②）

**Aurora は隔離サブネットにあり外と通信しない**（§6.1）ため、Actions の実行環境からは届かない。**VPC の中で SQL を流す役**が要る。

| 案 | 中身 | 良い点 | 弱い点 | 判定 |
|---|---|---|---|---|
| **A ECS 1 回実行タスク** | Actions が `aws ecs run-task` で、マイグレーション用のタスクを 1 回だけ動かす。アプリと同じイメージに移行ツールを入れる | 業務アプリと同じ経路を通る（PoC 段階は公開サブネット → DB、検証段階以降はプライベート → 隔離）。**GitHub に DB の接続情報を置かない**。基盤が増えない | タスクの終了を待って結果を拾う処理を書く。ログは CloudWatch Logs で見る | **推す** |
| B VPC 内のランナー | ジョブそのものを VPC の中で動かす | ワークフローに SQL の実行を直接書ける | 動かす基盤が 1 つ増える。ランナーに広い権限が付きやすい | 次点 |
| C RDS Data API | HTTPS の API で SQL を送る | ネットワークの経路が要らない | Aurora のどの構成で使えるか、DDL を流せるかを**確認していない** | 保留 |
| D 人が踏み台から流す | 作業者が手で流す | すぐできる | 記録が残らず、承認と実行が切れる | 採らない（PoC 段階の初回だけ可） |
| E アプリの起動時に流す | コンテナの起動時にマイグレーションを流す | 仕組みが要らない | 複数のタスクが同時に流す。失敗するとアプリが起動しない | 採らない |

**PoC 段階の扱い**: PoC 段階はコンテナを公開サブネットに置き（§5）、DB は RDS PostgreSQL（§7）。**マイグレーション用タスクも PoC 段階では公開サブネット（パブリック IP あり、ALB からの通信は受けない）で動かし、検証段階でプライベートへ移す**。Aurora・Glue への入口と経路（図 A-13）は検証段階以降の形だ。

**タスクの中の手順（案 A）:**

1. タスクのロールで、Secrets Manager から**移行用のロール**の接続情報を読む
2. ロックの待ち時間に上限をかける（業務を止めないため。値は未定）
3. 適用済みの版を表で管理し、**未適用の版だけを順に当てる**。版に紐づくデータの移し替え（`db/data/`）があれば、その版の構造の後に当てる
4. ② の YAML を upsert する（同じ内容を何度流しても結果が同じになるように書く）
5. 当てた版と件数を出力し、Actions が拾って記録に残す

**DB のロールを 3 つに分ける。**

| ロール | 使うもの | 権限 | 行レベルセキュリティ |
|---|---|---|---|
| 所有者（移行用） | マイグレーションのタスクだけ | 表の作成・変更、ポリシーの定義、② の upsert | **表の所有者は既定で RLS を素通りする**。このロールで業務の値（④）を読み書きしない。② のリファレンス値の upsert だけはこのロールで行う（全テナント共通の値を RLS の対象にするかは [データモデル](04-data.md) の N1・N16 で決める） |
| アプリ用 | 業務アプリ・ハブサービス（MDM）・ワーカー | 自分のスキーマの読み書き（§4.1 の「他からの扱い」に従う） | かかる。**所有者にしない** |
| 読み取り用 | 分析への抽出・調査 | 読むだけ | かかる |

> PostgreSQL の公式ドキュメント（5.9 Row Security Policies、2026-12-15 取得）: 表の所有者は通常 RLS を素通りし、`ALTER TABLE ... FORCE ROW LEVEL SECURITY` を付けると所有者にもかかる。スーパーユーザーと `BYPASSRLS` 属性のロールは常に素通りする。

**移行ツールは未決**（N15）。言語（Q-38）が Python なら Alembic、言語に依らないなら Flyway などが候補だ。条件は「版の順序と適用履歴を持つ」「SQL をそのまま書ける（RLS のポリシーを書くため）」「当てずに差分を見られる」の 3 つと置いた。[インプリメント設計「エージェントチームとハーネス」](../implementation/08-agent-teams.md) §5.6 は、エンティティ定義の YAML から DDL を生成し、次の版のマイグレーションを差分から Actions で作る案を出した。この案を採るなら条件に「あるべき姿の DDL との差分から次の版を作れる」が加わり、候補に Atlas・sqldef が入る（Atlas は RLS のポリシーを有償版でだけ扱う）。Alembic は SQLAlchemy のモデルを入力にするため、生成器がモデルを出す場合に限る。Flyway が差分から版を作れるかは確かめていない。

### 8.3 Glue に意味を入れる（③）

Glue Data Catalog に入るものは 2 種類あり、**入れ方が違う。**

| 種類 | 中身 | 入れ方 | 状態 |
|---|---|---|---|
| 技術メタ | 表・列・キー・制約・RLS の設定 | **Glue が Aurora から自動検出する**。こちらから書かない | Aurora PostgreSQL のスキーマ情報の取り込みは**プレビュー**（東京は対象。[データの置き場所と管理](05-data-future.md) §9.1） |
| 業務文脈 | 用語集・フォーム・参照リンク | **Actions `sync-catalog` が GitHub の YAML から書く** | 業務文脈は一般提供。東京で使えるかは未確認（[確認事項一覧](../verification-items.md) の AR-05-2） |

- **Glue は VPC の外の API なので、Actions から OIDC で直接呼べる。** Aurora と違い、VPC の中に処理を置く必要がない
- **自動検出が間に合わないときの代わりは、Glue のクローラ（JDBC 接続で VPC の中の Aurora を読む）だ。** ただし、クローラが作る従来型のテーブルに業務文脈（フォーム・用語集）を付けられなければ代わりにならない（未確認）
- **技術メタを migrations から自前で書く案は採らない。** DB の実体とずれたときに、どちらが正しいか分からなくなるためだ

**順番の問題がある。** `sync-catalog` は `deploy-db` の成功後に動くが、自動検出が新しい表を取り込む前に走ると、フォームを付ける相手の資産がまだない。そこで、**資産が見つからない表は失敗にせず保留にし、次の実行で付ける。** 付け漏れは ⑤ の点検（システムテーブルで「フォームの無い表」を抜き出す、データの置き場所と管理 §8）で拾う。

**Glue の既定のカタログはアカウント × リージョンに 1 つ**（データの置き場所と管理 §0 の 10 による）なので、環境ごとに 3 つできる。原本は GitHub なので 3 つに同じ内容を書けるが、検証・開発のカタログまで要るかは未決（N18）。

### 8.4 反映の順番と承認

<!-- diagram:a-14 -->

<svg viewBox="0 0 1220 570" role="img" aria-label="スキーマ変更を反映する順番（素案）。列は ① PR・② 開発・③ 検証・④ 本番・⑤ 点検、行は人・GitHub Actions・Aurora・Glue Data Catalog。PR はアーキ担当とスチュワードが承認し、validate が使い捨ての PostgreSQL に全版を当て直す。マージで開発に自動適用し、検証と本番は承認者が承認してから適用する。本番は適用前にスナップショットを取り、全テナントに同時に効く。各環境で DB が成功してからカタログを同期し、最後にシステムテーブルでフォームの無い表を抜き出してスチュワードが直す。下段は変え方で、拡張・移行・縮約の 3 回に分け、本番で戻す版は流さない。" style="width:100%;height:auto;min-width:min(100%,1000px);max-width:1220px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA140" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA141" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA142" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--text)"/></marker>
  <marker id="arA143" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA14" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">同じ版を 開発 → 検証 → 本番 の順に当て、DB が成功してからカタログを同期する。本番は全テナントに同時に効く</text>
  <text x="245" y="46.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">① PR</text>
  <text x="455" y="46.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">② 開発</text>
  <text x="665" y="46.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">③ 検証</text>
  <text x="875" y="46.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">④ 本番</text>
  <text x="1085" y="46.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">⑤ 点検</text>
  <rect x="20" y="60" width="1180" height="74" rx="2.22" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="28" y="101.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--warn)">人</text>
  <rect x="20" y="140" width="1180" height="94" rx="2.82" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6"/>
  <rect x="28" y="171" width="112" height="32" rx="3.2" fill="var(--bg2)" stroke="none" stroke-width="1.3"/><g transform="translate(35,178) scale(0.75,0.75) translate(-0,-0)" fill="#2088ff"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z" fill="#2088ff"/></g><text x="58" y="191.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--ok)">GitHub Actions</text>
  <rect x="20" y="240" width="1180" height="62" rx="1.86" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <rect x="28" y="255" width="112" height="32" rx="3.2" fill="var(--bg2)" stroke="none" stroke-width="1.3"/><g transform="translate(35,262) scale(0.28125,0.28125) translate(-0,-0)" fill="#c925d1" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#c925d1"/><path d="M36.213 16.011h-2.016v-2.005h2.016V12h2.017v2.006h2.016v2.005H38.23v2.006h-2.017zm9.074 8.023h-2.016v-2.006h2.016v-2.005h2.016v2.005h2.017v2.006h-2.017v2.006h-2.016v-2.006m-3.434 22.64c-1.495-3.292-4.482-6.263-7.792-7.75 3.31-1.487 6.297-4.459 7.792-7.75 1.494 3.291 4.482 6.263 7.791 7.75-3.31 1.487-6.297 4.458-7.79 7.75m12.139-8.753c-5.202 0-11.13-5.898-11.13-11.071 0-.555-.452-1.003-1.009-1.003s-1.008.448-1.008 1.003c0 5.173-5.93 11.071-11.13 11.071-.558 0-1.009.448-1.009 1.003s.45 1.003 1.008 1.003c5.202 0 11.13 5.898 11.13 11.07 0 .554.452 1.003 1.01 1.003.556 0 1.007-.45 1.007-1.003 0-5.172 5.93-11.07 11.13-11.07.558 0 1.009-.45 1.009-1.003 0-.555-.45-1.003-1.008-1.003m-31.39-19.904c6.85 0 10.587 1.988 10.587 3.008s-3.737 3.009-10.586 3.009-10.587-1.988-10.587-3.009 3.737-3.008 10.587-3.008m-.35 15.15c-5.012 0-8.62-1.063-10.236-2.19v-7.113c2.367 1.433 6.487 2.176 10.587 2.176s8.22-.743 10.586-2.176v6.484c-1.016 1.406-5.247 2.819-10.936 2.819M33.19 45.975c0 1.435-4.126 3.52-10.59 3.52-6.46 0-10.583-2.085-10.583-3.52v-4.407c2.258 1.354 6.014 2.192 10.276 2.192 2.942 0 5.786-.413 8.01-1.166l-.651-1.898c-2.019.682-4.633 1.058-7.359 1.058-5.39 0-9.252-1.402-10.276-2.76v-5.707c2.411 1.176 6.113 1.885 10.237 1.885 3.92 0 8.34-.725 10.936-2.269v2.162h2.016v-14.04c0-3.292-6.34-5.014-12.602-5.014S10 17.733 10 21.025v24.95c0 3.59 6.49 5.526 12.598 5.526 6.112 0 12.607-1.937 12.607-5.526v-2.887h-2.016z" fill="#fff"/></g><text x="58" y="275.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--info)">Aurora</text>
  <rect x="20" y="308" width="1180" height="62" rx="1.86" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <rect x="28" y="323" width="112" height="32" rx="3.2" fill="var(--bg2)" stroke="none" stroke-width="1.3"/><g transform="translate(35,330) scale(0.28125,0.28125) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M26.99 18.043h1v-1.006h-1zm-1.997 1.005v-3.016c0-.555.447-1.005.999-1.005h2.997c.552 0 .998.45.998 1.005v3.016c0 .555-.446 1.005-.998 1.005h-2.997c-.552 0-.999-.45-.999-1.005m7.99-6.032h1v-1.005h-1zm-1.997 1.005v-3.016c0-.555.447-1.005 1-1.005h2.996c.552 0 .999.45.999 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.552 0-.999-.45-.999-1.006m3.996 7.038h.999v-1.006h-1zm-1-3.016h2.997c.553 0 1 .45 1 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.553 0-1-.45-1-1.006v-3.016c0-.555.447-1.005 1-1.005m-10.361 8.436c-.339-.055-.644-.111-.94-.168l8.137 12.286c.11.165.168.36.168.558v2.283c1.047.286 2.024.29 2.997.015v-2.298c0-.199.059-.394.169-.559l8.163-12.286c-.3.057-.61.114-.95.169-2.446.388-5.681.61-8.88.61-3.198 0-6.43-.222-8.864-.61m-4.112-1.33c-.341-.305-.509-.653-.509-1.067 0-1.285 2.112-2.838 12.172-2.948l.021 2.01c-4.632.051-7.763.514-9.3.929 1.763.477 5.517 1.005 10.592 1.005 4.813 0 8.443-.473 10.317-.929-.827-.192-2.056-.413-3.798-.627l.243-1.996c6.245.768 6.753 1.612 6.753 2.556 0 .413-.169.76-.51 1.065L35.98 39.46v2.71c0 .41-.247.78-.626.933a7.4 7.4 0 0 1-2.813.563c-.943 0-1.905-.184-2.9-.553a1.01 1.01 0 0 1-.652-.943V39.46zm18.387 22.656c.158.369.083.796-.19 1.089l-4.494 4.791a1 1 0 0 1-1.455 0l-4.494-4.791a1.01 1.01 0 0 1-.19-1.089 1 1 0 0 1 .917-.607h1.997v-2.01h1.998v3.015c0 .555-.446 1.006-.999 1.006h-.68l2.179 2.322 2.178-2.322h-.68c-.553 0-1-.45-1-1.006v-3.016h1.999v2.01h1.997c.399 0 .76.24.917.608" fill="#fff"/></g><text x="58" y="343.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--info)">Glue Data Catalog</text>
  <rect x="150" y="68" width="190" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA14)"/><text x="245" y="93.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">アーキ担当・スチュワード</text><text x="245" y="107.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">PR を承認（CODEOWNERS）</text>
  <rect x="570" y="68" width="190" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA14)"/><text x="665" y="93.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">検証の承認者</text><text x="665" y="107.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">Environments で承認</text>
  <rect x="780" y="68" width="190" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA14)"/><text x="875" y="93.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">本番の承認者</text><text x="875" y="107.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">作業の時間帯を決めて承認</text>
  <rect x="990" y="68" width="190" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA14)"/><text x="1085" y="93.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">スチュワード</text><text x="1085" y="107.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">登録漏れを直す</text>
  <rect x="150" y="150" width="190" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA14)"/><g transform="translate(157,157) scale(0.75,0.75) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z" fill="#4169e1"/></g><text x="245" y="176.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">validate</text><text x="245" y="190.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">使い捨て PostgreSQL に</text><text x="245" y="205.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">全版を当て直す・V1〜V8</text>
  <rect x="360" y="150" width="190" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA14)"/><text x="455" y="183.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">deploy-db（開発）</text><text x="455" y="197.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">main へのマージで自動</text>
  <rect x="570" y="150" width="190" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA14)"/><text x="665" y="183.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">deploy-db（検証）</text><text x="665" y="197.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">開発で成功した版だけ</text>
  <rect x="780" y="150" width="190" height="74" rx="7.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA14)"/><text x="875" y="183.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">deploy-db（本番）</text><text x="875" y="197.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">適用前にスナップショット</text>
  <rect x="360" y="248" width="190" height="46" rx="4.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA14)"/><text x="455" y="274.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">開発の DB</text>
  <rect x="570" y="248" width="190" height="46" rx="4.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA14)"/><text x="665" y="274.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">検証の DB</text>
  <rect x="780" y="248" width="190" height="46" rx="4.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA14)"/><text x="875" y="267.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">本番の DB</text><text x="875" y="281.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">全テナントに同時に効く</text>
  <rect x="360" y="316" width="190" height="46" rx="4.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA14)"/><text x="455" y="342.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">sync（開発）</text>
  <rect x="570" y="316" width="190" height="46" rx="4.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA14)"/><text x="665" y="342.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">sync（検証）</text>
  <rect x="780" y="316" width="190" height="46" rx="4.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA14)"/><text x="875" y="342.8" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">sync（本番）</text>
  <rect x="990" y="316" width="190" height="46" rx="4.6" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA14)"/><text x="1085" y="335.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">システムテーブルで点検</text><text x="1085" y="349.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">フォームの無い表を抜き出す</text>
  <rect x="20" y="392" width="1180" height="126" rx="3.78" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="28" y="444.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">変え方</text>
  <text x="150" y="410.6" text-anchor="start" font-size="10" fill="var(--muted)">1 回のリリースで列を消さない。どの環境でも同じ順で当てる</text>
  <rect x="150" y="424" width="220" height="70" rx="7" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA14)"/><text x="260" y="448.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">1 拡張</text><text x="260" y="462.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">列・表を足す。古い列は残す</text><text x="260" y="477.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">アプリは新旧の両方に書く</text>
  <rect x="410" y="424" width="220" height="70" rx="7" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA14)"/><text x="520" y="448.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">2 移行</text><text x="520" y="462.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">既存の行を小分けに埋め戻す</text><text x="520" y="477.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">読む先を新しい列へ切り替える</text>
  <rect x="670" y="424" width="220" height="70" rx="7" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA14)"/><text x="780" y="448.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">3 縮約</text><text x="780" y="462.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">古い列を消す</text><text x="780" y="477.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">全アプリが新しい列だけを使ってから</text>
  <text x="920" y="440.6" text-anchor="start" font-size="10" fill="var(--text)">・本番で「戻す版」は流さない。誤りは次の版で直す</text>
  <text x="920" y="462.6" text-anchor="start" font-size="10" fill="var(--text)">・RLS のポリシーは表を作る版に一緒に書く</text>
  <text x="920" y="484.6" text-anchor="start" font-size="10" fill="var(--text)">・1 つの版に 1 つの目的</text>
  <text x="229" y="556.4" text-anchor="middle" font-size="9.5" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置:</text>
  <rect x="446" y="544" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="488" y="556.2" text-anchor="middle" font-size="9" fill="var(--muted)">L1 利用者接点</text>
  <rect x="534" y="544" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="565" y="556.2" text-anchor="middle" font-size="9" fill="var(--muted)">入口バー</text>
  <rect x="600" y="544" width="94" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="647" y="556.2" text-anchor="middle" font-size="9" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="698" y="544" width="84" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="740" y="556.2" text-anchor="middle" font-size="9" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="786" y="544" width="96" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="834" y="556.2" text-anchor="middle" font-size="9" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="886" y="544" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="928" y="556.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L5 データ基盤</text>
  <rect x="974" y="544" width="82" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1015" y="556.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L6 分析・活用</text>
  <rect x="1060" y="544" width="74" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1097" y="556.2" text-anchor="middle" font-size="9" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1138" y="544" width="62" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1169" y="556.2" text-anchor="middle" font-size="9" fill="var(--muted)">横断 3 帯</text>
  <path d="M340,187 L360,187" fill="none" stroke="var(--ok)" stroke-width="2" marker-end="url(#arA141)"/>
  <path d="M550,187 L570,187" fill="none" stroke="var(--ok)" stroke-width="2" marker-end="url(#arA141)"/>
  <path d="M760,187 L780,187" fill="none" stroke="var(--ok)" stroke-width="2" marker-end="url(#arA141)"/>
  <path d="M245,126 L245,150" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arA143)"/>
  <path d="M665,126 L665,150" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arA143)"/>
  <path d="M875,126 L875,150" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arA143)"/>
  <path d="M455,224 L455,248" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA140)"/>
  <path d="M455,294 L455,316" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA140)"/>
  <path d="M665,224 L665,248" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA140)"/>
  <path d="M665,294 L665,316" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA140)"/>
  <path d="M875,224 L875,248" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA140)"/>
  <path d="M875,294 L875,316" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA140)"/>
  <path d="M970,339 L990,339" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA140)"/>
  <path d="M1085,316 L1085,126" fill="none" stroke="var(--warn)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA143)"/>
  <path d="M370,459 L410,459" fill="none" stroke="var(--text)" stroke-width="1.5" marker-end="url(#arA142)"/>
  <path d="M630,459 L670,459" fill="none" stroke="var(--text)" stroke-width="1.5" marker-end="url(#arA142)"/>
</svg>

<!-- /diagram:a-14 -->

| 環境 | いつ動くか | 承認 | Aurora | Glue |
|---|---|---|---|---|
| 開発 | main へのマージで自動 | PR の承認（CODEOWNERS） | 適用 | 同期 |
| 検証 | 開発で成功した後 | GitHub Environments の承認者 | 適用 | 同期 |
| 本番 | 検証で成功した後 | 本番の承認者。作業の時間帯を決める（N17） | **適用前にスナップショットを取り**、適用 | 同期 |

- **環境ごとに IAM ロールを分け、信頼ポリシーで OIDC のトークンの `sub` を絞る。** GitHub のトークンは、Environments を使うジョブでは `sub` が `repo:{組織}/{リポジトリ}:environment:{環境名}` になる（GitHub Docs「OpenID Connect」、2026-12-15 取得）。これで開発のジョブが本番のロールを引き受けられなくなる
- **本番の適用は全テナントに同時に効く。** 1 つの DB を共有するプール方式なので（§7）、テナントごとに順に出すことはできない
- **戻すときは前に進めて直す。** 本番で「戻す版」を流さず、誤りは次の版で直す。スナップショットからの復元は最後の手段で、**全テナントが同じ時点に戻る**（§7「バックアップ・復元でできないこと」）
- PoC 段階（§7）は開発のアカウントだけなので、検証・本番の行は検証段階・本番段階から使う

**表の変え方は「拡張 → 移行 → 縮約」に揃える**（スキーマ変更を反映する順番（図 A-14）の下段）。列の名前や型を変えるときも 1 回のリリースでは消さず、足す・埋め戻す・消すの 3 回に分ける。業務アプリが新旧どちらの版の DB でも動く時間を作るためだ。
大きな表に索引を足すときはロックを避ける作り方（PostgreSQL の `CREATE INDEX CONCURRENTLY`）を使う。トランザクションの中では使えない理解で（未確認）、版の書き方に影響する。

---

## 9. 採らなかった構成

| 案 | 採らなかった理由 | 見直す条件 |
|---|---|---|
| API Gateway を入口に | コンテナの前段としては ALB で足りる。入口を自作の薄い層 1 つに寄せたい | 利用量に応じた課金や公開 API が要るとき |
| イベントも PostgreSQL で | **比べていない。** 「製品を足す前に設計で」（[システム構成](02-system.md) §3）に沿うのはこちら。EventBridge + SQS を置いたのは、失敗の退避と再送を自作しないため | イベント配信基盤の費用試算（Q-34）の結果で決める |
| Kafka（Amazon MSK） | 常時動かす基盤が増える。**費用が単価に乗るか未試算**（Q-34） | イベントの量が SQS で捌けなくなったとき |
| Kubernetes（EKS） | 運用の対象が増える。今の規模では Fargate で足りる | コンテナの数や配置の制御が Fargate で足りなくなったとき |
| キャッシュ（ElastiCache） | マスタ履歴と時点がずれる事故を抱える（[システム構成](02-system.md) §3） | 実測で DB の読み取りが詰まったとき |
| 全文検索（OpenSearch） | PostgreSQL の機能で始められる | 検索の要件が PostgreSQL で満たせなくなったとき |
| テナントごとの DB | 830 社分の DB を運用することになる | 「顧客 A だけ昨日に戻す」に応えると決めたとき（Q-36） |
| 画面だけ Vercel | **本番についての判断**（PoC 段階は Vercel。D-12）。運用する基盤と標準が 2 つになる。本リポジトリに Vercel の標準が無い（§7）。**画面層だけなら技術的には素直に載る**（[システム構成](02-system.md) §4） | 画面の反復速度が明確に足りなくなったとき |
| EC2 にアプリを載せる | OS の更新が自分の仕事になる | Fargate で動かせないソフトウェアが出たとき |

---

## 10. 用語

| 言葉 | 意味 |
|---|---|
| **RLS** | Row Level Security（行レベルセキュリティ）。PostgreSQL の機能。表ごとに「この利用者が読める・書ける行」の条件（ポリシー）を DB に置き、SQL に条件（WHERE）を書き忘れても、条件に合わない行は返さず、書き込ませない。本製品では全テーブルに `tenant_id` を持たせ、ほかのテナント（顧客企業）の行を見せない使い方を想定している（方式は Q-03）。表の所有者は既定で RLS を素通りするので、`FORCE ROW LEVEL SECURITY` を付ける（§8.2） |
| テナント | 製品を使う顧客企業の単位。1 つの DB を複数のテナントで共有し、行で分ける形をプール方式と呼ぶ |

---

## 関連

- [アーキテクチャ全体像](00-overview.md)
- [ビジネスアーキテクチャ](01-business.md)
- [システム構成](02-system.md)
- [データモデル](04-data.md)
- [データの置き場所と管理](05-data-future.md)
- [AI 駆動開発の将来像](06-ai-driven-future.md)
- [インプリメント設計「クラウド」](../implementation/04-cloud.md)
- [未決事項台帳](../open-questions.md)
