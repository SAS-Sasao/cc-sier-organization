# ERP 入門 — 学習ロードマップ

### 文書の立ち位置

左から右へ段階が進む。矢印は、枠の中の文書をまとめて次へ渡す流れ。太い枠がこの文書で、ほかの文書は名前を押すと開く。

<!-- diagram:o-01 -->

<svg viewBox="0 -28 1084 690" class="fit" data-name="14" role="img" aria-label="文書の立ち位置。左から、入力と計画、事前整理で作る設計の文書、要件定義から先の文書。下はどの段階でも使う文書。太い枠がこの文書" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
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
  <text x="392" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">事前整理</text>
  <text x="859.5" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">要件定義</text>
  <text x="1012" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">概要設計</text>
  <text x="218" y="64" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">事前整理で作る設計の文書</text>
  <text x="228" y="96" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">ERP 製品</text>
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
  <text x="228" y="238" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">AI 駆動開発</text>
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
  <text x="12" y="163" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">入力と計画</text>
  <rect x="10" y="177" width="150" height="46" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="196" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GrowthNow</text>
  <text x="19" y="214" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ブループリント</text>
  <rect x="10" y="253" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プログラム計画</text>
  <a href="../pre-project-plan.html"><title>事前整理の計画を開く</title>
  <rect x="10" y="317" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="339" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">事前整理の計画</text>
  </a>
  <text x="808" y="219" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">要件定義から先の文書</text>
  <rect x="806" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="815" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">要件定義書</text>
  <rect x="958" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="967" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">概要設計書</text>
  <text x="808" y="307" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どちらも 2 月の PJ 開始の後に書く</text>
  <text x="12" y="513" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">PJ 運営</text>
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
  <text x="12" y="597" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">学習</text>
  <text x="12" y="614" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どの段階でも読む</text>
  <rect x="150" y="554" width="135.36" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="159" y="573" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">学習ロードマップ</text>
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

**受ける物・渡す物**: 決まった相手は無い。どの段階でも読む。

<!-- /diagram:o-01 -->

---

**目的**: ERP を初めて扱う人が、業務側でもエンジニア側でも、自分の立場で読む頁と順番を選ぶための頁である。

**背景**: 普通の ERP 入門は、歴史 → 製品比較 → モジュール紹介の順に、導入する側の視点で、網羅を目的に書かれている。この資料は GrowthNow（データドリブン ERP）を**作って売る側の視点**で書き、要件定義に使えることを目的にする。

**伝えること**:

1. 頁は、GrowthNow で決めること（未決事項）の期限から逆算した順に並ぶ
2. どの頁も同じ 6 章で、本題は 4 章「データドリブンな ERP を作る立場からの論点」である
3. 要件定義に使うなら、4 章だけを通しで読むのが早い

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §1 | 決めることと、その前に要る知識 |
| §2.1 | 6 つの部の内容・位置づけ・状態 |
| §2.2 | 第 1 部（ERP の土台と競合）の 6 頁 |
| §2.3 | 第 3 部（生産管理）の 4 頁 |
| §2.4 | 第 6 部（横断テーマ）の 2 頁 |
| §3 | 6 章それぞれの中身 |
| §4 | 立場ごとの読む順 |

---

## 1. なぜこの順序なのか

**一般的な入門順（歴史 → 会計 → 販売 → 購買 → 生産 → 人事）では、早い期限に間に合わない。** そのため、先に決めるものから読む構成にした。次の表は期限の早い順で、期限の日付は [未決事項台帳](../open-questions.md) §1.1 にある。

| 決めること | 前提の知識 |
|---|---|
| 「全データを保有」の持ち方（Q-02） | 会計の記録構造、マルチテナント |
| マルチテナントの分離水準（Q-03） | マルチテナント |
| 電帳法・インボイスの対応水準（Q-04） | 法令要件 |
| 人事マスタの履歴（Q-05） | マスタと履歴 |
| 「BI 不要」の水準（Q-06） | 分析と指標 |
| 会計の正しさの担保（Q-18） | 会計の基本、統制 |

