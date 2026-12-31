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
| クラウド | **本番は AWS、PoC 段階は Vercel も使う** | D-12（決定済み） | PoC から本番へ移すときの扱い |
| テナント分離 | 1 つの DB を共有し、行レベルセキュリティで分ける | Q-03 / Q-36 | DB の数・バックアップ単位が変わる |
| イベント配信 | Outbox + EventBridge + SQS | Q-33 / Q-34 | サービス HUB の作りが変わる |
| 分析基盤 | S3（Iceberg）+ Redshift Serverless | Q-32 | 右下の破線枠が丸ごと変わる |
| 言語 | 販売管理・新規は Python、生産管理は Java | Q-38 | コンテナの中身が変わる。構成は変わらない |
| コンテナの土台 | Ubuntu（オーナー方針）。開発環境は Docker | D-21（開発は Ubuntu と Docker）。本番のイメージの土台は未決事項台帳に無い | イメージの更新手順・サイズが変わる。構成は変わらない |
| 会計 | GrowthNow の中にある | Q-39 | 仕訳ゲートウェイの相手が外部になる |
| 既存アプリの載せ方 | 販売管理・生産管理・HCM を同じ実行基盤・同じ DB に載せた**移行後の形** | Q-30 / Q-37 / Q-02 | 連携だけにとどめるなら、既存アプリは図の外に出て、間にアダプタが入る |

**移行期の部品**（既存アプリを包む層、移行期限定の CDC。[システム構成](02-system.md) §5）**は図の外。**

§5 の PoC 段階は AWS の構成である。Vercel で PoC をするときの構成は書いていない（アーキテクチャ全体像 §1.3）。

---

## 1. システム全体構成

**図 E-01** システム全体構成（仮案）。左の利用者と外の相手から、右の AWS の中へ読む。線の上の番号は §2 の表の番号である。下の段は開発とリリースの流れを示す。

<!-- diagram:e-01 -->

