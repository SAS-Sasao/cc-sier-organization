# インプリメント設計 16 案件のリポジトリと AWS — アプリとインフラの 2 つに分ける案と、守る設定・AWS の使いどころ

### 文書の立ち位置

<!-- diagram:o-01 -->

**この文書**: [エージェントチームとハーネス](../implementation/08-agent-teams.md)から分けた頁。図では、元の文書を太い枠で示す。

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
  <rect x="518" y="368" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="387" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">エージェントチームとハーネス</text>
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

**目的**: 案件のリポジトリを用意する担当が、リポジトリの分け方・フォルダの構成・承認と検査の設定・AWS の使いどころを決めるための頁である（案）。

**背景**: GitHub に慣れた人が少ないことを前提に、案件のメンバーが毎日触る場所を 1 つにする。一方で、環境（ネットワーク・DB・権限）を変えられる人は絞る。

**伝えること**:

1. 案件ごとのリポジトリは、アプリとインフラの 2 つにする案である（N46）
2. 仕様書はアプリのリポジトリに置き、コードと同じ PR で変える。承認する人（CODEOWNERS）と main の保護（ルールセット）は最初から入れる
3. 仕様書の正本は GitHub に置き、AWS のカタログへは近い将来に同期する案である。正本を移すかは未決である（N44）

## 全体の見取り図

**図 A-28** GitHub のリポジトリと AWS の置き場所（案）

案件ごとの 2 つのリポジトリと、共通のハーネス・知識、AWS の置き場所の関係を示す。どこに何を置き、誰が承認するかを読む。※ の行のうち、現行の出力（`tests/golden/`。マイグレ・混在だけ）は業務の担当が承認する（§4）。

<!-- diagram:a-28 -->

