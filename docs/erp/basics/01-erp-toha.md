# 01 — ERP とは何か

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-01** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ロードマップ](00-curriculum.md) / [会計の基本](02-kaikei.md) |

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
  <rect x="293.36" y="554" width="111.134" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="302.36" y="573" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ERP とは何か</text>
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

**受ける物・渡す物**: 決まった相手は無い。どの段階でも読む。

<!-- /diagram:o-01 -->

---

## 1. ひとことで

**会社の業務とお金の記録を 1 つの仕組みに載せ、「同じことを二度入力する」「部門ごとに数字が違う」をなくすための仕組み**。

ERP は Enterprise Resource Planning の略だが、**名前から意味を読み取ろうとしないほうがよい**。
もともとは生産計画の用語で、今の使われ方（基幹業務システム一式）とはずれている。

---

## 2. 業務の視点

### 2.1 ERP がない会社で起きること

販売は販売管理ソフト、在庫は Excel、会計は会計ソフト、給与は給与ソフト。
それぞれが別々にデータを持つと、次が起きる。

| 症状 | 具体例 |
|---|---|
| **二重入力** | 受注を販売システムに入れ、同じ内容を会計にも手で入れる |
| **数字が合わない** | 営業が見る売上と、経理が締めた売上が違う |
| **月次が遅い** | 各システムから出力して突き合わせる作業に数日かかる |
| **聞かないと分からない** | 「この取引は入金済みか」が担当者に聞かないと分からない |

### 2.2 ERP が解くこと

**1 つの取引を 1 回だけ記録し、各部門がそれぞれの見方で同じデータを見る。**

<!-- diagram:b-01 -->

<svg viewBox="0 0 880 330" role="img" aria-label="ERP が解くこと。受注を 1 回だけ入力すると、営業・在庫・会計・経営がそれぞれの見方で同じデータを見る。" style="width:100%;height:auto;min-width:min(100%,721px);max-width:880px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <rect x="300" y="22" width="280" height="68" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4" filter="url(#shB1)"/>
  <circle cx="336" cy="56" r="19" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.59" stroke-linecap="round"><circle cx="336" cy="51.0524" r="4.0052"/><path d="M328.6964,64.4816 a7.303599999999999,6.832399999999999 0 0 1 14.607199999999999,0"/></g>
  <text x="366" y="50" font-size="15" font-weight="700" fill="var(--text)">受注を 1 回だけ入力</text>
  <text x="366" y="70" font-size="10.5" fill="var(--muted)">入力する人も、入力する場所も 1 つ</text>
  <line x1="440" y1="90" x2="440" y2="118" stroke="var(--muted)" stroke-width="1.8"/>
  <line x1="118" y1="118" x2="762" y2="118" stroke="var(--muted)" stroke-width="1.8"/>
  <line x1="118" y1="118" x2="118" y2="144" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB1)"/>
  <rect x="22" y="148" width="192" height="92" rx="12" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB1)"/>
  <circle cx="118.0" cy="180" r="17" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.32" stroke-linecap="round"><circle cx="118.0" cy="175.5732" r="3.5836"/><path d="M111.4652,187.5888 a6.5348,6.113199999999999 0 0 1 13.0696,0"/></g>
  <text x="118" y="216" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">営業</text>
  <text x="118" y="233" text-anchor="middle" font-size="9.5" fill="var(--muted)">受注残として見える</text>
  <line x1="333" y1="118" x2="333" y2="144" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB1)"/>
  <rect x="237" y="148" width="192" height="92" rx="12" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" filter="url(#shB1)"/>
  <circle cx="332.66999999999996" cy="180" r="17" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="1.90"><ellipse cx="332.66999999999996" cy="174.73" rx="6.9563999999999995" ry="2.7403999999999997"/><path d="M325.7136,174.73 v10.54 a6.9563999999999995,2.7403999999999997 0 0 0 13.912799999999999,0 v-10.54"/><path d="M325.7136,180 a6.9563999999999995,2.7403999999999997 0 0 0 13.912799999999999,0"/></g>
  <text x="333" y="216" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">在庫</text>
  <text x="333" y="233" text-anchor="middle" font-size="9.5" fill="var(--muted)">引当がかかる</text>
  <line x1="547" y1="118" x2="547" y2="144" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB1)"/>
  <rect x="451" y="148" width="192" height="92" rx="12" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shB1)"/>
  <circle cx="547.3399999999999" cy="180" r="17" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.90" stroke-linejoin="round"><path d="M541.8591999999999,171.568 h7.1672 l3.7943999999999996,3.7943999999999996 v13.0696 h-10.961599999999999 Z"/><path d="M544.3888,180.4216 h5.9024"/><path d="M544.3888,183.7944 h5.9024"/></g>
  <text x="547" y="216" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">会計</text>
  <text x="547" y="233" text-anchor="middle" font-size="9.5" fill="var(--muted)">売掛金が立つ</text>
  <line x1="762" y1="118" x2="762" y2="144" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB1)"/>
  <rect x="666" y="148" width="192" height="92" rx="12" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8" filter="url(#shB1)"/>
  <circle cx="762.01" cy="180" r="17" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.90" stroke-linecap="round"><rect x="755.8968" y="173.8868" width="12.226399999999998" height="12.226399999999998" rx="1.8971999999999998"/><rect x="759.4804" y="177.4704" width="5.0592" height="5.0592" rx="0.8432"/><path d="M758.848,173.8868 V171.1464"/><path d="M758.848,186.1132 V188.8536"/><path d="M755.8968,176.838 H753.1564"/><path d="M768.1232,176.838 H770.8636"/><path d="M762.01,173.8868 V171.1464"/><path d="M762.01,186.1132 V188.8536"/><path d="M755.8968,180 H753.1564"/><path d="M768.1232,180 H770.8636"/><path d="M765.172,173.8868 V171.1464"/><path d="M765.172,186.1132 V188.8536"/><path d="M755.8968,183.162 H753.1564"/><path d="M768.1232,183.162 H770.8636"/></g>
  <text x="762" y="216" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--text)">経営</text>
  <text x="762" y="233" text-anchor="middle" font-size="9.5" fill="var(--muted)">売上見込みに反映</text>
  <rect x="80" y="258" width="720" height="40" rx="11" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="440" y="275" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">見え方は部門ごとに違うが、元になっているデータは同じ 1 件</text>
  <text x="440" y="291" text-anchor="middle" font-size="10" fill="var(--muted)">これが無いと、二重入力・数字の不一致・月次の遅れが起きる</text>