<svg viewBox="0 -28 1084 1002" role="img" aria-label="システム全体構成の仮案。左に利用者と外のシステム、AWS の中に入口、業務アプリ、サービス HUB、データ、ワーカー、保存・横断・分析を置き、データの流れを 13 の番号で示す。下は開発とリリースの流れ。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aE01" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bE01" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="161" y="0" width="922" height="778" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <g><title>AWS Cloud</title><rect x="170.0" y="6.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(173.1,9.1) scale(0.395) translate(-0,-0)"><g id="E01i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="E01i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="E01i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="352" y="122" width="272" height="278" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="652" y="122" width="208" height="348" rx="8" fill="var(--bg4)" stroke="var(--muted)"/>
  <path d="M352.0,507.0 A254.0,7.0 0 0 1 860.0,507.0 V605.0 A254.0,7.0 0 0 1 352.0,605.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2"/><path d="M352.0,507.0 A254.0,7.0 0 0 0 860.0,507.0" fill="none" stroke="var(--accent)" stroke-width="2"/>
  <rect x="878" y="428" width="206" height="318" rx="8" fill="var(--bg2)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <path d="M140 68 L172 68" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M140 140 L172 140" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)" marker-start="url(#bE01)"/>
  <path d="M320 68 L352 68" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M440 68 L464 68" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M548 96 L548 122" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M614 199 L660 199" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)" marker-start="url(#bE01)"/>
  <path d="M420 400 L420 502.233" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M756 501.351 L756 458" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aE01)"/>
  <path d="M756 406 L756 384" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aE01)"/>
  <path d="M756 328 L756 304" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aE01)"/>
  <path d="M660 275 L614 275" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M553.5 392 L553.5 416" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M140 591 L172 591" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M200 622 L200 642" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M320 671 L352 671" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M428 640 L428 609.994" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M600 640 L600 611.998" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)" marker-start="url(#bE01)"/>
  <path d="M790 609.826 L790 640" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M730 712 L730 742 L320 742" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M172 742 L140 742" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M140 258 L172 258" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)" marker-start="url(#bE01)"/>
  <path d="M860 68 L886 68" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M860 549 L896 549" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aE01)"/>
  <path d="M986 582 L986 604" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aE01)"/>
  <path d="M300 814 L321 814" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M493 814 L514 814" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M686 814 L707 814" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <path d="M879 814 L900 814" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE01)"/>
  <text x="200" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AWS（本番。D-12）</text>
  <text x="350.987" y="22" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">東京リージョンを想定・単一リージョン。PoC 段階の Vercel はこの図の外</text>
  <rect x="0" y="40" width="140" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(7.0,58.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="84" y="64" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <text x="84" y="81" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ブラウザ</text>
  <rect x="0.0" y="112.0" width="140.0" height="56.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M6.0,112.0 V168.0 M134.0,112.0 V168.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="70" y="127" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客の</text>
  <text x="70" y="145" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ID 基盤</text>
  <text x="70" y="162" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SAML / OIDC</text>
  <rect x="0.0" y="184.0" width="140.0" height="148.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M6.0,184.0 V332.0 M134.0,184.0 V332.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="70" y="202.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API で</text>
  <text x="70" y="220.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">つなぐ相手</text>
  <text x="70" y="237.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決済代行</text>
  <text x="70" y="254.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">電子インボイス</text>
  <text x="70" y="271.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Peppol）</text>
  <text x="70" y="288.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">行政の電子申請</text>
  <text x="70" y="305.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（将来）</text>
  <text x="70" y="322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">銀行 API（将来）</text>
  <rect x="0.0" y="530.0" width="140.0" height="238.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M6.0,530.0 V768.0 M134.0,530.0 V768.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="70" y="576.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ファイルで</text>
  <text x="70" y="594.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">つなぐ相手</text>
  <text x="70" y="611.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客の現行システム</text>
  <text x="70" y="628.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（移行）</text>
  <text x="70" y="645.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">銀行（振込・</text>
  <text x="70" y="662.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入金明細）</text>
  <text x="70" y="679.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">行政（e-Tax・</text>
  <text x="70" y="696.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">eLTAX・e-Gov）</text>
  <text x="70" y="713.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計事務所（仕訳）</text>
  <text x="70" y="730.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先（EDI）</text>
  <rect x="176.0" y="40.0" width="140.0" height="56.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="172.0" y="63.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="315.0" y="63.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon CloudFront</title><rect x="183.0" y="57.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(186.1,60.1) scale(0.24688) translate(-0,-0)"><g id="E01i1Icon-Architecture/48/Arch_Amazon-CloudFront_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i1Icon-Architecture-BG/48/Networking-Content-Delivery" fill="#8C4FFF"> <rect id="E01i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M41.5,43.5 C40.397,43.5 39.5,42.603 39.5,41.5 C39.5,40.397 40.397,39.5 41.5,39.5 C42.603,39.5 43.5,40.397 43.5,41.5 C43.5,42.603 42.603,43.5 41.5,43.5 L41.5,43.5 Z M41.5,37.5 C39.294,37.5 37.5,39.294 37.5,41.5 C37.5,43.706 39.294,45.5 41.5,45.5 C43.706,45.5 45.5,43.706 45.5,41.5 C45.5,39.294 43.706,37.5 41.5,37.5 L41.5,37.5 Z M22.5,32.5 C21.397,32.5 20.5,31.603 20.5,30.5 C20.5,29.397 21.397,28.5 22.5,28.5 C23.603,28.5 24.5,29.397 24.5,30.5 C24.5,31.603 23.603,32.5 22.5,32.5 L22.5,32.5 Z M22.5,26.5 C20.294,26.5 18.5,28.294 18.5,30.5 C18.5,32.706 20.294,34.5 22.5,34.5 C24.706,34.5 26.5,32.706 26.5,30.5 C26.5,28.294 24.706,26.5 22.5,26.5 L22.5,26.5 Z M45.389,47.124 C45.168,46.607 44.936,46.094 44.685,45.591 L42.896,46.486 C43.17,47.035 43.42,47.599 43.656,48.165 C42.82,48.762 41.943,49.288 41.028,49.74 C41.384,48.865 41.694,47.975 41.974,47.012 L40.054,46.454 C39.564,48.134 38.985,49.581 38.184,51.133 C36.357,51.698 34.452,52 32.5,52 C29.465,52 26.567,51.314 23.871,49.976 C22.503,46.615 21.838,43.534 21.838,40.559 C21.838,39.267 22.063,38.196 22.322,36.956 C22.386,36.652 22.45,36.343 22.514,36.024 L20.551,35.638 C20.49,35.949 20.427,36.25 20.365,36.545 C20.094,37.838 19.838,39.06 19.838,40.559 C19.838,43.074 20.274,45.644 21.154,48.354 C16.072,44.724 13,38.854 13,32.5 C13,32.389 13.01,32.273 13.012,32.161 C14.642,31.799 16.123,31.614 17.854,31.571 L17.804,29.572 C16.169,29.612 14.694,29.779 13.163,30.084 C14.081,22.683 19.212,16.394 26.323,14.019 C27.873,14.818 29.02,15.524 30.135,16.37 L31.344,14.776 C30.646,14.248 29.934,13.771 29.146,13.299 C30.244,13.108 31.363,13 32.5,13 C35.032,13 37.532,13.494 39.849,14.439 C39.342,14.593 38.82,14.763 38.243,14.971 L38.923,16.852 C40.316,16.349 41.408,16.04 42.571,15.821 C48.399,19.341 52,25.667 52,32.5 C52,38.156 49.605,43.416 45.389,47.124 L45.389,47.124 Z M43.008,13.749 C39.826,11.95 36.192,11 32.5,11 C30.392,11 28.324,11.301 26.357,11.895 C17.723,14.464 11.568,22.23 11.045,31.196 C11.01,31.625 11,32.062 11,32.5 C11,40.444 15.352,47.707 22.354,51.455 C25.459,53.12 28.968,54 32.5,54 C34.892,54 37.229,53.61 39.437,52.843 C41.684,52.086 43.773,50.963 45.646,49.507 C50.955,45.399 54,39.2 54,32.5 C54,24.732 49.787,17.546 43.008,13.749 L43.008,13.749 Z M38.384,37.411 L37.003,38.858 C34.022,36.015 31.047,34.146 27.637,32.975 L28.287,31.083 C31.979,32.351 35.188,34.362 38.384,37.411 L38.384,37.411 Z M38.444,22.364 C41.282,26.692 42.88,31.444 43.193,36.488 L41.197,36.612 C40.905,31.919 39.417,27.495 36.772,23.46 L38.444,22.364 Z M26.451,26.797 L24.773,25.708 C26.316,23.332 27.639,21.758 29.336,20.278 L30.65,21.786 C29.103,23.135 27.886,24.587 26.451,26.797 L26.451,26.797 Z M34.5,16.5 C35.603,16.5 36.5,17.397 36.5,18.5 C36.5,19.603 35.603,20.5 34.5,20.5 C33.397,20.5 32.5,19.603 32.5,18.5 C32.5,17.397 33.397,16.5 34.5,16.5 L34.5,16.5 Z M34.5,22.5 C36.706,22.5 38.5,20.706 38.5,18.5 C38.5,16.294 36.706,14.5 34.5,14.5 C32.294,14.5 30.5,16.294 30.5,18.5 C30.5,20.706 32.294,22.5 34.5,22.5 L34.5,22.5 Z" id="E01i1Amazon-CloudFront_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="260" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">CloudFront</text>
  <text x="260" y="73" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">+ AWS WAF</text>
  <text x="260" y="90" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面の配信・防御</text>
  <circle cx="177" cy="41" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="172" y="112" width="148" height="56" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Cognito</title><rect x="178.0" y="129.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(181.1,132.1) scale(0.24688) translate(-0,-0)"><g id="E01i2Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i2Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="E01i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="E01i2Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="260" y="127" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon</text>
  <text x="260" y="145" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Cognito</text>
  <text x="260" y="162" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証・企業 SSO</text>
  <circle cx="177" cy="113" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="172" y="230" width="148" height="56" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="246" y="245.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">NAT Gateway</text>
  <text x="246" y="262.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">出力ワーカーの</text>
  <text x="246" y="279.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外向きの出口</text>
  <circle cx="177" cy="231" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <rect x="176.0" y="560.0" width="140.0" height="62.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="172.0" y="586.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="315.0" y="586.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>AWS Transfer Family</title><rect x="183.0" y="580.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(186.1,583.1) scale(0.24688) translate(-0,-0)"><g id="E01i3Icon-Architecture/48/Arch_AWS-Transfer-Family_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i3Icon-Architecture-BG/48/Migration-Transfer" fill="#01A88D"> <rect id="E01i3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M51.924,21.3825 C51.77,21.7565 51.404,21.9995 51,21.9995 L47,21.9995 L47,27.9995 L49,27.9995 C49.553,27.9995 50,28.4475 50,28.9995 L50,51.9995 C50,52.5515 49.553,52.9995 49,52.9995 L15,52.9995 C13.346,52.9995 12,51.6535 12,49.9995 L12,21.9995 C12,21.4475 12.447,20.9995 13,20.9995 L24.076,20.9995 C24.386,20.9995 24.679,21.1435 24.868,21.3885 L26.884,23.9995 L31,23.9995 L31,25.9995 L26.393,25.9995 C26.083,25.9995 25.79,25.8565 25.601,25.6115 L23.585,22.9995 L14,22.9995 L14,49.9995 C14,50.5505 14.448,50.9995 15,50.9995 C15.552,50.9995 16,50.5505 16,49.9995 L16,28.9995 C16,28.4475 16.447,27.9995 17,27.9995 L31,27.9995 L31,29.9995 L18,29.9995 L18,49.9995 C18,50.3525 17.928,50.6855 17.816,50.9995 L48,50.9995 L48,29.9995 L47,29.9995 L45,29.9995 L43,29.9995 L43,27.9995 L45,27.9995 L45,20.9995 C45,20.4475 45.447,19.9995 46,19.9995 L48.586,19.9995 L43,14.4135 L37.414,19.9995 L40,19.9995 C40.553,19.9995 41,20.4475 41,20.9995 L41,25.9995 L41,29.9995 L41,31.9995 L45,31.9995 C45.404,31.9995 45.77,32.2435 45.924,32.6165 C46.079,32.9905 45.993,33.4205 45.707,33.7065 L37.707,41.7065 C37.512,41.9025 37.256,41.9995 37,41.9995 C36.744,41.9995 36.488,41.9025 36.293,41.7065 L28.293,33.7065 C28.007,33.4205 27.921,32.9905 28.076,32.6165 C28.231,32.2435 28.596,31.9995 29,31.9995 L33,31.9995 L33,25.9995 L35,25.9995 L35,32.9995 C35,33.5515 34.553,33.9995 34,33.9995 L31.414,33.9995 L37,39.5855 L42.586,33.9995 L40,33.9995 C39.447,33.9995 39,33.5515 39,32.9995 L39,29.9995 L39,25.9995 L39,21.9995 L35,21.9995 C34.596,21.9995 34.231,21.7565 34.076,21.3825 C33.921,21.0085 34.007,20.5785 34.293,20.2925 L42.293,12.2925 C42.684,11.9025 43.317,11.9025 43.707,12.2925 L51.707,20.2925 C51.993,20.5785 52.079,21.0085 51.924,21.3825" id="E01i3AWS-Transfer-Family_Icon-48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="260" y="578" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS Transfer</text>
  <text x="260" y="596" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Family</text>
  <text x="260" y="613" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SFTP の受け口</text>
  <circle cx="177" cy="561" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M172.0,648.0 V704.0 H320.0 V648.0 H234.2 L225.3,642.0 H175.0 L172.0,648.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon S3</title><rect x="178.0" y="665.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(181.1,668.1) scale(0.24688) translate(-0,-0)"><g id="E01i4Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i4Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="E01i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="E01i4Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="E01i4Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="260" y="663" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3 取込</text>
  <text x="260" y="681" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">バケット</text>
  <text x="260" y="698" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本を置く</text>
  <circle cx="177" cy="643" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M172.0,720.0 V770.0 H320.0 V720.0 H234.2 L225.3,714.0 H175.0 L172.0,720.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon S3</title><rect x="178.0" y="734.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(181.1,737.1) scale(0.24688) translate(-0,-0)"><g id="E01i5Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i5Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="E01i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="E01i5Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="E01i5Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="260" y="740.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3 出力</text>
  <text x="260" y="758.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">バケット</text>
  <circle cx="177" cy="715" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="352" y="40" width="88" height="56" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="396" y="64" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ALB</text>
  <text x="396" y="81" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">負荷分散</text>
  <circle cx="357" cy="41" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <rect x="468.0" y="40.0" width="388.0" height="56.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="464.0" y="63.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="855.0" y="63.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="662" y="64" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API ゲートウェイ（自作の薄い層）</text>
  <text x="662" y="81" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証の検証・テナント確定・監査・計測</text>
  <circle cx="469" cy="41" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="362" y="142" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務アプリ（ECS on Fargate）</text>
  <text x="362" y="159" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">コンテナの土台は Ubuntu（仮）</text>
  <rect x="362.0" y="170.0" width="121.0" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="422.5" y="186.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="422.5" y="203.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Python</text>
  <text x="422.5" y="220.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ベータ版</text>
  <circle cx="367" cy="171" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="493.0" y="170.0" width="121.0" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="553.5" y="186.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="553.5" y="203.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC</text>
  <text x="553.5" y="220.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Java と仮置き</text>
  <circle cx="498" cy="171" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="362.0" y="240.0" width="121.0" height="70.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="422.5" y="262.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HCM</text>
  <text x="422.5" y="279.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ほぼ完成</text>
  <text x="422.5" y="296.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">言語は未確認</text>
  <circle cx="367" cy="241" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="493.0" y="240.0" width="121.0" height="70.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="553.5" y="262" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計・勤怠</text>
  <text x="553.5" y="280" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ほか</text>
  <text x="553.5" y="297" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">経費・明細も</text>
  <rect x="539.2" y="228" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="574.6" y="241.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <circle cx="498" cy="241" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="362.0" y="322.0" width="121.0" height="70.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="422.5" y="344" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="422.5" y="362" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">購買</text>
  <text x="422.5" y="379" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">有無が未確認</text>
  <rect x="408.2" y="310" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="443.6" y="323.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <circle cx="367" cy="323" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="493.0" y="322.0" width="121.0" height="70.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="553.5" y="353" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">拡張・AI</text>
  <text x="553.5" y="370" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客改修・Claude</text>
  <circle cx="498" cy="323" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="493" y="416" width="121" height="60" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="553.5" y="433.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Lambda</text>
  <text x="553.5" y="450.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">拡張の実行。</text>
  <text x="553.5" y="467.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude は経路未決</text>
  <circle cx="498" cy="417" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="662" y="142" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">サービス HUB（SoE）</text>
  <text x="662" y="159" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">方式は未決（N21）</text>
  <rect x="660.0" y="170.0" width="192.0" height="58.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="756" y="186.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ハブサービス（MDM）</text>
  <text x="756" y="203.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">動くのはここ。</text>
  <text x="756" y="220.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データはデータ HUB</text>
  <circle cx="665" cy="171" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="664.0" y="246.0" width="184.0" height="58.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="660.0" y="270.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="847.0" y="270.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="756" y="271" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="756" y="288" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳の唯一の経路</text>
  <circle cx="665" cy="247" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M668.0,328.0 H844.0 A8.0,28.0 0 0 1 844.0,384.0 H668.0 A8.0,28.0 0 0 1 668.0,328.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M844.0,328.0 A8.0,28.0 0 0 0 844.0,384.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon EventBridge</title><rect x="674.0" y="345.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(677.1,348.1) scale(0.24688) translate(-0,-0)"><g id="E01i6Icon-Architecture/48/Arch_Amazon-EventBridge_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i6Icon-Architecture-BG/48/Application-Integration" fill="#E7157B"> <rect id="E01i6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M43.2617752,52 C41.6961147,52 40.4226302,50.736 40.4226302,49.182 C40.4226302,47.628 41.6961147,46.364 43.2617752,46.364 C44.8274357,46.364 46.1009202,47.628 46.1009202,49.182 C46.1009202,50.736 44.8274357,52 43.2617752,52 L43.2617752,52 Z M36.5437415,39 L28.4000902,39 L24.3277608,32 L28.4000902,25 L36.5437415,25 L40.6160709,32 L36.5437415,39 Z M22.7459802,17.636 C21.1803197,17.636 19.9058277,16.372 19.9058277,14.818 C19.9058277,13.264 21.1803197,12 22.7459802,12 C24.3106333,12 25.5851253,13.264 25.5851253,14.818 C25.5851253,16.372 24.3106333,17.636 22.7459802,17.636 L22.7459802,17.636 Z M43.2617752,44.364 C42.7197383,44.364 42.206919,44.473 41.7192872,44.636 L38.6161763,39.438 L42.6522355,32.5 C42.8315712,32.19 42.8315712,31.81 42.6522355,31.5 L37.9975691,23.5 C37.8182335,23.19 37.4857573,23 37.125071,23 L28.8010766,23 L26.0243968,18.349 C26.9865627,17.468 27.6001324,16.217 27.6001324,14.818 C27.6001324,12.162 25.4229172,10 22.7459802,10 C20.0680358,10 17.8908206,12.162 17.8908206,14.818 C17.8908206,17.475 20.0680358,19.636 22.7459802,19.636 C23.2880172,19.636 23.8008365,19.527 24.2884682,19.364 L26.8535722,23.659 L22.2926036,31.5 C22.1122605,31.81 22.1122605,32.19 22.2926036,32.5 L26.9462626,40.5 C27.1255982,40.81 27.4580744,41 27.8187607,41 L37.125071,41 C37.1512661,41 37.1754462,40.992 37.1996263,40.99 L39.9833586,45.651 C39.0211927,46.532 38.4076231,47.783 38.4076231,49.182 C38.4076231,51.838 40.5848382,54 43.2617752,54 C45.9387122,54 48.1159273,51.838 48.1159273,49.182 C48.1159273,46.525 45.9387122,44.364 43.2617752,44.364 L43.2617752,44.364 Z M47.9335692,25.636 C46.3679087,25.636 45.0934167,24.372 45.0934167,22.818 C45.0934167,21.264 46.3679087,20 47.9335692,20 C49.4982222,20 50.7727142,21.264 50.7727142,22.818 C50.7727142,24.372 49.4982222,25.636 47.9335692,25.636 L47.9335692,25.636 Z M50.9792525,26.539 C52.0734013,25.655 52.7877213,24.325 52.7877213,22.818 C52.7877213,20.162 50.6105062,18 47.9335692,18 C47.2958194,18 46.6903098,18.13 46.1331603,18.353 L43.4048407,14.432 C43.21543,14.162 42.9051189,14 42.5746578,14 L33.5071257,14 L33.5071257,16 L42.0467259,16 L44.4576819,19.466 C43.6083564,20.334 43.0784096,21.515 43.0784096,22.818 C43.0784096,25.475 45.2556247,27.636 47.9335692,27.636 C48.3678032,27.636 48.7818872,27.561 49.1838811,27.454 L51.8295855,32 L47.9809219,38.616 L49.725918,39.616 L53.8647426,32.5 C54.0450858,32.19 54.0450858,31.81 53.8647426,31.5 L50.9792525,26.539 Z M17.7084624,43.636 C16.1428019,43.636 14.8683099,42.372 14.8683099,40.818 C14.8683099,39.264 16.1428019,38 17.7084624,38 C19.2731155,38 20.5476075,39.264 20.5476075,40.818 C20.5476075,42.372 19.2731155,43.636 17.7084624,43.636 L17.7084624,43.636 Z M20.6221627,44.647 C21.7928819,43.767 22.5626146,42.386 22.5626146,40.818 C22.5626146,38.162 20.3853994,36 17.7084624,36 C17.00724,36 16.3443026,36.155 15.742823,36.421 L13.1706664,32 L17.6429747,24.311 L15.8979785,23.311 L11.1345017,31.5 C10.9551661,31.81 10.9551661,32.19 11.1345017,32.5 L14.1086522,37.614 C13.337912,38.468 12.8533028,39.583 12.8533028,40.818 C12.8533028,43.475 15.030518,45.636 17.7084624,45.636 C18.0762012,45.636 18.4308425,45.588 18.7744012,45.511 L21.5954112,49.568 C21.7838143,49.838 22.0931179,50 22.4245866,50 L31.4921186,50 L31.4921186,48 L22.9545335,48 L20.6221627,44.647 Z" id="E01i6AWS-EventBridge_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="767" y="352" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">EventBridge→SQS</text>
  <text x="767" y="369" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">購読ごとのキュー</text>
  <circle cx="665" cy="329" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="660.0" y="406.0" width="192.0" height="52.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="756" y="428" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Outbox リレー</text>
  <text x="756" y="445" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未送信を取り出して送る</text>
  <circle cx="665" cy="407" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <g><title>Amazon Aurora</title><rect x="366.0" y="514.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(369.1,517.1) scale(0.24688) translate(-0,-0)"><g id="E01i7Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i7Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="E01i7Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="E01i7Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="396" y="530" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Amazon Aurora PostgreSQL</text>
  <text x="846" y="530" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">隔離サブネット</text>
  <text x="366" y="550" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">書き込み 1 + 読み取り 1（複数 AZ）。行レベルセキュリティでテナントを分離</text>
  <text x="366" y="568" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hub = データ HUB（SoR）、ほかは各アプリなど（N27）。スキーマ 7 つ（仮）</text>
  <rect x="366" y="578" width="44" height="24" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="388" y="593.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">hub</text>
  <rect x="417" y="578" width="52" height="24" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="443" y="593.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">sales</text>
  <rect x="476" y="578" width="82" height="24" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="517" y="593.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">production</text>
  <rect x="565" y="578" width="46" height="24" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="588" y="593.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">hcm</text>
  <rect x="618" y="578" width="84" height="24" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="660" y="593.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">accounting</text>
  <rect x="709" y="578" width="86" height="24" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="752" y="593.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">integration</text>
  <rect x="802" y="578" width="40" height="24" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="822" y="593.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ext</text>
  <circle cx="357" cy="501" r="5" fill="var(--ng,#b4382f)" stroke="var(--ng,#b4382f)" stroke-width="1.6"/>
  <text x="352" y="728" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">ワーカー（ECS on Fargate）</text>
  <rect x="352.0" y="640.0" width="152.0" height="62.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="428" y="658.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取込ワーカー</text>
  <text x="428" y="675.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数・合計を</text>
  <text x="428" y="692.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">照合して登録</text>
  <circle cx="357" cy="641" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="524.0" y="640.0" width="152.0" height="62.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="527.0" y="643.0" width="146.0" height="56.0" rx="2" fill="none" stroke="var(--accent)" stroke-width="1.3"/><g transform="translate(660.0,643.0)"><circle cx="6.00" cy="6.00" r="3.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6.00" cy="6.00" r="1.20" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M9.60,6.00 L11.40,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.40,6.00 L0.60,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,9.60 L6.00,11.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,2.40 L6.00,0.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,8.55 L9.82,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,8.55 L2.18,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,3.45 L9.82,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,3.45 L2.18,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="593" y="658.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ジョブワーカー</text>
  <text x="593" y="675.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">締め・集計などの</text>
  <text x="593" y="692.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非同期の処理</text>
  <circle cx="529" cy="641" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <rect x="696.0" y="640.0" width="164.0" height="72.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="778" y="654.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出力・外部連携</text>
  <text x="778" y="672.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ワーカー</text>
  <text x="778" y="689.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ファイル生成と</text>
  <text x="778" y="706.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外部 API 呼び出し</text>
  <circle cx="701" cy="641" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <path d="M886.0,46.0 V98.0 H1076.0 V46.0 H965.8 L954.4,40.0 H889.0 L886.0,46.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon S3</title><rect x="892.0" y="61.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(895.1,64.1) scale(0.24688) translate(-0,-0)"><g id="E01i8Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i8Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="E01i8Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="E01i8Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="E01i8Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="995" y="68" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3 証憑・帳票</text>
  <text x="995" y="85" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">バケット（Object Lock）</text>
  <circle cx="891" cy="41" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="886" y="122" width="190" height="212" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">横断（全体に効く）</text>
  <text x="981" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CloudTrail: 操作の記録</text>
  <text x="981" y="190" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CloudWatch: 監視・ログ</text>
  <text x="981" y="207" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">KMS: 暗号鍵</text>
  <text x="981" y="224" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Secrets Manager: 接続情報</text>
  <text x="981" y="241" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Backup: 復元は全テナント単位</text>
  <text x="981" y="258" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GuardDuty: 脅威の検知</text>
  <text x="981" y="275" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">EventBridge Scheduler:</text>
  <text x="981" y="292" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">定期ジョブの起動</text>
  <text x="981" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SES: メール送信</text>
  <text x="888" y="448" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分析基盤</text>
  <text x="1074" y="448" text-anchor="end" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-32</text>
  <path d="M896.0,522.0 V582.0 H1076.0 V522.0 H971.6 L960.8,516.0 H899.0 L896.0,522.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <g><title>Amazon S3</title><rect x="902.0" y="541.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(905.1,544.1) scale(0.24688) translate(-0,-0)"><g id="E01i9Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i9Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="E01i9Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="E01i9Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="E01i9Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="1000" y="548" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3 データレイク</text>
  <text x="1000" y="565" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Iceberg + AWS Glue</text>
  <circle cx="901" cy="517" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M896.0,611.0 A90.0,7.0 0 0 1 1076.0,611.0 V667.0 A90.0,7.0 0 0 1 896.0,667.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M896.0,611.0 A90.0,7.0 0 0 0 1076.0,611.0" fill="none" stroke="var(--accent)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="986" y="632.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon Redshift</text>
  <text x="986" y="650.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Serverless</text>
  <text x="986" y="667.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">集計済みのデータ</text>
  <circle cx="901" cy="605" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="981" y="690" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">組み込み分析の画面は</text>
  <text x="981" y="705" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">API ゲートウェイ経由で</text>
  <text x="981" y="720" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">照会する。BI ツールを</text>
  <text x="981" y="735" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">別に持たない前提</text>
  <circle cx="156" cy="50" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="156" y="54.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">1</text>
  <circle cx="156" cy="122" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="156" y="126.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">2</text>
  <circle cx="336" cy="50" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="336" y="54.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">3</text>
  <circle cx="638" cy="181" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="638" y="185.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">4</text>
  <circle cx="420" cy="448" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="420" y="452.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">5</text>
  <circle cx="773" cy="484" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="773" y="488.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">6</text>
  <circle cx="638" cy="257" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="638" y="261.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">7</text>
  <circle cx="156" cy="573" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="156" y="577.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">8</text>
  <circle cx="336" cy="653" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="336" y="657.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">9</text>
  <circle cx="520" cy="742" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="520" y="746.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">10</text>
  <circle cx="156" cy="724" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="156" y="728.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">10</text>
  <circle cx="156" cy="240" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="156" y="244.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">11</text>
  <circle cx="873" cy="50" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="873" y="54.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">12</text>
  <circle cx="868" cy="531" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="868" y="535.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">13</text>
  <text x="0" y="808" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">開発・リリース</text>
  <text x="0" y="826" text-anchor="start" font-size="12" font-weight="400" fill="var(--warn)">IaC は未決</text>
  <rect x="128" y="790" width="172" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Docker</title><rect x="134.0" y="803.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(137.1,806.1) scale(0.65833) translate(-0,-0)"><g fill="#6172FF"><path d="M20.5 5A2.5 2.5 0 0 0 18 7.5 2.5 2.5 0 0 0 15.5 5H12v2a3 3 0 0 0 3 3h1.5v1.5H15A4.5 4.5 0 0 1 10.5 7V5H4a4 4 0 0 0-4 4v6a4 4 0 0 0 4 4h11a4 4 0 0 0 4-4v-5h2a3 3 0 0 0 3-3V5Z"/></g></g></g>
  <text x="228" y="810" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Docker</text>
  <text x="228" y="827" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発環境・Ubuntu</text>
  <rect x="321" y="790" width="172" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="327.0" y="803.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(330.1,806.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="421" y="810" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="421" y="827" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本</text>
  <rect x="514" y="790" width="172" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="520.0" y="803.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(523.1,806.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="614" y="810" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub Actions</text>
  <text x="614" y="827" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">OIDC で AWS に入る</text>
  <rect x="707" y="790" width="172" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon ECR</title><rect x="713.0" y="803.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(716.1,806.1) scale(0.24688) translate(-0,-0)"><g id="E01i10Icon-Architecture/48/Arch_Amazon-Elastic-Container-Registry_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i10Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="E01i10Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M30.726,29.9221953 C30.279,30.1827125 30,30.6666734 30,31.1847019 L30,51.5341041 L15,42.8578781 L15,23.0114745 L32.172,13.0777519 L47.088,20.4574036 L30.726,29.9221953 Z M49.704,20.42033 C49.704,19.9023015 49.426,19.4203446 48.921,19.1317717 L32.879,11.1960158 C32.433,10.9354986 31.876,10.9344966 31.428,11.1940118 L13.729,21.4333413 C13.28,21.6928565 13,22.1768174 13,22.6968499 L13,43.1725028 C13,43.6905313 13.279,44.1744922 13.728,44.4350094 L29.816,53.7414867 C30.04,53.8717454 30.292,53.9368747 30.545,53.9368747 C30.796,53.9368747 31.047,53.8727473 31.272,53.7424887 C31.721,53.4829735 32,52.9990126 32,52.4789801 L32,31.4993265 L48.978,21.6778267 C49.426,21.4193134 49.704,20.9373565 49.704,20.42033 L49.704,20.42033 Z M50,42.9410432 L37.004,51.5331022 L37.004,44.4099597 L43.603,39.4160446 C43.853,39.2266686 44,38.9300798 44,38.6164571 L44,30.4803034 L50,27.0064062 L50,42.9410432 Z M51.273,24.7990236 C50.825,24.5385063 50.267,24.5375044 49.817,24.7990236 L42.879,28.812993 C42.639,28.9422497 42,29.287936 42,30.0304101 L42,38.1174664 L35.663,42.9129875 C35.255,43.1805187 35.004,43.6414338 35.004,44.1344126 L35.004,52.5461134 C35.004,53.0661459 35.284,53.5501068 35.733,53.809622 C35.951,53.9348707 36.195,54 36.445,54 C36.709,54 36.982,53.9278568 37.239,53.7775584 L51.275,44.4971327 C51.722,44.2376175 52,43.7536566 52,43.2356281 L52,26.0625322 C52,25.5424997 51.721,25.0585388 51.273,24.7990236 L51.273,24.7990236 Z" id="E01i10Amazon-Elastic-Container-Registry_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="807" y="810" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon ECR</text>
  <text x="807" y="827" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">コンテナイメージ</text>
  <rect x="900" y="790" width="172" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon ECS</title><rect x="906.0" y="803.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(909.1,806.1) scale(0.24688) translate(-0,-0)"><g id="E01i11Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="E01i11Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="E01i11Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="E01i11Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1000" y="810" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ECS on Fargate</text>
  <text x="1000" y="827" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">へ配置</text>
  <text x="10" y="866" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="852.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,852.0 V872.0 M70.0,852.0 V872.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外のシステム</text>
  <rect x="176.0" y="852.0" width="18.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="172.0" y="858.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="193.0" y="858.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="204" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">受け口・API</text>
  <path d="M290.9,856.0 V872.0 H316.9 V856.0 H301.8 L300.2,852.0 H293.9 L290.9,856.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="322.88" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイル</text>
  <rect x="388.9" y="852.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="420.88" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ・処理</text>
  <path d="M515.2,852.0 H532.5 A4.3,10.0 0 0 1 532.5,872.0 H515.2 A4.3,10.0 0 0 1 515.2,852.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M532.5,852.0 A4.3,10.0 0 0 0 532.5,872.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="542.88" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント</text>
  <path d="M608.9,856.0 A13.0,4.0 0 0 1 634.9,856.0 V868.0 A13.0,4.0 0 0 1 608.9,868.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M608.9,856.0 A13.0,4.0 0 0 0 634.9,856.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="640.88" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <rect x="672.8" y="852.0" width="26.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="675.8" y="855.0" width="20.0" height="14.0" rx="2" fill="none" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(682.8,855.0)"><circle cx="6.00" cy="6.00" r="3.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6.00" cy="6.00" r="1.20" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M9.60,6.00 L11.40,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.40,6.00 L0.60,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,9.60 L6.00,11.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,2.40 L6.00,0.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,8.55 L9.82,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,8.55 L2.18,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,3.45 L9.82,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,3.45 L2.18,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="704.8" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">バッチ</text>
  <rect x="758.8" y="854" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="790.8" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未確認・未着手・未決</text>
  <rect x="928.8" y="853" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="946.8" y="866.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="970.8" y="866" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <rect x="68" y="877" width="22" height="18" rx="3" fill="none" stroke="var(--muted)" stroke-width="1.2"/><path d="M50 886 L68 886" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aE01)"/>
  <text x="96" y="890" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠に着く線 = 中の全部が相手</text>
  <path d="M278.88 886 L312.88 886" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aE01)"/>
  <text x="318.88" y="890" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">呼び出し・読み書き・ファイル</text>
  <path d="M504.88 886 L538.88 886" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aE01)"/>
  <text x="544.88" y="890" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">非同期イベント・分析への抽出</text>
  <text x="10" y="916" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">左上の点 = 置き場所</text>
  <circle cx="150" cy="912" r="5" fill="var(--warn)" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="160" y="916" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">公開サブネット</text>
  <circle cx="264" cy="912" r="5" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="274" y="916" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">プライベートサブネット</text>
  <circle cx="426" cy="912" r="5" fill="var(--ng,#b4382f)" stroke="var(--ng,#b4382f)" stroke-width="1.6"/>
  <text x="436" y="916" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">隔離サブネット</text>
  <circle cx="540" cy="912" r="5" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="550" y="916" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">VPC の外</text>
  <text x="672" y="916" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">番号 = 下の表の流れ。輪の色:</text>
  <circle cx="862" cy="912" r="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="876" y="916" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイル以外</text>
  <circle cx="968" cy="912" r="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="982" y="916" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイル</text>
  <text x="1078" y="938" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="947" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="263.56" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L1 利用者接点</text>
  <rect x="316" y="947" width="64" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="348" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">入口バー</text>
  <rect x="384" y="947" width="108.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="438.44" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L2 拡張・自動化</text>
  <rect x="496.88" y="947" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="545.32" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L3 業務アプリ</text>
  <rect x="597.76" y="947" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="654.12" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="714.48" y="947" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="947" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="863.8" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L6 分析・活用</text>
  <rect x="916.24" y="947" width="84.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="958.68" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L7 実行基盤</text>
  <rect x="1005.12" y="947" width="72.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1041.56" y="962.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">横断 3 帯</text>