<svg viewBox="0 -28 1084 624" class="fit" data-name="14" role="img" aria-label="GitHub のリポジトリと AWS の置き場所（案）。案件ごとのリポジトリはアプリとインフラの 2 つ。左は案件をまたぐ共通のハーネスと知識、案件ボードの Projects。右は AWS の検証環境、エビデンスの置き場所、仕様のカタログ、ループを回すランナー。アプリの workflow がアプリの反映を、インフラのリポジトリが環境を受け持つ。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA28" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA28" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="224" y="0" width="496" height="316" rx="8" fill="var(--bg2)" stroke="var(--muted)"/>
  <line x1="234" y1="55.2" x2="712" y2="55.2" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="71.7" x2="712" y2="71.7" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="88.2" x2="712" y2="88.2" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="104.7" x2="712" y2="104.7" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="121.2" x2="712" y2="121.2" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="137.7" x2="712" y2="137.7" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="154.2" x2="712" y2="154.2" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="170.7" x2="712" y2="170.7" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="187.2" x2="712" y2="187.2" stroke="var(--border2)" stroke-width="1"/>
  <rect x="224" y="378" width="496" height="136" rx="8" fill="var(--bg2)" stroke="var(--muted)"/>
  <rect x="809" y="0" width="274" height="474" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <g><title>AWS Cloud</title><rect x="818.0" y="6.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(821.1,9.1) scale(0.395) translate(-0,-0)"><g id="A28i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A28i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A28i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS</title><rect x="818.0" y="7.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(820.8,9.8) scale(0.36) translate(-0,-0)"><g id="A28i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A28i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A28i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <path d="M196 96 L224 96" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <path d="M196 236 L224 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <path d="M470 378 L470 316" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA28)"/>
  <path d="M712 232 L730 232 L730 100 L818 100" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <path d="M712 260 L752 260 L752 190 L818 190" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <path d="M712 290 L774 290 L774 300 L818 300" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA28)"/>
  <path d="M720 436 L796 436 L796 116 L818 116" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <text x="0" y="16" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">共通（案件のメンバーは触らない）</text>
  <rect x="0" y="34" width="196" height="124" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="6.0" y="72.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,75.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>Claude</title><rect x="6.0" y="97.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,100.6) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="38" y="49.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ハーネス（汎用版）</text>
  <text x="38" y="66.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">3 チームの Skill・</text>
  <text x="38" y="83.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Subagent</text>
  <text x="38" y="100.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks のスクリプト・検査</text>
  <text x="38" y="117.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">マイグレのチーム</text>
  <text x="38" y="134.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（/mig-team）</text>
  <text x="38" y="151.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">写して配り、同期は PR</text>
  <rect x="0" y="172" width="196" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="198" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">知識</text>
  <text x="10" y="215" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">K1〜K10（業務・データの型・</text>
  <text x="10" y="232" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">台帳・判定・アーキ・決定・</text>
  <text x="10" y="249" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">過去案件）</text>
  <text x="10" y="266" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">読むだけ。持ち主ごとに承認</text>
  <text x="10" y="283" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">置き場所は未決（N11）</text>
  <text x="95" y="320" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">版を指定して読む</text>
  <text x="95" y="337" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（どの版の知識で作ったかを残す）</text>
  <rect x="0" y="372" width="196" height="142" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="6.0" y="432.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,435.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="38" y="396" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">Projects</text>
  <text x="38" y="414" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">（案件ボード 1 枚）</text>
  <text x="38" y="431" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">アプリとインフラの</text>
  <text x="38" y="448" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Issue・PR を 1 枚に</text>
  <text x="38" y="465" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">自動で載せる workflow は</text>
  <text x="38" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">リポジトリごと（Free は</text>
  <text x="38" y="499" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 つまで）</text>
  <g><title>GitHub</title><rect x="234.0" y="8.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(236.8,10.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="262" y="23" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">{案件}-app — 案件のメンバーが毎日触る</text>
  <text x="232" y="50" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">置き場所</text>
  <text x="393" y="50" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">中身</text>
  <text x="537" y="50" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">タグ</text>
  <text x="604" y="50" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">承認</text>
  <text x="232" y="68" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">docs/01-requirements/</text>
  <text x="393" y="68" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要件定義書一式</text>
  <text x="537" y="68" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">req/vN</text>
  <text x="604" y="68" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">PM</text>
  <text x="232" y="84.5" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">docs/02-design/</text>
  <text x="393" y="84.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">基本設計書一式</text>
  <text x="537" y="84.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">—</text>
  <text x="604" y="84.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">設計の担当</text>
  <text x="232" y="101" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">specs/features/</text>
  <text x="393" y="101" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Gherkin（受け入れ条件）</text>
  <text x="537" y="101" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">spec/vN</text>
  <text x="604" y="101" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">PM・業務の担当</text>
  <text x="232" y="117.5" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">specs/design/</text>
  <text x="393" y="117.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">詳細の YAML・対応表</text>
  <text x="537" y="117.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">spec/vN</text>
  <text x="604" y="117.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">PM・業務の担当</text>
  <text x="232" y="134" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">design/…/entities/</text>
  <text x="393" y="134" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">エンティティ定義</text>
  <text x="537" y="134" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">spec/vN</text>
  <text x="604" y="134" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">データスチュワード</text>
  <text x="232" y="150.5" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">specs/unit/</text>
  <text x="393" y="150.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">単体テストの仕様</text>
  <text x="537" y="150.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">spec/vN</text>
  <text x="604" y="150.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">設計・業務の担当</text>
  <text x="232" y="167" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">db/</text>
  <text x="393" y="167" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DDL・スキーマの版</text>
  <text x="537" y="167" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">—</text>
  <text x="604" y="167" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">データスチュワード</text>
  <text x="232" y="183.5" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">src/・tests/</text>
  <text x="393" y="183.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">コードとテスト（※）</text>
  <text x="537" y="183.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">vX.Y.Z</text>
  <text x="604" y="183.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">開発の担当</text>
  <text x="232" y="200" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">.claude/・CLAUDE.md</text>
  <text x="393" y="200" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案件の設定・種別・hooks</text>
  <text x="537" y="200" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">—</text>
  <text x="604" y="200" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ハーネスの担当</text>
  <rect x="232" y="214" width="480" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="238.0" y="249.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(241.1,252.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="270" y="239" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">.github/workflows/（GitHub Actions）</text>
  <text x="270" y="256" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">spec-check・ci・review・build-loop（loop:run）・e2e</text>
  <text x="270" y="273" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">release: アプリとスキーマの反映だけ（環境は変えない）</text>
  <text x="270" y="290" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ルールセット: PR 必須・検査の合格・CODEOWNERS・force push 禁止</text>
  <g><title>GitHub</title><rect x="234.0" y="386.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(236.8,388.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="262" y="401" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">{案件}-infra — インフラの担当と IaC を書く担当だけ</text>
  <text x="262" y="424" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">IaC: 環境ごと（プレビュー・検証・本番）。Terraform を仮置き（未決 N41）</text>
  <text x="262" y="443" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Actions: 差分の確認（PR ごと）・反映（マージ後。本番は人の承認）</text>
  <text x="262" y="462" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">環境（ネットワーク・DB の設定・IAM）を変える権限はここだけ</text>
  <text x="262" y="481" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Issue は立てない。PR はアプリの Issue を指す</text>
  <text x="262" y="500" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">環境の変更はインフラの PR を先にマージする</text>
  <g><title>Terraform</title><rect x="235.0" y="411.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(237.5,413.5) scale(0.54167) translate(-0,-0)"><g fill="#844FBA"><path d="M1.44 0v7.575l6.561 3.79V3.787zm21.12 4.227l-6.561 3.791v7.574l6.56-3.787zM8.72 4.23v7.575l6.561 3.787V8.018zm0 8.405v7.575L15.28 24v-7.578z"/></g></g></g>
  <g><title>GitHub Actions</title><rect x="235.0" y="430.5" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(237.5,433) scale(0.54167) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="848" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AWS</text>
  <rect x="818" y="36" width="256" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon ECS</title><rect x="824.0" y="43.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,46.6) scale(0.24688) translate(-0,-0)"><g id="A28i2Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i2Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A28i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A28i2Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon Aurora</title><rect x="824.0" y="68.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,71.6) scale(0.24688) translate(-0,-0)"><g id="A28i3Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i3Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A28i3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A28i3Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Vercel</title><rect x="824.0" y="93.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,96.6) scale(0.65833) translate(-0,-0)"><g fill="#000000"><path d="m12 1.608 12 20.784H0Z"/></g></g></g>
  <g><title>OpenID Connect</title><rect x="824.0" y="118.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,121.6) scale(0.65833) translate(-0,-0)"><g fill="#F78C40"><path d="M14.54.889l-3.63 1.773v18.17c-4.15-.52-7.27-2.78-7.27-5.5 0-2.58 2.8-4.75 6.63-5.41v-2.31C4.42 8.322 0 11.502 0 15.332c0 3.96 4.74 7.24 10.91 7.78l3.63-1.71V.888m.64 6.724v2.31c1.43.25 2.71.7 3.76 1.31l-1.97 1.11 7.03 1.53-.5-5.21-1.87 1.06c-1.74-1.06-3.96-1.81-6.45-2.11z"/></g></g></g>
  <text x="960" y="54" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">直近: 検証環境（ECS・Aurora）</text>
  <text x="960" y="71" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">インフラのリポジトリが IaC で作る</text>
  <text x="960" y="88" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">E2E の実行先（いまは</text>
  <text x="960" y="105" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Vercel のプレビュー）</text>
  <text x="960" y="122" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI に書き込みの鍵は渡さない</text>
  <text x="960" y="139" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（OIDC）</text>
  <path d="M818.0,162.0 V256.0 H1074.0 V162.0 H925.5 L910.2,156.0 H821.0 L818.0,162.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <g><title>Amazon S3</title><rect x="824.0" y="185.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,188.6) scale(0.24688) translate(-0,-0)"><g id="A28i4Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i4Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A28i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A28i4Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A28i4Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>GitHub Actions</title><rect x="824.0" y="210.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,213.6) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="960" y="179" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">直近: エビデンスの</text>
  <text x="960" y="197" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">置き場所（S3）</text>
  <text x="960" y="214" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">いまは Actions の成果物</text>
  <text x="960" y="231" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（保存の期間は未確認）</text>
  <text x="960" y="248" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現新比較の結果もここへ</text>
  <rect x="818" y="264" width="256" height="134" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon S3</title><rect x="824.0" y="270.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,273.1) scale(0.24688) translate(-0,-0)"><g id="A28i5Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i5Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A28i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A28i5Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A28i5Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>GitHub</title><rect x="824.0" y="295.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,298.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>AWS Glue</title><rect x="824.0" y="320.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,323.1) scale(0.24688) translate(-0,-0)"><g id="A28i6Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i6Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A28i6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A28i6AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS</title><rect x="824.0" y="345.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,348.1) scale(0.395) translate(-0,-0)"><g id="A28i7Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A28i7Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A28i7Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon Bedrock</title><rect x="824.0" y="370.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,373.1) scale(0.24688) translate(-0,-0)"><g id="A28i8Icon-Architecture/48/Arch_Amazon-Bedrock_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i8Icon-Architecture-BG/48/Machine-Learning" fill="#01A88D"> <rect id="A28i8Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A28i8Icon-Service/48/Amazon-Bedrock_48" transform="translate(10.000000, 10.000000)" fill="#FFFFFF"> <path d="M41,20.9998818 C40.448,20.9998818 40,20.5508818 40,19.9998818 C40,19.4488818 40.448,18.9998818 41,18.9998818 C41.552,18.9998818 42,19.4488818 42,19.9998818 C42,20.5508818 41.552,20.9998818 41,20.9998818 L41,20.9998818 Z M16.977,41.8478818 L13.774,40.1018818 L17.515,37.8568818 L16.485,36.1428818 L11.738,38.9908818 L7,36.4058818 L7,30.5658818 L11.515,27.8568818 L10.485,26.1428818 L6,28.8338818 L2,26.4338818 L2,22.6178818 L7.447,19.8948818 L6.553,18.1048818 L2,20.3818818 L2,17.6178818 L6.956,15.1398818 L11,17.5658818 L11,20.3818818 L7.553,22.1048818 L8.447,23.8948818 L12.003,22.1168818 L15.557,23.8768818 L16.443,22.0848818 L13,20.3798818 L13,17.5658818 L17.515,14.8568818 C17.815,14.6768818 18,14.3508818 18,13.9998818 L18,8.99988178 L16,8.99988178 L16,13.4338818 L12,15.8338818 L8,13.4338818 L8,6.58788178 L11,4.92188178 L11,10.9998818 L13,10.9998818 L13,3.81088178 L16.024,2.12988178 L21.002,4.61588178 L21.001,26.4498818 L10.463,33.1558818 L11.537,34.8438818 L21.001,28.8218818 L21,39.4338818 L16.977,41.8478818 Z M38,28.9998818 C38.552,28.9998818 39,29.4488818 39,29.9998818 C39,30.5508818 38.552,30.9998818 38,30.9998818 C37.448,30.9998818 37,30.5508818 37,29.9998818 C37,29.4488818 37.448,28.9998818 38,28.9998818 L38,28.9998818 Z M30,38.9998818 C29.448,38.9998818 29,38.5508818 29,37.9998818 C29,37.4488818 29.448,36.9998818 30,36.9998818 C30.552,36.9998818 31,37.4488818 31,37.9998818 C31,38.5508818 30.552,38.9998818 30,38.9998818 L30,38.9998818 Z M32,5.99988178 C32.552,5.99988178 33,6.44888178 33,6.99988178 C33,7.55088178 32.552,7.99988178 32,7.99988178 C31.448,7.99988178 31,7.55088178 31,6.99988178 C31,6.44888178 31.448,5.99988178 32,5.99988178 L32,5.99988178 Z M41,16.9998818 C39.698,16.9998818 38.598,17.8388818 38.184,18.9998818 L23.001,18.9998818 L23.001,14.9998818 L32,14.9998818 C32.553,14.9998818 33,14.5518818 33,13.9998818 L33,9.81588178 C34.161,9.40188178 35,8.30188178 35,6.99988178 C35,5.34588178 33.654,3.99988178 32,3.99988178 C30.346,3.99988178 29,5.34588178 29,6.99988178 C29,8.30188178 29.839,9.40188178 31,9.81588178 L31,12.9998818 L23.001,12.9998818 L23.002,3.99788178 C23.002,3.61888178 22.788,3.27288178 22.449,3.10388178 L16.447,0.104881781 C16.151,-0.0421182195 15.803,-0.0341182195 15.515,0.125881781 L6.515,5.12588178 C6.197,5.30188178 6,5.63688178 6,5.99988178 L6,13.3818818 L0.553,16.1048818 C0.214,16.2748818 0,16.6208818 0,16.9998818 L0,26.9998818 C0,27.3508818 0.185,27.6768818 0.485,27.8568818 L5,30.5658818 L5,36.9998818 C5,37.3658818 5.2,37.7028818 5.521,37.8778818 L16.521,43.8778818 C16.671,43.9588818 16.835,43.9998818 17,43.9998818 C17.179,43.9998818 17.356,43.9518818 17.515,43.8568818 L22.515,40.8568818 C22.815,40.6768818 23,40.3508818 23,39.9998818 L23,32.9998818 L29,32.9998818 L29,35.1838818 C27.839,35.5978818 27,36.6978818 27,37.9998818 C27,39.6538818 28.346,40.9998818 30,40.9998818 C31.654,40.9998818 33,39.6538818 33,37.9998818 C33,36.6978818 32.161,35.5978818 31,35.1838818 L31,31.9998818 C31,31.4478818 30.553,30.9998818 30,30.9998818 L23,30.9998818 L23.001,26.9998818 L33.586,26.9998818 L35.301,28.7148818 C35.113,29.1058818 35,29.5378818 35,29.9998818 C35,31.6538818 36.346,32.9998818 38,32.9998818 C39.654,32.9998818 41,31.6538818 41,29.9998818 C41,28.3458818 39.654,26.9998818 38,26.9998818 C37.538,26.9998818 37.106,27.1128818 36.715,27.3008818 L34.707,25.2928818 C34.52,25.1048818 34.266,24.9998818 34,24.9998818 L23.001,24.9998818 L23.001,20.9998818 L38.184,20.9998818 C38.598,22.1608818 39.698,22.9998818 41,22.9998818 C42.654,22.9998818 44,21.6538818 44,19.9998818 C44,18.3458818 42.654,16.9998818 41,16.9998818 L41,16.9998818 Z" id="A28i8Fill-3"></path> </g> </g></g></g>
  <text x="960" y="293" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">近い将来: 仕様のカタログ</text>
  <text x="960" y="310" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ファイル: S3（GitHub から同期）</text>
  <text x="960" y="327" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">項目の対応: Glue Data Catalog の</text>
  <text x="960" y="344" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務文脈</text>
  <text x="960" y="361" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI へ: AWS Context か</text>
  <text x="960" y="378" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Bedrock KB</text>
  <rect x="818" y="406" width="256" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon ECS</title><rect x="824.0" y="424.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,427.1) scale(0.24688) translate(-0,-0)"><g id="A28i9Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i9Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A28i9Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A28i9Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="960" y="431" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">G3: ループを回すランナー</text>
  <text x="960" y="448" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS など</text>
  <text x="210" y="88" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">導入</text>
  <text x="210" y="228" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="478" y="352" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">接続先などの値を渡す（AWS 側に置く。二重に持たない）</text>
  <text x="736" y="94" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">アプリ</text>
  <text x="724" y="430" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">環境</text>
  <text x="542" y="536" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。仕様書の正本はアプリのリポジトリに残し、AWS のカタログへは同期だけ（正本を移すかは N44）。2 つに分けるかは N46</text>
  <text x="542" y="554" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Context は東京で提供されていない。検証環境はまだ無い（D-12）</text>
  <text x="10" y="582" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,572.0 V588.0 H76.0 V572.0 H60.9 L59.4,568.0 H53.0 L50.0,572.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイルの置き場</text>
  <rect x="196.0" y="570" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="228" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">まだ無い（直近・近い将来・G3）</text>
  <path d="M427.91999999999996 578 L461.91999999999996 578" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA28)"/>
  <text x="467.92" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">導入・読む・反映</text>
  <path d="M581.92 578 L615.92 578" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA28)"/>
  <text x="621.92" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照・後で同期</text>
