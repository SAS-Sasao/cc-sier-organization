# 31 — 生産管理システムに必要な機能

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | ERP 入門（第 3 部 生産管理） |
| 文書 ID | **LB-31** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | C-1 |
| 対象 | 初学者（業務・エンジニア両方）。[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) を読んだ人 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ERP 入門「学習ロードマップ」](00-curriculum.md) / [ERP 入門「生産管理の業務」](30-seisan-gyomu.md) / [ERP 入門「生産管理の業務フロー」](32-seisan-flow.md) / [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) / [ERP 入門「マスタと履歴」](03-master-rireki.md) / [ERP 入門「世の中の ERP と GrowthNow の差別化」](06-erp-landscape.md) / [未決事項台帳](../open-questions.md) |

> **この資料は一般論だ。** 機能の構成は、公開されている他社製品のドキュメントと JIS の用語定義から組み立てた。
> GrowthNow の既存の生産管理アプリ（PoC レベル）がどの機能を持っているかは見ていない（[確認事項一覧](../verification-items.md) の LB-31-1）。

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
  <a href="../basics/30-seisan-gyomu.html"><title>生産管理の業務を開く</title>
  <rect x="671.478" y="586" width="120.94" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="680.478" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務</text>
  </a>
  <rect x="800.418" y="586" width="221.88" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="809.418" y="605" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生産管理システムに必要な機能</text>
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

**渡す物**: 要件定義書へ「C-1 機能一覧」。

<!-- /diagram:o-01 -->

---

## 1. ひとことで

**生産管理システムの機能は、「定義する → 計画する → 指示して記録する → 評価する」の 4 段に並ぶ。**

中核は次の 5 つだ。ほかの機能はこの 5 つの入力を作るか、出力を使うかのどちらかだ。

| 中核 | ひとことで |
|---|---|
| 部品表（BOM） | 何を作るのに、何がいくつ要るか |
| 所要量計算（MRP） | いつ・何を・いくつ手配すべきか |
| 製造指図 | 確定した「これを作れ」 |
| 実績 | 実際に何が起きたか |
| 原価 | いくらかかったか |