</svg>

<!-- /diagram:b-01 -->

### 2.3 代表的なモジュール

| モジュール | 扱うもの |
|---|---|
| 会計（FI/GL） | 仕訳・総勘定元帳・決算 |
| 販売（SD） | 見積・受注・出荷・請求 |
| 購買（MM） | 発注・入荷・買掛 |
| 在庫 | 入出庫・棚卸 |
| 生産 | 部品表・所要量計算 |
| 人事（HCM） | 人事・給与・勤怠・評価 |

**GrowthNow が対象にするのは次の通り。**

| モジュール | 単体機能の状態 | 連携機能 | 笹尾さんの関わり |
|---|---|---|---|
| **HCM・GW** | **ほぼ完成** | **未実装** | 連携先として理解が要る |
| **販売管理** | **ベータ版あり**（Python / PostgreSQL） | **未実装** | **メインで担当** |
| **生産管理** | **PoC レベル** | **未実装** | **メインで担当** |
| 店舗管理 | 未確認（Q-31: 既存アプリの有無） | 未実装 | 対象に含む |
| 会計 | 未確認（Q-39: 会計・勤怠・経費・明細をどの群に置くか） | 未実装 | 連携先として理解が要る |
| 勤怠・経費・明細発行 | 未確認（同上） | 未実装 | 連携先として理解が要る |
| 購買 ／ 在庫 | 未確認（Q-31: 対象かどうか） | — | 不明 |

HCM・GW は人事・労務・評価・給与を指す。出どころ: ブループリント（モジュールの一覧）＋ オーナー確認（成熟度）

> **ブループリントの ERP 箱に書かれているのは表の下半分だけ。** 担当の中心である
> 販売管理・生産管理は図に明記されていないため、**図だけを読むと範囲を取り違える。**

> **「既存アプリのブラッシュアップ」の意味が、モジュールごとに違う。**
> HCM は仕上げ、販売管理は改良、**生産管理は実質これから作る**（PoC レベル）。
> 同じ扱いで工数を見積もると外す。

