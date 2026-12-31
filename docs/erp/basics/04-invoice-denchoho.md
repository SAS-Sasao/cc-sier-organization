# 04 — インボイス制度と電子帳簿保存法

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
  <rect x="627.114" y="554" width="236.3" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="636.114" y="573" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">インボイス制度と電子帳簿保存法</text>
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

**渡す物**: 要件定義書へ「B-4 法令要件一覧」。

<!-- /diagram:o-01 -->

---

**目的**: ERP を初めて扱う人が、インボイス制度と電子帳簿保存法が、請求書のデータと保存の仕方に何を求めるかをつかむ頁である。

**背景**: 対応の水準（Q-04）を決める前に読む。制度の説明は国税庁のページに基づく。保存の要件の具体は未確認で、税務の専門家のレビューも受けていない（[確認事項一覧](../verification-items.md) の LB-04-1・7）。

**伝えること**:

1. 仕入れにかかった消費税の控除を受けるには「決まった項目が書かれた書類」を「決まった方法で保存」する必要があり、その両方がそのままシステム要件になる
2. 対応の水準は、最低限・標準・優良の 3 つで考える。どれにするかは未決である
3. 税率と経過措置は、変わる前提で作る

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §2.1〜§2.5 | インボイス制度。納める消費税の計算（図 B-03）、6 つの記載事項、売手と買手の義務、経過措置 |
| §2.6 | 電子帳簿保存法の 3 区分 |
| §3 | データの構造・保存・削除にかかる制約 |
| §4 | GrowthNow で決めること。対応の水準（Q-04）、登録番号の持ち方、法改正への備え |
| §6 | 国税庁の出典（取得日つき）と、未確認の点の番号 |

---

## 1. ひとことで

**この 2 つの制度は、後から足せない種類の要件だ。**
請求書のデータ構造と保存方式に関わるため、データモデルを決める前に方針が要る。

---

## 2. 業務の視点

### 2.1 インボイス制度とは

国税庁の説明は次のとおり。

<!-- 引用 -->
> 令和5年(2023年)10月1日からスタート。税率が複数あっても、事業者の方が消費税を正確に
> 納めていただけるように、消費税の金額等を書いた請求書・領収書等（インボイス）を基に
> 計算する仕組みです。

**図 B-03** 消費税と仕入税額控除。消費税の納付額の計算を、左から右へ引き算で示す。下の書類は支払った分を差し引くための条件である。

<!-- diagram:b-03 -->

<svg viewBox="0 -28 1084 252" class="fit" data-name="14" role="img" aria-label="納付する消費税額の計算。売上時に受け取った消費税から、仕入等で支払った消費税を差し引いた残りを納める。この差し引きが仕入税額控除で、受けるにはインボイスの保存が必要。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aIA3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bIA3" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M517 126 L517 82" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aIA3)"/>
  <rect x="10" y="10" width="280" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="150" y="42" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">売上時に受け取った消費税</text>
  <text x="150" y="59" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">売った分</text>
  <rect x="354" y="10" width="326" height="72" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="517" y="33.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">仕入等で支払った消費税</text>
  <text x="517" y="50.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">買った分。これを差し引くのが</text>
  <text x="517" y="67.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">「仕入税額控除」</text>
  <rect x="744" y="10" width="330" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="909" y="42" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">納付する税額</text>
  <text x="909" y="59" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差し引いた残り</text>
  <text x="322" y="54" text-anchor="middle" font-size="26" font-weight="700" fill="var(--muted)">−</text>
  <text x="712" y="54" text-anchor="middle" font-size="22" font-weight="700" fill="var(--muted)">＝</text>
  <path d="M404.0,126.0 H630.0 V176.0 C573.5,164.0 517.0,188.0 460.5,176.0 S404.0,176.0 404.0,176.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="517" y="145.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">インボイスの保存</text>
  <text x="517" y="162.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">控除を受ける条件</text>
  <text x="527" y="108" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">保存が必要</text>
  <text x="660" y="150" text-anchor="start" font-size="12" font-weight="700" fill="var(--warn)">インボイスが無い仕入れ・経費は、</text>
  <text x="660" y="169" text-anchor="start" font-size="12" font-weight="700" fill="var(--warn)">原則として控除できない（国税庁）</text>
  <text x="10" y="212" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,198.0 H76.0 V214.7 C69.5,208.0 63.0,221.3 56.5,214.7 S50.0,214.7 50.0,214.7 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="212" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">書類</text>
  <rect x="124.0" y="200" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="156" y="212" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">控除される分</text>
  <path d="M246.0 208 L280.0 208" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aIA3)"/>
  <text x="286" y="212" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">控除の条件</text>
</svg>

<!-- /diagram:b-03 -->

国税庁は「インボイスがない仕入れや経費については、原則として、仕入税額控除ができません」と
明記している。