**全部が最初から要るわけではない。** 生産形態（[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §2.3）で必須の機能が変わる。

---

## 2. 業務の視点 — 機能は「誰の、どの困りごとを解くか」で読む

### 2.1 機能の全体図

<!-- diagram:b-06 -->

<svg viewBox="0 0 1060 508" role="img" aria-label="生産管理システムの機能の全体図。定義する段に品目、部品表、工順、設備とカレンダー。計画する段に需要と生産計画、所要量計算、負荷と日程計画。指示して記録する段に製造指図、購買と外注の手配、実績の収集、在庫と現品、品質検査。評価する段に原価と進捗・予実の表示。中核は部品表、所要量計算、製造指図、実績の収集、原価の 5 つ。販売管理、仕入先と外注先、現場の端末、共有する層、会計とつながる。" style="width:100%;height:auto;min-width:min(100%,869px);max-width:1060px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB6" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB6" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">生産管理システムの機能（4 段・14 機能）</text>
  <rect x="664" y="13" width="16" height="16" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="686" y="26" font-size="10.5" fill="var(--muted)">太枠 ＝ 中核の 5 機能</text>
  <text x="840" y="26" font-size="11" font-weight="700" fill="var(--text)">つながる相手</text>
  <rect x="20" y="48" width="794" height="84" rx="12" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="34" y="84" font-size="13" font-weight="700" fill="var(--text)">定義する</text>
  <text x="34" y="102" font-size="9.5" fill="var(--muted)">何を、どう作るか</text>
  <rect x="184.0" y="65.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="195.0" y="83.0" font-size="10" font-weight="700" fill="var(--muted)">1</text>
  <text x="244.0" y="101.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">品目</text>
  <rect x="338.0" y="65.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shB6)"/>
  <text x="349.0" y="83.0" font-size="10" font-weight="700" fill="var(--accent)">2</text>
  <text x="398.0" y="101.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">部品表（BOM）</text>
  <rect x="492.0" y="65.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="503.0" y="83.0" font-size="10" font-weight="700" fill="var(--muted)">3</text>
  <text x="552.0" y="101.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">工順</text>
  <rect x="646.0" y="65.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="657.0" y="83.0" font-size="10" font-weight="700" fill="var(--muted)">4</text>
  <text x="706.0" y="101.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">設備・カレンダー</text>
  <line x1="814" y1="90.0" x2="838" y2="90.0" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="840" y="70.0" width="200" height="40" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="852" y="87.0" font-size="11.5" font-weight="700" fill="var(--text)">共有する層</text>
  <text x="852" y="102.0" font-size="9.5" fill="var(--muted)">品目の番号・名称</text>
  <rect x="20" y="154" width="794" height="84" rx="12" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="34" y="190" font-size="13" font-weight="700" fill="var(--text)">計画する</text>
  <text x="34" y="208" font-size="9.5" fill="var(--muted)">いつ・何を・いくつ</text>
  <rect x="222.5" y="171.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="233.5" y="189.0" font-size="10" font-weight="700" fill="var(--muted)">5</text>
  <text x="282.5" y="207.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">需要と生産計画</text>
  <rect x="415.0" y="171.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shB6)"/>
  <text x="426.0" y="189.0" font-size="10" font-weight="700" fill="var(--accent)">6</text>
  <text x="475.0" y="207.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">所要量計算（MRP）</text>
  <rect x="607.5" y="171.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="618.5" y="189.0" font-size="10" font-weight="700" fill="var(--muted)">7</text>
  <text x="667.5" y="207.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">負荷・日程計画</text>
  <line x1="814" y1="196.0" x2="838" y2="196.0" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="840" y="176.0" width="200" height="40" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="852" y="193.0" font-size="11.5" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="852" y="208.0" font-size="9.5" fill="var(--muted)">受注・内示</text>
  <rect x="20" y="260" width="794" height="84" rx="12" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="34" y="296" font-size="13" font-weight="700" fill="var(--text)">指示して記録する</text>
  <text x="34" y="314" font-size="9.5" fill="var(--muted)">確定と、起きた事実</text>
  <rect x="158.3" y="277.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shB6)"/>
  <text x="169.3" y="295.0" font-size="10" font-weight="700" fill="var(--accent)">8</text>
  <text x="218.3" y="313.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">製造指図</text>
  <rect x="286.7" y="277.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="297.7" y="295.0" font-size="10" font-weight="700" fill="var(--muted)">9</text>
  <text x="346.7" y="313.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">購買・外注の手配</text>
  <rect x="415.0" y="277.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shB6)"/>
  <text x="426.0" y="295.0" font-size="10" font-weight="700" fill="var(--accent)">10</text>
  <text x="475.0" y="313.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">実績の収集</text>
  <rect x="543.3" y="277.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="554.3" y="295.0" font-size="10" font-weight="700" fill="var(--muted)">11</text>
  <text x="603.3" y="313.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">在庫・現品</text>
  <rect x="671.7" y="277.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="682.7" y="295.0" font-size="10" font-weight="700" fill="var(--muted)">12</text>
  <text x="731.7" y="313.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">品質検査</text>
  <line x1="814" y1="274.0" x2="838" y2="274.0" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="840" y="262.0" width="200" height="24" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="852" y="278.0" font-size="10.5" fill="var(--text)"><tspan font-weight="700">仕入先・外注先</tspan><tspan fill="var(--muted)" font-size="9.5">　注文・納入</tspan></text>
  <line x1="814" y1="302.0" x2="838" y2="302.0" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="840" y="290.0" width="200" height="24" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="852" y="306.0" font-size="10.5" fill="var(--text)"><tspan font-weight="700">現場の端末・MES</tspan><tspan fill="var(--muted)" font-size="9.5">　作業の実績</tspan></text>
  <line x1="814" y1="330.0" x2="838" y2="330.0" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="840" y="318.0" width="200" height="24" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="852" y="334.0" font-size="10.5" fill="var(--text)"><tspan font-weight="700">共有する層</tspan><tspan fill="var(--muted)" font-size="9.5">　在庫</tspan></text>
  <rect x="20" y="366" width="794" height="84" rx="12" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="34" y="402" font-size="13" font-weight="700" fill="var(--text)">評価する</text>
  <text x="34" y="420" font-size="9.5" fill="var(--muted)">いくら・予定との差</text>
  <rect x="286.7" y="383.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shB6)"/>
  <text x="297.7" y="401.0" font-size="10" font-weight="700" fill="var(--accent)">13</text>
  <text x="346.7" y="419.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">原価</text>
  <rect x="543.3" y="383.0" width="120" height="50" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" filter="url(#shB6)"/>
  <text x="554.3" y="401.0" font-size="10" font-weight="700" fill="var(--muted)">14</text>
  <text x="603.3" y="419.0" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">進捗・予実の表示</text>
  <line x1="814" y1="408.0" x2="838" y2="408.0" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="840" y="388.0" width="200" height="40" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="852" y="405.0" font-size="11.5" font-weight="700" fill="var(--text)">会計</text>
  <text x="852" y="420.0" font-size="9.5" fill="var(--muted)">原価の仕訳</text>
  <line x1="84" y1="134" x2="84" y2="151" stroke="var(--muted)" stroke-width="2" marker-end="url(#arB6)"/>
  <line x1="84" y1="240" x2="84" y2="257" stroke="var(--muted)" stroke-width="2" marker-end="url(#arB6)"/>
  <line x1="84" y1="346" x2="84" y2="363" stroke="var(--muted)" stroke-width="2" marker-end="url(#arB6)"/>
  <path d="M806,274 V224" fill="none" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arWB6)"/>
  <rect x="20" y="476" width="1020" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="497" font-size="11" fill="var(--text)">橙の破線 ＝ <tspan font-weight="700">記録した実績と在庫が、次の計画の入力になる</tspan>。記録が合っていなければ、計画の計算は間違った答えを出す</text>
</svg>

<!-- /diagram:b-06 -->

図の右側の「共有する層」は GrowthNow の構成（D-09: 製品の括り方）を先取りして描いたものだ。**在庫をそこに置くのは仮置き**で、どこまで上げるかは未決だ（Q-40: MDM にどこまで上げるか。§4.4）。

### 2.2 機能の一覧

| 段 | # | 機能 | 何をするか | 主に使う人 | 無いと何が起きるか |
|---|---|---|---|---|---|
| **定義する** | 1 | 品目 | 製品・部品・材料を登録する。単位、作るか買うか、リードタイムを持つ | 生産管理・設計 | 同じ物が別の名前で二重に登録される |
| | 2 | 部品表（BOM） | 親 1 つに子がいくつ要るかを登録する | 設計・生産技術 | 必要な部品を人が毎回拾い出す |
| | 3 | 工順 | 工程の順序、設備、段取り時間と加工時間を登録する | 生産技術 | 日程も労務費も計算できない |
| | 4 | 設備・カレンダー | 設備の能力、稼働日を登録する | 生産管理 | 休日に完成する計画ができる |
| **計画する** | 5 | 需要と生産計画 | 受注・内示・予測をまとめ、製品をいつ・いくつ作るか決める | 生産管理・営業 | 何を根拠に作っているかが人によって違う |
| | 6 | 所要量計算（MRP） | 生産計画を部品表で展開し、在庫を引いて、手配の案を作る | 生産管理 | 欠品と過剰在庫が同時に起きる |
| | 7 | 負荷・日程計画 | 設備や人の能力に対して仕事量が収まるかを見て、順番と日時を決める | 生産管理・製造 | 計画はあるが、能力的に実行できない |
| **指示して記録する** | 8 | 製造指図 | 「これを、いつまでに、いくつ作れ」を発行し、状態を追う | 生産管理・製造 | 口頭と紙で指示が伝わる。進捗が見えない |
| | 9 | 購買・外注の手配 | 買う物・外に出す物を注文し、納入を管理する | 購買 | 手配漏れ。納入遅れに気づかない |
| | 10 | 実績の収集 | 着手・完了、使った材料、作業時間、不良を記録する | 製造 | 在庫も進捗も原価も、すべて推定になる |
| | 11 | 在庫・現品 | 入出庫を記録し、どこに・いくつあるかを持つ。ロットの追跡 | 倉庫・生産管理 | 帳簿と現物が合わない。不良の影響範囲を追えない |
| | 12 | 品質検査 | 受入・工程内・出荷前の検査の合否を記録する | 品質 | 不合格品が次工程や顧客へ流れる |
| **評価する** | 13 | 原価 | 材料費・労務費・間接費を製品ごとに集計する。予定との差を出す | 経理・生産管理 | 儲かっている製品と損をしている製品が分からない |
| | 14 | 進捗・予実の表示 | 計画と実績の差を、指図・工程・設備・期間の単位で見せる | 全員 | 問題に気づくのが納期の当日になる |

機能の区切り方は、Microsoft Dynamics 365 の構成（部品表・工順・製造オーダー・原価管理・マスター プラン）と
Business Central の製造機能の説明（計画・日程・実行・分析、外注、品質、原価）を参考にしている（§6）。**14 という数に根拠はなく、区切り方しだいで増減する。**

### 2.3 生産形態で要る機能が変わる

◎ 無いと業務が回らない ／ ○ あると効く ／ △ 場合による ／ — 該当しない

| 機能 | 見込・繰り返し | 受注生産 | 受注仕様組立 | 個別受注設計 | プロセス型 |
|---|---|---|---|---|---|
| 品目・部品表の**事前登録** | ◎ | ◎ | ◎ | **△**（注文ごとに部品表ができる） | ◎（配合表） |
| 需要予測 | ◎ | ○ | ○ | △ | ◎ |
| 所要量計算（MRP） | ◎ | ◎ | ◎ | ○ | ◎ |
| 製番（注文ごとの紐付け） | △ | ○ | ○ | **◎** | △ |
| 仕様の選択 | △ | △ | **◎** | △ | △ |
| 負荷・日程計画 | ○ | ◎ | ○ | ◎ | ○ |
| 案件ごとの原価 | △ | ○ | ○ | **◎** | △ |
| ロット追跡・有効期限 | ○ | ○ | ○ | △ | **◎** |
| 連産品・副産物 | — | — | — | — | **◎** |

列は [ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §2.3 の 4 分類に、プロセス型を足したものだ。

> **この表はこちらの整理だ。** 製品ベンダーの資料で確かめられたのは 2 点だけだ。
> 個別受注向けの TECHS-S NOA が「部品マスタなどの事前登録なしで運用できる」「仕掛中の原価と完成時予測原価が把握できる」ことを掲げていること、
> GEN が「MRP と製番のハイブリッド運用」を掲げていることだ（§6）。

### 2.4 どこから作るか

機能には依存の順がある。後ろの機能は、前の機能のデータが正しいことを前提にする。

| 順 | 機能 | 前提になるもの | これで初めて言えること |
|---|---|---|---|
| 1 | 品目、在庫・現品 | — | 「何が、どこに、いくつある」 |
| 2 | 製造指図、実績の収集 | 1 | 「何を、いくつ作っていて、どこまで進んだ」 |
| 3 | 部品表、所要量計算 | 1・2（在庫と仕掛りが正しいこと） | 「何を、いつ、いくつ手配すべきか」 |
| 4 | 工順、原価 | 2・3（実績の時間と材料が取れていること） | 「いくらかかった。予定と比べてどうか」 |
| 5 | 負荷・日程計画 | 3・4（工順と設備能力が正しいこと） | 「能力的に実行できる計画か」 |

14 機能のうち主な 9 つだけを並べた。残りは、設備・カレンダーが 5 の前提、需要と生産計画が 3 の入力、購買・外注の手配が 3 の出力の受け皿、品質検査が 2 の実績の一部、進捗・予実の表示が 2 以降のどこにでも載る、という位置づけだ。

> **在庫の数字が合っていない状態で所要量計算を入れても、間違った手配が速く出るだけだ。**
> 計算の機能は、記録の機能が回ってから載せるものだ。

---

## 3. エンジニアの視点 — 主な機能の中身

### 3.1 部品表（BOM）

親の品目 1 つを作るのに必要な子の品目と数量（**員数**）の一覧だ。子がさらに子を持つので、全体は木の形になる。

| 論点 | 中身 |
|---|---|
| 階層の持ち方 | **1 つの部品表は 1 階層だけ**を持ち、子の品目が自分の部品表を持つことで多段になる（Dynamics 365 の方式） |
| 版と有効期間 | 部品表は設計変更で変わる。**版**を持ち、期間・数量・拠点などで「どの版を使うか」を決める |
| 承認 | 承認された版だけが、計画と製造に使える |
| 種類 | 設計用（E-BOM）、製造用、計画用、原価計算用。**単純な導入では計画用・製造用・原価計算用を 1 つで兼ねられる**。設計変更が頻繁だと分かれる |
| 見せ方 | 親子の連鎖を木で見せる**ストラクチャ型**と、表で見せる**サマリー型**（JIS） |

**製造指図を作るとき、部品表をその指図にコピーする。** 指図ができたあとに部品表が改版されても、
その指図は当時の構成のまま残る。[ERP 入門「マスタと履歴」](03-master-rireki.md) のスナップショットと同じ考え方だ。

| よくある失敗 | 結果 |
|---|---|
| 版を持たず上書きする | 過去の指図・原価が再現できない |
| 親子が循環する | A の子に A があると展開が終わらない。登録時に検査が要る |
| 歩留りを持たない | 不良の分だけ必ず足りなくなる |

### 3.2 工順

製品を作る工程の順序だ。Dynamics 365 では、工程ごとに次を定義する。

| 項目 | 意味 | 使われる先 |
|---|---|---|
| 工程の順序 | 次にどの工程へ進むか。直列が基本で、並行して進む形も定義できる | 日程計画 |
| 必要な資源 | どの設備・作業者が要るか | 負荷計画 |
| 段取り時間・加工時間 | 準備にかかる時間と、1 個あたりにかかる時間 | 日程計画・原価 |
| 原価の計算方法 | 時間にどの単価を掛けるか | 原価 |

**部品表が「物」の定義なら、工順は「時間と能力」の定義だ。** 両方が揃って初めて、製品の見積原価が計算できる。

### 3.3 所要量計算（MRP）

JIS の定義では、**生産計画・部品構成表・在庫の 3 つの情報**に基づいて、資材の必要量と時期を求める仕組みだ。

品目は 2 種類に分けて扱う。

| | 意味 | 数量の決まり方 |
|---|---|---|
| 独立需要品目 | 外から需要が来る品目（製品など） | 受注や予測で決まる |
| 従属需要品目 | 上位の品目の需要から決まる品目（部品・材料） | **計算で決まる** |

計算の手順は 4 つだ。

| 手順 | すること |
|---|---|
| 1. 総所要量 | 親の計画数量 × 員数 |
| 2. 正味所要量 | 総所要量 − 有効在庫。JIS の式では、有効在庫 ＝ 手持在庫 − 引当量 ＋ 発注残 |
| 3. ロットまとめ | 最小発注数や発注単位に丸める |
| 4. 先行 | 必要な日からリードタイムの分だけさかのぼって、着手日・発注日を決める |

#### 計算例

製品 A を第 5 週に 100 個出荷する。A は部品 B を 2 個と部品 C を 1 個使う。
話を簡単にするため、**引当量（ほかの使い道が決まっている数）は 0** とし、C の発注残 30 個は第 4 週までに納入される前提にする。

<!-- diagram:b-07 -->

<svg viewBox="0 0 940 318" role="img" aria-label="所要量計算の例。製品 A を第 5 週に 100 個出荷するには、組立に 1 週かかるので第 4 週に着手する。部品 B と部品 C は第 4 週に揃っている必要があり、納入に 2 週かかる B は第 2 週に 150 個、1 週かかる C は第 3 週に 100 個を発注する。" style="width:100%;height:auto;min-width:min(100%,770px);max-width:940px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB7" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB7" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">所要量計算は、出荷日からさかのぼって着手日・発注日を決める</text>
  <rect x="312" y="44" width="112" height="218" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="368.0" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">第 1 週</text>
  <rect x="424" y="44" width="112" height="218" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="480.0" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">第 2 週</text>
  <rect x="536" y="44" width="112" height="218" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="592.0" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">第 3 週</text>
  <rect x="648" y="44" width="112" height="218" fill="var(--bg2)" stroke="var(--border)"/>
  <text x="704.0" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">第 4 週</text>
  <rect x="760" y="44" width="112" height="218" fill="var(--bg3)" stroke="var(--border)"/>
  <text x="816.0" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">第 5 週</text>
  <path d="M44,116 V223 H64 M44,161 H64" fill="none" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="28" y="82" width="250" height="34" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2"/>
  <text x="40" y="103" font-size="12" font-weight="700" fill="var(--text)">製品 A</text>
  <text x="268" y="103" text-anchor="end" font-size="9.5" fill="var(--muted)">100 個を出荷</text>
  <rect x="64" y="144" width="214" height="34" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="76" y="165" font-size="12" font-weight="700" fill="var(--text)">部品 B　× 2</text>
  <text x="268" y="165" text-anchor="end" font-size="9.5" fill="var(--muted)">手持 50</text>
  <rect x="64" y="206" width="214" height="34" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="76" y="227" font-size="12" font-weight="700" fill="var(--text)">部品 C　× 1</text>
  <text x="268" y="227" text-anchor="end" font-size="9.5" fill="var(--muted)">手持 20・発注残 30</text>
  <rect x="650" y="86" width="108" height="26" rx="6" fill="color-mix(in srgb,var(--accent) 24%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/><text x="704.0" y="104" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">組立に 1 週</text>
  <rect x="426" y="148" width="220" height="26" rx="6" fill="color-mix(in srgb,var(--ok) 24%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/><text x="536.0" y="166" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">納入まで 2 週</text>
  <rect x="538" y="210" width="108" height="26" rx="6" fill="color-mix(in srgb,var(--ok) 24%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/><text x="592.0" y="228" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">納入まで 1 週</text>
  <line x1="760" y1="70" x2="760" y2="262" stroke="var(--ng)" stroke-width="2"/>
  <text x="766" y="104" font-size="10.5" font-weight="700" fill="var(--ng)">出荷日</text>
  <line x1="648" y1="70" x2="648" y2="262" stroke="var(--warn)" stroke-width="2" stroke-dasharray="6 4"/>
  <text x="642" y="255" text-anchor="end" font-size="10.5" font-weight="700" fill="var(--warn)">A の着手日 ＝ B と C が揃っているべき日</text>
  <circle cx="424" cy="161" r="5" fill="var(--ok)"/>
  <text x="415" y="165" text-anchor="end" font-size="10" font-weight="700" fill="var(--ok)">150 個発注</text>
  <circle cx="536" cy="223" r="5" fill="var(--ok)"/>
  <text x="527" y="227" text-anchor="end" font-size="10" font-weight="700" fill="var(--ok)">100 個発注</text>
  <path d="M752,76 H454" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="3 3" marker-end="url(#arB7)"/>
  <text x="446" y="80" text-anchor="end" font-size="10" fill="var(--muted)">さかのぼる</text>
  <rect x="20" y="274" width="900" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="295" font-size="11" fill="var(--text)">部品が要るのは出荷日ではなく<tspan font-weight="700">親の着手日</tspan>。そこからリードタイムの分だけ前が発注日になる。階層が深いほど、手配は早く始めなければならない</text>
</svg>

<!-- /diagram:b-07 -->

| 品目 | 必要な週 | 総所要量 | 手持在庫 | 発注残 | 正味所要量 | ロットまとめ | リードタイム | 着手・発注する週 |
|---|---|---|---|---|---|---|---|---|
| A（製品） | 第 5 週 | 100 | 0 | 0 | **100** | 100 | 1 週 | **第 4 週に着手** |
| B（部品） | 第 4 週 | 100 × 2 = 200 | 50 | 0 | **150** | 150 | 2 週 | **第 2 週に発注** |
| C（部品） | 第 4 週 | 100 × 1 = 100 | 20 | 30 | **50** | 100（発注は 100 個単位） | 1 週 | **第 3 週に発注** |

B と C が必要な週は第 5 週ではなく**第 4 週**だ。A の着手日に揃っていなければならないためだ。
C は 50 個足りないだけだが、100 個単位でしか買えないので 100 個を発注し、50 個が在庫に残る。

#### MRP の弱点

| 弱点 | 中身 | 対処する機能 |
|---|---|---|
| **能力を見ない** | 材料の数と時期だけを計算する。設備や人が足りるかは考えない | 負荷・日程計画（§2.2 の 7） |
| 計画が動く | 需要や在庫が変わると、再計算で手配の案が変わる | 確定した指図・発注は動かさない、という区切り |
| 入力が正しい前提 | 部品表・在庫・リードタイムのどれかが違えば、答えも違う | 記録の機能の精度（§2.4） |
| 出どころが見えにくい | 「この部品はどの注文のためか」が、まとめた時点で分からなくなる | 親の所要をたどる機能（JIS の用語でペギング） |

資材だけでなく要員・設備も計画の対象にした考え方を、JIS は従来の MRP と区別して **MRP II** と呼ぶことがあるとしている。

### 3.4 製造指図と状態

製造指図は「作って終わり」のデータではなく、**状態を持って進む**。Dynamics 365 の例だ。

<!-- diagram:b-08 -->

<svg viewBox="0 0 1020 232" role="img" aria-label="製造指図の状態遷移。作成、見積、日程確定までは現場に出す前の段階で、人が見直せる。リリース、着手、完了報告は現場で進行中の段階で、実績を積み、原則見直さない。終了で実際原価が確定し、以後は原価を計上できない。" style="width:100%;height:auto;min-width:min(100%,836px);max-width:1020px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">製造指図は状態を持って進む（状態は Dynamics 365 の例。下の 3 区間は本書の整理）</text>
  <rect x="42" y="52" width="114" height="72" rx="10" fill="var(--bg2)" stroke="var(--muted)" stroke-width="2" filter="url(#shB8)"/>
  <text x="99.0" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">作成</text>
  <text x="99.0" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">手で作る／</text>
  <text x="99.0" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">計算の案を確定</text>
  <line x1="158" y1="88.0" x2="175" y2="88.0" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB8)"/>
  <rect x="178" y="52" width="114" height="72" rx="10" fill="var(--bg2)" stroke="var(--muted)" stroke-width="2" filter="url(#shB8)"/>
  <text x="235.0" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">見積</text>
  <text x="235.0" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">材料の予定が立つ</text>
  <text x="235.0" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">見積原価を計算</text>
  <line x1="294" y1="88.0" x2="311" y2="88.0" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB8)"/>
  <rect x="314" y="52" width="114" height="72" rx="10" fill="var(--bg2)" stroke="var(--muted)" stroke-width="2" filter="url(#shB8)"/>
  <text x="371.0" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">日程確定</text>
  <text x="371.0" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">着手日・完了日を</text>
  <text x="371.0" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">決める</text>
  <line x1="430" y1="88.0" x2="447" y2="88.0" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB8)"/>
  <rect x="450" y="52" width="114" height="72" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB8)"/>
  <text x="507.0" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">リリース</text>
  <text x="507.0" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">現場へ出す</text>
  <text x="507.0" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">作業票を印刷</text>
  <line x1="566" y1="88.0" x2="583" y2="88.0" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB8)"/>
  <rect x="586" y="52" width="114" height="72" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB8)"/>
  <text x="643.0" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">着手</text>
  <text x="643.0" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">材料・時間の</text>
  <text x="643.0" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">消費を計上できる</text>
  <line x1="702" y1="88.0" x2="719" y2="88.0" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB8)"/>
  <rect x="722" y="52" width="114" height="72" rx="10" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shB8)"/>
  <text x="779.0" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">完了報告</text>
  <text x="779.0" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">完成品の在庫が</text>
  <text x="779.0" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">増える</text>
  <line x1="838" y1="88.0" x2="855" y2="88.0" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB8)"/>
  <rect x="858" y="52" width="114" height="72" rx="10" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2" filter="url(#shB8)"/>
  <text x="915.0" y="76" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">終了</text>
  <text x="915.0" y="96" text-anchor="middle" font-size="9.5" fill="var(--muted)">実際原価が確定</text>
  <text x="915.0" y="110" text-anchor="middle" font-size="9.5" fill="var(--muted)">以後は計上不可</text>
  <path d="M42,134 V140 H428 V134" fill="none" stroke="var(--muted)" stroke-width="2"/><text x="235.0" y="158" text-anchor="middle" font-size="11" font-weight="700" fill="var(--muted)">現場に出す前 — 人が見直せる</text>
  <path d="M450,134 V140 H836 V134" fill="none" stroke="var(--accent)" stroke-width="2"/><text x="643.0" y="158" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">現場で進行中 — 実績を積む。原則見直さない</text>
  <path d="M858,134 V140 H972 V134" fill="none" stroke="var(--ng)" stroke-width="2"/><text x="915.0" y="158" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ng)">締め</text>
  <rect x="20" y="186" width="980" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="207" font-size="11" fill="var(--text)">外せない区切りは 2 つ。<tspan font-weight="700">「現場に出す前と後」</tspan>と<tspan font-weight="700">「完成の報告と、原価の確定」</tspan>。状態の名前と数は製品によって違う</text>