</svg>

<!-- /diagram:a-28 -->

---

## 1. リポジトリの分け方 — 案件ごとに 2 つ

**案件ごとのリポジトリは、アプリ（`{案件}-app`）とインフラ（`{案件}-infra`）の 2 つにする案である（N46）。** 案件のメンバーが毎日触るのは、アプリのリポジトリ 1 つで済む。

| リポジトリ | 中身 | 案件のメンバー | 直す人 | 版の付け方 |
|---|---|---|---|---|
| **アプリ**（案件ごと） | 要件定義書・設計書・**仕様書**（Gherkin・詳細の YAML）・コード・テスト・アプリの CI | **毎日触る** | 3 チームと人 | 要件のタグ・設計（仕様）のタグ・リリースのタグ |
| **インフラ**（案件ごと） | IaC（環境ごと）・反映の workflow | インフラの担当だけ | インフラのチーム（`infra-architect`・`iac-engineer`・`deploy-engineer`。`infra-reviewer` は読むだけ。[エージェントチームとハーネス](08-agent-teams.md) §6）と、承認する人（インフラの担当） | 反映のタグ |
| ハーネス（共通。汎用版のリポジトリ） | 3 チームの Skill・Subagent・hooks・ルールのひな形・検査のスクリプト・テンプレート・マイグレのチーム（`/mig-team`） | 触らない（案件のリポジトリを作るときに写し、直しは同期の PR で受け取る） | ハーネスの担当。外側のループ（振り返り）の改善案を人がチェックして取り込む | 汎用版の版（`harness.yaml` の version と `.harness/lock.yaml`） |
| 知識（共通） | K1〜K10（業務・データの型・台帳・判定・アーキ・決定・過去案件・開発の仕方） | 触らない（読むだけ） | 持ち主ごと（CODEOWNERS）。置き場所は未決（N11） | 知識のタグ |

