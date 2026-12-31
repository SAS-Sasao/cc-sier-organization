# 06 — 世の中の ERP と GrowthNow の差別化

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-06** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | A-3 |
| 対象 | 初学者（業務・エンジニア両方） |
| 根拠 | **Microsoft 公式の価格ページを curl で取得**（§6）。他社価格は未確認（確認事項一覧の LB-06-4） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [学習ロードマップ](00-curriculum.md) / [ERP とは何か](01-erp-toha.md) |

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
  <rect x="379.88" y="586" width="283.598" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="388.88" y="605" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">世の中の ERP と GrowthNow の差別化</text>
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

**この文書で受け持つ成果物**: 「A-3 競合比較表」。

<!-- /diagram:o-01 -->

---

## 1. ひとことで

**GrowthNow が戦う土俵には、すでに強い製品が並んでいる。**

だから差別化は「統合している」ことでは作れない。統合は大手がとっくにやっているためだ。
**どこで勝つのかを、競合が持っていないものから定義する**必要がある。

---

## 2. 業務の視点 — ERP まわりの製品は 4 種類に分かれる

「ERP」と呼ばれる製品は 1 種類ではない。**土俵が違うものを同じ表で比べると判断を誤る。**

### 2.1 A — グローバル統合型

| 製品 | 特徴 |
|---|---|
| SAP S/4HANA | 大企業向けの代表格。業務を製品の型に合わせる前提が強い |
| Oracle Fusion / NetSuite | NetSuite は中堅向けクラウド |
| **Microsoft Dynamics 365（D365）** | **ブループリントが比較対象に挙げている製品**。下記 §2.1.1 |

**導入にコンサルが入るのが当たり前**の領域だ。製品代より導入費のほうが大きくなることもある。

#### 2.1.1 D365 Business Central の中身

Microsoft Learn（公式）には次のように書かれている。

> Business Central provides functionality for common business processes in
> **small and medium-sized companies**, mainly within **wholesale and professional services**.
> However, more complex processes, such as **assembly, manufacturing, service, and directed
> warehouse management** are also supported.

**中小企業向け**で、主たる対象は**卸売と専門サービス**。そのうえで**組立・製造・サービス・
指図式倉庫管理**にも対応している、という位置づけだ。

公式に挙げられている業務領域は次のとおり。

| 領域 | 内容（公式の記述より） |
|---|---|
| Finance | 支払・入金、資金繰り、収益の繰延、年度末決算、固定資産 |
| Financial Business Intelligence | 予算・勘定スケジュール・分析ビューによる業績把握 |
| Sales | 見積・受注・返品・得意先、直送 |
| Purchasing | 請求・発注・返品・仕入先 |
| Inventory | 品目登録・分類・在庫調整・**在庫原価計算** |
| Project Management | プロジェクト、資源スケジュール、予算、進捗、工数 |
| Fixed Assets | 固定資産、定期償却、保守費用 |
| Relationship Management | 営業活動の管理（CRM 相当） |
| **Human Resources** | **従業員の記録と、分析目的の欠勤登録** |
| Planning | 生産オペレーションの計画 |
| Assembly Management | 品目を組み合わせてキットにする |
| **Manufacturing** | 製造資源と能力、工程スケジュール、部品の引き当て、製造実行 |
| Warehouse Management | 入出荷の流れ |
| Service Management | サービスコール、サービスオーダー、修理部品 |
| Workflow | 承認を含む業務フロー |
| Exchanging Data Electronically | 電子文書の送受信、銀行ファイルの入出力、為替レート更新 |

> **注目すべきは Human Resources の記述だ。** 「従業員の記録」と「欠勤登録」であり、
> **給与計算は含まれていない。** 勤怠管理の記載もない。
> 日本の給与計算・年末調整は、海外製 ERP が標準では持たない領域だ。
> これは §4.6 の差別化に効く。

### 2.2 B — 国産統合型

GRANDIT / OBIC7 / Biz∫ / GLOVIA / SuperStream-NX / ProActive など。

**日本の商習慣と法令に最初から合っている**のが強みだ。締め・手形・源泉・年末調整といった、
グローバル製品が苦手とする部分を標準で持つ。

### 2.3 B' — 国産クラウド ERP（業種特化型）— **GEN**