</svg>

<!-- /diagram:b-08 -->

| 状態 | 何が起きるか |
|---|---|
| 作成 | 手で作るか、所要量計算の案を確定して作る |
| 見積 | 材料と資源の消費量を見積もる。**原材料に出庫の予定が立つ**（引当をいつ行うかは設定による）。完成品の見積原価が計算される |
| 日程確定 | 着手日・完了日を決める。粗く決める方法と、工程を設備・時刻まで割り付ける方法がある |
| リリース | 現場に出す。材料が揃っているかを確かめ、**ピッキングリストや作業票を印刷できる** |
| 着手 | **ここから材料と作業時間の消費を計上できる** |
| 完了報告 | **完成品の在庫が増える**。仕掛品の会計を使う場合、仕掛品を減らして製品を増やす仕訳が起きる |
| 終了 | 実際原価を計算し、見積原価と置き換える。**これ以降、その指図に原価を計上できない** |

状態の名前と各状態で起きることは Dynamics 365 のドキュメントに拠る。**図の下の 3 つの区間分けは、こちらの整理だ。**

計算や人が計画を動かしてよい範囲は、次の 3 段で考える。

| 段階 | 動かしてよいか |
|---|---|
| 計画オーダ（計算が出した案） | 再計算のたびに作り直してよい |
| 確定後・リリース前 | **再計算では動かさない**。人が日程や数量を見直すことはできる |
| リリース後 | 現場が動いているので、人による見直しも原則しない。実績を積むだけ |