</svg>

<!-- /diagram:e-01 -->

**細かい図なので、右上の「拡大」で開いて見ること。**

### 1.1 読み方

| 見るところ | 意味 |
|---|---|
| **列** | 左から、利用者・外部 → 入口 → 業務アプリ → サービス HUB → 保存・横断・分析。下の円柱がデータで、ファイルは下段を通る |
| **2 つの HUB** | **サービス HUB**（SoE・リアルタイムの中継点）と**データ HUB**（SoR・唯一の正式データ）に分ける |
| **最下段** | 開発・リリース。手元の Docker（Ubuntu。D-21）→ GitHub → Actions → ECR → ECS。**AWS は本番**で、PoC 段階の Vercel はこの図の外（D-12） |
| **線の種類** | 実線＝呼び出し・読み書き・ファイル ／ 破線＝非同期イベント・分析への抽出 |
| **番号の輪** | §2 の流れの番号。橙の輪（8・9・10）はファイル |
| **箱の左上の点** | 置き場所。橙＝公開サブネット ／ 緑＝プライベートサブネット ／ 赤＝隔離サブネット ／ 白抜き＝VPC の外（AWS が運用する） |
| **破線の箱** | 未確認・未着手・未決 |

- **データの正本**: 円柱の中の **`hub` スキーマがデータ HUB** で、他のスキーマは各アプリの取引の正本である（D-14）
- **2 つの HUB の分け方**: [データの置き場所と管理](05-data-future.md) §1.0 による。ハブサービス（MDM）は**動く場所**がサービス HUB の列、**持つデータ**はデータ HUB である（同書 §1.0 からの解釈）
- **未決**: マスタを登録・変更する場所（N26）と、データ HUB を同じ Aurora に置くか別にするか（N27）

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
| 4 | 業務アプリ ⇔ ハブサービス（MDM） | 内部 API・JSON | 採番、マスタの登録・更新。照会の経路は表の下 |
| 5 | 業務アプリ → Aurora | SQL | 業務データの更新。**送るイベントも同じトランザクションで書く** |
| 6 | Aurora → Outbox リレー → EventBridge → SQS | JSON イベント | 受注確定・出荷確定・給与確定などの「確定した事実」 |
| 7 | 仕訳ゲートウェイ → 会計 | 内部 API・JSON | 仕訳。**会計へ書く経路はここだけ** |
| 8 | ファイルの相手 → Transfer Family → S3 取込バケット | SFTP | 移行データ、取引先からの受発注（入金明細は画面から上げる。下の表） |
| 9 | S3 取込バケット → 取込ワーカー → Aurora | ファイル読み込み → SQL | **件数と合計を照合してから**登録する |
| 10 | Aurora → 出力・外部連携ワーカー → S3 出力バケット → 相手 | ファイル | 振込データ、仕訳データ、行政への提出ファイル |
| 11 | 出力・外部連携ワーカー ⇔ NAT Gateway ⇔ API の相手 | HTTPS | 決済、電子インボイスの送受信（行政の電子申請と銀行の API 接続は将来） |
| 12 | 業務アプリ → S3 証憑・帳票バケット | HTTPS（AWS の API） | 請求書・領収書などの証憑、発行した帳票。**利用者はアプリ経由で上げ下ろしする**（ブラウザと S3 を直接つなぐかは未定） |
| 13 | Aurora の hub（データ HUB）→ S3 データレイク → Redshift Serverless | 抽出（**方式は未決**） | 分析用のデータ。全社の参照・集計はデータ HUB から（D-14） |

