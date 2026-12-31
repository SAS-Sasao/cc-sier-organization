# 30 — 生産管理の業務

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | ERP 入門（第 3 部 生産管理） |
| 文書 ID | **LB-30** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方）。製造業の現場を知らない人を想定 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ERP 入門「学習ロードマップ」](00-curriculum.md) / [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) / [ERP 入門「生産管理の業務フロー」](32-seisan-flow.md) / [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) / [ERP 入門「会計の基本」](02-kaikei.md) / [未決事項台帳](../open-questions.md) |

> **この資料は一般論だ。** GrowthNow の既存の生産管理アプリ（PoC レベル）の中身も、顧客の工場の実際も見ていない（[確認事項一覧](../verification-items.md) の LB-30-2・3）。
> 「生産管理とはこういう仕事だ」という共通の語彙を揃えるための資料だ。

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
  <rect x="671.478" y="586" width="120.94" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="680.478" y="605" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生産管理の業務</text>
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

**受ける物・渡す物**: 決まった相手は無い。どの段階でも読む。

<!-- /diagram:o-01 -->

---

## 1. ひとことで

**生産管理は、作る作業そのものではなく、「何を・いつ・いくつ作るか」を決めて、そのとおりに進むよう調整する仕事だ。**

JIS（日本産業規格）の定義では、決められた**品質（Q）・原価（C）・数量と納期（D）**で生産するために、
**需要予測・生産計画・生産実施・生産統制**を行う活動とされている（JIS Z 8141）。

作るのは製造現場だが、現場が動けるのは「材料が揃っている」「何をどの順で作るかが指示されている」からだ。
その段取りを付け、ずれたら直すのが生産管理だ。

---

## 2. 業務の視点

### 2.1 何が難しいのか

製品を 1 つ作るのに部品が 50 点要るとする。**49 点が揃っていても、1 点が届かなければ組み立てられない。**

| 手配 | 起きること |
|---|---|
| 早く・多く | 在庫が積み上がる。置き場所とお金が寝る |
| 遅く・少なく | 欠品で製造が止まる。納期に遅れる |

生産管理は、この板挟みの中で次の 3 つを決め続ける。

| 問い | 決める中身 |
|---|---|
| **何を** | どの製品・部品を作るか、買うか |
| **いつ** | いつ着手し、いつ完成させるか。材料はいつまでに要るか |
| **いくつ** | 注文の数か、まとめた数か。不良を見込んで多めにするか |

さらに、部門ごとに望むことが違う。

| 部門 | 望むこと | 生産管理への要求 |
|---|---|---|
| 営業 | 顧客の希望納期で出したい | 「割り込みで先に作ってほしい」 |
| 製造 | 段取り替えを減らして効率よく作りたい | 「同じ物をまとめて作らせてほしい」 |
| 経理 | 在庫を減らしたい | 「売れる分だけ作ってほしい」 |
| 購買 | まとめて安く買いたい | 「早めに確定数量がほしい」 |

**全員の言い分が同時には通らない。** 生産管理は調整役であり、その判断材料として数字（在庫・負荷・進捗）が要る。

### 2.2 業務の流れ

<!-- diagram:b-04 -->

