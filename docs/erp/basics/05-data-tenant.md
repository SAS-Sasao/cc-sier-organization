# 05 — 全データ保有とマルチテナント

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
  <a href="../basics/04-invoice-denchoho.html"><title>インボイス制度と電子帳簿保存法を開く</title>
  <rect x="627.114" y="554" width="236.3" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="636.114" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インボイス制度と電子帳簿保存法</text>
  </a>
  <rect x="150" y="586" width="221.88" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="159" y="605" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">全データ保有とマルチテナント</text>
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

**渡す物**: 要件定義書へ「D-2 マルチテナント要件」、概要設計書へ「G-4 テナント分離方式」。

<!-- /diagram:o-01 -->

---

**目的**: ERP を初めて扱う人が、多くの顧客のデータを分ける 3 つの方式と、後から変えにくい理由をつかむ頁である。

**背景**: 分け方は、インフラ・データモデル・価格のすべてに波及するので、後から変えにくい。3 つの方式の定義は AWS の資料で確かめたが、コストなどの評価は測っておらず、GrowthNow の今の方式も確認していない（[確認事項一覧](../verification-items.md) の LB-05-2・4）。

**伝えること**:

1. 「全顧客のデータを 1 つの仕組みで持つ」と「顧客ごとに完全に分ける」は、同時には満たせない
2. 分け方は、サイロ（顧客ごと）・ブリッジ（中間）・プール（まとめる）の 3 つである
3. 分け方（Q-03）もデータの持ち方（Q-02）も未決で、片方だけでは決められない

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §2 | 顧客が求めることと、提供側が求めることの衝突 |
| §3.1・§3.2 | 3 つの方式の違いと、プール方式で他社のデータを見せない手段 |
| §3.3・§3.4 | 後から変えると何が起きるか。DB のほかに分ける層 |
| §4.1・§4.2 | 分け方と横断分析の関係。「全データ保有」の 2 つの読み方 |
| §4.3・§4.4 | アドオンで許す範囲（Q-01）と、締め処理から付く条件 |
| §5 | 業務の言葉と技術の言葉の対応 |

---

## 1. ひとことで

**まとめるか分けるかが、概要設計の最初の山である。** GrowthNow の中核主張である「全業務アプリ＋全データを保有」は、どこかで必ずこのトレードオフにぶつかる。

---

## 2. 業務の視点

### 2.1 顧客が求めること

| 顧客の要求 | 背景 |
|---|---|
| 他社とデータが混ざらないこと | 自社の売上・給与が他社に見えたら契約できない |
| 自社のペースで締めたい | 他社の処理で自社の月次が遅れるのは困る |
| 自社の業務に合わせたい | 標準のままでは業務が回らない |
| 解約時にデータを引き取りたい | 乗り換えられない状態（ロックイン）を嫌う |

### 2.2 提供側が求めること

| 提供側の要求 | 背景 |
|---|---|
| 1 つのコードで提供 | 顧客ごとに分岐すると保守が破綻する |
| 一斉にアップデートしたい | 法改正対応を全顧客に同時に届ける |
| 運用コストを抑えたい | 顧客ごとにサーバを立てると利益が出ない |
| データを横断して分析したい | **「BI ツール不要」の主張を支えるため** |

### 2.3 ここが衝突する

> 顧客は**分けてほしい**。提供側は**まとめたい**。

@8,000 円/月という価格（ブループリント）は、**まとめる前提**でなければ成立しない可能性がある。
顧客ごとに環境を立てると、運用コストが価格を超えかねない。

---

## 3. エンジニアの視点

### 3.1 マルチテナントの 3 方式

| 方式 | データの置き方 | 分離 | コスト | 一斉更新 |
|---|---|---|---|---|
| **サイロ** | 顧客ごとに DB・環境を分ける | 強い | 高い | 難しい |
| **ブリッジ** | 専用と共有を混ぜる。たとえば、標準はプールで、一部の顧客だけ DB を分ける | 混ぜ方による | 中 | 中 |
| **プール** | 1 つのテーブルに全顧客、`tenant_id` で分ける | **仕組みに依存** | 低い | 容易 |

このほかに、1 つの DB の中で顧客ごとにスキーマを分ける形がある。この形を「ブリッジ」と呼ぶ資料もある。4 つの比べと、どこで何を守るかは [テナント分離の実装](../architecture/18-tenant-isolation.md) §1 にある。

### 3.2 プール方式の肝は「漏れないこと」の保証

`tenant_id` で分ける場合、**1 箇所でも WHERE 句を書き忘れたら他社のデータが見える。**
アプリ層の規律だけで守るのは現実的ではない。

| 手段 | 内容 |
|---|---|
| 行レベルセキュリティ（RLS） | DB 側でテナント条件を強制する。効き方と注意は [インフラ構成](../architecture/03-infrastructure.md) §10 |
| 接続単位でのテナント設定 | セッション変数にテナントを入れ、DB が判定する |
| 共通データアクセス層 | 生 SQL を書かせず、必ず層を通す |
| テストで検査 | 他テナントのデータが取れないことを自動検査する |

> **「気をつける」では守れない。** 仕組みで強制する設計が要る。

### 3.3 方式選択が後から変えられない理由

| 変更 | 何が起きるか |
|---|---|
| プール → サイロ（全顧客） | 全顧客のデータを切り出して移設。止める時間が長くなる見込み（未確認） |
| プール → 専用の DB（1 社だけ） | その 1 社だけを移す。ほかの顧客は止めない案で、本番の量では試していない（[テナント分離の実装](../architecture/18-tenant-isolation.md) §6.3） |
| サイロ → プール | 全顧客のキーを振り直す。ID 衝突の解決が要る |