> **連携機能はどのモジュールでも未実装。** 残っている仕事の本体はモジュールではなく
> **連携層**である（[アーキテクチャ全体像](../architecture/00-overview.md) §2）。

---

## 3. エンジニアの視点

### 3.1 「統合」の実体は 3 つ

「統合されている」は曖昧な言葉だ。実装としては次の 3 つを指す。

| # | 何を共有するか | 共有しないとどうなるか |
|---|---|---|
| 1 | **マスタ**（取引先・商品・組織・従業員） | 同じ取引先が別 ID で二重登録される |
| 2 | **取引の記録**（最終的に仕訳へ落ちる） | 業務上の売上と会計上の売上がずれる |
| 3 | **参照整合**（削除・変更の伝播ルール） | 使われている取引先が消せてしまう |

**1 つの DB に入れることが統合ではない。** 同じ DB でもマスタが二重なら統合されていない。

### 3.2 なぜ ERP は作るのが難しいのか

| 理由 | 具体的に何が制約になるか |
|---|---|
| **止められない** | 月次・給与計算には締切がある。障害が日程に直撃する |
| **消せない** | 会計記録は訂正しても**消さない**（監査証跡）。論理削除すら設計が要る |
| **法令が変わる** | 税率・制度改正が外から来る。改修が終わらない |
| **業務が会社ごとに違う** | 「標準で入る」業務が実は入らない。アドオンが増える |
| **間違いが金銭に直結する** | テストで落とすと決算が狂う |

> **「AI で速く作る」が最も効きにくいのがこの領域だ。** 速く書けても、
> 正しさの担保（監査証跡・職務分離・締め処理）は速度では解決しない。

### 3.3 モノリスかモジュールか

| 方式 | 長所 | 短所 |
|---|---|---|
| 単一アプリ（モノリス） | 整合が取りやすい。結合が簡単 | 一部の変更が全体に波及。スケールしにくい |
| モジュール分割 | 独立して開発・配備できる | **モジュール間の整合が自前の責任になる** |

ERP で分割を選ぶ場合、**「仕訳が二重に立たない」「マスタが分裂しない」をどう保証するか**が
設計の本体になる。これは [ERP 入門「全データ保有とマルチテナント」](05-data-tenant.md) で扱う。

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 「全業務アプリ＋全データを保有」は統合の極端版

ブループリントの中核主張は、業務アプリを GrowthNow に寄せ、**データが 1 箇所に揃う**ことだ。
揃っているから BI もコンサルも要らない、という論理構成になっている。

これは §3.1 の「統合」を、**モジュール間だけでなく顧客の全業務に広げる**という主張である。

### 4.2 対立する要求が同居している

ブループリントには「ユーザー固有アドオン環境」も並んでいる。
**この 2 つは設計上まっすぐ衝突する。**

| | 求めること | 相手に与える影響 |
|---|---|---|
| 全データを保有 | 統一されたデータ構造 | アドオンの自由度を縛る |
| 個社アドオン | 自由にデータ構造を足せる | 統一構造を壊す |

→ **Q-01**（改修の線引き）と **Q-02**（データの持ち方）は**対で決める**必要がある。
片方だけ決めると、もう片方で破綻する。

### 4.3 対象モジュールは「持つ」。ただし既存アプリがある

**販売管理・生産管理・店舗管理も対象**である。うち**販売管理と生産管理は既存アプリが存在**し、
**ブラッシュアップ**が担当範囲だ。既存アプリがあることで、次の論点が立つ。

| 論点 | 新規開発なら | 既存アプリのブラッシュアップなら |
|---|---|---|
| 要件定義のやり方 | To-Be だけ書く | **As-Is の把握が先に要る** |
| データモデル | 自由に設計できる | **既存の構造に引きずられる** |
| 「全データを保有」 | 最初から統合できる | **既存アプリのデータをどう取り込むかが課題** |
| 移行 | 不要 | **既存顧客のデータ移行が要る** |
| 工数 | 作る量で決まる | **現状を読む時間が加わる** |

**とくに 3 行目が重い。** 既存の販売管理・生産管理が別のデータ構造を持っているなら、
「全業務アプリ＋全データを保有」という主張は、**既存アプリを作り直すか、統合層を挟むか**の
どちらかを選ばないと成立しない。