ハーネスは汎用版の持ち物で、案件のメンバーは直さない。直すと同期で衝突として PR に出る。不具合は、汎用版への要望 `docs/00-project/harness-feedback.yaml` に残す（[汎用版と試しの結果](17-harness-trial.md) §1）。

アプリとインフラを分ける理由は 3 つある。

| 理由 | 中身 |
|---|---|
| 権限 | 環境を変える権限はインフラのリポジトリの Actions だけに、アプリとスキーマの反映の権限はアプリのリポジトリに渡す（下） |
| レビュー | 環境の変更（費用・セキュリティ・本番）を、アプリの変更とは別の人が別の観点で見る |
| 変える頻度 | アプリは毎日、環境はまれ。インフラのリポジトリを触る人は少なくてよい |

**仕様書をアプリのリポジトリに置く理由**は、仕様・実装・テストを同じ Git で版管理し、仕様の変更とコードの変更を同じ PR で見られるようにするためである（BDD の記事の主張と同じ。[BDD のループ](09-bdd-loop.md) §2）。仕様だけ別のリポジトリにすると、どの版の仕様でどのコードが通ったかが追えなくなる。

**権限の分け方**（案。[確認事項一覧](../verification-items.md)の AI-08-14）

- 環境（ネットワーク・DB のインスタンスと設定・IAM）を変える権限は、インフラのリポジトリの Actions だけに渡す
- アプリのリポジトリに渡すのは、アプリの反映（イメージの登録とサービスの更新）と、DB のスキーマの反映（`deploy-db`）だけ
- `deploy-db` の権限は移行用のタスクだけを動かせるもの: そのタスクの `ecs:RunTask` と、移行用のタスクロールへの `iam:PassRole`
- どちらも GitHub OIDC で、信頼の条件でリポジトリを絞る