> **これは 1 製品の例で、状態の名前と数は製品ごとに違う。** ただし
> 「現場に出す前と後を分ける」「完成の報告と、原価の確定を分ける」という 2 つの区切りは外せない、とこちらは考える。
> 前者は人が見直してよい範囲を、後者は会計の締め（[ERP 入門「会計の基本」](02-kaikei.md)）との関係を決めるためだ。

### 3.5 実績の収集と、現場システムとの境界

記録する実績は 4 種類だ（Business Central の説明による）。

| 実績 | 何に使うか |
|---|---|
| 材料の消費 | 在庫を減らす。材料費 |
| 作業時間 | 進捗。労務費 |
| 完成数 | 在庫を増やす。進捗 |
| 不良（仕損） | 歩留り。品質 |

材料の消費は、1 件ずつ入力する方法のほかに、**自動で引き落とす**方法がある。

| 方法 | いつ引き落とすか | 向く場面 |
|---|---|---|
| 個別に計上 | 使うたび | 高価な材料、使用量がばらつく材料 |
| 先引き（フォワードフラッシュ） | 指図の着手時に、予定量をまとめて | 予定どおり使う前提の材料 |
| 後引き（バックフラッシュ） | 完成の報告時に、完成数 × 員数で | 安価で数えるのが割に合わない材料（ねじ等） |