→ [ERP 入門「全データ保有とマルチテナント」](05-data-tenant.md) §4.1（Q-02: データの持ち方 / Q-03: 分離水準）に
**既存アプリという条件が加わる**。関連する未決は **Q-29**（既存アプリの中身）/ **Q-30**（統合か連携か）/ **Q-31**（店舗管理・購買・在庫の扱い）（[未決事項台帳](../open-questions.md)）。

### 4.4 会計への仕訳はどこから来るか

販売管理・生産管理を持つなら、**売上と原価の仕訳はそこから流れてくる**。

<!-- diagram:b-02 -->

<svg viewBox="0 0 880 352" role="img" aria-label="会計への仕訳の出どころ。販売管理の売上、生産管理の原価、経費管理の費用、勤怠と給与の人件費が会計の総勘定元帳へ集まり、試算表と決算書になる。販売と生産は既存アプリのため既存システム連携になる。" style="width:100%;height:auto;min-width:min(100%,721px);max-width:880px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAB2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWB2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNB2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shB2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlB2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAB2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="24" font-size="11.5" font-weight="700" fill="var(--accent2)">仕訳の出どころ</text>
  <rect x="24" y="40" width="248" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB2)"/>
  <circle cx="54" cy="67" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.79" stroke-linejoin="round"><path d="M48.8416,59.064 h6.7456000000000005 l3.5711999999999997,3.5711999999999997 v12.3008 h-10.3168 Z"/><path d="M51.2224,67.3968 h5.5552"/><path d="M51.2224,70.5712 h5.5552"/></g>
  <text x="80" y="64" font-size="13" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="80" y="81" font-size="9.5" fill="var(--muted)">売上計上</text>
  <rect x="188" y="57" width="72" height="20" rx="10" fill="color-mix(in srgb,var(--accent2) 14%,transparent)" stroke="var(--accent2)"/>
  <text x="224.0" y="71" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">既存アプリ</text>
  <path d="M280,67 C340,67 340,190 396,190" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".8" marker-end="url(#arB2)"/>
  <rect x="24" y="106" width="248" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shB2)"/>
  <circle cx="54" cy="133" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.79" stroke-linecap="round"><rect x="48.2464" y="127.2464" width="11.5072" height="11.5072" rx="1.7855999999999999"/><rect x="51.6192" y="130.6192" width="4.7616" height="4.7616" rx="0.7936"/><path d="M51.024,127.2464 V124.66720000000001"/><path d="M51.024,138.7536 V141.3328"/><path d="M48.2464,130.024 H45.6672"/><path d="M59.7536,130.024 H62.3328"/><path d="M54,127.2464 V124.66720000000001"/><path d="M54,138.7536 V141.3328"/><path d="M48.2464,133 H45.6672"/><path d="M59.7536,133 H62.3328"/><path d="M56.976,127.2464 V124.66720000000001"/><path d="M56.976,138.7536 V141.3328"/><path d="M48.2464,135.976 H45.6672"/><path d="M59.7536,135.976 H62.3328"/></g>
  <text x="80" y="130" font-size="13" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="80" y="147" font-size="9.5" fill="var(--muted)">原価計上</text>
  <rect x="188" y="123" width="72" height="20" rx="10" fill="color-mix(in srgb,var(--accent2) 14%,transparent)" stroke="var(--accent2)"/>
  <text x="224.0" y="137" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">既存アプリ</text>
  <path d="M280,133 C340,133 340,190 396,190" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".8" marker-end="url(#arB2)"/>
  <rect x="24" y="172" width="248" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shB2)"/>
  <circle cx="54" cy="199" r="16" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="1.79" stroke-linejoin="round"><path d="M48.8416,191.064 h6.7456000000000005 l3.5711999999999997,3.5711999999999997 v12.3008 h-10.3168 Z"/><path d="M51.2224,199.3968 h5.5552"/><path d="M51.2224,202.5712 h5.5552"/></g>
  <text x="80" y="196" font-size="13" font-weight="700" fill="var(--text)">経費管理</text>
  <text x="80" y="213" font-size="9.5" fill="var(--muted)">費用計上</text>
  <rect x="202" y="189" width="58" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 14%,transparent)" stroke="var(--accent)"/>
  <text x="231.0" y="203" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">新規</text>
  <path d="M280,199 C340,199 340,190 396,190" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".8" marker-end="url(#arB2)"/>
  <rect x="24" y="238" width="248" height="54" rx="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" filter="url(#shB2)"/>
  <circle cx="54" cy="265" r="16" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.18" stroke-linecap="round"><circle cx="54" cy="260.8336" r="3.3728000000000002"/><path d="M47.8496,272.1424 a6.1504,5.7536 0 0 1 12.3008,0"/></g>
  <text x="80" y="262" font-size="13" font-weight="700" fill="var(--text)">勤怠 → 給与</text>
  <text x="80" y="279" font-size="9.5" fill="var(--muted)">人件費</text>
  <rect x="202" y="255" width="58" height="20" rx="10" fill="color-mix(in srgb,var(--accent) 14%,transparent)" stroke="var(--accent)"/>
  <text x="231.0" y="269" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent)">新規</text>
  <path d="M280,265 C340,265 340,190 396,190" fill="none" stroke="var(--muted)" stroke-width="1.6" opacity=".8" marker-end="url(#arB2)"/>
  <rect x="404" y="150" width="212" height="80" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6" filter="url(#shlB2)"/>
  <circle cx="440" cy="190" r="20" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.23"><ellipse cx="440" cy="183.8" rx="8.184000000000001" ry="3.224"/><path d="M431.816,183.8 v12.4 a8.184000000000001,3.224 0 0 0 16.368000000000002,0 v-12.4"/><path d="M431.816,190 a8.184000000000001,3.224 0 0 0 16.368000000000002,0"/></g>
  <text x="470" y="184" font-size="15" font-weight="700" fill="var(--text)">会計（GL）</text>
  <text x="470" y="203" font-size="10" fill="var(--muted)">総勘定元帳</text>
  <text x="470" y="219" font-size="10" fill="var(--muted)">追記のみ・締めでロック</text>
  <line x1="620" y1="190" x2="656" y2="190" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arB2)"/>
  <rect x="664" y="150" width="190" height="38" rx="10" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="680" y="167" font-size="12" font-weight="700" fill="var(--text)">試算表</text>
  <text x="680" y="181" font-size="9.5" fill="var(--muted)">締めた結果</text>
  <rect x="664" y="196" width="190" height="38" rx="10" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="680" y="213" font-size="12" font-weight="700" fill="var(--text)">決算書</text>
  <text x="680" y="227" font-size="9.5" fill="var(--muted)">年度の確定</text>
  <rect x="24" y="306" width="830" height="34" rx="10" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 5"/>
  <text x="40" y="327" font-size="10.5" fill="var(--text)">販売管理・生産管理は既存アプリ。会計へ渡す仕訳の IF は「モジュール間」ではなく「既存システム連携」になる（Q-30）</text>
