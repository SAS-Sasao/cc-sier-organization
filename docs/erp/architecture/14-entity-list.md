# 14 エンティティの一覧 — 63 のデータの置き場所・区分・決める人を引く

### 文書の立ち位置

<!-- diagram:o-01 -->

**この文書**: [データモデル](../architecture/04-data.md)から分けた頁。図では、元の文書を太い枠で示す。

<svg viewBox="0 -28 1084 690" class="fit" data-name="14" role="img" aria-label="文書の立ち位置。左から、入力と計画、事前整理で作る設計の文書、要件定義から先の文書。下はどの段階でも使う文書。太い枠は、この頁の元の文書" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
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
  <rect x="518" y="138" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="157" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">データモデル</text>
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

<!-- /diagram:o-01 -->

---

**目的**: データ設計と業務の担当が、あるデータの置き場所・区分・決める業務・使うアプリ・履歴の持ち方を引くための頁である（To-Be の案）。

**背景**: どのデータをハブ（全アプリが共有する置き場所）に置くかは、[データモデル](04-data.md) §3.2 の問いで判定した。その結果を、エンティティ（データの種類）ごとに 1 行で並べた。

**伝えること**:

1. 一覧は主題ごとに 4 つある。自社組織（O1〜O18）・取引先（P1〜P16）・品目（I1〜I16）・横断（X1〜X13）で、計 63 件である
2. 「ハブ」は置き場所、「ゴールデンマスタ」はデータの種類で、同じ意味ではない。ゴールデンマスタはハブに入れるものの 1 つである。共通コードにも、ハブに置くものがある
3. 置き場所と区分は仮である。どこまでハブに上げるか（Q-40）と、購買・在庫や会計が対象か（Q-31・Q-39）が未決だからである

## 全体の見取り図

**図 A-15** どこで何を管理するか

置き場所ごとに、入る区分とエンティティを並べた。大きな枠が置き場所、箱の色と破線が区分である。矢印は値が渡る向きを表す。

<!-- diagram:a-15 -->