[GEN（ジェン）](https://www.gen-square.com/) は GEN株式会社のクラウド ERP だ。
**ここが最も重要な比較相手になる。** 理由は §4.1 で述べる。

| 項目 | 内容（公式サイトより） |
|---|---|
| 中核の機能 | [販売管理](https://www.gen-square.com/) ／ 在庫管理 ／ [生産管理](https://www.gen-square.com/seisan/) |
| 対象 | 中小企業。**業種別に 9 エディション** |
| 価格 | **月額 23,500 円〜**（GEN TRADING の場合・税別・GMSP 除く）。ユーザー数に応じた課金 |
| 実績 | 「バックオフィス支援 20 年の知見」 |
| 補助金 | 「デジタル化・AI導入補助金2026」の対象ツール |

**業種別エディション（9 種）**

| エディション | 対象 |
|---|---|
| GEN FINSIGHT SUITE | 経営企画向け。**「データドリブン経営を目指す製造業のためのインテリジェント ERP」** |
| GEN CRAFTSMAN PRO | 本格的な製造業向け。精密なスケジューリング・工程設計・山崩し |
| GEN CRAFTSMAN | 工場向け |
| GEN PRODUCTS | メーカー向け |
| GEN TRADING | 商社向け |
| GEN WEAR | アパレル向け |
| GEN KITCHEN | 化粧品・食品向け |
| GEN PROJECTS | クリエイティブ向け |
| GEN SUBSCRIBE | サブスク向け |

**生産管理の実装内容**（[公式ページ](https://www.gen-square.com/seisan/)より）

| 機能 | 内容 |
|---|---|
| **MRP エンジン標準搭載** | 内示受注・確定受注を工程／仕入先／外製先ごとに振り分け、オーダーを自動生成。**製番管理とのハイブリッド運用も可能** |
| 進捗・工程管理 | どの部署からも最新の進捗にアクセスできる |
| **高度な原価管理** | 品目別原価に加え、**工場間接費・設備償却の按分（間接費配賦）**に対応 |
| QR／バーコード | ピッキングリスト等に印字。帳票は PDF・Excel 出力、直接メール送信 |
| 連携 | **会計／EDI／EC の取り込みがワンクリック**。フォーマット変換機能。オプションで WEB-EDI |
| **BOOST 機能群（ノーコード）** | **帳票編集・画面構成・項目追加・計算式の追加をノーコードで実装できる** |
| API | 公開済み。スプレッドシート連携あり |
| **GEN DISCOVERY** | サブスクの制約を超え、**専有環境を所有できるオーナー制度** |

### 2.4 C — 業務特化クラウド

| 領域 | 例 |
|---|---|
| 会計 | freee / マネーフォワード クラウド / 奉行クラウド |
| 人事・労務 | SmartHR / ジョブカン / GENERALIST |

**1 領域に絞って安く速く**が特徴だ。統合はしておらず、必要なら API でつなぐ。

### 2.5 D — 業務アプリ基盤（ノーコード）

kintone / Microsoft Power Platform など。**ERP ではない。**
顧客が自分で業務アプリを作る基盤で、ブループリントの「キントーン化」が指しているのはここだ。

### 2.6 よくある誤解 — M365 は ERP ではない

| | 中身 | ERP か |
|---|---|---|
| **Microsoft 365（M365）** | Office / Teams / SharePoint / Power Platform | **いいえ**。業務基盤であって ERP ではない |
| **Dynamics 365（D365）** | 財務・販売・在庫・製造・CRM | **はい**。ブループリントの比較対象 |

**名前が 1 文字違いで中身が別物だ。** 社内の議論で混ざりやすいので、
「M365」と言われたら Office 側のことか D365 のことかを確認すること。

---

## 3. エンジニアの視点 — 比較すべき軸

機能の多さで比べても差が出ない。**作る側が気にすべき軸**は次のとおり。

| 軸 | 何を見るか | GrowthNow に効く理由 |
|---|---|---|
| **拡張の方式** | アドオン / ノーコード / API のどれで広げるか | Q-01（改修の線引き）そのもの |
| **データの開放度** | 顧客が自分のデータに自由に触れるか | 「全データを保有」の価値はここで決まる |
| テナント方式 | 共有か分離か | Q-03（マルチテナントの分離水準）そのもの |
| **導入の重さ** | コンサルが要るか、自分で始められるか | 「コンサル不要」の主張が立つかどうか |
| 法令対応の供給 | ベンダーが改正に追随するか | 国産の強みが出る軸 |
| 単価 | ユーザーあたり月額 | §4.2 |

---

## 4. GrowthNow の差別化 — 主張を 1 つずつ検証する

### 4.0 3 製品の機能カバー範囲

<!-- diagram:y-04 -->

<svg viewBox="0 0 668 778" role="img" aria-label="D365 Business Central、GEN、GrowthNow の機能カバー範囲の比較表。22 領域について、公式に記載が確認できたもの、上位プランのみのもの、確認できていないもの、記載がないものを区別して示している。" style="width:100%;height:auto;min-width:min(100%,547px);max-width:668px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arY4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAY4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWY4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNY4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shY4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlY4" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAY4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="24" y="26" font-size="12.5" font-weight="700" fill="var(--text)">機能カバー範囲の比較</text>
  <text x="24" y="44" font-size="10" fill="var(--muted)">公式に記載が確認できたものだけ ✓ にしている。? は確認できていないという意味で、無いという意味ではない</text>
  <rect x="236" y="60" width="130" height="30" rx="7" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1"/>
  <text x="301.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">D365 BC</text>
  <text x="301.0" y="88" text-anchor="middle" font-size="8.5" fill="var(--muted)">Microsoft Learn</text>
  <rect x="372" y="60" width="130" height="30" rx="7" fill="var(--bg4)" stroke="var(--border2)" stroke-width="1"/>
  <text x="437.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">GEN</text>
  <text x="437.0" y="88" text-anchor="middle" font-size="8.5" fill="var(--muted)">公式サイト</text>
  <rect x="508" y="60" width="130" height="30" rx="7" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="573.0" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="573.0" y="88" text-anchor="middle" font-size="8.5" fill="var(--muted)">ブループリント / 想定</text>
  <rect x="24" y="92" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="109" font-size="11" fill="var(--text)">会計・財務</text>
  <circle cx="301.0" cy="104.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="109" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="104.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="109" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="104.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="109" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="134" font-size="11" fill="var(--text)">固定資産</text>
  <circle cx="301.0" cy="129.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="134" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="129.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="134" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="129.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="134" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="142" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="159" font-size="11" fill="var(--text)">販売</text>
  <circle cx="301.0" cy="154.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="159" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="154.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="159" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="154.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="159" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="184" font-size="11" fill="var(--text)">購買</text>
  <circle cx="301.0" cy="179.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="179.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="179.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="184" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="192" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="209" font-size="11" fill="var(--text)">在庫</text>
  <circle cx="301.0" cy="204.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="209" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="204.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="209" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="204.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="209" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <text x="32" y="234" font-size="11" fill="var(--text)">倉庫管理</text>
  <circle cx="301.0" cy="229.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="234" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="229.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="234" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="229.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="234" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="242" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="259" font-size="11" fill="var(--text)">生産・製造</text>
  <circle cx="301.0" cy="254.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="259" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">P</text>
  <circle cx="437.0" cy="254.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="259" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="254.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="259" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="284" font-size="11" fill="var(--text)">所要量計画（MRP）</text>
  <circle cx="301.0" cy="279.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="279.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="279.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="284" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="292" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="309" font-size="11" fill="var(--text)">原価・間接費配賦</text>
  <circle cx="301.0" cy="304.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="309" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="304.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="309" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="304.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="309" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <text x="32" y="334" font-size="11" fill="var(--text)">プロジェクト管理</text>
  <circle cx="301.0" cy="329.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="334" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="329.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="334" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="329.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="573.0" y="334" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <rect x="24" y="342" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="359" font-size="11" fill="var(--text)">人事（記録）</text>
  <circle cx="301.0" cy="354.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="359" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="354.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="359" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="354.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="359" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="384" font-size="11" fill="var(--text)">勤怠</text>
  <circle cx="301.0" cy="379.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="301.0" y="384" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <circle cx="437.0" cy="379.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="384" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="379.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="384" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <rect x="24" y="392" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="409" font-size="11" fill="var(--text)">給与計算</text>
  <circle cx="301.0" cy="404.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="301.0" y="409" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <circle cx="437.0" cy="404.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="409" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="404.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="409" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="434" font-size="11" fill="var(--text)">経費精算</text>
  <circle cx="301.0" cy="429.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="301.0" y="434" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="437.0" cy="429.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="434" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="429.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="434" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <rect x="24" y="442" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="459" font-size="11" fill="var(--text)">CRM・顧客管理</text>
  <circle cx="301.0" cy="454.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="459" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="454.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="459" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="454.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="573.0" y="459" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <text x="32" y="484" font-size="11" fill="var(--text)">組み込み分析</text>
  <circle cx="301.0" cy="479.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="484" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="479.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="484" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="479.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="484" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <rect x="24" y="492" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="509" font-size="11" fill="var(--text)">ノーコード拡張</text>
  <circle cx="301.0" cy="504.5" r="9" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width="1.3"/>
  <text x="301.0" y="509" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">△</text>
  <circle cx="437.0" cy="504.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="509" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="504.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="573.0" y="509" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <text x="32" y="534" font-size="11" fill="var(--text)">API 公開</text>
  <circle cx="301.0" cy="529.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="534" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="529.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="534" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="529.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="534" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="542" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="559" font-size="11" fill="var(--text)">ワークフロー・承認</text>
  <circle cx="301.0" cy="554.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="559" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="554.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="437.0" y="559" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="573.0" cy="554.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="559" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <text x="32" y="584" font-size="11" fill="var(--text)">EDI・電子データ交換</text>
  <circle cx="301.0" cy="579.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="301.0" y="584" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="437.0" cy="579.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="584" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="579.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="584" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <rect x="24" y="592" width="614" height="25" fill="color-mix(in srgb,var(--bg3) 60%,transparent)"/>
  <text x="32" y="609" font-size="11" fill="var(--text)">専有環境の選択</text>
  <circle cx="301.0" cy="604.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="301.0" y="609" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <circle cx="437.0" cy="604.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="609" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="604.5" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="573.0" y="609" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--muted)">?</text>
  <text x="32" y="634" font-size="11" fill="var(--text)">業種別エディション</text>
  <circle cx="301.0" cy="629.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="301.0" y="634" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <circle cx="437.0" cy="629.5" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="437.0" y="634" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">✓</text>
  <circle cx="573.0" cy="629.5" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="573.0" y="634" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">—</text>
  <circle cx="33" cy="658" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="33" y="662" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ok)">✓</text>
  <text x="48" y="662" font-size="10" fill="var(--muted)">公式に記載あり</text>
  <circle cx="145" cy="658" r="9" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.3"/>
  <text x="145" y="662" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ok)">P</text>
  <text x="160" y="662" font-size="10" fill="var(--muted)">上位プランのみ（BC は Premium）</text>
  <circle cx="348.6" cy="658" r="9" fill="color-mix(in srgb,var(--warn) 16%,transparent)" stroke="var(--warn)" stroke-width="1.3"/>
  <text x="348.6" y="662" text-anchor="middle" font-size="10" font-weight="700" fill="var(--warn)">△</text>
  <text x="363.6" y="662" font-size="10" fill="var(--muted)">別製品で可（Power Platform）</text>
  <circle cx="33" cy="680" r="9" fill="color-mix(in srgb,var(--muted) 16%,transparent)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="33" y="684" text-anchor="middle" font-size="10" font-weight="700" fill="var(--muted)">?</text>
  <text x="48" y="684" font-size="10" fill="var(--muted)">確認できていない</text>
  <circle cx="155" cy="680" r="9" fill="color-mix(in srgb,var(--ng) 16%,transparent)" stroke="var(--ng)" stroke-width="1.3"/>
  <text x="155" y="684" text-anchor="middle" font-size="10" font-weight="700" fill="var(--ng)">—</text>
  <text x="170" y="684" font-size="10" fill="var(--muted)">記載なし</text>
  <rect x="24" y="702" width="620" height="54" rx="10" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="40" y="722" font-size="11" font-weight="700" fill="var(--text)">読み取れること: D365 BC は範囲が最も広い。だが<tspan fill="var(--accent2)">勤怠と給与計算は持たない</tspan>（人事は記録が中心）</text>
  <text x="40" y="742" font-size="10.5" fill="var(--muted)">GEN も人事まわりは公式サイトで確認できなかった。GrowthNow の列は ? が多い — <tspan fill="var(--warn)">まだ決めていないということ</tspan></text>