第 1 部のあとは、重点の販売管理・生産管理に進む（§2）。

---

## 2. 全体の構成

### 2.1 部の構成

**6 つの部に分けた。いま頁があるのは、第 1 部・第 3 部・第 6 部である。**

凡例 — ◎ この資料の読み手が受け持つ範囲（重点の部） / ○ 受け持たないが連携する相手。**同じ深さで学ぶ**

| 部 | 内容 | 位置づけ | 想定本数 | 状態 |
|---|---|---|---|---|
| 第 1 部 | **ERP の土台と競合** — 統合・会計・マスタと履歴・法令・マルチテナント・競合 | どの担当でも要る土台 | 6 | 作成中 |
| **第 2 部** | **販売管理** — 受注・出荷・請求・入金（O2C）、価格、与信、在庫引当 | ◎ 受け持つ範囲 | 5〜6 | 未着手 |
| **第 3 部** | **生産管理** — 部品表（BOM）、所要量計算（MRP）、工程、原価計算。概論 2 本・業務フロー・用語集はあり。個別の深掘りは未着手 | ◎ 受け持つ範囲 | 5〜6 | 作成中 |
| **第 4 部** | **販売・生産 → 会計の連携** — 売上・原価の仕訳、在庫評価、締めとの関係 | ◎ 受け持つ範囲 | 3〜4 | 未着手 |
| 第 5 部 | HCM・勤怠・経費 — 人事マスタ、勤怠実績、給与計算、人件費が会計へ流れるまで | ○ 渡す・受け取る相手 | 5〜6 | 未着手 |
| 第 6 部 | 店舗管理 ／ 分析（BI 不要の中身） ／ 拡張 ／ 移行 ／ メタデータハブ ／ エージェントのためのデータ基盤 | ◎ / ○ 製品全体の横断テーマ | 5〜6 | 作成中 |

合計 **29〜34 本**を想定するが、**見積もりであって確約ではない**。

第 2〜4 部は受け持つ範囲で、要件定義と設計を書く。

**○ は「軽く触れる」ではない。** 連携先の仕組みを知らないと、販売管理から会計へ渡す仕訳も、勤怠から給与への受け渡しも設計できない。
GrowthNow は「全業務アプリ＋全データを保有」を掲げる製品である。受け持つ範囲だけを知っていても、統合されたデータモデルの議論に参加できない。

> **第 1 部に会計を入れている理由。** 販売管理も生産管理も、**最後は会計に落ちる**。
> 売上計上・原価計上の意味が分からないまま販売管理の要件は書けない。
> [ERP 入門「会計の基本」](02-kaikei.md) は、重点の部の前提として読むこと。

**番号の付け方**: 十の位が部を表す（第 1 部は 01〜06、第 2 部は 20 番台、第 3 部は 30 番台）。
あとから書いた部を間に挟んでも、ファイル名の順が読む順になるようにするためである。

### 2.2 第 1 部 — ERP の土台と競合

| # | トピック | 何が分かるか | 状態 |
|---|---|---|---|
| 01 | [ERP とは何か](01-erp-toha.md) | 「統合」とは具体的に何を統合するのか | 作成中 |
| 02 | [会計の基本](02-kaikei.md) | 仕訳・締め・監査証跡。ERP の背骨 | 作成中 |
| 03 | [マスタと履歴](03-master-rireki.md) | 「いつ時点の情報か」を持つ設計 | 作成中 |
| 04 | [インボイス制度と電子帳簿保存法](04-invoice-denchoho.md) | 法令がデータモデルに課す要件 | 作成中 |
| 05 | [全データ保有とマルチテナント](05-data-tenant.md) | GrowthNow の中核主張と、その難しさ | 作成中 |
| 06 | [世の中の ERP と GrowthNow の差別化](06-erp-landscape.md) | 競合の分類と、どこで勝てるのか | 作成中 |