### 2.2 インボイスに必要な記載事項（6 項目）

国税庁の記載をそのまま引く。**これがそのままデータ項目の要件になる。**
右の 2 列は、設計に落としたときの本資料の解釈である。

| # | 記載事項 | 必要なデータ | 設計上の注意 |
|---|---|---|---|
| ① | インボイスの交付先である相手方の氏名または名称 | 取引先マスタ参照 + **発行時点のスナップショット** | 社名変更で過去の請求書が変わってはいけない（[マスタと履歴](03-master-rireki.md)） |
| ② | 売手(自社)の氏名又は名称及び **登録番号** | 自社の登録番号 | テナントごとに異なる。**テナント属性として持つ** |
| ③ | 取引年月日 | 取引日 | 発行日・計上日と別物 |
| ④ | 取引内容(軽減税率の対象品目である旨) | 明細行 + 軽減税率フラグ | 明細ごとに税率が違いうる |
| ⑤ | 10％・8％それぞれの対象となる対価の総額及び **適用税率** | **税率ごとの集計** | 明細から集計する。保存もする |
| ⑥ | 10％・8％それぞれの **消費税額等** | 税率ごとの税額 | **端数処理の方法を決める**（[会計の基本](02-kaikei.md) §3.4） |

> 国税庁は②の登録番号・⑤の適用税率・⑥の消費税額等を「特に注意する項目」としている。
> また **書類の名称は問わない**（請求書に限らず領収書・納品書でもよい）としている。

### 2.3 簡易インボイス

小売業・飲食店業・タクシー業など**不特定多数に販売する業種**は、記載事項の一部を省略できる。

| 省略できるもの | 内容 |
|---|---|
| 宛先（①） | 省略可 |
| 税率・税額（⑤⑥） | **どちらか一方の記載でよい** |

### 2.4 売手・買手それぞれの義務

| 立場 | 義務 |
|---|---|
| **売手** | 事前にインボイス発行事業者の登録が必要。登録すると**課税事業者として消費税の申告が必要**。買手から求められたら**交付しなければならない**。**交付した写しを保存する** |
| **買手** | 仕入税額控除を受けるには、**交付されたインボイスを保存する** |

### 2.5 経過措置

国税庁によれば、**令和13年（2031年）9月末まで**は、インボイスの保存がなくても
仕入税額相当額の一定割合を仕入税額とみなして控除できる経過措置がある。

また、簡易課税制度・2割特例・3割特例を使う場合は、受け取ったインボイスを保存しなくても
仕入税額控除を受けられる。

### 2.6 電子帳簿保存法とは

国税庁の説明は次のとおり。

<!-- 引用 -->
> 電子帳簿保存法は、税務関係帳簿書類のデータ保存を可能とする法律で、同法に基づく各種制度を
> 利用することで、経理のデジタル化が図れます。

制度は **3 区分**。

| 区分 | 対象 |
|---|---|
| 電子帳簿等保存 | 自分が電子で作った帳簿・書類 |
| スキャナ保存 | 紙で受け取った書類をスキャンして保存 |
| **電子取引** | 電子でやり取りした取引情報 |

**とくに重要なのが「電子取引」だ。** 国税庁は次のように書いている。

<!-- 引用 -->
> 取引に関する書類に通常記載される情報（取引情報）を含む電子データをやり取りした場合の、
> 当該データに関する保存義務やその保存方法等についても同法により定められていますので、
> 所得税法・法人税法上の保存義務者となる方は、特に「電子取引」についてご確認ください。

なお「優良な電子帳簿」の要件を満たすと、個人事業者の青色申告特別控除が適用される旨も
記載されている。

---

## 3. エンジニアの視点

### 3.1 データモデルに落ちる要件

§2.2 の 6 項目は、そのままテーブル設計の制約になる。項目ごとの必要なデータと注意は、§2.2 の表の右の 2 列にある。

> **⑤⑥が「税率ごと」である点が設計の肝だ。** 1 枚の請求書に 10% と 8% が混在し、
> それぞれで合計と税額を出す必要がある。合計 1 本だけ持つ設計では要件を満たせない。

### 3.2 保存に関わる設計

| 要素 | 何が要るか |
|---|---|
| 交付した写しの保存（売手） | 発行した PDF / データそのものを保存する。**再生成では不可の可能性**がある（未確認。§6） |
| 受領分の保存（買手） | 受け取ったデータを原本として保存する |
| 電子取引データの保存 | やり取りしたデータの保存義務。**メール添付も対象になりうる** |
| 検索 | 保存したものを後から探せる必要がある（具体の要件は未確認。§6） |

### 3.3 「消せない」が法令側からも来る

[02 会計の基本](02-kaikei.md) で「仕訳は追記専用」と述べたが、
**保存義務は法令からも課される**。設計への含意は次のとおり。