**4 の照会**は当面、`hub` スキーマを読み取り専用で直接読む（[システム構成](02-system.md) §3 の配信方式の段階 1）。どちらの経路でも基準日を付ける（**直接読む経路でそれを強制する手段は未定**）。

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

[プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)の外部 IF（B1〜B11）を、上の構成のどこで受けるかに割り当てた。「流れ」は §2 の番号である。

**ファイル形式の列は想定**（仕様書は未確認。[確認事項一覧](../verification-items.md) の AR-03-3）、**「いつから」の列は案**。

| ID | 相手 | 向き | つなぎ方 | ファイル形式（想定） | 受け口 | 流れ | いつから |
|---|---|---|---|---|---|---|---|
| B1 | 銀行（振込） | 出 | 振込ファイルを出力し、**利用者が自分でネットバンキングへ上げる** | 全銀フォーマット（固定長テキスト） | S3 出力バケット | 10 | 検証段階 |
| B1 | 銀行（入金明細） | 入 | 明細ファイルを画面から上げる | 全銀フォーマット / CSV | S3 取込バケット | 画面から上げて 9 | 検証段階 |
| B2 | 電子インボイス | 双方向 | **接続事業者の API を呼ぶ**（自社では接続点にならない） | JP PINT（XML） | 出力・外部連携ワーカー | 11 | 本番段階（対応水準は未決。Q-04） |
| B3 | 電子帳簿保存法 | 保存 | — | PDF・画像・XML | S3 証憑・帳票バケット | 12 | 検証段階（対応水準は未決。Q-04。**Object Lock で保存要件を満たせるかは未確認**） |
| B4 | e-Tax / eLTAX | 出 | 提出用ファイルを出力し、利用者が提出する | 各システムの取込形式（CSV / XML） | S3 出力バケット | 10 | 本番段階 |
| B5 | e-Gov | 出 | 同上。API 接続は後回し | 同上 | S3 出力バケット | 10 | 本番段階 |
| B6 | 会計事務所・税理士 | 双方向 | 仕訳データの出力と取込 | CSV | S3 取込 / 出力バケット | 9・10 | 検証段階 |
| B7 | 販売・購買 EDI | 双方向 | **未確認**。SFTP を仮に置いたが、業種の標準手順に従う | 業種ごとの標準 | Transfer Family | 8・10 | **未定** |
| B8 | 決済 | 双方向 | 決済代行の API と通知 | JSON | ALB / NAT Gateway | 11（相手からの通知は図に無い） | **未定** |
| B9 | 現行システムからの移行 | 入 | 抽出ファイルを SFTP か画面で受ける | CSV / データベースの書き出し | Transfer Family / S3 取込バケット | 8・9 | 検証段階（PoC 段階では試験データを S3 に直接置く） |
| B10 | 企業の ID 基盤 | 入 | SAML 2.0 / OIDC | — | Cognito | 2 | 検証段階 |
| B11 | GitHub | 入 | GitHub Actions から OIDC で AWS に入る | コンテナイメージ | ECR | 図の下の段 | PoC 段階 |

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
| AI エージェント | Claude を呼ぶ（経路は未決） | 持たない | — | エージェントの定義。**Claude Code と Claude に寄せる**（D-11） |
| データベース | Aurora PostgreSQL | 持たない | PostgreSQL 互換（**版は未決**） | スキーマ 7 つ、行レベルセキュリティの定義 |
| イベント | EventBridge / SQS | 持たない | — | イベントの定義（JSON） |
| 分析 | S3 / Glue / Redshift Serverless | 持たない | Apache Iceberg / SQL | 変換の定義（**道具は未決**） |
| リリース | GitHub Actions | GitHub が用意する実行環境 | Docker | ワークフロー |
| 開発環境 | 開発者の手元 | 手元の OS | **Docker**（オーナー方針） | 本番と同じ土台（Ubuntu）のコンテナで動かす想定。Dev Container か Compose かは未決 |