**自動引き落としは入力の手間を減らすが、「実際に何個使ったか」というデータは残らない**（残るのは理論値だ）。

#### ERP と現場システム（MES）の境界

国際規格 ISA-95 は、工場のシステムを 5 つの階層（レベル 0〜4）に分けている。

| 階層 | 中身 | システムの例 |
|---|---|---|
| レベル 4 | 事業の計画と物流 | **ERP** |
| レベル 3 | 製造の運用管理 | **MES**（製造実行システム）など |
| レベル 0〜2 | 物理的な工程そのもの、検知と操作、監視と制御 | 機械、センサー、PLC などの制御機器 |

ISA-95 は主に**レベル 3 と 4 の間の受け渡し**を扱う規格だ。

> **生産管理システム（ERP 側）は「何をいくつ作れ」を出し、「いくつできた」を受け取る。**
> 設備が秒単位で何をしたかはレベル 3 以下の仕事だ。どこまでを自分で持つかを決めないと、範囲が際限なく広がる。

### 3.6 購買・外注の手配

所要量計算の出力のうち「買う物」「外に出す物」は、注文になる。

| 論点 | 中身 |
|---|---|
| 案から注文へ | 計算の案をそのまま注文にせず、人が確かめて確定する段階を挟む |
| 納入の管理 | 注文した数に対して、いつ・いくつ納入されたか。**発注残**は所要量計算の入力になる（§3.3） |
| 外注 | 指図の全部または一部の工程を、外の会社に出す |
| 法令 | 外注は取適法の対象になりうる（[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §2.6） |

取適法の条文から、外注の発注データに要る項目を引くと次のとおりだ。

| 条文 | 発注データに要る項目 |
|---|---|
| 第 4 条（明示） | 給付の内容、代金の額、支払期日、支払方法。**示した日時と方法**（書面か電磁的方法か） |
| 第 3 条（支払期日） | **受領日**、支払期日。受領日から 60 日以内であることの検査 |
| 第 5 条（遵守事項） | 支払手段（手形でないこと）、代金を減額した場合の理由 |
| 第 7 条（記録の保存） | 上記と、受領・支払の記録を保存する仕組み |

項目の細目は公正取引委員会規則で定められており、**そちらは読んでいない**（[確認事項一覧](../verification-items.md) の LB-31-8）。

### 3.7 在庫・現品

| 論点 | 中身 |
|---|---|
| 残高ではなく移動を記録する | 在庫数は「入出庫の記録を足し引きした結果」として持つ。数を直接書き換えない |
| 場所 | 倉庫、棚、工程のそば。仕掛品は工場の中にある |
| ロット・シリアル | 同じ品目でも「いつ作った・どの材料で作った」を区別する。不良が出たときに影響範囲をたどるため |
| 引当 | まだ出庫していないが、使い道が決まっている数。**「在庫はあるのに使えない」を表す** |
| 棚卸し | 帳簿と現物の差を記録し、差の分を調整の移動として計上する |

### 3.8 原価

<!-- diagram:b-09 -->

<svg viewBox="0 0 960 312" role="img" aria-label="原価の流れ。材料費、労務費、間接費が仕掛品に集まり、完了報告で製品になり、出荷で売上原価になる。仕掛品と製品はまだ売れていない在庫で会社の資産、売上原価は売れた分の費用。月末に完成していない分は仕掛品の金額として残る。" style="width:100%;height:auto;min-width:min(100%,787px);max-width:960px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB9" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB9" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--accent2)">原価の流れ — 実績が、在庫の金額と費用になる</text>
  <rect x="24" y="58" width="258" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB9)"/>
  <circle cx="54" cy="85" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.79" stroke-linejoin="round"><path d="M48.8416,77.064 h6.7456000000000005 l3.5711999999999997,3.5711999999999997 v12.3008 h-10.3168 Z"/><path d="M51.2224,85.3968 h5.5552"/><path d="M51.2224,88.5712 h5.5552"/></g>
  <text x="80" y="82" font-size="13" font-weight="700" fill="var(--text)">材料費</text>
  <text x="80" y="99" font-size="9.5" fill="var(--muted)">材料の消費実績 × 単価</text>
  <path d="M290,85 C330,85 322,151 356,151" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arB9)"/>
  <rect x="24" y="124" width="258" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB9)"/>
  <circle cx="54" cy="151" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.18" stroke-linecap="round"><circle cx="54" cy="146.8336" r="3.3728000000000002"/><path d="M47.8496,158.1424 a6.1504,5.7536 0 0 1 12.3008,0"/></g>
  <text x="80" y="148" font-size="13" font-weight="700" fill="var(--text)">労務費</text>
  <text x="80" y="165" font-size="9.5" fill="var(--muted)">作業時間の実績 × 時間単価</text>
  <path d="M290,151 C330,151 322,151 356,151" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arB9)"/>
  <rect x="24" y="190" width="258" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB9)"/>
  <circle cx="54" cy="217" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.79" stroke-linecap="round"><rect x="48.2464" y="211.2464" width="11.5072" height="11.5072" rx="1.7855999999999999"/><rect x="51.6192" y="214.6192" width="4.7616" height="4.7616" rx="0.7936"/><path d="M51.024,211.2464 V208.6672"/><path d="M51.024,222.7536 V225.3328"/><path d="M48.2464,214.024 H45.6672"/><path d="M59.7536,214.024 H62.3328"/><path d="M54,211.2464 V208.6672"/><path d="M54,222.7536 V225.3328"/><path d="M48.2464,217 H45.6672"/><path d="M59.7536,217 H62.3328"/><path d="M56.976,211.2464 V208.6672"/><path d="M56.976,222.7536 V225.3328"/><path d="M48.2464,219.976 H45.6672"/><path d="M59.7536,219.976 H62.3328"/></g>
  <text x="80" y="214" font-size="13" font-weight="700" fill="var(--text)">間接費</text>
  <text x="80" y="231" font-size="9.5" fill="var(--muted)">家賃・償却・電気代などを配賦</text>
  <path d="M290,217 C330,217 322,151 356,151" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".85" marker-end="url(#arB9)"/>
  <rect x="364" y="111" width="150" height="80" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shlB9)"/><text x="439.0" y="141" text-anchor="middle" font-size="15" font-weight="700" fill="var(--text)">仕掛品</text><text x="439.0" y="161" text-anchor="middle" font-size="10" fill="var(--muted)">作りかけの在庫</text><text x="439.0" y="176" text-anchor="middle" font-size="10" fill="var(--muted)">（工場の中）</text>
  <rect x="578" y="111" width="150" height="80" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shlB9)"/><text x="653.0" y="141" text-anchor="middle" font-size="15" font-weight="700" fill="var(--text)">製品</text><text x="653.0" y="161" text-anchor="middle" font-size="10" fill="var(--muted)">完成した在庫</text><text x="653.0" y="176" text-anchor="middle" font-size="10" fill="var(--muted)">（倉庫の中）</text>
  <rect x="792" y="111" width="148" height="80" rx="13" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2" filter="url(#shlB9)"/><text x="866.0" y="141" text-anchor="middle" font-size="15" font-weight="700" fill="var(--text)">売上原価</text><text x="866.0" y="161" text-anchor="middle" font-size="10" fill="var(--muted)">売れた分の</text><text x="866.0" y="176" text-anchor="middle" font-size="10" fill="var(--muted)">費用</text>
  <line x1="516" y1="151" x2="574" y2="151" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB9)"/>
  <text x="545.0" y="142" text-anchor="middle" font-size="10" font-weight="700" fill="var(--muted)">完了報告</text>
  <line x1="730" y1="151" x2="788" y2="151" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB9)"/>
  <text x="759.0" y="142" text-anchor="middle" font-size="10" font-weight="700" fill="var(--muted)">出荷</text>
  <path d="M364,98 V90 H728 V98" fill="none" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="546" y="82" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">まだ売れていない ＝ 会社の資産（在庫）</text>
  <path d="M792,98 V90 H940 V98" fill="none" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="866" y="82" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ok)">売れた ＝ 費用</text>
  <rect x="20" y="264" width="920" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="36" y="285" font-size="11" fill="var(--text)">月末にまだ完成していない分は<tspan font-weight="700">仕掛品の金額として残る</tspan>。実績の入力が締めに間に合わないと、この金額と月の利益が狂う</text>