<svg viewBox="0 0 1150 584" role="img" aria-label="生産管理の業務の流れ。営業が需要を掴み、生産管理が生産計画と所要量計算を行い、購買と外注の手配と製造指示に分かれ、製造が作って実績を記録し、品質と倉庫が検査して入庫し、営業が出荷する。製造の実績は経理の原価計算へ流れる。製造の途中でずれが出るたびに、生産管理が計画をやり直す。" style="width:100%;height:auto;min-width:min(100%,943px);max-width:1150px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">生産管理の業務の流れ（誰が、どの順に）</text>
  <rect x="778" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="800" y="26" font-size="10.5" fill="var(--muted)">生産管理の仕事</text>
  <rect x="898" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="4 3"/>
  <text x="920" y="26" font-size="10.5" fill="var(--muted)">隣の業務（販売・購買・会計）</text>
  <rect x="20" y="52" width="1110" height="78" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="68.0" y="95.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">営業</text>
  <rect x="20" y="130" width="1110" height="78" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="68.0" y="173.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">生産管理</text>
  <rect x="20" y="208" width="1110" height="78" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="68.0" y="251.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">購買</text>
  <rect x="20" y="286" width="1110" height="78" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="68.0" y="329.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">製造</text>
  <rect x="20" y="364" width="1110" height="78" fill="var(--bg3)" stroke="var(--border)" stroke-width="1"/>
  <text x="68.0" y="407.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">品質・倉庫</text>
  <rect x="20" y="442" width="1110" height="78" fill="var(--bg2)" stroke="var(--border)" stroke-width="1"/>
  <text x="68.0" y="485.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">経理</text>
  <line x1="116" y1="52" x2="116" y2="520" stroke="var(--border2)" stroke-width="1.2"/>
  <path d="M231.4,91.0 H242.8 V169.0 H252.1" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <path d="M358.1,169.0 H369.5 V169.0 H378.9" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <path d="M484.9,169.0 H496.2 V169.0 H505.6" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <path d="M484.9,169.0 H496.2 V247.0 H505.6" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <path d="M611.6,169.0 H623.0 V325.0 H632.4" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <path d="M611.6,247.0 H623.0 V325.0 H632.4" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <path d="M738.4,325.0 H749.8 V403.0 H759.1" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <path d="M865.1,403.0 H876.5 V91.0 H885.9" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <path d="M686.4,347.0 V481.0 H1012.6" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arB4)"/>
  <text x="698.4" y="474.0" font-size="10" fill="var(--muted)">実績（材料・時間・完成数）</text>
  <path d="M686.4,303.0 V134.0 H306.1 V145.0" fill="none" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arWB4)"/>
  <text x="559.6" y="122.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">ずれを見つけて計画へ戻す（生産統制）</text>
  <rect x="127.4" y="69.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="5 3" filter="url(#shB4)"/>
  <text x="179.4" y="88.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">需要を掴む</text>
  <text x="179.4" y="103.0" text-anchor="middle" font-size="9" fill="var(--muted)">受注・内示・予測</text>
  <circle cx="127.4" cy="66.0" r="9.5" fill="var(--accent2)"/>
  <text x="127.4" y="70.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">1</text>
  <rect x="254.1" y="147.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB4)"/>
  <text x="306.1" y="166.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">生産計画</text>
  <text x="306.1" y="181.0" text-anchor="middle" font-size="9" fill="var(--muted)">いつ・いくつ作るか</text>
  <circle cx="254.1" cy="144.0" r="9.5" fill="var(--accent)"/>
  <text x="254.1" y="148.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">2</text>
  <rect x="380.9" y="147.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB4)"/>
  <text x="432.9" y="166.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">所要量計算</text>
  <text x="432.9" y="181.0" text-anchor="middle" font-size="9" fill="var(--muted)">何がいくつ足りないか</text>
  <circle cx="380.9" cy="144.0" r="9.5" fill="var(--accent)"/>
  <text x="380.9" y="148.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">3</text>
  <rect x="507.6" y="225.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="5 3" filter="url(#shB4)"/>
  <text x="559.6" y="244.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">購買・外注の手配</text>
  <text x="559.6" y="259.0" text-anchor="middle" font-size="9" fill="var(--muted)">買う・外に出す</text>
  <circle cx="507.6" cy="222.0" r="9.5" fill="var(--accent2)"/>
  <text x="507.6" y="226.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">4</text>
  <rect x="507.6" y="147.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB4)"/>
  <text x="559.6" y="166.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">製造指示</text>
  <text x="559.6" y="181.0" text-anchor="middle" font-size="9" fill="var(--muted)">社内で作る</text>
  <circle cx="507.6" cy="144.0" r="9.5" fill="var(--accent)"/>
  <text x="507.6" y="148.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">4</text>
  <rect x="634.4" y="303.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB4)"/>
  <text x="686.4" y="322.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">製造と記録</text>
  <text x="686.4" y="337.0" text-anchor="middle" font-size="9" fill="var(--muted)">着手・完了・不良を記録</text>
  <circle cx="634.4" cy="300.0" r="9.5" fill="var(--accent)"/>
  <text x="634.4" y="304.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">5</text>
  <rect x="761.1" y="381.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB4)"/>
  <text x="813.1" y="400.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">検査・入庫</text>
  <text x="813.1" y="415.0" text-anchor="middle" font-size="9" fill="var(--muted)">合否と保管</text>
  <circle cx="761.1" cy="378.0" r="9.5" fill="var(--accent)"/>
  <text x="761.1" y="382.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">6</text>
  <rect x="887.9" y="69.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="5 3" filter="url(#shB4)"/>
  <text x="939.9" y="88.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">出荷</text>
  <text x="939.9" y="103.0" text-anchor="middle" font-size="9" fill="var(--muted)">ここから販売管理</text>
  <circle cx="887.9" cy="66.0" r="9.5" fill="var(--accent2)"/>
  <text x="887.9" y="70.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">7</text>
  <rect x="1014.6" y="459.0" width="104" height="44" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="5 3" filter="url(#shB4)"/>
  <text x="1066.6" y="478.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">原価計算</text>
  <text x="1066.6" y="493.0" text-anchor="middle" font-size="9" fill="var(--muted)">会計の仕訳へ</text>
  <circle cx="1014.6" cy="456.0" r="9.5" fill="var(--accent2)"/>
  <text x="1014.6" y="460.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fff">8</text>
  <rect x="20" y="534" width="1110" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="555" font-size="11" fill="var(--text)">一直線には進まない。<tspan font-weight="700">5 の途中で必ずずれる</tspan>（機械が止まる・材料が遅れる・不良が出る・急ぎの注文が入る）。ずれを見つけて 2・3 をやり直すのが生産管理の日常</text>
</svg>

<!-- /diagram:b-04 -->

この 8 つを 26 工程に開き、「だれが・いつ・何を見て・何を残すか」まで並べたものが [ERP 入門「生産管理の業務フロー」](32-seisan-flow.md) だ。

| # | 工程 | 誰が | 何を決める・何をする | 出てくるもの |
|---|---|---|---|---|
| 1 | 需要を掴む | 営業 | 確定した注文（受注）、まだ確定していない予告（内示）、売れる見込み（需要予測） | 受注・内示・予測 |
| 2 | 生産計画 | 生産管理 | 製品をいつ・いくつ作るか | 生産計画 |
| 3 | 所要量計算 | 生産管理 | 製品を作るのに、どの部品・材料がいつ・いくつ要るか。在庫を引いた不足分はいくつか | 手配の案（作る物・買う物の一覧） |
| 4 | 手配 | 生産管理・購買 | 不足分を **買う**（購買）／**外に作ってもらう**（外注）／**社内で作る**（製造指示） | 注文書、製造指示書 |
| 5 | 製造と記録 | 製造 | 指示どおりに作り、**着手・完了・使った材料・かかった時間・不良の数**を記録する | 作業実績 |
| 6 | 検査・入庫 | 品質・倉庫 | 合否を判定し、合格品を倉庫に入れる | 検査記録、入庫 |
| 7 | 出荷 | 倉庫・営業 | 顧客へ出す。ここから先は販売管理の範囲 | 出荷、売上 |
| 8 | 原価計算 | 経理 | その製品を作るのにいくらかかったかを計算する | 製造原価 → 会計の仕訳 |

2 の生産計画は、JIS では期間の長さで 3 段に分けている。

| 計画 | 決めること |
|---|---|
| 大日程計画 | 月別の生産量。日程の親になる長期の計画 |
| 中日程計画 | 部門別の生産予定 |
| 小日程計画 | 日々の作業予定 |

#### 計画どおりには進まない — 生産統制

上の 1〜8 は一直線に見えるが、実際は **5 の途中で必ずずれる**（機械が止まる、材料が遅れる、不良が出る、急ぎの注文が入る）。
ずれを見つけて直す仕事を**生産統制**と呼び、JIS は次の活動を定義している。

| 活動 | 見るもの | JIS の定義（要約） |
|---|---|---|
| **進捗管理**（進度管理・納期管理） | 時間 | 仕事の進行状況を把握し、日々の進み具合を調整する |
| **余力管理**（工数管理） | 能力 | 工程や作業者ごとに、いまの負荷と能力を把握し、作業を再配分して均衡させる |
| **現品管理**（現物管理） | 物 | 資材・仕掛品・製品が、どこに・いくつあるかを確実に把握する |

> **生産管理の仕事の大半は、計画を立てることより、ずれた計画を直すことだ。**
> システムの要件を考えるときも「計画を作れるか」より「ずれに気づけるか・直せるか」のほうが効く。

### 2.3 生産形態で仕事が変わる

「生産管理」とひとくくりにされるが、**何を作っている会社かで、仕事の中身がまったく違う。**
最初に見るべき軸は「**注文を受けてから、どこから作り始めるか**」だ。

<!-- diagram:b-05 -->

<svg viewBox="0 0 940 372" role="img" aria-label="生産形態の比較。設計、材料の調達、部品の加工、組立、出荷の 5 段階のうち、見込生産は組立までを注文の前に済ませて製品を在庫する。受注生産は材料の調達までを先に済ませる。受注仕様組立は部品の加工までを先に済ませる。個別受注設計は注文を受けてから設計を始める。" style="width:100%;height:auto;min-width:min(100%,770px);max-width:940px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB5" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">生産形態の違いは「注文を受けてから、どこから作り始めるか」</text>
  <text x="264.0" y="66" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">設計</text>
  <text x="364.0" y="66" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">材料の調達</text>
  <text x="464.0" y="66" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">部品の加工</text>
  <text x="564.0" y="66" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">組立</text>
  <text x="664.0" y="66" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">出荷</text>
  <text x="732" y="66" font-size="11" font-weight="700" fill="var(--text)">先に持っておくもの</text>
  <text x="24" y="106" font-size="13" font-weight="700" fill="var(--text)">見込生産</text>
  <text x="24" y="122" font-size="10" fill="var(--muted)">MTS</text>
  <rect x="217" y="90" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="264.0" y="111" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="317" y="90" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="364.0" y="111" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="417" y="90" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="464.0" y="111" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="517" y="90" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="564.0" y="111" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="617" y="90" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="664.0" y="111" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <line x1="614" y1="83" x2="614" y2="130" stroke="var(--warn)" stroke-width="2.4"/>
  <path d="M608,77 L620,77 L614,86 Z" fill="var(--warn)"/>
  <text x="605" y="83" text-anchor="end" font-size="9.5" font-weight="700" fill="var(--warn)">注文</text>
  <text x="732" y="111" font-size="11" fill="var(--text)">製品の在庫</text>
  <text x="24" y="164" font-size="13" font-weight="700" fill="var(--text)">受注生産</text>
  <text x="24" y="180" font-size="10" fill="var(--muted)">MTO</text>
  <rect x="217" y="148" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="264.0" y="169" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="317" y="148" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="364.0" y="169" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="417" y="148" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="464.0" y="169" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <rect x="517" y="148" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="564.0" y="169" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <rect x="617" y="148" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="664.0" y="169" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <line x1="414" y1="141" x2="414" y2="188" stroke="var(--warn)" stroke-width="2.4"/>
  <path d="M408,135 L420,135 L414,144 Z" fill="var(--warn)"/>
  <text x="405" y="141" text-anchor="end" font-size="9.5" font-weight="700" fill="var(--warn)">注文</text>
  <text x="732" y="169" font-size="11" fill="var(--text)">材料の在庫</text>
  <text x="24" y="222" font-size="13" font-weight="700" fill="var(--text)">受注仕様組立</text>
  <text x="24" y="238" font-size="10" fill="var(--muted)">CTO</text>
  <rect x="217" y="206" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="264.0" y="227" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="317" y="206" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="364.0" y="227" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="417" y="206" width="94" height="34" rx="7" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="464.0" y="227" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">見込みで先に</text>
  <rect x="517" y="206" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="564.0" y="227" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <rect x="617" y="206" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="664.0" y="227" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <line x1="514" y1="199" x2="514" y2="246" stroke="var(--warn)" stroke-width="2.4"/>
  <path d="M508,193 L520,193 L514,202 Z" fill="var(--warn)"/>
  <text x="505" y="199" text-anchor="end" font-size="9.5" font-weight="700" fill="var(--warn)">注文</text>
  <text x="732" y="227" font-size="11" fill="var(--text)">部品・ユニットの在庫</text>
  <text x="24" y="280" font-size="13" font-weight="700" fill="var(--text)">個別受注設計</text>
  <text x="24" y="296" font-size="10" fill="var(--muted)">ETO</text>
  <rect x="217" y="264" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="264.0" y="285" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <rect x="317" y="264" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="364.0" y="285" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <rect x="417" y="264" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="464.0" y="285" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <rect x="517" y="264" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="564.0" y="285" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <rect x="617" y="264" width="94" height="34" rx="7" fill="color-mix(in srgb,var(--accent) 22%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="664.0" y="285" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">注文を受けてから</text>
  <line x1="214" y1="257" x2="214" y2="304" stroke="var(--warn)" stroke-width="2.4"/>
  <path d="M208,251 L220,251 L214,260 Z" fill="var(--warn)"/>
  <text x="223" y="257" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">注文</text>
  <text x="732" y="285" font-size="11" fill="var(--text)">持たない</text>
  <rect x="20" y="326" width="900" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="347" font-size="11" fill="var(--text)">注文の位置が右にあるほど、<tspan font-weight="700">顧客が待つ時間は短いが、売れ残る危険が大きい</tspan>。左にあるほどその逆。1 つの会社に複数の形態が混ざることも多い</text>
</svg>

<!-- /diagram:b-05 -->

| 形態 | 注文が来る前に済ませておくこと | 管理の中心 | 主な困りごと |
|---|---|---|---|
| **見込生産**（MTS） | 製品を作って在庫しておく | 需要予測と在庫 | 作りすぎ・欠品 |
| **受注生産**（MTO） | 設計と、材料の調達まで | 納期と進捗 | 割り込みで計画が崩れる |
| **受注仕様組立**（CTO） | 共通の部品・ユニットを作っておく | 仕様の組み合わせと部品在庫 | 仕様違いの部品が足りない |
| **個別受注設計**（ETO） | 何もない。注文ごとに設計から始める | 案件ごとの原価と納期 | 設計変更で手配がやり直しになる |

4 分類の名前と英語の呼び名は Microsoft Dynamics 365 のドキュメントに拠っている（§6）。
**表と図で「注文の前にどこまで済ませるか」を 1 か所に置いたのは、こちらの整理だ。** 実際の境目は会社と製品によって違う。
JIS は大きく**見込生産**（市場の需要を見越して作り、不特定の顧客に出す）と
**受注生産**（顧客が定めた仕様の製品を作る）の 2 つに分けている。

ほかにも軸がある。

| 軸 | 分類 | 説明（JIS） |
|---|---|---|
| 作り方 | 個別生産 | 個々の注文に応じて、その都度 1 回限りの生産を行う |
| | ロット生産 | 品種ごとに生産量をまとめて、複数の製品を交互に生産する |
| | 連続生産 | 同一の製品を一定期間続けて生産する |
| 品種と量 | 多種少量 / 中種中量 / 少種多量 | 多くの種類を少しずつ作るか、少ない種類を大量に作るか |

もう 1 つ、**組立型かプロセス型か**という違いがある。

| | 組立型（ディスクリート） | プロセス型 |
|---|---|---|
| 作り方 | 部品を組み合わせる | 原料を混ぜる・反応させる |
| 数え方 | 個数 | 重さ・容量 |
| 元に戻せるか | 分解できる | 戻せない |
| 特有の事情 | 部品点数が多い | **1 回の製造で複数の製品が同時にできる**（連産品・副産物）。ロットごとに品質が違う |

> **「どの生産形態を相手にするか」を決めずに生産管理システムは設計できない。**
> 必要な機能が形態ごとに違うためだ（[ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) §2.3）。

### 2.4 手配の考え方は 2 通りある

部品や材料を「どの単位でまとめて手配するか」には、大きく 2 つの流儀がある。

| | MRP 方式 | 製番管理方式 |
|---|---|---|
| 考え方 | **品目ごと**に必要数をまとめ、在庫を引いて不足分を手配する | **注文（製造番号）ごと**に、必要な物すべてに同じ番号を付けて手配する |
| 向く形態 | 見込生産・繰り返し生産。部品を複数の製品で共用する | 個別生産、小ロットの生産 |
| 長所 | 在庫を共用できるので無駄が少ない | 「この注文の物がどこまで進んだか」「いくらかかったか」が追いやすい |
| 短所 | ある部品が**どの注文のためのものか**が見えにくい | 注文ごとに手配するので、共通部品でも在庫を融通しにくい |

製番管理方式は JIS に定義があり、個別生産のほか、品種ごとの月間生産量が少ない（ロットサイズの小さい）ロット生産で用いられることが多いとされている。
両方を混ぜる運用を掲げる製品もあり、競合の GEN は「MRP と製番のハイブリッド運用」を公開している（[ERP 入門「世の中の ERP と GrowthNow の差別化」](06-erp-landscape.md) §2.3）。

### 2.5 在庫は 3 種類ある

販売管理で「在庫」と言えば売り物（製品）のことだが、製造業の在庫は 3 段階ある。

| 在庫 | 中身 | 誰が見るか |
|---|---|---|
| **原材料** | 買ってきたまま、まだ手を付けていない物 | 購買・生産管理 |
| **仕掛品**（しかかりひん） | 作り始めたが、まだ完成していない物 | 製造・生産管理 |
| **製品** | 完成して、売れる状態の物 | 営業・倉庫・生産管理 |

（JIS は在庫を「原材料、仕掛品、半製品及び製品」と定義している。**半製品**は、途中段階だがそのまま売ることもできる物を指すのが一般的な用法だ。この説明は JIS の定義ではない。）

> **仕掛品は数えにくい在庫だ。** 倉庫ではなく工場の中にあり、工程が進むたびに姿も価値も変わる。
> 「在庫が合わない」という問題の多くはここで起きる。

### 2.6 外に作ってもらう（外注）には法律がかかる

製造の一部を他社に委託することを外注と呼ぶ。発注側と受注側の規模に差がある場合、
**中小受託取引適正化法（取適法）**の対象になる。旧称は下請代金支払遅延等防止法（下請法）で、
改正法が **2026 年 1 月 1 日に施行**されている。

| 発注側の義務 | 条文 | 内容 |
|---|---|---|
| 発注内容の明示 | 第 4 条 | 委託したら**直ちに**、給付の内容・代金の額・支払期日・支払方法などを、書面または電磁的方法で示す |
| 支払期日 | 第 3 条 | 物を受け取った日から**60 日以内**で、できる限り短い期間に定める。検査をするかどうかは問わない |
| 支払遅延の禁止 | 第 5 条 | 支払期日を過ぎて払わないことを禁じる。**手形の交付も、これに含まれる** |
| 記録の作成と保存 | 第 7 条 | 給付・受領・支払などを記録した書類または電磁的記録を作成し、保存する |

対象になるかは、資本金または従業員数で決まる（第 2 条。たとえば従業員 300 人を超える法人が、300 人以下の事業者に製造を委託する場合）。

> 外注の発注データに「いつ示したか」「いつ受け取ったか」「いつ払うか」を持たないシステムは、この法律への対応を人手に頼ることになる。
> インボイスや電帳法（[ERP 入門「インボイス制度と電子帳簿保存法」](04-invoice-denchoho.md)）と同じく、**法令がデータ項目を決める**例だ。

### 2.7 現場でよく聞く困りごと

一般に、生産管理の現場では次のような声が出る。

| 困りごと | 背景 |
|---|---|
| 「進捗が分からない」 | 進捗が紙や口頭でしか伝わっていない |
| 「納期を即答できない」 | 負荷と材料の状況を 1 か所で見られない |
| 「材料 1 つで止まった」 | 所要量の計算と在庫の数字が合っていない |
| 「帳簿と現物が合わない」 | 実績の入力が遅れる・漏れる。仕掛品が数えられていない |
| 「原価が月末まで不明」 | 原価が締め処理のあとでしか出ない |
| 「表計算が無いと回らない」 | 計画や進捗が担当者個人の表計算ファイルにある |

> **これは一般論で、GrowthNow の顧客に聞いた結果ではない**（[確認事項一覧](../verification-items.md) の LB-30-2）。

---

## 3. エンジニアの視点

### 3.1 業務を 4 種類のデータで言い直す

§2 の業務は、データとしては次の 4 種類に分けられる。**性質が違うので、同じ扱いをしてはいけない。**

| 種類 | 中身 | 例 | 更新のされ方 |
|---|---|---|---|
| **定義**（マスタ） | 何を、どう作るか | 品目、部品表、工程の順序、設備 | たまに変わる。**いつから有効かを持つ**（[ERP 入門「マスタと履歴」](03-master-rireki.md)） |
| **計画** | これから作る・買う予定 | 生産計画、手配の案 | **計算で作られ、何度も作り直される** |
| **実績** | 実際に起きたこと | 着手・完了、使った材料、作業時間、不良 | **追記のみ**。あとから書き換えない |
| **残高** | その結果としての今の状態 | 在庫数、仕掛りの金額 | 実績から導かれる。直接は書き換えない |

> **販売管理との一番の違いは「計画」だ。** 販売管理の伝票は人が入力した事実だが、
> 生産管理の計画は**システムが計算して作り、条件が変わるたびに作り直す**。
> 「昨日の計画」と「今日の計画」が違うのは不具合ではなく仕様だ。

### 3.2 主な登場データ

| データ | 業務での呼び名 | 何を表すか |
|---|---|---|
| 品目 | 製品・部品・材料 | 作る物、買う物、使う物のすべて |
| 部品表 | BOM、部品構成表 | 親の品目 1 つを作るのに、子の品目がいくつ要るか |
| 工順 | 工程表、ルーティング | どの工程を、どの順に、どの設備で、何分かけて行うか |
| 需要 | 受注・内示・予測 | 外から来る「いつ・いくつ要る」 |
| 計画オーダ | 手配の案 | 計算で出た「いつ・いくつ作る／買う」。まだ確定していない |
| 製造指図 | 製造指示、製造オーダ | 確定した「これを、いつまでに、いくつ作れ」 |
| 購買発注 | 注文 | 確定した「これを、いつまでに、いくつ納めてほしい」 |
| 実績 | 日報、作業報告 | 指図に対して実際に起きたこと |
| 在庫移動 | 入出庫 | 物が、どこから・どこへ・いくつ動いたか |

これらが機能としてどう組み合わさるかは [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) で扱う。

### 3.3 業務の「ずれ」はデータの「差」として現れる

§2.2 で、生産管理の仕事の大半はずれを直すことだと書いた。システムから見ると、ずれは 2 つのデータの差だ。

| ずれ | 比べるもの |
|---|---|
| 納期遅れ | 指図の完成予定日 ⇔ 実績の完了日 |
| 作りすぎ・不足 | 指図の数量 ⇔ 実績の完成数 |
| 材料の使いすぎ | 部品表の数量 × 完成数 ⇔ 実績の消費数 |
| 時間のかかりすぎ | 工順の標準時間 × 完成数 ⇔ 実績の作業時間 |
| 在庫の不一致 | 帳簿の在庫数 ⇔ 棚卸しで数えた数 |

**左右の両方がデータとして残っていなければ、差は出せない。** 計画を上書きして消してしまう設計では、
「当初の予定に対してどうだったか」に答えられなくなる。

### 3.4 よくある失敗

| 失敗 | 結果 |
|---|---|
| 単位を 1 つしか持たない | 買うときは「箱」、使うときは「個」、在庫は「kg」。換算を持たないと数が合わない |
| 部品表を上書きで直す | 過去の指図が「当時どの部品で作ったか」を再現できない |
| 在庫数を直接書き換えられる | なぜその数になったかを追えない。棚卸しの差の原因が分からない |
| 実績を後でまとめて入力 | 在庫と進捗が常に古い。計算した手配が現実とずれる |
| 計画と実績を上書きで持つ | §3.3 の差が出せない |

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 生産管理だけ「これから作る」に近い

GrowthNow の生産管理は **PoC レベル**だ（D-08: 各モジュールはどこまでできているか）。HCM がほぼ完成、販売管理がベータ版であるのに対し、
生産管理は実質これから作ることになる（[アーキテクチャ全体像](../architecture/00-overview.md)）。

| | 要件定義のやり方 |
|---|---|
| HCM・販売管理 | いま動いている物（As-Is）を読み、足りないところを足す |
| **生産管理** | **As-Is が薄い。あるべき姿（To-Be）を自分たちで書く比重が高い** |

**本トピックと [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) は、その To-Be を書くための語彙を揃える資料だ。**

### 4.2 最初に決めるべきは「どの生産形態を相手にするか」

§2.3 のとおり、形態で必要な機能が変わる。決まらないと機能一覧（C-1）が書けず、MRP を作るのか製番管理を作るのかも決まらない。

この問いは **N35**（対象にする生産形態はどれか）、根拠になる「既存 830 社のうち製造業は何社で、どの形態か」は **N36**（Q-15: 現状クラウドサービスは何のサービスか、と同じ根）として、[未決事項台帳](../open-questions.md) §4（起票前の候補）に置いている。

### 4.3 在庫は生産管理の中に置けない

製品の括り方（D-09）で、MDM（ERP と HCM が共有する層）には、マスタだけでなく在庫情報のようなトランザクションも含めると決まっている。
在庫は販売・生産・店舗の 3 つが見るためだ。ただし**どこまで上げるかは未決**（Q-40: MDM にどこまで上げるか）で、物理的な置き場所も仮置きだ。
§2.5 の 3 種類の在庫を当てはめると、次の問いが出る。

| 在庫 | 見るモジュール | MDM に上げるか |
|---|---|---|
| 製品 | 販売・生産・店舗 | 上げる（製品の括り方（D-09）の例がこれ） |
| 原材料 | 生産（と購買） | **決まっていない** |
| 仕掛品 | 生産だけ | **決まっていない** |

Q-40（MDM にどこまで上げるか）の具体例だ。原材料と仕掛品を生産管理の中に残すと、
「全データを保有」の分析（在庫の総額、滞留）で 2 か所を見ることになる。

### 4.4 購買が対象外だと、生産管理は半分しか動かない

§2.2 の 3〜4 のとおり、所要量計算の出力の片方は「買う物の一覧」だ。
**購買・在庫が対象かどうかは Q-31 で未決**だ。

| 購買が… | 生産管理から見ると |
|---|---|
| 対象に入る | 手配の案をそのまま注文にできる |
| 対象外 | 手配の案を**外の仕組みへ渡す連携**が要る。納入予定を**受け取る連携**も要る |

### 4.5 原価は会計の仕訳になる

§2.2 の 8 で出た製造原価は、会計の仕訳になる（[ERP 入門「会計の基本」](02-kaikei.md)、[ERP 入門「ERP とは何か」](01-erp-toha.md) の図「仕訳の出どころ」）。
会計をどの群に置くかは Q-39（会計・勤怠・経費・明細をどの群に置くか）で未決だ。今はブループリント原本の 4 群で、会計を独立の群に仮置きしている。**渡す相手が決まらないので、原価の仕訳の形も決められない。**

### 4.6 「データドリブン」は実績を取ることから始まる

§3.3 のとおり、分析できるのは**記録された実績だけ**だ。そして実績の記録は現場の手間だ。

| 粒度 | 取るもの | 分かること | 現場の負担 |
|---|---|---|---|
| 1 | 指図ごとの完成数だけ | 何がいくつできたか | 小 |
| 2 | 1 ＋ 工程ごとの着手・完了 | どの工程で止まっているか、工程ごとの所要時間 | 中 |
| 3 | 2 ＋ 作業者・設備ごとの時間、材料の実消費、不良の理由 | 原価の内訳、稼働率、不良の原因 | 大 |

**「BI ツール不要」（Q-06）で何を見せるかを決めると、現場に何を入力させるかが決まる。** 逆順では決まらない。

### 4.7 外注の法令対応は後から足しにくい

§2.6 の取適法は、発注データに日付と条件の項目を要求する。Q-04（電帳法・インボイスの対応水準）と同じ種類の論点だが、
**Q-04 の範囲に取適法は入っていない**。外注を機能として持つなら、同じ場で扱う必要がある。

---

## 5. 用語（業務用語 ↔ 技術用語）

このトピックで出てきた主な言葉だ。生産管理の言葉をまとめて調べるときは [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) を使う。

| 業務用語 | 読み・英語 | 技術的には | 注意 |
|---|---|---|---|
| QCD | 品質・原価・納期 | 評価指標の 3 分類 | 生産管理の目的そのもの |
| 内示 | ないじ | 確定前の需要。予測と受注の中間 | 確定で数量が変わる。**受注と同じ扱いにしない** |
| 手配 | てはい | 計画オーダを確定して、指図・発注にすること | 「買う」「作る」「外に出す」の総称 |
| 製造指図 | せいぞうさしず | 製造オーダのレコード | 会社により「製造指示」「作業指示」 |
| 製番 | せいばん | 製造番号。注文に紐づく手配一式のキー | 製番管理方式の中心 |
| 仕掛品 | しかかりひん・WIP | 着手済み・未完成の在庫 | 数えにくい。原価計算の要 |
| リードタイム | LT | 着手から完了までの所要期間 | 買う物は「発注から納入まで」 |
| 段取り | だんどり | 製造前の準備時間（型の交換など） | 作る数に関係なくかかる |
| 歩留り | ぶどまり | 産出量 ÷ 投入した主原材料の量 | 100% にならない前提で計算する |
| 外注 | がいちゅう | 製造の委託。発注の一種 | 取適法の対象になりうる |
| 見込生産 / 受注生産 | MTS / MTO | 需要の起点（予測か受注か） | 1 社の中に両方あることが多い |
| 生産統制 | — | 計画と実績の差の検知と是正 | 本トピックでは進捗・余力・現品の 3 つを取り上げた |

> **「在庫」と「現品」は同じではない。** 在庫は帳簿上の数、現品は実際にそこにある物だ。
> 両者が一致していることを確かめる作業が棚卸しだ。

---

## 6. 出典

| 出典 | 使った内容 | 取得方法 |
|---|---|---|
| [JIS Z 8141:2001](https://kikakurui.com/z8/Z8141-2001-01.html) | 生産管理・生産計画・見込生産・受注生産・個別／ロット／連続生産・製番管理方式・進捗管理・余力管理・現品管理・在庫・歩留りの定義 | 生産管理用語。kikakurui.com の転載を curl で取得（46,227 字）。**旧版**。現行の 2022 年版は未確認 |
| [MS Learn 製造の概要](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview) | 生産形態の 4 分類（Make to stock / Make to order / Configure to order / Engineer to order） | Production process overview。curl で原文取得（13,718 字、英語版） |
| [MS Learn 部品表](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/bill-of-material-bom) | プロセス型の連産品・副産物 | Bills of materials and formulas。curl で原文取得（11,163 字、英語版） |
| [e-Gov 取適法](https://laws.e-gov.go.jp/law/331AC0000000120) | 取適法の題名・施行日・第 2〜5 条・第 7 条 | 昭和三十一年法律第百二十号。法令 API で条文を取得（11,715 字）。施行日 2026-01-01 は API の改正情報による |
| [GEN 生産管理](https://www.gen-square.com/seisan/) | GEN の「MRP と製番のハイブリッド」 | curl で原文取得（5,665 字） |
| [未決事項台帳](../open-questions.md) | D-08 / D-09 / Q-04 / Q-06 / Q-15 / Q-31 / Q-39 / Q-40 | — |
| 一次情報なし | §2.1 の部門間の板挟み、§2.2 の 8 工程の並べ方と「必ずずれる」「仕事の大半はずれを直すこと」、§2.3 の表の「注文が来る前に済ませておくこと」「管理の中心」「困りごと」と図の注文の位置、組立型／プロセス型の表（連産品・副産物を除く）、§2.4 の長所・短所、§2.5 の表、§2.7、§3 全体、§5 | モデルの知識と、こちらの整理に基づく記述 |

Microsoft Learn の日本語版は機械翻訳で用語が崩れていたため（かんばんが別の語になる等）、英語版を根拠にした。