</svg>

<!-- /diagram:y-04 -->

**? は「確認できていない」であって「無い」ではない。** GEN は公式サイト 2 ページ、
GrowthNow はブループリントと想定しか根拠がないため、?（未確認）が多くなっている。

読み取れることは 3 つ。

| # | 読み取り |
|---|---|
| 1 | **D365 BC の範囲が最も広い。** 固定資産・プロジェクト・倉庫・CRM・ワークフローまで標準で持つ |
| 2 | **その D365 BC に、勤怠と給与計算が無い。** 人事は「記録」が中心（§2.1.1） |
| 3 | **GrowthNow の列は ? が多い。** 競合より劣っているのではなく、**まだ決めていない**ということ |

### 4.1 GEN がほぼ同じことを、既に実装している

ブループリントの主張を、§2 の各分類と突き合わせる。

| GrowthNow の主張 | A/B 統合型 | **GEN** | C 特化型 | D ノーコード | 差別化になるか |
|---|---|---|---|---|---|
| 全業務アプリを持つ | ✅ | ✅ | ❌ | ❌ | **ならない** |
| 全データを保有 | ✅ | ✅ | ❌ | ❌ | **ならない** |
| **データドリブン** | 🔶 | **✅ FINSIGHT SUITE が明示** | ❌ | ❌ | **ならない** |
| BI ツール不要 | 🔶 | 🔶 | ❌ | ❌ | 条件つき（§4.3） |
| コンサル不要 | ❌ | 🔶 | ✅ | ✅ | 条件つき（§4.4） |
| **顧客がノーコードで改修** | 🔶 | **✅ BOOST 機能群** | ❌ | ✅ | **ならない**（§4.5） |
| 販売・在庫・生産を持つ | ✅ | **✅** | ❌ | ❌ | **ならない** |
| @8,000 円 | ❌ | 要確認（§4.2） | ✅ | ✅ | **要検証** |