<svg viewBox="0 -28 1084 660" class="fit" data-name="14" role="img" aria-label="どこで何を管理するか。置き場所ごとに区分を分けた図。製品共通には法令・標準で決まる共通コードと、標準を配って顧客が足す共通コードの標準部分。ハブ（hub スキーマ・ハブサービス）にはゴールデンマスタ 23 件、共通コード（テナント設定）、共通トランザクション 4 件（仮）。各アプリのスキーマには個別の 21 件。MDM の外は認証基盤の利用者・権限。各アプリはハブの API で書き、ハブの値は読み取り専用で読む。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aMPL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bMPL" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="216" height="420" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="232" y="0" width="492" height="540" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="826" y="0" width="258" height="540" rx="4" fill="var(--bg4)" stroke="var(--border2)"/>
  <rect x="240" y="46" width="476" height="278" rx="4" fill="color-mix(in srgb,var(--accent) 7%,var(--bg2))" stroke="var(--accent)"/>
  <path d="M826 134 L716 134" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMPL)"/>
  <path d="M724 252 L826 252" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMPL)"/>
  <path d="M108 310 L108 371 L240 371" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMPL)"/>
  <text x="10" y="19" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">製品共通</text>
  <text x="10" y="36" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">全テナント共通。当社が配る</text>
  <text x="242" y="19" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ハブ（hub スキーマ・ハブサービス）</text>
  <text x="242" y="36" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">全アプリが共有する 1 か所</text>
  <text x="836" y="19" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">各アプリのスキーマ</text>
  <text x="836" y="36" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">個別 21 件。そのアプリだけが書く</text>
  <rect x="8" y="46" width="200" height="116" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="108" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">法令・標準で決まる</text>
  <text x="108" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">通貨 X1</text>
  <text x="108" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">国・地域 X2</text>
  <text x="108" y="125.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">税区分・税率 X4</text>
  <text x="108" y="142.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">祝日 X5</text>
  <rect x="93.12" y="2" width="116.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="151.56" y="15.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">置き場所は未決 N1</text>
  <rect x="8" y="176" width="200" height="134" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="108" y="205" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">標準を配り、顧客が足す</text>
  <text x="108" y="222" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">組織の種別 O2</text>
  <text x="108" y="239" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先の区分 P1</text>
  <text x="108" y="256" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">締め・支払の区分 P2</text>
  <text x="108" y="273" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">品目区分 I1・単位 X3</text>
  <text x="108" y="290" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">勘定科目 X6</text>
  <text x="16" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">tenant_id を持たない</text>
  <rect x="8" y="440" width="200" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="108" y="466" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">MDM の外: 認証基盤</text>
  <text x="108" y="483" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者・権限 X13</text>
  <text x="250" y="66" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">ゴールデンマスタ 23 件 — 名寄せして 1 件にする</text>
  <rect x="248" y="74" width="226" height="118" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="361" y="95" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">自社組織 10 件</text>
  <text x="361" y="112" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会社 O4・事業所 O5</text>
  <text x="361" y="129" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">組織 O6・階層 O12</text>
  <text x="361" y="146" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">従業員 O7・所属 O13</text>
  <text x="361" y="163" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">倉庫 O8・店舗 O9</text>
  <text x="361" y="180" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原価センタ O10・O14</text>
  <rect x="482" y="74" width="226" height="118" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="595" y="95" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取引先 7 件</text>
  <text x="595" y="112" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先 P3・拠点 P4</text>
  <text x="595" y="129" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">銀行口座 P5</text>
  <text x="595" y="146" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">役割 P7・関係 P8</text>
  <text x="595" y="163" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引口座 P9</text>
  <text x="595" y="180" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引条件 P11（付帯。推奨・N4）</text>
  <rect x="248" y="198" width="226" height="118" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="361" y="219" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">品目 5 件</text>
  <text x="361" y="236" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">品目 I3</text>
  <text x="361" y="253" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">品目 × 拠点 I5（仮）</text>
  <text x="361" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">代替品・後継品 I6</text>
  <text x="361" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">単位換算 I8（付帯）</text>
  <text x="361" y="304" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の管理ルール I9（付帯・仮）</text>
  <rect x="482" y="198" width="226" height="118" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="595" y="236" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">横断 1 件</text>
  <text x="595" y="253" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">コード対応表 X7</text>
  <text x="595" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">各アプリのコードと</text>
  <text x="595" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社 ID を結ぶ</text>
  <rect x="240" y="336" width="476" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="478" y="358.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">共通コード（テナント設定）4 件と稼働日</text>
  <text x="478" y="375.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">役職 O1・品目分類 I2・採番 X9・端数処理 X10、稼働日 X5</text>
  <text x="478" y="392.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製品標準に顧客が足した分（O2・P1・P2・I1・X3・X6）</text>
  <rect x="240" y="420" width="476" height="108" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="478" y="444.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">共通トランザクション 4 件 — 2 つ以上のアプリが書く</text>
  <text x="478" y="461.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の移動と残高 I13（仮）・伝票の連結 X8</text>
  <text x="478" y="478.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ロット・シリアル I4（仮）・引当 I14（置き場所は未定）</text>
  <text x="478" y="495.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本はデータ HUB（D-13）。在庫・引当・ロットは</text>
  <text x="478" y="512.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">即時はサービス HUB が受ける</text>
  <rect x="653.2" y="406" width="58.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="682.6" y="419.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮 Q-40</text>
  <rect x="834" y="46" width="242" height="130" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="64.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">販売・購買</text>
  <text x="955" y="81.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">担当者 P6・担当営業 P10・与信 P12</text>
  <text x="955" y="98.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">価格・値引 P13・価格表 I10</text>
  <text x="955" y="115.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">取引先の品番 I7</text>
  <text x="955" y="132.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕入単価 P14（生産も）</text>
  <text x="955" y="149.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注・出荷・請求 P15</text>
  <text x="955" y="166.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">発注・受入 P16</text>
  <rect x="834" y="184" width="242" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="202" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産</text>
  <text x="955" y="219" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">設備・作業区 O11・部品表・工順 I11</text>
  <text x="955" y="236" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">補充の条件 I12（店舗も）</text>
  <text x="955" y="253" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製造指図・実績 I15</text>
  <rect x="834" y="270" width="242" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="289" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">店舗</text>
  <text x="955" y="306" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">POS の売上 I16・店舗の売価（I10）</text>
  <rect x="834" y="324" width="242" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="342" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">HCM</text>
  <text x="955" y="359" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">雇用区分 O3・勤務体系 O16</text>
  <text x="955" y="376" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">給与・評価の規程 O17</text>
  <text x="955" y="393" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">勤怠・給与の記録 O18</text>
  <rect x="834" y="410" width="242" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="955" y="429.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">会計</text>
  <text x="955" y="446.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳の決め方 X11</text>
  <text x="955" y="463.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳・元帳 X12（Q-39）</text>
  <text x="836" y="498" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">承認経路 O15 は各アプリが持つ</text>
  <text x="836" y="515" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（要判断）</text>
  <text x="771" y="91" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">書く:</text>
  <text x="771" y="108" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ハブの API</text>
  <text x="771" y="125" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">（案・N26）</text>
  <text x="771" y="154" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">取引先・品目は</text>
  <text x="771" y="171" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">申請 → 承認</text>
  <text x="775" y="244" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">読む:</text>
  <text x="775" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">読み取り専用</text>
  <text x="10" y="564" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="552" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ゴールデンマスタ</text>
  <rect x="196" y="552" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="228" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通コードほか</text>
  <rect x="330" y="552" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="362" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通トランザクション</text>
  <rect x="500" y="552" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="532" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別アプリ</text>
  <path d="M610 560 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <text x="650" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">矢印 = 値が渡る向き</text>
  <rect x="784.88" y="551" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="802.88" y="564.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">札</text>
  <text x="826.88" y="564" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仮・未決</text>
  <text x="1078" y="588" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="215.12" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="263.56" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="316" y="597" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="348" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="384" y="597" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="438.44" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="496.88" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="545.32" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="597.76" y="597" width="112.72" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="654.12" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <rect x="714.48" y="597" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="762.92" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="815.36" y="597" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="863.8" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="916.24" y="597" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="958.68" y="612.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1005.12" y="597" width="72.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1041.56" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">横断 3 帯</text>