- 削除機能を作る場合、**保存期間内のものは削除できない**制御が要る
- 顧客から「消してほしい」と言われても応じられない場合がある
- テナント解約時のデータ消去ポリシーと**衝突しうる**

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 Q-04 はここで決める

> **電子帳簿保存法・インボイス制度への対応水準は**（Q-04） — 期限 12/19

「対応する / しない」の二択ではない。決めるべきは**水準**だ。

| 水準 | 内容 | 影響 |
|---|---|---|
| 最低限 | 6 記載事項を出力できる | 売手側だけ |
| 標準 | ＋ 受領側の保存・検索に対応 | 買手側の業務が回る |
| 優良 | ＋「優良な電子帳簿」の要件を満たす | 顧客側に税制上の利点 |

**どの水準を掲げるかは営業上の主張にもなる。** ただし各水準の具体要件は未確認である（§6）。

### 4.2 テナントごとに登録番号が違う

②の登録番号は**事業者ごと**だ。マルチテナントでは、
**テナント属性として登録番号を持ち、帳票生成時に正しく差し込む**必要がある。

→ [全データ保有とマルチテナント](05-data-tenant.md) の分離設計に、
「テナント固有の法的識別子」という要素が加わる。

### 4.3 法改正が続く前提で作る

インボイス制度には**経過措置（2031年9月末）**があり、税制改正も毎年ある。

| 作り方 | 改正時に起きること |
|---|---|
| 税率・期限をコードに埋める | 改正のたびに全テナント再リリース |
| **有効期間つきマスタ** | データ更新で対応できる |

[マスタと履歴](03-master-rireki.md) の有効期間つきマスタが、**ここでも効く**。
税率は「いつからいつまで何パーセントか」を持つべきマスタの典型だ。

### 4.4 「全データを保有」と保存義務は噛み合う

保存義務があるということは、**データを持ち続ける正当な理由がある**ということだ。
GrowthNow の「全データを保有」という主張は、法令側の要請と方向が一致する。

ただし **保存しているだけでは要件を満たさない**。形式・検索・訂正削除の記録といった
「どう保存するか」が定められているため、保持しているデータが要件を満たす形かは別問題だ。

---

## 5. 用語（業務用語 ↔ 技術用語）

| 業務用語 | 技術的には | 注意 |
|---|---|---|
| インボイス（適格請求書） | 6 項目を満たす帳票データ | 書類の名称は問わない |
| 登録番号 | 事業者の識別子（テナント属性） | 顧客ごとに異なる |
| 仕入税額控除 | 納税額の計算ロジック | インボイスの保存が前提 |
| 軽減税率 | 明細行の税率区分 | 1 枚に複数税率が混在する |
| 簡易インボイス | 記載事項を一部省略した形式 | 業種限定 |
| 電子取引 | 電子でやり取りした取引データ | **保存義務の対象**。メール添付も含みうる |
| スキャナ保存 | 紙を電子化して保存する制度 | 電子取引とは別区分 |

---

## 6. 出典

**国税庁のページを curl で取得して記述した。**

| ページ（クリックで開く） | 発行元 | 取得 | 抽出文字数 |
|---|---|---|---|
| [インボイス制度について](https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/invoice_about.htm) | 国税庁 | 2026-12-08 | 6,126 字 |
| [電子帳簿等保存制度特設サイト](https://www.nta.go.jp/law/joho-zeikaishaku/sonota/jirei/tokusetsu/index.htm) | 国税庁 | 2026-12-08 | 929 字 |

さらに読むなら（いずれも国税庁）:

- [インボイス制度 特設サイト](https://www.nta.go.jp/taxes/shiraberu/zeimokubetsu/shohi/keigenzeiritsu/invoice.htm) — 通達・Q&A・リーフレットの入口
- [電子帳簿保存法関係](https://www.nta.go.jp/law/joho-zeikaishaku/sonota/jirei/index.htm) — 法令・取扱通達・一問一答

§2 の引用（開始日・仕入税額控除・6 記載事項・簡易インボイス・売手買手の義務・経過措置・
電帳法の 3 区分・電子取引の注意喚起）は、**上記ページの本文に基づく**。

§2.2 の表の右の 2 列と、§3 以降の設計上の含意は、**本資料の解釈**であり国税庁の記述ではない。

本文で「未確認」とした点は、[確認事項一覧](../verification-items.md) の次の番号で追う。

- 保存の要件の具体（検索要件など）: LB-04-1
- 「優良な電子帳簿」の具体要件: LB-04-2
- 交付した写しが再生成では不可かどうか: LB-04-4

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-04** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | B-4 |
| 対象 | 初学者（業務・エンジニア両方） |
| 根拠 | **国税庁のページを curl で取得して記述**（§6） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [学習ロードマップ](00-curriculum.md) / [会計の基本](02-kaikei.md) |