**GEN の存在によって、差別化の候補がほぼ潰れる。**

- 「データドリブン」は **GEN FINSIGHT SUITE が商品名のレベルで名乗っている**
- 「顧客が自由に改修」は **BOOST 機能群として既に実装されている**
- 販売管理・在庫管理・生産管理という**担当領域そのものが、GEN の中核機能**
- マルチテナントの分離（Q-03: マルチテナントの分離水準）についても、**GEN DISCOVERY という専有環境の商品が既にある**

> **これは「似た製品がある」という話ではない。** GrowthNow が差別化として挙げている
> 項目の多くが、**同じ市場の既存製品に実装済み**だということだ。
> 何で勝つのかを、ここから組み直す必要がある。

### 4.2 価格は差別化になる（唯一、数字で確認できた点）

<!-- diagram:y-02 -->

<svg viewBox="0 0 880 470" role="img" aria-label="価格と業務範囲のポジショニング図。縦軸が月額単価、横軸がカバーする業務範囲。Microsoft Dynamics 365 Business Central の 3 プランと、ブループリント記載の現状クラウドサービスおよび GrowthNow の目標価格をプロットしている。" style="width:100%;height:auto;min-width:min(100%,721px);max-width:880px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arY2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAY2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWY2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNY2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shY2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlY2" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAY2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <line x1="92" y1="342" x2="840" y2="342" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="346" text-anchor="end" font-size="10" fill="var(--muted)">0</text>
  <line x1="92" y1="276" x2="840" y2="276" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="280" text-anchor="end" font-size="10" fill="var(--muted)">4,000</text>
  <line x1="92" y1="210" x2="840" y2="210" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="214" text-anchor="end" font-size="10" fill="var(--muted)">8,000</text>
  <line x1="92" y1="145" x2="840" y2="145" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="149" text-anchor="end" font-size="10" fill="var(--muted)">12,000</text>
  <line x1="92" y1="79" x2="840" y2="79" stroke="var(--border2)" stroke-dasharray="3 5" opacity=".7"/>
  <text x="82" y="83" text-anchor="end" font-size="10" fill="var(--muted)">16,000</text>
  <line x1="92" y1="46" x2="92" y2="342" stroke="var(--border2)" stroke-width="1.6"/>
  <line x1="92" y1="342" x2="840" y2="342" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="30" y="28" font-size="11" font-weight="700" fill="var(--accent2)">月額（円 / ユーザー）</text>
  <text x="92" y="368" font-size="11" fill="var(--muted)">狭い</text>
  <text x="840" y="368" text-anchor="end" font-size="11" fill="var(--muted)">全業務</text>
  <text x="466.0" y="370" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent2)">カバーする業務範囲 →</text>
  <rect x="750" y="71" width="82" height="140" fill="color-mix(in srgb,var(--accent2) 12%,transparent)" stroke="var(--accent2)" stroke-dasharray="4 4"/>
  <text x="791" y="141" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent2)">約 1/2</text>
  <circle cx="197" cy="322" r="9" fill="var(--info)" opacity=".9"/>
  <circle cx="197" cy="322" r="15" fill="none" stroke="var(--info)" opacity=".45"/>
  <text x="219" y="290" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">D365 BC</text>
  <text x="219" y="305" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">Team Members</text>
  <text x="219" y="320" text-anchor="start" font-size="9.5" fill="var(--info)">¥1,199／参照・承認・限定更新</text>
  <circle cx="556" cy="145" r="9" fill="var(--accent)" opacity=".9"/>
  <circle cx="556" cy="145" r="15" fill="none" stroke="var(--accent)" opacity=".45"/>
  <text x="534" y="113" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">D365 BC</text>
  <text x="534" y="128" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">Essentials</text>
  <text x="534" y="143" text-anchor="end" font-size="9.5" fill="var(--accent)">¥11,994／財務・営業・業務管理</text>
  <circle cx="735" cy="71" r="9" fill="var(--accent)" opacity=".9"/>
  <circle cx="735" cy="71" r="15" fill="none" stroke="var(--accent)" opacity=".45"/>
  <text x="713" y="39" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">D365 BC</text>
  <text x="713" y="54" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">Premium</text>
  <text x="713" y="69" text-anchor="end" font-size="9.5" fill="var(--accent)">¥16,491／＋サービス管理・製造</text>
  <circle cx="122" cy="335" r="9" fill="var(--muted)" opacity=".9"/>
  <circle cx="122" cy="335" r="15" fill="none" stroke="var(--muted)" opacity=".45"/>
  <text x="144" y="351" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">現状クラウドサービス</text>
  <text x="144" y="366" text-anchor="start" font-size="9.5" fill="var(--muted)">¥400／範囲は未確認</text>
  <circle cx="803" cy="210" r="9" fill="var(--accent2)" opacity=".9"/>
  <circle cx="803" cy="210" r="15" fill="none" stroke="var(--accent2)" opacity=".45"/>
  <text x="781" y="226" text-anchor="end" font-size="11.5" font-weight="700" fill="var(--text)">GrowthNow（目標）</text>
  <text x="781" y="241" text-anchor="end" font-size="9.5" fill="var(--accent2)">¥8,000／全業務アプリ＋全データ</text>
  <rect x="24" y="384" width="832" height="68" rx="11" fill="var(--bg3)" stroke="var(--border2)" stroke-dasharray="6 5"/>
  <text x="40" y="404" font-size="10.5" fill="var(--text)"><tspan font-weight="700">D365 の 3 点</tspan>: Microsoft 公式（日本）の価格ページ。年払い・税別。2026-12-08 取得</text>
  <text x="40" y="422" font-size="10.5" fill="var(--text)"><tspan font-weight="700">現状クラウド / GrowthNow の 2 点</tspan>: ブループリント（画像 PDF の目視読み取り）。<tspan fill="var(--warn)">数値は目標値（D-03）。現状の数字は Q-15 で要確認</tspan></text>
  <text x="40" y="440" font-size="10" fill="var(--warn)">SAP / Oracle / 国産統合型 / 業務特化クラウド / kintone は<tspan font-weight="700">価格を確認していないため非表示</tspan>。推測で点を置かない</text>