</svg>

<!-- /diagram:b-02 -->

既存アプリから仕訳を受け取る場合、**モジュール間 IF（外部 IF 一覧の A 系）が内部ではなく
既存システム連携**になる。外部 IF 一覧の見直しが必要だ。

---

## 5. 用語（業務用語 ↔ 技術用語）

| 業務用語 | 技術的には | 注意 |
|---|---|---|
| 伝票 | 1 件のトランザクション記録 | 「伝票」は紙を指すこともある |
| 計上する | 会計記録（仕訳）を作る | 「入力した」とは別。計上日が重要 |
| 締める | 対象期間を変更不可にする | 単なるフラグではなくロック処理 |
| マスタ | 参照される基準データ | 更新頻度が低いだけで、不変ではない |
| トランザクション | 日々発生する取引データ | DB の「トランザクション」とは別の意味 |
| モジュール | 業務領域ごとの機能のまとまり | デプロイ単位とは限らない |
| 基幹システム | 止まると業務が止まるシステム | ERP とほぼ同義で使われる |

> **「トランザクション」は業務用語と技術用語で意味が違う。** 会話が噛み合わない
> 典型なので、どちらの意味かを明示すること。

---

## 6. 出典

| 内容 | 出典 |
|---|---|
| GrowthNow の対象モジュール | ブループリント「Growth Now 全体イメージ図」（2026.8.21）。**画像 PDF を目視で読み取ったもの** |
| 対立する要求の指摘 | [プログラム計画 §3.1](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) |

**本トピックの ERP 一般論は、外部の一次情報を取得して書いたものではない。**
モデルの知識に基づく説明であり、**教科書や規格と突き合わせていない**（[確認事項一覧](../verification-items.md) の LB-01-2）。