### 2.3 第 3 部 — 生産管理

| # | トピック | 何が分かるか | 状態 |
|---|---|---|---|
| 30 | [生産管理の業務](30-seisan-gyomu.md) | 生産管理とは何をする仕事か。生産形態で仕事がどう変わるか | 作成中 |
| 31 | [生産管理システムに必要な機能](31-seisan-kinou.md) | 4 段・14 機能の全体と、部品表・所要量計算・製造指図・実績・原価の中身 | 作成中 |
| 32 | [生産管理の業務フロー](32-seisan-flow.md) | だれが・いつ・何をするか。9 つの立場と 26 工程、月・週・日・随時の周期 | 作成中 |
| 33 | [生産管理の用語集](33-seisan-yogo.md) | 生産管理の言葉 159 語を、場面ごとに初学者向けに解説。索引つき | 作成中 |

読む順は第 2 部のあとを想定するが、**生産管理の 4 本は第 2 部を読んでいなくても読める**。
言葉が分からなくなったら、先に [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) を開くこと。

### 2.4 第 6 部 — 横断テーマ

| # | トピック | 何が分かるか | 状態 |
|---|---|---|---|
| 60 | [メタデータハブ入門](60-metadata-hub.md) | データの「ありか・意味・使い方」を 1 か所に集める仕組み。AWS Glue Data Catalog と、Claude Code が根拠つきで集計するデモ（re:Invent 2026 ANT313 の記事を読む） | 作成中 |
| 61 | [エージェントのためのデータ基盤](61-agent-data-platform.md) | AI エージェントが使いやすいデータ基盤とは何か。AWS が発表したデータベース・分析・ビジネスの文脈の 3 分野の機能（多くはプレビュー）と、GrowthNow で当たる場所（筆者の考え）。AWS ブログ 2026-12-15 の記事を読む | 作成中 |

メタデータハブ入門は [データの意味の管理](../architecture/13-data-meaning.md) と [Aurora と Glue への反映](../architecture/16-aurora-glue.md) の前提知識である。

---

## 3. 各トピックの構成

**一般論と本案件を繋ぐのは、4 章である。**

| 章 | 内容 |
|---|---|
| 1 | ひとことで（要点は、頁の冒頭の「伝えること」にある） |
| 2 | **業務の視点** — 現場で何が起きているか |
| 3 | **エンジニアの視点** — システムとしてどう実現するか |
| 4 | **データドリブンな ERP を作る立場からの論点** ★本資料の主目的 |
| 5 | 用語（業務用語 ↔ 技術用語の対応） |
| 6 | 出典 |

各トピックで確認していないことは、[確認事項一覧](../verification-items.md) に文書ごとにまとめている。

---

## 4. 読み方

| あなたの立場 | 読む順 |
|---|---|
| 業務側 | 各トピックの冒頭 → §1 → §2 → §4 |
| エンジニア側 | 各トピックの冒頭 → §1 → §3 → §4 |
| 要件定義に使う | **§4 だけ**を、「ERP とは何か」から順に |

**用語が分からなくなったら、各トピックの §5（用語）に戻ること。** 業務用語と技術用語が 1 対 1 で対応しない
ことが多く、ここが最初の詰まりどころである。生産管理の 4 本の言葉は、[ERP 入門「生産管理の用語集」](33-seisan-yogo.md) にまとめてある。

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 学習ロードマップ |
| 文書 ID | **LB-00** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | ERP を初めて扱う人（業務・エンジニア両方） |
| 立場 | **GrowthNow を作る側**から見て必要な範囲に絞る |
| 担当の中心 | **販売管理・生産管理**（既存アプリのブラッシュアップ含む） |
| 学習対象 | **販売管理・生産管理と、会計・HCM・勤怠・経費の両方**。担当の濃淡はあるが、学習内容は削らない |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [未決事項台帳](../open-questions.md) / [要件定義の成果物一覧](../requirements-deliverables.md) |