</svg>

<!-- /diagram:y-02 -->

Microsoft 公式（日本）の価格は次のとおり（2026-12-08 取得、年払い・税別）。

| プラン | 月額 | 含むもの |
|---|---|---|
| Business Central Team Members | **¥1,199** | 参照・承認・限定的な更新 |
| Business Central Essentials | **¥11,994** | 財務・営業・業務管理 |
| Business Central Premium | **¥16,491** | ＋ **サービス管理・製造** |

**GrowthNow の @8,000 円は、Premium の約 1/2、Essentials の約 2/3。** 価格差は実在する。

**GEN の価格は月額 23,500 円〜**（GEN TRADING の場合・税別・GMSP 除く）。
ただし **ユーザー単価なのか総額の下限なのかが読み取れなかった**。
公式には「ユーザー数に応じた柔軟な課金」とあるため、**基本料金の下限**である可能性が高いものの、
**確認できていないので図にはプロットしていない**（確認事項一覧の LB-06-3）。

単位が総額の下限だとすると、ユーザー数が増えるほど 1 人あたり単価は下がる。
**@8,000 円との比較は、人数を置かないと成立しない。**

> **ブループリントの数字そのものが噛み合っていない。**
> 18 万 Lic × @400 円 × 12 か月 = **8.64 億円/年** で、記載の **6 億円**と 1.44 倍ずれる。
> 6 億から逆算すると単価は **278 円/月**。**120 億（＝6 億 × 20 倍）の根拠がここに依存**しているため、
> 比較に使う前に確定が要る（Q-15: 現状クラウドサービスの数字が噛み合わない）。