**AI エージェント**: Claude を Bedrock 経由で呼ぶか Anthropic の API で呼ぶかは未決である（D-11 は経路を決めていない）。製品の中で Claude Code をどう動かすかも未決で、構成には反映していない。

### 4.1 スキーマの割り当て（仮）

| スキーマ | 持ち主 | 中身 | 他からの扱い |
|---|---|---|---|
| `hub` | ハブサービス | 取引先・品目・組織・従業員、コードの対応、伝票どうしの連結、**共通トランザクション（在庫の移動と残高）** | 読み取り専用で直接参照。書き込みは API 経由 |
| `sales` | 販売管理 | 見積・受注・出荷・請求 | 触らない |
| `production` | 生産管理 | 製造指示・実績 | 触らない |
| `hcm` | HCM | 人事・勤怠・給与・評価（勤怠の置き場所は未決。表の下） | 触らない |
| `accounting` | 会計 | 仕訳・元帳・会計期間 | 触らない。**書くのは仕訳ゲートウェイ経由のみ** |
| `integration` | サービス HUB | 送信待ちイベント（Outbox）、ジョブテーブル、取込の履歴 | 各アプリは自分のイベントを書くだけ |
| `ext` | 拡張機構 | 顧客が足した項目 | 本体のテーブルに列を足さない |

