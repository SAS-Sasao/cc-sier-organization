# 01 — ERP とは何か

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
  <rect x="293.36" y="554" width="111.134" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="302.36" y="573" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ERP とは何か</text>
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

**目的**: ERP を初めて扱う人が、ERP は何をなくす仕組みか、「統合」とは何を統合することかをつかむ頁である。

**背景**: GrowthNow が掲げる「全業務アプリ＋全データを保有」を考える土台になる。一般論の部分は、外部の資料で確かめていない（[確認事項一覧](../verification-items.md) の LB-01-2）。

**伝えること**:

1. ERP は、会社の業務とお金の記録を 1 つの仕組みに載せ、「同じことを二度入力する」「部門ごとに数字が違う」をなくすための仕組みである
2. 「統合」の実体は、マスタ・取引の記録・参照整合の 3 つを共有することである
3. 全データの保有と、顧客ごとのアドオンはぶつかる。改修の線引き（Q-01）もデータの持ち方（Q-02）も未決である

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §2.1・§2.2 | ERP が無い会社で起きることと、ERP がどう解くか（図 B-01） |
| §2.3 | 代表的なモジュールと、GrowthNow が対象にする業務アプリ |
| §3.1 | 「統合」で共有する 3 つと、共有しないと起きること |
| §3.2・§3.3 | ERP を作るのが難しい理由と、1 つのアプリにするか分けるか |
| §4.1〜§4.3 | GrowthNow で決めること。改修の線引き（Q-01）、データの持ち方（Q-02）、既存アプリの扱い（Q-29・Q-30） |
| §4.4 | 会計への仕訳がどこから来るか（図 B-02） |
| §5 | 業務の言葉と技術の言葉の対応 |

---

## 1. ひとことで

**ERP という名前から、意味を読み取ろうとしないほうがよい。** Enterprise Resource Planning の略だが、もともとは生産計画の用語で、今の使われ方（基幹業務システム一式）とはずれている。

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

**図 B-01** ERP が解くこと。受注を例にした流れで、左の 1 回の入力が 1 件のデータになり、右の 4 つの部門が同じデータを見る。

<!-- diagram:b-01 -->

<svg viewBox="0 -28 1084 380" class="fit" data-name="14" role="img" aria-label="ERP が解くこと。受注を 1 回だけ入力して 1 件のデータにすると、営業・在庫・会計・経営がそれぞれの見方で同じデータを見る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aIA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bIA1" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="10" y="292" width="1064" height="30" rx="4" fill="color-mix(in srgb,var(--warn) 9%,var(--bg3))" stroke="none"/>
  <path d="M270 140 L380 140" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA1)"/>
  <path d="M650 140 L796 140" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M796 32 L796 248" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M796 32 L820 32" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA1)"/>
  <path d="M796 104 L820 104" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA1)"/>
  <path d="M796 176 L820 176" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA1)"/>
  <path d="M796 248 L820 248" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA1)"/>
  <rect x="10" y="104" width="260" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(17.0,130.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="154" y="136" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">受注を 1 回だけ入力</text>
  <text x="154" y="153" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入力する人も、入力する場所も 1 つ</text>
  <path d="M380.0,87.0 A135.0,7.0 0 0 1 650.0,87.0 V193.0 A135.0,7.0 0 0 1 380.0,193.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M380.0,87.0 A135.0,7.0 0 0 0 650.0,87.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="515" y="134" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">同じ 1 件のデータ</text>
  <text x="515" y="151" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見え方は部門ごとに違うが、</text>
  <text x="515" y="168" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">元になっているデータは同じ</text>
  <rect x="820" y="6" width="254" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="947" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">営業</text>
  <text x="947" y="45" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注残として見える</text>
  <rect x="820" y="78" width="254" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="947" y="100" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">在庫</text>
  <text x="947" y="117" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">引当がかかる</text>
  <rect x="820" y="150" width="254" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="947" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">会計</text>
  <text x="947" y="189" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">売掛金が立つ</text>
  <rect x="820" y="222" width="254" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="947" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">経営</text>
  <text x="947" y="261" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">売上見込みに反映</text>
  <text x="325" y="132" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">記録する</text>
  <text x="723" y="131" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">同じデータを見る</text>
  <text x="542" y="312" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">これが無いと、二重入力・数字の不一致・月次の遅れが起きる</text>
  <text x="10" y="346" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,336.0 A13.0,4.0 0 0 1 76.0,336.0 V348.0 A13.0,4.0 0 0 1 50.0,348.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M50.0,336.0 A13.0,4.0 0 0 0 76.0,336.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="346" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">データ（DB）</text>
  <path d="M173.92000000000002 342 L207.92000000000002 342" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aIA1)"/>
  <text x="213.92" y="346" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">記録する・見る</text>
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

**GrowthNow の業務アプリは、できている度合いがモジュールごとに違う**（D-08: 各モジュールはどこまでできているか）。

- **HCM・GW が指す範囲**: 人事・労務・評価・給与・タレントマネジメント（D-09: 製品の括り方）
- **まだ分からないこと**: 店舗管理に既存アプリがあるか、購買・在庫を対象にするか（Q-31）。会計・勤怠・経費・明細発行をどの群に置くか、会計と明細発行は対象外か（Q-39）。勤怠と経費は、既存のサービスを使う（D-27）
- **この資料の読み手が受け持つ中心**: 販売管理と生産管理で、店舗管理も対象に含む。HCM・会計・勤怠・経費・明細発行は、連携先として理解が要る
- **ブループリントを読むときの注意**: 中心の販売管理・生産管理は図に明記されていない。**図だけを読むと範囲を取り違える**