**2 つをまたぐときの決まり**（案）

| # | 決まり | 理由 |
|---|---|---|
| 1 | Issue はアプリのリポジトリにだけ立てる。インフラの PR は本文にアプリの Issue（`{組織}/{案件}-app#123` の形）を書く | 探す場所を 1 つにする |
| 2 | Projects（案件ボード）は 1 枚にし、両方の Issue・PR を載せる | Projects はほかのリポジトリの Issue・PR を載せられる。2 つを自動で載せるには GitHub Free では足りない（下） |
| 3 | 環境の変更が要るときは、インフラの PR を先にマージし、アプリの PR はそのあと | アプリが、まだ無い環境を前提にしない |
| 4 | 接続先などの環境の値はアプリのリポジトリに書かず、AWS 側（Parameter Store など）から読む | 同じ値を 2 か所で持たない |
| 5 | 実装のループがインフラを読む必要があるときは、Actions でインフラのリポジトリを読み取りだけで取り出す | 書き込みはインフラのチームとインフラの担当に限る（[汎用版と試しの結果](17-harness-trial.md) §1） |

決まり 2 の自動で載せる workflow はリポジトリごとに要り、作れる数は GitHub Free 1・Pro と Team 5・Enterprise Cloud 20 である（公式ドキュメント。確認事項一覧の AI-08-15）。