</svg>

<!-- /diagram:b-09 -->

製品の原価は、材料費・労務費・間接費の 3 つで組み立てる（Dynamics 365 は material / labor / overhead と呼んでいる）。

| 要素 | 元になるデータ | 計算 |
|---|---|---|
| 材料費 | 材料の消費実績（§3.5） | 消費数 × 材料の単価 |
| 労務費 | 作業時間の実績、工順（§3.2） | 時間 × 時間あたりの単価 |
| 間接費 | 工場の家賃・設備の償却・電気代など、製品に直接ひも付かない費用 | 決めた基準で製品に割り振る（**配賦**） |

評価の方式は大きく 2 つだ。

| | 標準原価 | 実際原価 |
|---|---|---|
| 考え方 | あらかじめ決めた単価で計算し、実際との**差**を別に出す | 実際にかかった額で計算する |
| 長所 | 月の途中でも原価が分かる。差が管理の材料になる | 実態に近い |
| 短所 | 標準の決め方と見直しに手間がかかる | 締めるまで確定しない。単価の決め方（先入先出・移動平均など）で結果が変わる |

Dynamics 365 は両方に対応しており、実際原価の側で先入先出・後入先出・移動平均・期間の加重平均を挙げている。

> **原価は、生産管理が作って会計が使うデータだ。** 指図の終了（§3.4）で実際原価が確定し、仕訳になる。
> 月をまたぐ指図は、月末時点の仕掛品の金額を出す必要がある。**締めの日程に合わせて実績が入力されていること**が前提だ。

### 3.9 データの骨格