- **在庫は仮に `hub` へ置いた。** 販売・生産・店舗の 3 つが見るため、1 つのアプリの中には置けない（D-09: 製品の括り方 / [アーキテクチャ全体像](00-overview.md) §3）。どこまで共通側に上げるかは、MDM にどこまで上げるか（Q-40）で決まる
- **在庫の区分**は「両方」とする案で（[データの置き場所と管理](05-data-future.md) §1.0）、両方で持つデータはデータ HUB が完全な正本である（D-13）
- **いまの値の置き場所**は未決である。在庫などのいまの値をサービス HUB 側（`integration`）に分けるか、採番の連番・冪等キーをどこに置くかは、データ HUB の置き場所と同期の間隔（N27）と合わせて決める
- **勤怠の置き場所**は未決である（Q-39）。仮の 4 群では勤怠・経費・明細は HCM と別の群で、その群のスキーマは未割り当てになる
- **在庫を `hub` に置くと、引当は受注登録と別のトランザクションになる。** どのサービスが引当を行うかは Q-40（MDM にどこまで上げるか）と合わせて決める
- スキーマの呼び名は `hub` / `integration` で、システムアーキテクチャ全体図（図 A-01）・[システム構成](02-system.md)と同じ

**全テーブルに `tenant_id` を持たせ、行レベルセキュリティ（RLS。§10）で絞る。** 既存アプリのテーブルに `tenant_id` があるかは未確認（Q-35: 既存 DB の 6 項目）。

---

## 5. AWS のサービス一覧

「段階」は §7 の 3 つの段階。**PoC 段階（最小）／ 検証段階 ／ 本番段階**。一覧は 28 行で、PoC 段階で使うのが 7、検証段階で加わるのが 16（AWS Glue を含む）、本番段階で加わるのが 5 である。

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
| 分析 | AWS Glue | 業務の意味の目録（§8.1 の ③）、データレイクの目録と変換 | VPC の外 | 検証・本番（表の下） |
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

**AWS Glue の段階**: 業務の意味の目録は検証段階、データレイクは本番段階で使う。目録を持つ環境は未決（N18）。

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

推奨は次のとおりである。

| | 推奨 |
|---|---|
| 配置 | **本番は AWS 一本化。** PoC 段階は Vercel（D-12: 本番は AWS、PoC 段階は Vercel）。本番で Vercel を使うかは、画面層の高速反復が明確に必要になった時点で再検討 |
| テナント分離 | **インフラ層（RLS）で強制し、アプリ層はそれに乗る。** ベースはプール方式 |
| 最初の一歩 | **「RLS によるテナント分離 PoC」。インフラ選択より先に検証する価値がある** |

理由は 3 つ。

1. 会計・監査証跡を持つ基幹は、法令対応機能（WORM・RLS・CloudTrail）がネイティブで揃う側に置くべき。Vercel 単独では DB・WORM ストレージ・テナント別ジョブ分離のいずれも満たせず、**AWS 相当を外付けすることになって併用の利点が消える**
2. 本リポジトリの開発標準に **Vercel の分が 0 件**で、1 月のスケジュールへの影響が大きい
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
[AI 駆動開発の将来像](06-ai-driven-future.md) の ⑥ 反映（AI 駆動開発のブループリント（図 A-10）のソリューションの段）と、[インプリメント設計「クラウド」](../implementation/04-cloud.md) §3「AI 駆動開発で AWS を使うところ」の中身だ。AI 駆動開発の将来像の生成の段階 G3 は「AI が作った DDL をこの経路に乗せる」段階で、**経路そのものは製品の開発で PoC 段階から使う**（AI が作ったかどうかで経路を変えない）。
この章の未決は N15〜N19（移行ツール、② と ④ の境目、本番適用の承認者、Glue のカタログを持つ環境、自動検出を待つか。[未決事項台帳](../open-questions.md)）。前提として [データの置き場所と管理](05-data-future.md) の N7（定義の原本を GitHub に置くか）が要る。

**図 A-13** Aurora と Glue への入口と経路（検証段階以降の形）。左の 5 つの入口から右の AWS へ読む。定義（①②③）は GitHub を通り、業務の値（④⑤）は通らない。Aurora へは VPC の中のタスクが書き、Glue へは API で書く。

<!-- diagram:a-13 -->