---

## 2. 2 つのリポジトリの構成（案）

**要件・設計・仕様・コード・テストはアプリに、環境の設計と IaC はインフラに置く。**

```
{案件}-app/
├── CLAUDE.md               ハーネスの部品 §2。案件の種別（project_type）も書く（正本は project.yaml）
├── project.yaml            案件の種別（project_type）・data_migration・インフラのリポジトリの名前（infra_repo）・/pj の既定
├── .claude/
│   ├── settings.json       権限・hooks（H1〜H13）。汎用版から写す
│   ├── rules/              ハーネスの部品 §3
│   └── skills/ agents/     汎用版から写したものと、案件固有のもの
├── .harness/lock.yaml      写した汎用版の版とファイルのハッシュ（同期のコマンドが使う）
├── .mcp.json               版を固定。チケット・チャットの MCP（認証情報は環境変数）。M365 は claude.ai のコネクタで、ここには書かない
├── docs/
│   ├── 00-project/         決定の記録（decisions.yaml。DC-NNN）と実行の記録（runs/。/pj の答え・読んだ版・結果）。汎用版と試しの結果 §1
│   ├── 01-requirements/    要件定義書一式（業務要件・システム要件）・RFP 項目一覧・問合せ一覧・用語集（YAML が原本。人が読む形は生成する。RFP の原本は置かない）
│   ├── 02-design/          基本設計書一式（同上）
│   └── templates/          顧客の指定の様式（Word・Excel・PowerPoint。ドキュメント生成 §3）
├── specs/
│   ├── features/{業務}/    Gherkin（*.feature）。AI が読む本体
│   ├── design/{業務}/      詳細の YAML（画面・API・ルール、entities/ にエンティティ定義。データ移行が有なら対応表も）
│   └── unit/{業務}/        単体テスト仕様（UT-NNN。パターンと期待値）
├── db/
│   ├── schema.sql          あるべき姿の DDL（YAML から生成。手で直さない）
│   ├── migrations/         スキーマの版（SQL。Actions が PR に足す）
│   ├── reference/          リファレンス値（Aurora と Glue への反映 §2 の ②）
│   └── data/               データの移し替え（人が書く）
├── src/
├── poc/                    PoC（凍結していない仕様で一部の機能だけ。poc-builder が作る。汎用版と試しの結果 §1）
├── Dockerfile・compose.yaml 開発の環境（env-engineer が作る。D-21）
├── migration/              移行のスクリプト（データ移行が「有」のとき）
├── tests/
│   ├── steps/              ステップ定義
│   ├── golden/             現行の出力（マイグレ・混在だけ）
│   ├── unit/
│   └── e2e/
└── .github/
    └── workflows/          §4

{案件}-infra/
├── CLAUDE.md               IaC の決まり（短く）
├── infra.yaml              環境の設計（infra-architect が書く。汎用版と試しの結果 §1）
├── .claude/
│   └── settings.json       権限・hooks（本番への書き込みを止める）
├── envs/
│   ├── preview/            E2E のプレビューの環境
│   ├── staging/            検証環境
│   └── prod/               本番（変更は人の承認）
├── modules/
└── .github/
    └── workflows/          差分の確認（PR ごと）・反映（マージ後。本番は人の承認）
```

- 汎用版 0.2.0 のインフラのひな形（`payload-infra/`）は、環境を `envs/poc/`（Vercel + Neon）と `envs/aws/` の 2 つに分けている。上の preview・staging・prod の分け方とは、まだ揃えていない（[汎用版と試しの結果](17-harness-trial.md) §1）
- 取り込んだ議事録・チケット・チャットと RFP の原本は、リポジトリに置かない（D-17）。要望一覧・RFP 項目一覧の出典は、元の場所へのリンクだけにする
- 議事録を MD ファイルなど AI が判断しやすい形で運用する場合の置き場所は、[PJ 運営ガイド](../pj-operation-guide.md)で整理してから本書に合わせる