| データ | 種類（[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §3.1 を細分） | 履歴の持ち方 | 注意 |
|---|---|---|---|
| 品目 | 定義 | 有効期間 | 単位の換算を持つ |
| 部品表・工順 | 定義 | **版 ＋ 有効期間 ＋ 承認** | 指図にコピーする |
| 需要（受注・内示・予測） | 計画の入力 | 変更の履歴 | 内示と受注を区別する |
| 計画オーダ | 計画 | **再計算で作り直す**。比較に使うなら、ある時点の写しを残す | 確定前は消えてよい |
| 製造指図・購買発注 | 計画 → 確定 | 状態の遷移を記録 | 確定後は再計算で動かさない（§3.4） |
| 実績（消費・時間・完成・不良） | 実績 | **追記のみ**。訂正は取消と再計上 | 入力日と作業日を分ける |
| 在庫移動 | 実績 | 追記のみ | 残高（在庫数）はここから導く |
| 原価 | 実績から導く | 締めで確定 | 確定後は動かさない |

ERP 入門「生産管理の業務」§3.1 の 4 種類（定義・計画・実績・残高）のうち、計画を「入力」「案」「確定」に分けて書いている。残高にあたる在庫数と仕掛りの金額は、在庫移動と原価の行に含めた。

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 機能の数では競いにくい

GrowthNow の生産管理は PoC レベルだ（D-08: 各モジュールはどこまでできているか）。一方、[ERP 入門「世の中の ERP と GrowthNow の差別化」](06-erp-landscape.md) で最も近い競合とした GEN は、生産管理の公式ページで次の機能を公開している。

| §2.2 の番号 | GEN が公開している機能 |
|---|---|
| 6 | MRP エンジン（製番管理と併用できる） |
| 8・14 | 進捗管理・工程管理の見える化 |
| 13 | 原価管理（間接費の配賦を含む） |
| 10・11 | QR コード・バーコードでの処理 |
| 10 | スマートフォンからの実績登録（製造残数・作業者・設備・不適合理由） |
| 7 | 工程・設備・人員の負荷管理（山崩し） |
| 連携 | 会計・EDI・EC とのデータ連携、API |
| 拡張 | ノーコードでの帳票・画面・項目・計算式の追加 |
| — | AI（レポートデータの分析、数式の助言） |
| 2・5・9・11・12・14 | 「その他の主な機能」の一覧: 計画生産、製番管理、購買管理、外注管理、在庫管理、品質管理、**構成表**、BI 分析 など |

§1 の中核 5 つは、**どれも公式ページに記載がある**（部品表は「構成表」として機能一覧に、製造指図は負荷管理の説明の中に「製造指示」として出てくる）。ただし記載があることを確かめただけで、中身の深さは見ていない。

**PoC から同じ機能を積み上げても、追いつくだけで差にはならない。**

### 4.2 差になりうるのは「作業時間」と「勤怠・給与」が同じ製品にあること

[ERP 入門「世の中の ERP と GrowthNow の差別化」](06-erp-landscape.md) §4.6 は、機能面の差を「販売・生産から日本の勤怠・給与まで 1 つで持つこと」とした。
これを生産管理の言葉に直すと、次のようになる。

| | 一般の生産管理システム | 勤怠・給与を同じ製品に持つ場合 |
|---|---|---|
| 労務費の単価 | あらかじめ決めた時間単価（賃率）を掛ける | **給与の実績から出せる可能性がある** |
| 作業時間 | 現場が生産管理に入力する | 勤怠の打刻と突き合わせられる。**二重入力を無くせる可能性がある** |
| 直接作業と間接作業の割合 | 別に集計する | 勤怠の総時間 − 指図に計上した時間、で出せる |

> **これは仮説で、成り立つかは確かめていない。** 少なくとも次の 3 つが条件になる。
> 勤怠が指図・工程の単位で時間を持てること。給与の情報を原価計算に使ってよい権限の設計ができること（個人の給与が原価の明細から逆算できてはいけない）。
> HCM と生産管理の連携が実装されること（D-08: 各モジュールはどこまでできているか。連携機能はどのモジュールでも未実装）。

### 4.3 「BI ツール不要」は、計画の写しを残す設計を要求する

所要量計算の案は再計算で作り直される（§3.3）。そのまま作ると、**「当初の計画に対して実績はどうだったか」に答えられない。**

| 見せたい指標 | 要るデータ | 落とし穴 |
|---|---|---|
| 納期遵守率 | 指図の**当初の**完成予定日、実績の完了日 | 予定日を上書きで直すと、常に 100% になる |
| 製造リードタイム | 着手と完了の実績 | 実績をあとからまとめて入力すると、入力日になってしまう |
| 歩留り | 投入数、完成数、不良数 | 後引き（§3.5）だと投入数が理論値になり、**歩留りが常に標準どおりに見える** |
| 原価差異 | 標準原価、実際原価 | 標準を持たない方式では出せない |
| 設備の稼働率 | 設備ごとの作業時間、カレンダー上の稼働可能時間 | 設備単位で実績を取っていなければ出ない |

**どの指標を製品として見せるか（Q-06: 「BI ツール不要」の水準）を先に決めないと、実績の粒度も、計画の写しを残す要否も決まらない。**

### 4.4 共有する層との境界

| データ | 置き場所の案 | 根拠 |
|---|---|---|
| 品目の番号・名称・基準単位 | 共有する層（MDM） | [システム構成](../architecture/02-system.md) は「採番はマスタ管理、製造仕様は生産管理」としている |
| 部品表・工順 | 生産管理 | 同上 |
| 在庫 | 共有する層（仮置き） | D-09（製品の括り方）。[インフラ構成](../architecture/03-infrastructure.md) は `hub` に仮置き |
| 製造指図・実績 | 生産管理 | 同上（`production`） |

**完了報告（§3.4）は、生産管理の実績と、共有する層の在庫を同時に動かす。** 2 つの置き場所にまたがる更新になるため、
「実績は入ったが在庫は増えていない」状態をどう防ぐかが設計の論点になる。Q-40（MDM にどこまで上げるか）と Q-33（配信方式）に依存する。

### 4.5 所要量計算は重い処理になりうる（未試算）

所要量計算は、全品目・全階層・全期間を対象にする計算だ。複数の顧客が同じ基盤を共有する構成（Q-03: マルチテナントの分離水準）では、
**ある顧客の計算が他の顧客の画面を遅くしない**仕組みが要る。

[インフラ構成](../architecture/03-infrastructure.md) の仮案は、時間のかかる処理をジョブとして切り出す方式だ。
**所要量計算がこの方式に収まるかは試算していない**（品目数・階層の深さ・顧客数のどれも分かっていないため）。

### 4.6 部品表の版は、履歴の設計と同じ場で決める

Q-05（マスタの履歴をどう持つか）は人事マスタを題材にしているが、部品表と工順も同じ問題を持つ（§3.1）。
Dynamics 365 は「版 ＋ 有効期間 ＋ 承認」で持っており、**有効期間だけの設計では承認前の版を表せない**。
人事マスタと別の仕組みにするか、共通の仕組みにするかは決まっていない。

### 4.7 AI の使いどころは、実績が溜まってから

AI の活用の候補として、需要予測、日程の調整案、不良や遅れの兆候の検知が考えられる。
GEN は生産管理のページで、すでに AI 機能を 2 つ掲げている（レポートデータの分析と、数式の助言）。
ただし**どれも過去の実績データを前提にする**。PoC レベルの生産管理には、まだその実績がない。

**先に要るのは §4.3 の実績の粒度だ。** AI の機能を要件に書くのは、その後になる。この節は検証していない見通しだ。

### 4.8 台帳にまだ無い問い

[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §4.2 の対象形態（N35）に加えて、本トピックから次の 3 つの問いが出る（[未決事項台帳](../open-questions.md) §4 の起票前の候補）。

- **N37** 現場の実績を**どの粒度まで**製品で取るか。現場システム（MES）との境界はどこか（§4.3・§3.5）
- **N38** 外注を機能として持つか。持つなら取適法の項目を持つか（§3.6）
- **N39** 労務費を給与の実績から出すか、時間単価で出すか（§4.2）

---

## 5. 用語（業務用語 ↔ 技術用語）

このトピックで出てきた主な言葉だ。生産管理の言葉をまとめて調べるときは [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) を使う。

| 業務用語 | 読み・英語 | 技術的には | 注意 |
|---|---|---|---|
| 部品表 | BOM（Bill of Materials）、部品構成表 | 親子と員数を持つ自己参照の構造 | プロセス型では配合表（フォーミュラ） |
| 員数 | いんずう | 親 1 に対する子の数量 | 単位に注意（個・kg・m） |
| E-BOM / M-BOM | 設計部品表 / 製造部品表 | 同じ製品の別の構成表現 | 単純な場合は 1 つで兼ねる |
| 工順 | こうじゅん、ルーティング | 工程の順序と所要時間の定義 | 「工程表」「手順」とも |
| 所要量計算 | MRP、資材所要量計画 | 需要を部品表で展開するバッチ計算 | 能力は見ない |
| 総所要量 / 正味所要量 | — | 展開した必要数 / そこから有効在庫を引いた不足数 | 手配するのは正味のほう |
| 有効在庫 | — | 手持在庫 − 引当量 ＋ 発注残 | 手持在庫とは別物 |
| 加工費 | — | 材料費以外（労務費と間接費）をまとめて呼ぶ用法が多い | 労務費と同じ意味で使わない |
| 発注残 | はっちゅうざん | 注文済みで未納入の数量 | 有効在庫に含める |
| 計画オーダ | — | 計算が出した手配の案。未確定 | 再計算で消える・変わる |
| 製造指図 | 製造オーダ | 確定した製造の指示。状態を持つ | — |
| リリース | 指図の発行 | 現場へ出す状態遷移 | これ以降は人による見直しも原則しない |
| バックフラッシュ | 後引き | 完成報告を起点にした材料消費の自動計上 | 実消費のデータは残らない |
| 仕掛品 | WIP | 着手済み・未完成の在庫とその金額 | 月末の評価が要る |
| 配賦 | はいふ | 間接費を基準に従って製品へ割り振る計算 | 基準の選び方で製品別の損益が変わる |
| 標準原価 | — | 事前に決めた単価による原価 | 実際との差（原価差異）を管理する |
| ペギング | — | 下位品目の所要が、どの親の所要から来たかをたどること | 製番管理なら最初から紐づいている |
| 山積み / 山崩し | — | 期間ごとに負荷を積み上げる / 能力を超えた分を前後へずらす | 負荷計画の作業 |
| MES | 製造実行システム | ISA-95 のレベル 3 | ERP の外に置くことが多い |

> **「オーダ」は 3 つの意味で使われる。** ①顧客からの注文（受注）、②仕入先への注文（発注）、③社内への製造の指示（製造オーダ＝製造指図）。
> 会話では必ずどれかを言い添える。

---

## 6. 出典

| 出典 | 使った内容 | 取得方法 |
|---|---|---|
| [JIS Z 8141:2001](https://kikakurui.com/z8/Z8141-2001-01.html) | MRP・独立需要品目・従属需要品目・総所要量・正味所要量・有効在庫（式）・ペギング・MRP II・部品表のストラクチャ型とサマリー型の定義 | JIS Z 8141:2001 生産管理用語。kikakurui.com の転載。curl で原文取得（46,227 字）。**旧版**。現行の 2022 年版は未確認 |
| [MS Learn 製造の概要](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview) | 製造指図の段階と各段階で起きること、先引き・後引き、原価の 3 要素、評価方式 | Production process overview。curl で原文取得（13,718 字、英語版） |
| [MS Learn 部品表](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/bill-of-material-bom) | 部品表の階層・版・承認・種類、指図作成時の展開 | Bills of materials and formulas。curl で原文取得（11,163 字、英語版） |
| [MS Learn 工順](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/routes-operations) | 工順の構成要素（順序・資源・段取り時間と加工時間・原価の計算方法） | Routes and operations。curl で原文取得（26,477 字、英語版）。冒頭の概要部分だけを読んだ |
| [MS Learn 原価管理](https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/cost-management-home-page) | 原価管理の方針（在庫評価の方式） | Cost management home page。curl で原文取得（3,971 字、英語版） |
| [MS Learn BC 製造](https://learn.microsoft.com/en-us/dynamics365/business-central/production-manage-manufacturing) | 実績の 4 種類、製造機能の範囲（計画・日程・実行・分析、外注、品質、原価） | Manufacturing overview（Business Central）。curl で原文取得（4,707 字、英語版） |
| [ISA-95 紹介](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) | ISA-95 の階層と、レベル 3・4 の間を扱うこと | ISA-95 Standard（ISA 公式）。curl で原文取得（14,765 字）。**規格本文ではなく紹介ページ** |
| [e-Gov 取適法](https://laws.e-gov.go.jp/law/331AC0000000120) | 取適法 第 3・4・5・7 条 | e-Gov 法令検索: 昭和三十一年法律第百二十号。法令 API で条文を取得（11,715 字） |
| [GEN 生産管理](https://www.gen-square.com/seisan/) | GEN の生産管理の機能 | クラウド生産管理システム GEN。curl で原文取得（5,665 字） |
| [TECHS-S NOA](https://www.techs-s.com/product/techs-s-noa) | TECHS-S NOA の特徴 | TECHS-S NOA（テクノア）。curl で原文取得（3,887 字） |
| [未決事項台帳](../open-questions.md) | D-08 / D-09 / Q-03 / Q-05 / Q-06 / Q-33 / Q-40 | — |
| 一次情報なし | §2.2 の「無いと何が起きるか」、§2.3 の表、§2.4 の順序、§3.1 の「よくある失敗」、§3.3 の計算例と弱点、§3.4 の区間分け・3 段の表・引用枠、§3.5 の「向く場面」と境界の引用枠、§3.6 の論点の表、§3.7、§3.8 の長所・短所、§3.9、§4.2〜§4.7、§5（加工費の用法を含む） | モデルの知識と、こちらの整理に基づく記述 |