</svg>

<!-- /diagram:a-15 -->

---

## 1. 置き場所から引く

置き場所ごとに、入る区分・件数・書く人・読む人が引ける。

| 置き場所 | 入るもの（区分） | 件数 | 誰が・どう書くか | 誰が読むか |
|---|---|---|---|---|
| 製品共通 | 共通コード（法令・標準で決まる） | 3 件（X1・X2・X4）と X5 の祝日 | 当社がリリースで配る | 全アプリ |
| 製品共通 + ハブ | 共通コード（標準を配り、顧客が足す） | 6 件（O2・P1・P2・I1・X3・X6） | 標準は当社。足した分は顧客が管理画面で | 全アプリ |
| **ハブ** | **ゴールデンマスタ** | **23 件** | マスタ管理・人事・経理などが**ハブの API で**（現行の案。登録・変更する場所〈N26〉は未決）。取引先・品目は申請 → 承認 | 全アプリ（読み取り専用） |
| **ハブ** | 共通コード（テナント設定） | 4 件（O1・I2・X9・X10）と X5 の稼働日 | 顧客が管理画面で | 全アプリ |
| **データ HUB**（在庫・ロットは即時はサービス HUB が受ける。D-13） | 共通トランザクション | 3 件（I13・X8・I4 は仮）。I14 は置き場所が未定 | 各アプリが API で記録する（在庫・ロットはサービス HUB） | 販売・生産・店舗 |
| 各アプリ | 個別 | 21 件 | そのアプリだけ | そのアプリ。他のアプリは API・イベントで受け取る |
| ハブの外 | MDM の外 | 1 件（X13） | 管理者が認証基盤で | 全アプリ |

**「ハブ」と「ゴールデンマスタ」は別の軸である。**

- **ハブは置き場所である。** `hub` スキーマと、それを持つハブサービス（MDM〈マスタデータ管理〉）のことで、全アプリが共有する 1 か所を指す（[インフラ構成](03-infrastructure.md) §4.1）
- **ゴールデンマスタは、ハブに入れるものの 1 種類である。** 取引先・品目・従業員のように、アプリごとにコードが違っても「同じもの」と分かる必要があるデータを、名寄せして 1 件にしたもの
- **ハブにはほかに 2 種類が入る。** 共通コード（テナント設定）と、共通トランザクション（在庫のように 2 つ以上のアプリが書く記録）である。両方の HUB で持つ物の正本はデータ HUB で（D-13）、ここの「ハブ」（`hub` スキーマ）を 2 つの HUB にどう分けるかは未決である（N27。[データの置き場所と管理](05-data-future.md) §1.0）。共通トランザクションの置き場所の決まりは [データモデル](04-data.md) §3.1 にある

**見分け方の目安**: 「2 つ以上のアプリが同じ値を使う」だけなら、ハブに置く候補である。そのうち「同じものだと突き合わせる必要がある」のがゴールデンマスタ、「区分の一覧や設定値で、分かれば足りる」のが共通コードである（判定の手順は [データモデル](04-data.md) §3.2）。