**全顧客の方式を変えるときは、全データの移行を伴う。** だから分離の水準（Q-03）は、早く決める。

### 3.4 分離は DB だけの話ではない

| 層 | 分離の論点 |
|---|---|
| データ | テーブル / スキーマ / DB |
| **処理** | 他テナントの重い処理（月次締め・給与計算）で待たされないか |
| ファイル | 帳票 PDF・添付の保管先 |
| ログ・監査証跡 | 他テナントの記録が混ざらないか |
| バックアップ / 復元 | **1 社だけ復元できるか**（プール方式だと難しい） |
| 暗号鍵 | 顧客ごとに鍵を分けるか |

> **バックアップ / 復元の単位は見落とされがちだ。** 「顧客 A だけ昨日の状態に戻したい」に
> 答えられるかは、方式を選ぶ時点で決まる。

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 Q-02 と Q-03 は対で決める

> **「全データを保有」はどう持つか**（Q-02） / **マルチテナントの分離水準**（Q-03）

この 2 つは独立に決められない。

| 分離方式の選択（Q-03） | データの持ち方への影響（Q-02） |
|---|---|
| サイロ | **横断分析ができない**。「全データ保有」の価値が出ない |
| プール | 横断分析はできるが、**分離の保証コストが上がる** |
| ブリッジ | 中間。横断分析には集約の仕組みが別途要る |

**「全データを保有して分析に使う」という主張を取るなら、サイロは選べない。**
逆に、顧客が完全分離を求めるなら、横断分析の主張を下げる必要がある。

### 4.2 「全データ保有」の 2 つの意味を分ける

ブループリントの文言は、2 通りに読める。

| 読み方 | 意味 | 必要なもの |
|---|---|---|
| **(a) 顧客ごとの全業務データ** | 1 社の業務が GrowthNow 内で完結する | モジュール間の統合 |
| **(b) 全顧客を横断したデータ** | 顧客をまたいだ比較・ベンチマーク | テナント横断の集計基盤＋**顧客の同意** |

(a) だけなら分離方式は自由に選べる。
**(b) を含むなら、契約・プライバシーの論点が入る**（顧客データを他社との比較に使ってよいか）。

→ **どちらの意味かが確認できていない**（[確認事項一覧](../verification-items.md) の LB-05-1）。意味によって設計も契約も変わる。

### 4.3 アドオンとの衝突（Q-01）

[ERP 入門「ERP とは何か」](01-erp-toha.md) §4.2 で触れた衝突が、ここで具体化する。

| アドオンで許す範囲 | データ構造への影響 | 横断分析への影響 |
|---|---|---|
| 画面の変更のみ | なし | なし |
| 既定の拡張枠に値を入れる | 枠は共通 | **分析可能**（意味は顧客ごとに違う） |
| 任意の項目を追加 | 顧客ごとにスキーマが違う | **横断分析が困難** |
| 任意のテーブルを追加 | 構造が分裂 | **横断分析は不可能に近い** |

**キントーン化は「顧客がある程度自由に改修できる」ことを指す（D-02）。その "ある程度" は、この表のどこで線を引くかである。**
下に行くほど顧客の自由度は上がり、「全データ保有」の価値は下がる。

### 4.4 締め処理と分離（Q-03 の条件）

[ERP 入門「会計の基本」](02-kaikei.md) §4.3 で触れたとおり、月次締めは顧客ごとに走る。
分離の水準（Q-03）を決めるときは、**「ある顧客の締め処理が他の顧客を待たせないこと」**を条件に含めること。

プール方式では、これは**処理層の分離**（キュー・同時実行制御）で担保する話になる。
データの分離だけ考えていると見落とす。

---

## 5. 用語（業務用語 ↔ 技術用語）

| 業務用語 | 技術的には | 注意 |
|---|---|---|
| テナント | 顧客企業を表す識別単位 | 1 社 = 1 テナントとは限らない（グループ会社） |
| サイロ / プール / ブリッジ | 分離方式の 3 類型 | ブリッジの意味は資料で割れる。この頁は「専用と共有を混ぜる」の意味で使う |
| 行レベルセキュリティ（RLS） | DB が行単位でアクセスを制限する仕組み | アプリ側の WHERE に頼らない |
| 横断分析 | テナントをまたいだ集計 | **契約上の論点を伴う** |
| アドオン | 顧客固有の追加機能 | 本体更新で壊れない構造が要る |
| ロックイン | 他社製品へ移れない状態 | 顧客が最も警戒する |

---

## 6. 出典

| 内容 | 出典 |
|---|---|
| 3 方式 | サイロ / プール / ブリッジの定義: [AWS Well-Architected SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/silo-pool-and-bridge-models.html)（2027-01-02 取得）。分離・コスト・一斉更新の評価はこの頁の整理 |
| GrowthNow の主張 | 全業務アプリ＋全データ保有、アドオン環境、@8,000 円: ブループリント（**画像 PDF の目視読み取り**。現状サービスの数字は Q-15 で要確認。ブループリントの数値は D-03 で目標値と決定） |
| 改修の線引き（Q-01）/ データの持ち方（Q-02）/ 分離水準（Q-03） | [未決事項台帳](../open-questions.md) |
| 衝突の指摘 | [プログラム計画 §3.1](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| 更新日 | 2027-01-02 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-05** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | D-2・G-4 |
| 対象 | 初学者（業務・エンジニア両方） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ロードマップ](00-curriculum.md) / [マスタと履歴](03-master-rireki.md) / [テナント分離の実装](../architecture/18-tenant-isolation.md)（実装の決まり） |