---

## 3. Issue・ラベル・ブランチ

**ラベル・ブランチ・タグは、チームと人の関門に合わせて付ける案である。** ブランチの `{type}` をチームにするのは、どのチームの作業か（どの CODEOWNERS とどの hooks が効くか）を、名前から読めるようにするためである。

| もの | 決まり（案） |
|---|---|
| ラベル | `team:req` / `team:design` / `team:build`、`gate:req-approval` / `gate:spec-freeze` / `gate:acceptance`、`loop:run`（ループの起動）、`loop:blocked`（人を呼んだ） |
| Issue | 要件定義・設計は案件の Issue 1 本にチェックリスト。実装は**シナリオのまとまり（feature）ごとに 1 本**。立てるのはアプリのリポジトリだけ（§1） |
| ブランチ | `{type}/{日付}-{概要}`（[GitHub](03-github.md) §2 の形）に揃え、`{type}` にチームを入れる: `req/{日付}-{概要}`・`design/{日付}-{概要}`・`build/{日付}-{feature}`。ループは 1 feature 1 ブランチ |
| Projects | 案件ボード。列は関門に合わせる（要件 → 要件の承認待ち → 設計 → 設計の承認待ち → 実装のループ → 受入待ち → 完了） |
| タグ | `req/vN`（要件の承認）・`spec/vN`（設計の承認と仕様書の凍結）・`vX.Y.Z`（リリース） |

---

## 4. 守る設定と Actions

**案件の 2 つのリポジトリには、CODEOWNERS とルールセットを最初から入れる。** 本リポジトリは、どちらも使っていない（[GitHub](03-github.md) §3）。

| 守る設定 | 中身（案） |
|---|---|
| CODEOWNERS | 文書と仕様のパスごとに、承認する役割を割り当てる（次の表） |
| ルールセット（main の保護） | PR 必須・検査の合格が必須・CODEOWNERS の承認が必須・force push の禁止・**マージ前にブランチを最新にすることを必須**（スキーマのマイグレーションの版がぶつからないように。[設計チーム](13-design-team.md) §6） |

| CODEOWNERS のパス（案） | 承認する人 |
|---|---|
| `docs/01-requirements/` | PM（用語集 `glossary.yaml` は PM と業務の担当。[要件定義の入力・問合せ・用語集](12-requirements-input.md) §3） |
| `docs/02-design/` | 設計の担当 |
| **`specs/features/`・`specs/design/`** | **PM と業務の担当（受け入れの条件と、その期待値の細部だから）** |
| `specs/unit/` | 設計の担当と業務の担当（期待値） |
| `specs/design/{業務}/entities/`・`db/` | データスチュワード（[設計チーム](13-design-team.md) §6） |
| `tests/golden/` | 業務の担当（マイグレ・混在） |
| `tests/steps/` | 開発の担当 |
| インフラのリポジトリの全体 | インフラの担当 |

| Actions（案） | いつ | すること |
|---|---|---|
| `spec-check` | PR ごと | Gherkin・ID のつながり・単体テスト仕様の網羅などを検査し、生成した HTML のプレビューを付ける（下） |
| `req-release` | PM が起動する | 要件の検査（RFP の行き先・未回答の問合せ・業務要件のつながり・候補のままの用語。用語で止めるかは N51）を通したら、要件のタグ（`req/vN`）を打つ。タグはこの workflow だけが打てる（タグのルールセット。[要件定義の入力・問合せ・用語集](12-requirements-input.md) §2） |
| `build-loop` | ラベル `loop:run` | claude-code-action でループを回す（[BDD のループ](09-bdd-loop.md) §4） |
| `db-migrate` | エンティティ定義の YAML が変わった PR ごと | DDL を生成し、スキーマの次の版を PR に足し、同じ workflow の中で検査する（[設計チーム](13-design-team.md) §6） |
| `ci` | — | 型・lint・単体テスト・API のテスト。単体テストと単体テスト仕様の対応（`UT-NNN`）を検査する（[設計チーム](13-design-team.md) §7） |
| `e2e` | — | プレビューの環境に出して E2E を回し、エビデンスを成果物として残す（[BDD のループ](09-bdd-loop.md) §6）。プレビューの環境は、インフラのリポジトリで前もって作った共有の環境とし、アプリのリポジトリはサービスの更新だけを行う（案。確認事項一覧の AI-08-30） |
| `review` | — | 観点を分けた AI のレビュー（本リポジトリの `claude-code-review.yml` と同じ形） |
| `release` | — | アプリを反映する（GitHub OIDC。環境は変えない。[クラウド](04-cloud.md)） |
| `poc-deploy` | 人が手で起動する | `poc/` を Vercel + Neon に出す（[汎用版と試しの結果](17-harness-trial.md) §1） |
| インフラの workflow | インフラのリポジトリの PR ごと・マージ後 | PR ごとに差分を確かめ、マージ後に反映する。本番は環境ごとの承認を通す |
| `sync-catalog`（近い将来） | — | 承認した仕様書と設計の項目を AWS のカタログへ同期する（§5.2） |