---

## 2. 主題から引く

エンティティ 1 件ずつの、置き場所・区分・決める業務・使うアプリ・履歴・範囲が引ける。

| 列 | 読み方 |
|---|---|
| # | 記号は主題を表す。O は自社組織、P は取引先、I は品目、X は横断 |
| 置き場所（正本） | 「どこで」管理するか。§1 の置き場所に当たる。マスタをデータ HUB 方式で持つ前提（Q-02、未決） |
| 区分 | 「何として」管理するか。意味は [データモデル](04-data.md) §3.1。「付帯」は、ゴールデンマスタの 1 件ごとに付く値 |
| 層 | データの性質の段。意味は [データモデル](04-data.md) §1.1 |
| 使うアプリ | To-Be の想定。購買・在庫が対象か（Q-31）、会計が GrowthNow の中にあるか（Q-39）は未決 |
| 範囲 | 誰の持ち物か。意味は [データモデル](04-data.md) §1.3 |

区分の条件と、判断が分かれたものの理由は [データモデル](04-data.md) §3.2、区分ごと・層ごとの件数は同 §3.4 にある。

### 2.1 自社組織（18 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  O1 | 役職・職位・等級 | ハブ | 共通コード | リファレンス | 人事 | HCM、全アプリ（承認） | 有効期間 | テナント  |
|  O2 | 組織の種別（本部・部・課） | 製品共通 + ハブ | 共通コード | リファレンス | 人事 | 全アプリ | — | 製品標準 + テナント  |
|  O3 | 雇用区分・勤務形態 | HCM | 個別 | リファレンス | 人事 | HCM | 有効期間 | テナント  |
|  O4 | 会社（自社の法人） | ハブ | ゴールデン | リソース | 経営企画・経理 | 全アプリ | 有効期間 | テナント  |
|  O5 | 事業所・拠点 | ハブ | ゴールデン | リソース | 総務 | 全アプリ | 有効期間 | テナント  |
|  O6 | 組織（部門） | ハブ | ゴールデン | リソース | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O7 | 従業員 | ハブ | ゴールデン | リソース | 人事 | 全アプリ | 有効期間 | テナント  |
|  O8 | 倉庫・保管場所 | ハブ | ゴールデン | リソース | 物流・各拠点 | 販売・生産・店舗 | 有効期間 | テナント  |
|  O9 | 店舗 | ハブ（運営の属性は店舗管理） | ゴールデン | リソース | 店舗運営 | 店舗・販売 | 有効期間 | テナント  |
|  O10 | 原価センタ | ハブ | ゴールデン | リソース | 経理 | 会計・生産・HCM | 有効期間 | テナント  |
|  O11 | 設備・作業区 | 生産 | 個別 | リソース | 生産技術 | 生産 | 有効期間 | テナント  |
|  O12 | 組織の階層 | ハブ | ゴールデン | 関係 | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O13 | 所属（従業員 × 組織 × 役職） | ハブ | ゴールデン | 関係 | 人事 | 全アプリ | 有効期間 + 遡及訂正 | テナント  |
|  O14 | 組織 × 原価センタ | ハブ | ゴールデン | 関係 | 経理 | 会計・生産・HCM | 有効期間 | テナント  |
|  O15 | 承認経路 | 各アプリ | 個別（**要判断**） | ルール | 各部門 | 全アプリ | 有効期間 | テナント  |
|  O16 | 勤務体系・就業規則 | HCM | 個別 | ルール | 人事 | HCM | 有効期間 | テナント  |
|  O17 | 給与・評価の規程 | HCM | 個別 | ルール | 人事 | HCM | 有効期間 | テナント  |
|  O18 | 勤怠・給与・評価の記録 | HCM | 個別 | トランザクション | — | HCM（人件費の仕訳は会計へ） | — | テナント  |