> **ブループリントの記載（D365(BC) @20,000 円/月）は公式価格より高め。**
> 税込み・パートナー経由・古い情報のいずれかかもしれないが、**確認していない**（確認事項一覧の LB-06-2）。
> **比較の根拠になる数字なので、どちらを使うかを決める必要がある。**

**製造を含むのは Premium だけ**という点も重要だ。笹尾さんの担当である生産管理は、
**D365 では上位プランの機能**にあたる。ここが直接の比較相手だ。

### 4.3 「BI ツール不要」が差別化になる条件

統合型も標準帳票は持っている。**帳票が出ることは差別化にならない。**

差が出るのは **指標の定義を誰が持つか**だ。

| | 今の一般的な姿 | GrowthNow が狙えること |
|---|---|---|
| 指標の定義 | コンサルや情シスが都度決める | **製品に最初から入っている** |
| 使う人 | 分析が分かる人 | 現場の人 |

**「この数字は何を分母にしているか」を製品が答えられること**が差別化の中身だ。
→ Q-06（「BI ツール不要」の水準と指標定義の持ち主。期限 12/26）はここを決める問いだ。

### 4.4 「コンサル不要」が差別化になる条件

C の業務特化クラウドは、すでにコンサル無しで導入できる。
**「コンサル不要」単体では C と同じ**だ。