「いつ」が「—」の行は、起動の条件を本書に書いていない。

`spec-check` が見るもの（案）:

- Gherkin の構文・タグ（要件 ID が実在するか）・[設計チーム](13-design-team.md) §4 の ID のつながり
- 業務要件のつながり（[要件定義チーム](11-requirements-team.md) §5 の 4 つの検査）
- 用語の検査（[要件定義の入力・問合せ・用語集](12-requirements-input.md) §3。止めるか警告にとどめるかは未決。N51）
- 単体テスト仕様の網羅（[設計チーム](13-design-team.md) §7）
- 凍結した版から `specs/` が変わっていたら人の承認を要求する
- 変わった YAML から生成した HTML のプレビューを PR に付け、承認する人はそれを見る
- 要件の PR では、RFP の全項目の行き先と、設計に要る項目・曖昧な言葉・未回答の問合せ（[要件定義の入力・問合せ・用語集](12-requirements-input.md) §2）を見る

---

## 5. AWS の扱い

**E2E・エビデンス・運用で AWS を使うのは、AWS の検証環境ができてからの案である。** いまは検証環境が無い（D-12）。

### 5.1 直近（検証環境ができてから）

| 使うところ | 中身（案） | いま |
|---|---|---|
| E2E の実行先 | PoC 段階は Vercel のプレビュー（D-12）。AWS の検証環境ができたら、IaC で作った検証環境（ECS・Aurora）に出して E2E を回す | 検証環境は無い |
| エビデンスの置き場 | Actions の成果物（artifact）。検証環境ができたら S3 に移す | — |
| 認証 | GitHub OIDC。長期の鍵を置かず、AI に書き込みの鍵を渡さない。ロールの分け方は §1 | 本リポジトリでは使っていない |
| 環境のデータ・運用 | [環境のコード化と、運用保守の AI との協業](../architecture/11-env-and-operation.md) §1・§2 のとおり（IaC・AWS Ops Agent は読み取りから） | — |

### 5.2 近い将来 — 仕様書を AWS のカタログで管理する

**版と承認は GitHub に残し、Actions が AWS へ同期する案である。** 仕様書を AWS のカタログで管理したい意向があるため、[データの意味の管理](../architecture/13-data-meaning.md) と同じ形にした。直近は GitHub に置く。

| 置くもの | AWS の置き場所（案） | 理由・未確認 |
|---|---|---|
| 仕様書のファイル（Gherkin・YAML・設計書の書き出し） | S3 | 文書の置き場所 |
| 仕様の項目（要件・機能・シナリオ・エンティティの対応） | Glue Data Catalog の業務文脈 | Glue Data Catalog はデータのメタデータの置き場所で、**文書そのものを置く所ではない**。項目の対応だけを載せる案。東京で使えるかは未確認（[データの意味の管理](../architecture/13-data-meaning.md) §5.1、確認事項一覧の AI-08-9） |
| エージェントへの渡し方 | AWS Context（MCP）か、Bedrock のナレッジベース | AWS Context は東京で提供されていない（[データの意味の管理](../architecture/13-data-meaning.md) §5.1） |
| エビデンス | S3（保存の期間は契約と監査で決める） | — |

**正本を AWS へ移すかは決めていない**（[エージェントチームとハーネス](08-agent-teams.md) §11 の N44）。移すなら、承認（CODEOWNERS）と版（タグ）を AWS 側でどう持つかを先に決める必要がある。

### 5.3 ループを回す場所

GitHub が用意する使い捨ての Ubuntu から始め、回数が増えたら AWS 上の自前のランナー（ECS など）に移す案である（[ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) §2。N32 の候補: オーケストレーターの置き場所）。実行の時間の上限と費用は未確認（確認事項一覧の AI-08-10）。

---

## 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| [Adding items automatically（GitHub Docs）](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically) と [Adding items to your project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project) | curl（5,663 字・8,734 字） | §1（Projects にほかのリポジトリの Issue・PR を載せる・自動で載せる workflow の数） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2027-01-01（エージェントチームとハーネスから分けた） |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-16** |
| 元の文書 | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 案件のリポジトリの分け方と構成、Issue・ブランチ・守る設定・Actions、AWS の扱い |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（元の頁） / [インプリメント設計「設計チーム」](13-design-team.md) / [インプリメント設計「ハーネスの部品」](15-harness-parts.md) / [インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) |