設計の重心は連携層に置く。その理由と、アプリごとの出来上がり、既存アプリのブラッシュアップの意味がモジュールごとに違うことは [事前整理の計画](../pre-project-plan.md) §2.4、群の分け方は [アーキテクチャ全体像](../architecture/00-overview.md) §3 にある。モジュールの一覧はブループリントによる。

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

> **「AI で速く作る」が最も効きにくいのがこの領域だ。** 理由は [ERP 入門「会計の基本」](02-kaikei.md) §4.1 にある。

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

→ 改修の線引き（**Q-01**）とデータの持ち方（**Q-02**）は**対で決める**必要がある。
片方だけ決めると、もう片方で破綻する。

### 4.3 対象モジュールは「持つ」。ただし既存アプリがある

**販売管理・生産管理・店舗管理も対象**である。うち**販売管理と生産管理は既存アプリが存在**し、
それを**ブラッシュアップ**する。既存アプリがあることで、次の論点が立つ。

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

→ データの持ち方（Q-02）と分離の水準（Q-03）の判断に、**既存アプリという条件が加わる**（[ERP 入門「全データ保有とマルチテナント」](05-data-tenant.md) §4.1）。
関連する未決は、既存アプリの中身（Q-29）、統合か連携か（Q-30）、店舗管理・購買・在庫の扱い（Q-31）である（[未決事項台帳](../open-questions.md)）。

### 4.4 会計への仕訳はどこから来るか

販売管理・生産管理を持つなら、**売上と原価の仕訳はそこから流れてくる**。費用と人件費の仕訳は、既存のサービスを使う経費・勤怠（D-27）と、HCM の給与から来る。

**図 B-02** 会計への仕訳の出どころ。左の出どころから仕訳が会計に集まり、試算表と決算書になる流れを示す。上の段は販売・生産の既存アプリ、下の段は経費・勤怠の既存のサービス（D-27）と HCM の給与である。

<!-- diagram:b-02 -->

<svg viewBox="0 -28 1084 384" class="fit" data-name="14" role="img" aria-label="会計への仕訳の出どころ。既存アプリの販売管理の売上と生産管理の原価、既存のサービスを使う経費管理の費用と、勤怠・給与の人件費が、会計の総勘定元帳へ集まり、試算表と決算書になる。販売・生産・経費・勤怠は既存システム連携で、給与の扱いは未決（Q-30）。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aIA2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bIA2" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="560" height="150" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="166" width="560" height="150" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M226 60 L590 60" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M226 116 L590 116" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M226 226 L590 226" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M226 282 L590 282" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M590 60 L590 282" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M590 169 L628 169" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA2)"/>
  <path d="M842 169 L874 169" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M874 123 L874 215" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M874 123 L906 123" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA2)"/>
  <path d="M874 215 L906 215" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aIA2)"/>
  <text x="16" y="23" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">既存アプリ</text>
  <text x="104" y="23" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仕訳の IF は「モジュール間」でなく「既存システム連携」（Q-30）</text>
  <text x="16" y="189" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">既存のサービスと HCM</text>
  <text x="174.48" y="189" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">経費・勤怠は既存のサービス（D-27）、給与は HCM（扱いは未決 Q-30）</text>
  <rect x="16" y="36" width="210" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="121" y="56" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">販売管理</text>
  <text x="121" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">売上計上</text>
  <rect x="16" y="92" width="210" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="121" y="112" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産管理</text>
  <text x="121" y="129" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原価計上</text>
  <rect x="16" y="202" width="210" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="121" y="222" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">経費管理</text>
  <text x="121" y="239" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">費用計上</text>
  <rect x="16" y="258" width="210" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="121" y="278" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">勤怠 → 給与</text>
  <text x="121" y="295" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人件費</text>
  <rect x="628" y="122" width="214" height="94" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="735" y="156.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">会計（GL）</text>
  <text x="735" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">総勘定元帳</text>
  <text x="735" y="190.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">追記のみ・締めでロック</text>
  <text x="400" y="52" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">仕訳（既存システム連携）</text>
  <text x="400" y="218" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">仕訳（経費は既存システム連携）</text>
  <rect x="906" y="98" width="168" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="990" y="119" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">試算表</text>
  <text x="990" y="136" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">締めた結果</text>
  <rect x="906" y="190" width="168" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="990" y="211" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">決算書</text>
  <text x="990" y="228" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">年度の確定</text>
  <text x="10" y="344" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="332" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="344" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仕訳が集まる所</text>
  <path d="M184.0 340 L218.0 340" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aIA2)"/>
  <text x="224" y="344" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仕訳・数字の流れ</text>
</svg>

<!-- /diagram:b-02 -->

既存アプリや既存のサービスから仕訳を受け取る場合、**会計へ渡す連携は、内部のモジュール間（外部 IF 一覧の A 系）ではなく、既存システムとの連携**になる。HCM の給与から受け取る分が、モジュール間か既存システム連携かは、統合の度合い（Q-30）で決まる。
外部 IF 一覧の見直しが必要だ。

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

**この頁の ERP 一般論は、外部の一次情報を取得して書いたものではない。**
モデルの知識に基づく説明であり、**教科書や規格と突き合わせていない**（[確認事項一覧](../verification-items.md) の LB-01-2）。

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-01** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ロードマップ](00-curriculum.md) / [会計の基本](02-kaikei.md) |