GrowthNow が言えるのは「**全業務をカバーしていながら**コンサル不要」であり、
**A・B の統合範囲と、C の導入の軽さを両立する**という主張になる。

ただし次の衝突がある。

> コンサルを不要にするほど、ブループリントの収益源にある
> **「AX コンサルフィー」が減る。** どちらを取るかは事業判断だ（Q-14: @8,000 円を正当化する価値 と関係）。

### 4.5 「AI で顧客が改修」— ノーコード改修は GEN が実装済み

**GEN は BOOST 機能群として、帳票編集・画面構成・項目追加・計算式の追加をノーコードで
提供している。** 汎用のノーコード基盤ではなく、**ERP の中に組み込まれた形**だ。

つまり [全データ保有とマルチテナント](05-data-tenant.md) §4.3 で「差別化の深さを決める」と
書いた線引きは、**GEN が既に引いて商品にしている**ということだ。

| | GEN の BOOST | GrowthNow が狙うもの |
|---|---|---|
| 帳票編集 | ✅ | — |
| 画面構成 | ✅ | — |
| 項目追加 | ✅ | — |
| 計算式追加 | ✅ | — |
| **AI による生成** | 公式サイトでは**確認できず** | ここだけが残る |

**残る差は「ノーコードか、AI か」だけ。** しかもこれは追随される側の差だ。

### 4.6 競合が持っていないもの — ここしか残らない

§4.1〜4.5 を踏まえると、**GEN や統合型大手が持っていないもの**は次の 3 つだけ。

| # | 持っているもの | なぜ真似できないか |
|---|---|---|
| **1** | **既存の販売管理・生産管理アプリ** | 実際に動いている業務資産。**ただし GEN の生産管理と機能で比べられる**（§4.1） |
| **2** | **既存顧客 830 社・18 万ライセンス** | 導入実績と、乗り換えてもらう足がかり（ブループリント記載。Q-15: 現状クラウドサービスの数字 で要確認） |
| **3** | **日本の勤怠・給与計算まで 1 つで持つこと** | **D365 BC は持たない**（人事は記録が中心）。GEN も公式サイトでは確認できなかった |

**2 のほうが強い資産だ。** 1 は GEN の MRP エンジン・原価配賦・BOOST と**正面から機能比較される**
ためで、既存アプリがそれらに劣っていれば資産にならない（Q-29: 既存アプリの中身 で確認する必要がある）。