### 2.2 取引先（16 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  P1 | 取引先の区分・業種 | 製品共通 + ハブ | 共通コード | リファレンス | マスタ管理 | 販売・購買 | — | 製品標準 + テナント  |
|  P2 | 締め・支払の区分（月末締め翌月末払いなど） | 製品共通 + ハブ | 共通コード | リファレンス | 経理 | 販売・購買・会計 | — | 製品標準 + テナント  |
|  P3 | 取引先（法人・個人事業主） | ハブ | ゴールデン | リソース | 営業・購買が申請 → マスタ管理が承認 | 販売・購買・生産・会計 | 有効期間 | テナント  |
|  P4 | 取引先の拠点（請求先・納入先・支払先） | ハブ | ゴールデン | リソース | 同上 | 販売・購買・会計 | 有効期間 | テナント  |
|  P5 | 取引先の銀行口座 | ハブ | ゴールデン | リソース | 経理 | 会計・購買・販売（入金の消込） | 有効期間 | テナント  |
|  P6 | 取引先の担当者 | 販売・購買 | 個別 | リソース | 営業・購買 | 販売・購買 | — | テナント  |
|  P7 | 取引先の役割（得意先・仕入先・外注先など） | ハブ | ゴールデン | 関係 | P3 と同じ | 全アプリ | 有効期間 | テナント  |
|  P8 | 取引先どうしの関係（請求先・親会社） | ハブ | ゴールデン | 関係 | P3 と同じ | 販売・購買・会計 | 有効期間 | テナント  |
|  P9 | 自社の会社 × 取引先（取引口座） | ハブ | ゴールデン | 関係 | 営業・購買 + 経理 | 販売・購買・会計 | 有効期間 | テナント  |
|  P10 | 得意先 × 担当営業 | 販売 | 個別 | 関係 | 営業 | 販売 | 有効期間 | テナント  |
|  P11 | 取引条件（締め・支払・支払方法） | ハブ | ゴールデン（付帯。取引口座に付く。**推奨。N4: 取引条件をハブに置くか**） | ルール | 営業・購買が決め、経理が承認 | 販売・購買・会計 | 有効期間 | テナント  |
|  P12 | 与信限度 | 販売 | 個別 | ルール | 営業・経理 | 販売（会計は読むだけ） | 有効期間 | テナント  |
|  P13 | 得意先別の価格・値引 | 販売 | 個別 | ルール | 営業 | 販売 | 有効期間 | テナント  |
|  P14 | 仕入・外注の単価と条件 | 購買（対象かは Q-31）・生産 | 個別 | ルール | 購買 | 購買・生産 | 有効期間 | テナント  |
|  P15 | 受注・出荷・請求 | 販売 | 個別 | トランザクション | — | 販売（ハブには伝票の連結だけ） | — | テナント  |
|  P16 | 発注・受入 | 購買（対象かは Q-31） | 個別 | トランザクション | — | 購買 | — | テナント  |

### 2.3 品目（16 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  I1 | 品目区分（製品・部品・原材料・商品・サービス） | 製品共通 + ハブ | 共通コード | リファレンス | マスタ管理 | 全アプリ | — | 製品標準 + テナント  |
|  I2 | 品目分類（カテゴリの階層） | ハブ | 共通コード | リファレンス | マスタ管理 | 販売・店舗・生産 | 有効期間 | テナント  |
|  I3 | 品目（全社品目 ID・名称・基準単位・税区分・JAN） | ハブ | ゴールデン | リソース | マスタ管理が採番 | 全アプリ | 有効期間 | テナント  |
|  I4 | ロット・シリアル | データ HUB（即時はサービス HUB。D-13。**仮**） | 共通トランザクション（受入・製造のたびに増え、在庫の移動と同じ記録に付くため） | リソース | 受入・製造 | 販売・生産・店舗 | — | テナント  |
|  I5 | 品目 × 拠点（扱うか・在庫を管理するか） | ハブ | ゴールデン（**仮**） | 関係 | 各拠点 | 販売・生産・店舗 | 有効期間 | テナント  |
|  I6 | 代替品・後継品 | ハブ | ゴールデン | 関係 | 営業・生産 | 販売・生産 | 有効期間 | テナント  |
|  I7 | 取引先の品番（得意先品番・仕入先品番） | 販売・購買 | 個別 | 関係 | 営業・購買 | 販売・購買 | 有効期間 | テナント  |
|  I8 | 単位換算（1 箱 = 12 個） | ハブ | ゴールデン（付帯） | ルール | マスタ管理 | 全アプリ | 有効期間 | テナント  |
|  I9 | 在庫の管理ルール（ロット管理・期限管理・引当の順） | ハブ | ゴールデン（付帯。**仮**） | ルール | 物流 | 販売・生産・店舗 | 有効期間 | テナント  |
|  I10 | 販売価格・価格表 | 販売（店舗の売価は店舗管理） | 個別 | ルール | 営業 | 販売・店舗 | 有効期間 | テナント  |
|  I11 | 部品表・工順 | 生産 | 個別 | ルール | 設計・生産技術 | 生産 | 版 + 有効期間 | テナント  |
|  I12 | 生産・補充の条件（リードタイム・ロット・安全在庫・内外製） | 生産・店舗 | 個別 | ルール | 生産管理・店舗 | 生産・店舗 | 有効期間 | テナント  |
|  I13 | 在庫の移動と残高 | データ HUB（即時はサービス HUB。D-13） | 共通トランザクション（**仮。Q-40: MDM にどこまで上げるか**） | トランザクション | — | 販売・生産・店舗 | 追記のみ | テナント  |
|  I14 | 引当 | 未定（どのサービスが行うかも未決。N5） | 共通トランザクション（**要判断**） | トランザクション | — | 販売・生産・店舗 | — | テナント  |
|  I15 | 製造指図・実績 | 生産 | 個別 | トランザクション | — | 生産（原価は会計へ） | — | テナント  |
|  I16 | POS の売上 | 店舗 | 個別 | トランザクション | — | 店舗 | — | テナント  |