<svg viewBox="0 -28 1084 668" role="img" aria-label="Aurora と Glue Data Catalog への入口は 5 つ。定義の 3 つは GitHub の PR と Actions を通り、業務の値と初期移行は GitHub を通らずに製品の入口から Aurora に入る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA13" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="208" y="0" width="296" height="332" rx="8" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="521" y="0" width="562" height="556" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <g><title>AWS Cloud</title><rect x="530.0" y="6.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(533.1,9.1) scale(0.395) translate(-0,-0)"><g id="A13i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A13i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A13i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="532" y="150" width="352" height="324" rx="8" fill="var(--bg2)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <path d="M184 76 L216 76" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M184 156 L216 156" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M184 234 L216 234" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M376 93 L388 93" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M376 213 L388 213" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M496 93 L508 93 L508 50 L700 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M496 213 L516 213 L516 84 L700 84" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M750 100 L750 130 L680 130 L680 204" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M920 74 L986 74 L986 204" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M698 249 L722 249" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M184 360 L544 360" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M698 360 L722 360" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M184 516 L544 516" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M570 488 L570 466" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M698 435 L722 435" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA13)"/>
  <path d="M874 360 L902 360" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA13)"/>
  <text x="0" y="16" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">入口（何を入れるか）</text>
  <text x="218" y="20" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GitHub（定義の原本と承認）</text>
  <text x="560" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AWS（環境ごとのアカウント: 開発・検証・本番）</text>
  <rect x="0" y="40" width="184" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="55" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">① 構造</text>
  <text x="92" y="72" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">db/migrations/</text>
  <text x="92" y="89" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">版番号つき SQL</text>
  <text x="92" y="106" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">表・列・制約・RLS・権限</text>
  <rect x="0" y="120" width="184" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="143.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">② リファレンス値</text>
  <text x="92" y="160.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">db/reference/*.yaml</text>
  <text x="92" y="177.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">区分・コード体系・税率</text>
  <rect x="0" y="198" width="184" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="221.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">③ 意味（カタログ）</text>
  <text x="92" y="238.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">catalog/*.yaml</text>
  <text x="92" y="255.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">用語集・フォーム・参照リンク</text>
  <rect x="216" y="40" width="160" height="226" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="296" y="81" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Pull Request</text>
  <text x="296" y="98" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">①②③ を同じ PR で</text>
  <text x="296" y="115" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">審査する</text>
  <text x="296" y="132" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Actions validate:</text>
  <text x="296" y="149" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使い捨て PostgreSQL</text>
  <text x="296" y="166" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">に当てて検査</text>
  <text x="296" y="183" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">V1〜V8・SQL の</text>
  <text x="296" y="200" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">静的検査</text>
  <text x="296" y="217" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS が</text>
  <text x="296" y="234" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認</text>
  <rect x="388" y="60" width="108" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="442" y="80.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">deploy-db</text>
  <text x="442" y="97.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージ後</text>
  <text x="442" y="114.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">①②</text>
  <rect x="388" y="180" width="108" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="442" y="200.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">sync-catalog</text>
  <text x="442" y="217.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">deploy-db の</text>
  <text x="442" y="234.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">後。③</text>
  <rect x="700" y="34" width="220" height="66" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="810" y="54.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">IAM ロール</text>
  <text x="810" y="71.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GitHub の OIDC で引き受ける</text>
  <text x="810" y="88.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">環境ごとに別ロール</text>
  <text x="544" y="170" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">VPC（環境ごと）</text>
  <text x="544" y="190" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">プライベートサブネット</text>
  <text x="722" y="190" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">隔離（外と通信しない）</text>
  <rect x="544" y="204" width="154" height="90" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="621" y="219" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">マイグレーション</text>
  <text x="621" y="237" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">用タスク</text>
  <text x="621" y="254" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS Fargate・1 回だけ</text>
  <text x="621" y="271" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">接続情報は</text>
  <text x="621" y="288" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Secrets Manager</text>
  <rect x="544" y="328" width="154" height="64" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="621" y="347" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">業務アプリ・</text>
  <text x="621" y="365" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ハブサービス</text>
  <text x="621" y="382" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS（§1 の図）</text>
  <rect x="544" y="404" width="154" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="621" y="422.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">取込ワーカー</text>
  <text x="621" y="439.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数と合計を</text>
  <text x="621" y="456.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">照合して登録</text>
  <path d="M722.0,211.0 A76.0,7.0 0 0 1 874.0,211.0 V459.0 A76.0,7.0 0 0 1 722.0,459.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M722.0,211.0 A76.0,7.0 0 0 0 874.0,211.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="798" y="277.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon</text>
  <text x="798" y="295.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Aurora</text>
  <text x="798" y="312.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PostgreSQL</text>
  <text x="798" y="329.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">hub / sales</text>
  <text x="798" y="346.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">production / hcm</text>
  <text x="798" y="363.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">accounting</text>
  <text x="798" y="380.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">integration / ext</text>
  <text x="798" y="397.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ロール: 所有者・</text>
  <text x="798" y="414.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリ・読み取り</text>
  <g><title>Amazon Aurora</title><rect x="786.0" y="222.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(789.1,225.1) scale(0.24688) translate(-0,-0)"><g id="A13i1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A13i1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A13i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A13i1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="902" y="204" width="174" height="236" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="989" y="249.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS Glue</text>
  <text x="989" y="267.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Data Catalog</text>
  <text x="989" y="284.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">VPC の外（API で書く）</text>
  <text x="989" y="301.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">技術メタ: 自動検出</text>
  <text x="989" y="318.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（取り込みはプレビュー）</text>
  <text x="989" y="335.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務文脈: 用語集・</text>
  <text x="989" y="352.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">フォーム・参照リンク</text>
  <text x="989" y="369.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（③ で書く）</text>
  <text x="989" y="386.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アカウント ×</text>
  <text x="989" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">リージョンに 1 つ</text>
  <path d="M544.0,494.0 V544.0 H698.0 V494.0 H608.7 L599.4,488.0 H547.0 L544.0,494.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="621" y="515" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3 取込バケット</text>
  <text x="621" y="532" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">VPC エンドポイント経由</text>
  <text x="218" y="290" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検証・本番は GitHub Environments の</text>
  <text x="218" y="307" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">承認後に動く。OIDC のトークンに</text>
  <text x="218" y="324" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">環境名が入り、ロールを環境ごとに絞る</text>
  <rect x="0" y="325" width="184" height="70" rx="4" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="347.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">④ 業務の値</text>
  <text x="92" y="364.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先・品目・従業員・伝票</text>
  <text x="92" y="381.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者・外部システム</text>
  <rect x="0" y="486" width="184" height="60" rx="4" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="92" y="503.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">⑤ 初期移行</text>
  <text x="92" y="520.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存アプリ・顧客の旧システム</text>
  <text x="92" y="537.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">一括のファイル</text>
  <text x="216" y="444" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">④⑤ は GitHub を通さない。</text>
  <text x="216" y="463" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">顧客の値を GitHub に置かない（§6.2）</text>
  <text x="216" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">④ は §2 の流れ 3〜5、⑤ は流れ 9 と同じ経路</text>
  <text x="604" y="44" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">OIDC で引き受け</text>
  <text x="688" y="145" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ecs:RunTask</text>
  <text x="992" y="150" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">③ API</text>
  <text x="360" y="352" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">画面・API（CloudFront → ALB）</text>
  <text x="360" y="508" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ファイル（一括）</text>
  <text x="712" y="500" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">①② はこのタスクが Aurora に当てる: ①DDL → ②upsert</text>
  <text x="712" y="517" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">破線 = Glue が Aurora から自動検出（プレビュー）</text>
  <text x="10" y="578" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,568.0 A13.0,4.0 0 0 1 76.0,568.0 V580.0 A13.0,4.0 0 0 1 50.0,580.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M50.0,568.0 A13.0,4.0 0 0 0 76.0,568.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <path d="M113.9,568.0 V584.0 H139.9 V568.0 H124.8 L123.3,564.0 H116.9 L113.9,568.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="145.92" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイルの置き場</text>
  <path d="M259.92 574 L293.92 574" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA13)"/>
  <text x="299.92" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流し込む経路</text>
  <path d="M389.92 574 L423.92 574" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA13)"/>
  <text x="429.92" y="578" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">自動検出（プレビュー・未確認）</text>
  <text x="1078" y="602" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="611" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="263.56" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="611" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="348" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="611" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="438.44" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="611" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="545.32" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="611" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="654.12" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="714.48" y="611" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="626.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="611" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="863.8" y="626.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L6 分析・活用</text>
  <rect x="916.24" y="611" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="958.68" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="611" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="1041.56" y="626.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
</svg>

<!-- /diagram:a-13 -->

### 8.1 入口は 5 つ

| 入口 | 入れるもの | 原本 | 通り道 | 入れる先 | 段階（§7） |
|---|---|---|---|---|---|
| ① 構造 | 表・列・制約・索引、RLS のポリシー、ロールと権限 | GitHub `db/migrations/`（版番号つきの SQL） | PR → Actions `deploy-db` → OIDC → ECS の 1 回実行タスク | Aurora の全スキーマ（PoC 段階は RDS PostgreSQL。§7） | PoC |
| ② リファレンス値 | 区分・コード体系・税率・通貨・祝日など、製品として持つ値 | GitHub `db/reference/*.yaml` | ① と同じタスクの後半で upsert | Aurora（置き場所は [データモデル](04-data.md) の N1 で未決） | PoC |
| ③ 意味 | 用語集、フォーム（データモデルの区分・決める人・正本・履歴）、参照リンク | GitHub `catalog/*.yaml` | PR → Actions `sync-catalog` → OIDC → Glue の API | Glue Data Catalog | 検証 |
| ④ 業務の値 | 取引先・品目・組織・従業員・伝票 | 製品（Aurora が正本） | 画面・API・ファイル取込（§2 の 3〜5） | Aurora | PoC |
| ⑤ 初期移行 | 既存アプリ・顧客の旧システムの値 | 移行元 | S3 取込バケット → 取込ワーカー（§2 の 9。件数と合計を照合） | Aurora | 検証〜本番 |

③ は**定義の原本を GitHub に置く前提**で、置くかは未決である（[データの置き場所と管理](05-data-future.md) §8.1 の N7）。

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
| 所有者（移行用） | マイグレーションのタスクだけ | 表の作成・変更、ポリシーの定義、② の upsert | **表の所有者は既定で RLS を素通りする**（表の下） |
| アプリ用 | 業務アプリ・ハブサービス（MDM）・ワーカー | 自分のスキーマの読み書き（§4.1 の「他からの扱い」に従う） | かかる。**所有者にしない** |
| 読み取り用 | 分析への抽出・調査 | 読むだけ | かかる |

**所有者のロールでは業務の値（④）を読み書きしない。** ② のリファレンス値の upsert だけはこのロールで行う（全テナント共通の値を RLS の対象にするかは [データモデル](04-data.md) の N1・N16 で決める）。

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

**順番の問題がある。** `sync-catalog` は `deploy-db` の成功後に動くが、自動検出が新しい表を取り込む前に走ると、フォームを付ける相手の資産がまだない。そこで、**資産が見つからない表は失敗にせず保留にし、次の実行で付ける。** 付け漏れは点検の段（システムテーブルで「フォームの無い表」を抜き出す、データの置き場所と管理 §8）で拾う。

**Glue の既定のカタログはアカウント × リージョンに 1 つ**（データの置き場所と管理 §0 の 10 による）なので、環境ごとに 3 つできる。原本は GitHub なので 3 つに同じ内容を書けるが、検証・開発のカタログまで要るかは未決（N18）。

### 8.4 反映の順番と承認

**図 A-14** スキーマ変更を反映する順番。上の帯は左の PR から右の点検へ進み、横の行が担い手である。同じ版を開発・検証・本番の順に当て、DB が成功してからカタログを同期する。下の帯は、表の変え方の 3 回のリリースを示す。

<!-- diagram:a-14 -->

<svg viewBox="0 -28 1084 624" role="img" aria-label="スキーマ変更を反映する順番。同じ版を開発、検証、本番の順に当て、DB が成功してからカタログを同期する。人は PR と環境ごとの承認を受け持つ。本番は全テナントに同時に効く。下は表の変え方の 3 回のリリース。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA14" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M158 0 H337 L346 15 L337 30 H158 L167 15 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M342 0 H521 L530 15 L521 30 H342 L351 15 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M526 0 H705 L714 15 L705 30 H526 L535 15 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M710 0 H889 L898 15 L889 30 H710 L719 15 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M894 0 H1073 L1082 15 L1073 30 H894 L903 15 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="38" width="1084" height="76" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="38" width="150" height="76" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,67.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="114" width="1084" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="114" width="150" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="202" width="1084" height="76" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="202" width="150" height="76" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="278" width="1084" height="72" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="278" width="150" height="72" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="364" width="1084" height="150" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M251 107 L251 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M619 107 L619 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M803 107 L803 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M332 158 L354 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M516 158 L538 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M700 158 L722 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M435 195 L435 209" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M435 271 L435 285" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M619 195 L619 209" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M619 271 L619 285" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M803 195 L803 209" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M803 271 L803 285" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M884 314 L906 314" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M987 285 L987 107" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA14)"/>
  <path d="M246 431 L278 431" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <path d="M514 431 L546 431" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA14)"/>
  <text x="254" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PR</text>
  <text x="438" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">開発</text>
  <text x="622" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検証</text>
  <text x="806" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">本番</text>
  <text x="990" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">点検</text>
  <text x="31" y="81" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <text x="9" y="154.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="9" y="171.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <g><title>GitHub Actions</title><rect x="118.0" y="147.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(121.1,150.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="9" y="245" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Aurora</text>
  <g><title>Amazon Aurora</title><rect x="118.0" y="229.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(121.1,232.1) scale(0.24688) translate(-0,-0)"><g id="A14i0Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A14i0Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A14i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A14i0Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="9" y="310.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Glue Data</text>
  <text x="9" y="327.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Catalog</text>
  <g><title>AWS Glue</title><rect x="118.0" y="303.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(121.1,306.1) scale(0.24688) translate(-0,-0)"><g id="A14i1Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A14i1Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A14i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A14i1AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="170" y="45" width="162" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="251" y="63" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">アーキ担当・</text>
  <text x="251" y="81" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">スチュワード</text>
  <text x="251" y="98" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS で承認</text>
  <rect x="538" y="45" width="162" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="619" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検証の承認者</text>
  <text x="619" y="89" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Environments で承認</text>
  <rect x="722" y="45" width="162" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="803" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">本番の承認者</text>
  <text x="803" y="89" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">作業の時間帯を決めて承認</text>
  <rect x="906" y="45" width="162" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="987" y="72" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">スチュワード</text>
  <text x="987" y="89" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">登録漏れを直す</text>
  <rect x="170" y="121" width="162" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="251" y="145.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">validate</text>
  <text x="251" y="162.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使い捨て PostgreSQL に</text>
  <text x="251" y="179.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全版を当て直す・V1〜V8</text>
  <rect x="354" y="121" width="162" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="435" y="154" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">deploy-db（開発）</text>
  <text x="435" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">main へのマージで自動</text>
  <rect x="538" y="121" width="162" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="619" y="154" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">deploy-db（検証）</text>
  <text x="619" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発で成功した版だけ</text>
  <rect x="722" y="121" width="162" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="803" y="154" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">deploy-db（本番）</text>
  <text x="803" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">適用前にスナップショット</text>
  <path d="M354.0,216.0 A81.0,7.0 0 0 1 516.0,216.0 V264.0 A81.0,7.0 0 0 1 354.0,264.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M354.0,216.0 A81.0,7.0 0 0 0 516.0,216.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="435" y="251" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">開発の DB</text>
  <path d="M538.0,216.0 A81.0,7.0 0 0 1 700.0,216.0 V264.0 A81.0,7.0 0 0 1 538.0,264.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M538.0,216.0 A81.0,7.0 0 0 0 700.0,216.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="619" y="251" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検証の DB</text>
  <path d="M722.0,216.0 A81.0,7.0 0 0 1 884.0,216.0 V264.0 A81.0,7.0 0 0 1 722.0,264.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/><path d="M722.0,216.0 A81.0,7.0 0 0 0 884.0,216.0" fill="none" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="803" y="242.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">本番の DB</text>
  <text x="803" y="259.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全テナントに同時に効く</text>
  <rect x="354" y="285" width="162" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="435" y="318.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">sync（開発）</text>
  <rect x="538" y="285" width="162" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="619" y="318.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">sync（検証）</text>
  <rect x="722" y="285" width="162" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="803" y="318.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">sync（本番）</text>
  <rect x="906" y="285" width="162" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="987" y="301" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">システムテーブル</text>
  <text x="987" y="319" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">で点検</text>
  <text x="987" y="336" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">フォームの無い表を抜く</text>
  <text x="10" y="386" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">表の変え方</text>
  <text x="106" y="386" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 回のリリースで列を消さない。どの環境でも同じ順で当てる</text>
  <rect x="10" y="398" width="236" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="128" y="418.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">1 拡張</text>
  <text x="128" y="435.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">列・表を足す。古い列は残す</text>
  <text x="128" y="452.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリは新旧の両方に書く</text>
  <rect x="278" y="398" width="236" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="396" y="418.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">2 移行</text>
  <text x="396" y="435.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存の行を小分けに埋め戻す</text>
  <text x="396" y="452.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む先を新しい列へ切り替える</text>
  <rect x="546" y="398" width="236" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="664" y="418.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">3 縮約</text>
  <text x="664" y="435.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">古い列を消す。全アプリが</text>
  <text x="664" y="452.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">新しい列だけを使ってから</text>
  <text x="820" y="416" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">本番で「戻す版」は流さない。</text>
  <text x="820" y="432" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">誤りは次の版で直す</text>
  <text x="820" y="454" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">RLS のポリシーは表を作る版に書く</text>
  <text x="820" y="476" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">1 つの版に 1 つの目的</text>
  <text x="10" y="538" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,528.0 A13.0,4.0 0 0 1 76.0,528.0 V540.0 A13.0,4.0 0 0 1 50.0,540.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M50.0,528.0 A13.0,4.0 0 0 0 76.0,528.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <rect x="113.92" y="526" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="145.92" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全テナントに効く所</text>
  <path d="M271.92 534 L305.92 534" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA14)"/>
  <text x="311.92" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">反映の順</text>
  <path d="M377.92 534 L411.92 534" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA14)"/>
  <text x="417.92" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">点検の結果を人へ返す</text>
  <text x="1078" y="560" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="569" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="263.56" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="569" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="348" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="569" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="438.44" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="569" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="545.32" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="569" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="654.12" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="714.48" y="569" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="584.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="569" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="863.8" y="584.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L6 分析・活用</text>
  <rect x="916.24" y="569" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="958.68" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="569" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="1041.56" y="584.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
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
| 画面だけ Vercel | **本番についての判断**（PoC 段階は Vercel。D-12）。運用する基盤と標準が 2 つになる。本リポジトリの開発標準に Vercel の分が無い（§7） | 画面の反復速度が明確に足りなくなったとき |
| EC2 にアプリを載せる | OS の更新が自分の仕事になる | Fargate で動かせないソフトウェアが出たとき |

画面層だけなら、Vercel に技術的には素直に載る（[システム構成](02-system.md) §4）。

---

## 10. 用語

| 言葉 | 意味 |
|---|---|
| **RLS** | Row Level Security（行レベルセキュリティ）。表ごとに「この利用者が読める・書ける行」の条件（ポリシー）を DB に置く PostgreSQL の機能（表の下） |
| テナント | 製品を使う顧客企業の単位。1 つの DB を複数のテナントで共有し、行で分ける形をプール方式と呼ぶ |

- **RLS の効き方**: SQL に条件（WHERE）を書き忘れても、条件に合わない行は返さず、書き込ませない
- **本製品での使い方（想定）**: 全テーブルに `tenant_id` を持たせ、ほかのテナント（顧客企業）の行を見せない（方式は Q-03）
- 表の所有者は既定で RLS を素通りするので、`FORCE ROW LEVEL SECURITY` を付ける（§8.2）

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