一方 2 は、**既に自社サービスを使っている顧客**であり、GEN にも大手にも無い接点だ。

**3 が、機能面で唯一はっきりした差だ。**

D365 BC を入れた会社は、勤怠と給与を別製品で揃え、連携を作ることになる。
GrowthNow は「**販売・生産から、勤怠・給与・会計まで 1 つで**」と言える。

> **差別化の組み立て方としては、「全業務アプリ＋全データ保有」や「データドリブン」を
> 前面に出すのは避けたほうがよいと考える。GEN が同じことを言っているためだ。**
>
> 代わりに次の 3 つを軸にするほうが、競合が持っていない条件に立脚できる。
>
> 1. **既存 830 社への到達可能性**（GEN にも大手にも無い接点）
> 2. **安く届けられること**（@8,000 円）
> 3. **販売・生産から日本の勤怠・給与まで 1 つで持つこと**（D365 BC に無い）
>
> ただしこれは**こちらの判断であって、決定ではない**（確認事項一覧の LB-06-8）。

### 4.7 差別化が崩れる条件

| 条件 | 何が起きるか |
|---|---|
| 大手が同価格帯を出す | §4.2 の価格差が消える |
| **GEN が @8,000 円帯を出す** | **価格という最後の差が消える**。GEN は補助金対象でもあり、実質負担はさらに下がりうる |
| 既存 830 社が移らない | §4.6-2 の資産が機能しない（既存顧客をアップセルで移すことは D-16 で決定。移る割合は未確認） |
| 既存アプリを作り直す | §4.6-1 の資産が資産でなくなる（Q-29: 既存アプリの中身 / Q-30: 統合か連携か） |
| 指標定義を製品に載せない | §4.3 が「ただの標準帳票」になる |
| アドオンを自由にしすぎる | 「全データ保有」が成立せず、§4.1 の主張自体が崩れる |

---

## 5. 用語（業務用語 ↔ 技術用語）

| 用語 | 意味 | 注意 |
|---|---|---|
| M365 | Microsoft 365（Office / Teams / Power Platform） | **ERP ではない** |
| D365 | Dynamics 365（ERP / CRM） | ブループリントの比較対象 |
| Business Central（BC） | D365 の中堅企業向け ERP | 製造は Premium のみ |
| ノーコード基盤 | 顧客が自分でアプリを作る土台 | kintone / Power Platform |
| 統合型 ERP | 全業務を 1 製品で覆う形 | A・B が該当 |
| GEN（ジェン） | GEN株式会社のクラウド ERP | **販売・在庫・生産が中核。担当領域と重なる** |
| BOOST 機能群 | GEN のノーコード拡張 | 帳票・画面・項目・計算式を顧客が変えられる |
| MRP | 資材所要量計画 | GEN は標準搭載。製番管理とのハイブリッドも |
| 間接費配賦 | 工場間接費・設備償却を品目へ割り振る | GEN は対応済み |
| 業務特化クラウド | 1 領域に絞った SaaS | C が該当。安く速いが統合しない |
| ライセンス単価 | ユーザーあたりの月額 | プランで大きく違う |

---

## 6. 出典

| 内容 | 出典 | 取得 |
|---|---|---|
| D365 BC の業務領域・機能範囲 | [Business functionality supported by Business Central（Microsoft Learn）](https://learn.microsoft.com/ja-jp/dynamics365/business-central/across-business-functionality) — **curl で取得**（4,441 字抽出） | 2026-12-08 |
| D365 BC の価格 3 点 | [Dynamics 365 Business Central の価格（Microsoft 日本）](https://www.microsoft.com/ja-jp/dynamics-365/products/business-central/pricing) | 2026-12-08 / curl / 9,473 字抽出 |
| ブループリントの数値 | D365(BC) @20,000 円・現状クラウド @400 円・GrowthNow @8,000 円・830 社・18 万 Lic: ブループリント「Growth Now 全体イメージ図」（2026.8.21）。**画像 PDF の目視読み取り** | 2026-12-07 |
| GEN の機能・価格・エディション | [クラウド生産管理システム GEN](https://www.gen-square.com/seisan/) / [GEN 公式トップ](https://www.gen-square.com/) — **curl で取得**（5,382 字 / 3,788 字抽出） | 2026-12-08 |
| その他の製品の分類・特徴 | **一次情報を取得していない**。モデルの知識に基づく記述 | — |