### 2.4 横断（13 件）

| # | エンティティ | 置き場所（正本） | 区分 | 層 | 決める（業務） | 使うアプリ | 履歴 | 範囲 |
|---|---|---|---|---|---|---|---|---|
|  X1 | 通貨 | 製品共通の置き場所（[データの置き場所と管理](05-data-future.md) §2.4） | 共通コード | リファレンス | 製品 | 全アプリ | — | 製品  |
|  X2 | 国・地域 | 製品共通の置き場所 | 共通コード | リファレンス | 製品 | 全アプリ | — | 製品  |
|  X3 | 単位（個・kg・箱） | 製品共通 + ハブ | 共通コード | リファレンス | 製品が標準、顧客が追加 | 全アプリ | — | 製品標準 + テナント  |
|  X4 | 税区分・税率 | 製品共通の置き場所 | 共通コード | リファレンス | 製品（法令） | 販売・購買・店舗・会計 | **有効期間が必須** | 製品  |
|  X5 | カレンダー（祝日・稼働日） | 祝日は製品共通、稼働日はハブ | 共通コード | リファレンス | 祝日は製品、稼働日は各拠点 | 全アプリ | 年ごと | 製品 + テナント  |
|  X6 | 勘定科目 | 製品共通 + ハブ | 共通コード | リファレンス | 経理 | 会計・仕訳ゲートウェイ・経費 | 有効期間 | 製品標準 + テナント  |
|  X7 | コード対応表（各アプリのコード ↔ 全社 ID） | ハブ | ゴールデン | 関係 | マスタ管理 | 全アプリ（**移行期は必須**） | 有効期間 | テナント  |
|  X8 | 伝票の連結（元の伝票 ↔ 先の伝票） | データ HUB | 共通トランザクション | トランザクション | — | 全アプリ | 追記のみ | テナント  |
|  X9 | 採番の規則 | ハブ | 共通コード（テナント設定） | ルール | マスタ管理 | 全アプリ | — | テナント  |
|  X10 | 税の端数処理 | ハブ | 共通コード | ルール | 経理 | 販売・購買・店舗・会計 | 有効期間 | テナント  |
|  X11 | 仕訳の決め方（どの取引をどの科目へ） | 会計・仕訳ゲートウェイ | 個別 | ルール | 経理 | 会計 | 有効期間 | テナント  |
|  X12 | 仕訳・元帳 | 会計（対象かは Q-39） | 個別 | トランザクション | — | 会計 | 追記のみ | テナント  |
|  X13 | 利用者・権限 | 認証基盤 | **MDM の外**（横断帯 A 認証・認可） | — | 管理者 | 全アプリ | — | テナント  |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-31（データモデルから分けた） |
| ドキュメント種別 | 調べる頁（To-Be の案） |
| 文書 ID | **AR-14** |
| 元の文書 | **AR-04** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | マスタと取引の 63 のエンティティの、置き場所・区分・層・決める業務・使うアプリ・履歴・範囲 |
| 決めたいこと | MDM にどこまで上げるか（Q-40）の判断材料。**決定ではない** |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [データモデル](04-data.md)（元の頁） / [取引の仕分けと項目](15-transaction-items.md) / [データの置き場所と管理](05-data-future.md) / [データの意味の管理](13-data-meaning.md)（この一覧をカタログにどう載せるか） / [インフラ構成](03-infrastructure.md)（スキーマの割り当て） |
