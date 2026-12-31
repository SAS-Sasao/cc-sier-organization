# 04 データモデル — データを整理する枠と、ハブと個別アプリの仕分け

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

**渡す物**: 要件定義書へ「C-4 概念データモデル」「D-2 マルチテナント要件」、概要設計書へ「G-1 論理データモデル」「G-4 テナント分離方式」。**この文書で受け持つ成果物**: 「E-1 アーキテクチャ方針」。

<!-- /diagram:o-01 -->

---

**目的**: データ設計と業務の担当が、データをハブ（全アプリが共有する場所）と個別アプリのどちらに置くかを、同じ基準で判定する頁である（To-Be の案）。

**背景**: アプリごとに持つと、名称や税区分がずれたまま残る。価格や部品表のような 1 つのアプリの業務と一体の物までハブに上げると、各アプリが身動きできなくなる。

**伝えること**:

1. 判定の基準は「2 つ以上のアプリが、業務の処理中に同じ値を使うか」である。照会・表示や分析だけで使うものは数えない
2. 63 のエンティティ（データの種類）は、ゴールデンマスタ 23・共通コード 14・共通トランザクション 4・個別アプリ 21・MDM（マスタデータ管理）の外 1 に分けた（意味は §3.1）。ハブに上げる範囲は未決で、件数は仮である（Q-40）
3. 区分を 1 つに決めたエンティティでも、中の属性は分けて持つ。全社 ID と共通の属性はハブ、業務の属性は各アプリに置く案である

## 全体の見取り図

**図 A-04** 汎化したデータモデル

縦はデータの層（§1.1）、横は主題（§1.2）で、升目にエンティティを区分（§3.1）ごとの箱でまとめた。箱には代表の名前と件数を書き、線はまとまりの間の参照を表す。全社 ID を持つリソースを、関係・ルール・伝票が指す。線は、鳥の足の側が参照する側（多）、縦棒の側が参照される側（1）である。

<!-- diagram:a-04 -->

<svg viewBox="0 -28 1620 800" class="fit" data-name="14" role="img" aria-label="汎化したデータモデル。縦はリファレンス・リソース・関係・ビジネスルール・トランザクションと残高の 5 層、横は自社組織・取引先・品目・横断の 4 主題。升目ごとに代表の名前と件数を書き、63 件のうち MDM の外の 1 件を除く 62 件を入れた。区分はゴールデンマスタ 23、共通コード 14、共通トランザクション 4（仮）、個別アプリ 21。線は参照で、鳥の足が多の側。会社と取引先は法人を指す（推奨案。N2 で未決）。所属などの関係は会社・組織の升目を、取引口座は取引先と会社を、品目×拠点は品目と拠点を、取引条件は取引口座を、単位換算と在庫ルールは品目を、在庫の移動は品目×拠点を指す。伝票の連結は各アプリの伝票と在庫を結ぶ。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aDMX" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bDMX" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="130" y="0" width="290" height="28" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="546" y="0" width="290" height="28" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="950" y="0" width="290" height="28" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="1304" y="0" width="290" height="28" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="36" width="1620" height="124" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="166" width="1620" height="124" rx="4" fill="var(--bg2)" stroke="none"/>
  <rect x="0" y="296" width="1620" height="124" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="426" width="1620" height="124" rx="4" fill="var(--bg2)" stroke="none"/>
  <rect x="0" y="556" width="1620" height="124" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M1095 172 L1095 88" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M420 187 L450 187" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M546 187 L516 187" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M691 238 L691 218" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1095 238 L1095 218" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M130 325 L116 325 L116 195 L130 195" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M836 316 L856 316 L856 195 L836 195" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M546 325 L528 325 L528 228 L301 228 L301 218" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M950 316 L936 316 L936 206 L950 206" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M950 338 L920 338 L920 291 L528 291" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M950 455 L936 455 L936 316" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M836 455 L876 455 L876 336 L836 336" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M836 585 L894 585 L894 344 L836 344" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M836 521 L894 521" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M1240 575 L1262 575 L1262 325 L1240 325" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1304 594 L1240 594" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1282 594 L1282 690 L691 690 L691 608" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1095 690 L1095 674" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1594 521 L1608 521 L1608 59 L1594 59" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M1594 651 L1608 651 L1608 521" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <text x="275" y="19" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">自社組織</text>
  <text x="691" y="19" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取引先</text>
  <text x="1095" y="19" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">品目</text>
  <text x="1449" y="19" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">横断</text>
  <text x="6" y="70" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">リファレンス</text>
  <text x="6" y="200" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">リソース</text>
  <text x="6" y="330" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">関係</text>
  <text x="6" y="451" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ビジネス</text>
  <text x="6" y="469" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ルール</text>
  <text x="6" y="581" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">トランザク</text>
  <text x="6" y="599" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ション・残高</text>
  <rect x="130" y="42" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="275" y="61" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">役職・組織の種別</text>
  <text x="275" y="78" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 2 件</text>
  <rect x="130" y="108" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="275" y="127" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">雇用区分</text>
  <text x="275" y="144" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="546" y="42" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="691" y="61" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取引先の区分・締め</text>
  <text x="691" y="78" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 2 件</text>
  <rect x="950" y="42" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1095" y="61" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">品目区分・分類</text>
  <text x="1095" y="78" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 2 件</text>
  <rect x="1304" y="42" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1449" y="61" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">通貨・税・勘定科目ほか</text>
  <text x="1449" y="78" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 6 件</text>
  <rect x="130" y="172" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="275" y="191" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">会社・組織・拠点・従業員</text>
  <text x="275" y="208" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 7 件</text>
  <rect x="130" y="238" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="275" y="257" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">設備・作業区</text>
  <text x="275" y="274" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="450" y="174" width="66" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="483" y="193" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">法人</text>
  <text x="483" y="210" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">推奨案</text>
  <rect x="459.12" y="159" width="56.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="487.56" y="172.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N2</text>
  <rect x="546" y="172" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="691" y="191" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取引先・拠点・口座</text>
  <text x="691" y="208" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 3 件</text>
  <rect x="546" y="238" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="691" y="257" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取引先の担当者</text>
  <text x="691" y="274" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="950" y="172" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="1095" y="191" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">品目</text>
  <text x="1095" y="208" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 1 件</text>
  <rect x="950" y="238" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="1095" y="257" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ロット・シリアル</text>
  <text x="1095" y="274" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通トランザクション 1 件</text>
  <rect x="1212" y="224" width="24" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1224" y="237.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮</text>
  <rect x="130" y="302" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="275" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">所属・階層・原価の対応</text>
  <text x="275" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 3 件</text>
  <rect x="546" y="302" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="691" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取引口座・役割ほか</text>
  <text x="691" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 3 件</text>
  <rect x="546" y="368" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="691" y="387" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">得意先 × 担当営業</text>
  <text x="691" y="404" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="950" y="302" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="1095" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">品目×拠点・代替品</text>
  <text x="1095" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 2 件</text>
  <rect x="1176" y="288" width="60" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1206" y="301.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">拠点は仮</text>
  <rect x="950" y="368" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1095" y="387" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取引先の品番</text>
  <text x="1095" y="404" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="1304" y="302" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="1449" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">コード対応表</text>
  <text x="1449" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 1 件</text>
  <rect x="130" y="432" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="275" y="451" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">承認経路・人事の規程</text>
  <text x="275" y="468" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 3 件</text>
  <rect x="332" y="418" width="84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="374" y="431.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">承認は要判断</text>
  <rect x="546" y="432" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="691" y="451" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取引条件</text>
  <text x="691" y="468" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 1 件（付帯）</text>
  <rect x="775.12" y="418" width="56.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="803.56" y="431.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N4</text>
  <rect x="546" y="498" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="691" y="517" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">与信・価格・仕入単価</text>
  <text x="691" y="534" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 3 件</text>
  <rect x="950" y="432" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="1095" y="451" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">単位換算・在庫ルール</text>
  <text x="1095" y="468" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 2 件（付帯）</text>
  <rect x="1176" y="418" width="60" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1206" y="431.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">在庫は仮</text>
  <rect x="950" y="498" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1095" y="517" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">価格表・部品表・補充</text>
  <text x="1095" y="534" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 3 件</text>
  <rect x="1304" y="432" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1449" y="451" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">採番・端数処理</text>
  <text x="1449" y="468" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 2 件</text>
  <rect x="1304" y="498" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1449" y="517" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">仕訳の決め方</text>
  <text x="1449" y="534" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="130" y="562" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="275" y="581" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">勤怠・給与・評価の記録</text>
  <text x="275" y="598" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <rect x="546" y="562" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="691" y="581" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">受注〜請求・発注・受入</text>
  <text x="691" y="598" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 2 件</text>
  <rect x="950" y="562" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="1095" y="581" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">在庫の移動と残高・引当</text>
  <text x="1095" y="598" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通トランザクション 2 件</text>
  <rect x="1093.2" y="548" width="142.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1164.6" y="561.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮 Q-40・引当は要判断</text>
  <rect x="950" y="628" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1095" y="647" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">製造指図・POS の売上</text>
  <text x="1095" y="664" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 2 件</text>
  <rect x="1304" y="562" width="290" height="46" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="1449" y="581" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">伝票の連結</text>
  <text x="1449" y="598" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通トランザクション 1 件</text>
  <rect x="1566" y="548" width="24" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1578" y="561.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮</text>
  <rect x="1304" y="628" width="290" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1449" y="647" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">仕訳・元帳</text>
  <text x="1449" y="664" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">個別 1 件</text>
  <path d="M1101 172 L1095 162 L1089 172" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1089 95 L1101 95" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M427 193 L427 181" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M443 181 L443 193" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M539 181 L539 193" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M523 193 L523 181" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M697 238 L691 228 L685 238" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M685 225 L697 225" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1101 238 L1095 228 L1089 238" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1089 225 L1101 225" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M130 319 L120 325 L130 331" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M123 189 L123 201" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M836 322 L846 316 L836 310" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M843 201 L843 189" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M546 319 L536 325 L546 331" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M295 225 L307 225" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M950 310 L940 316 L950 322" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M943 200 L943 212" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M950 332 L940 338 L950 344" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M950 449 L940 455 L950 461" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M836 461 L846 455 L836 449" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M843 342 L843 330" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M836 591 L846 585 L836 579" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M843 350 L843 338" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M836 527 L846 521 L836 515" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1240 581 L1250 575 L1240 569" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1247 331 L1247 319" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1304 588 L1294 594 L1304 600" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1247 600 L1247 588" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M685 615 L697 615" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1089 681 L1101 681" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1594 527 L1604 521 L1594 515" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1601 65 L1601 53" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M1594 657 L1604 651 L1594 645" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="6" y="712" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">法人は推奨案で足した箱で、会社と取引先が法人を指す。63 件には数えない。利用者・権限は MDM の外（1 件。X13）で、升目に入れていない。</text>
  <text x="6" y="730" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">同じ升目の中の参照（拠点 → 会社、引当 → 在庫など）と、個別アプリからの参照の多くは線にしていない。</text>
  <text x="10" y="760" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="748" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ゴールデンマスタ 23 件</text>
  <rect x="235.84" y="748" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="267.84" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通コード 14 件</text>
  <rect x="385.68" y="748" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="417.68" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通トランザクション 4 件（仮）</text>
  <rect x="624.56" y="748" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="656.56" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別アプリ 21 件</text>
  <rect x="774.4" y="747" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="792.4" y="760.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">札</text>
  <text x="816.4" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決・仮・要判断</text>
  <path d="M930.4 756 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M954.4 750 L944.4 756 L954.4 762" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="960.4" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照する側（多）</text>
  <path d="M1074.4 756 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M1091.4 750 L1091.4 762" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="1104.4" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照される側（1）</text>
  <path d="M1225.36 756 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <text x="1265.36" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照</text>
  <path d="M1307.36 756 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="1347.36" y="760" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別アプリからの参照（主なもの）</text>
</svg>

<!-- /diagram:a-04 -->

1 件ずつの置き場所・区分・決める人は [エンティティの一覧](14-entity-list.md)、取引 23 件の仕分けと取引テーブルの列のそろえ方は [取引の仕分けと項目](15-transaction-items.md)、どこに置き・どう流すかは [データの置き場所と管理](05-data-future.md) にある。

---

## 1. 整理の枠組み

データは、層（縦）・主題（横）・誰の持ち物か（テナント）の 3 つの軸で整理する。[システム構成](02-system.md)と同じく「**マスタはデータ HUB 方式**」（Q-02: 「全データ保有」の持ち方、未決）を前提とする。

### 1.1 縦軸 — データの「層」

| 層 | 何か | 例 | 変わり方 |
|---|---|---|---|
| **リファレンス** | 区分・コードの一覧。他のデータが「どれに当たるか」を指すための値 | 通貨、税区分、品目区分、役職 | ほとんど変わらない。法令や組織の決めごとで変わる |
| **リソース** | 業務の主語・目的語になる実体。1 件ずつ名前と識別子を持つ | 従業員、取引先、品目、倉庫 | 追加・変更がときどき起きる。**名寄せの対象** |
| **関係** | リソースどうしの結びつき。いつからいつまで、が付く | 所属（従業員 × 組織）、取引先の役割、品目 × 倉庫 | 異動・取引開始などで変わる |
| **ビジネスルール** | 業務の計算や判断に使う条件 | 取引条件、価格表、部品表、承認経路 | 業務の見直しで変わる。**アプリの処理と一体** |
| **トランザクション・残高** | 日々増える記録と、その結果としての状態 | 受注、在庫の移動、仕訳 | 毎日増える |

- **関係を独立させた理由**: 「従業員がどの組織にいるか」は従業員の属性でも組織の属性でもなく、有効期間を持つ別のデータである。リソースの中に入れると、異動の履歴が持てない（[ERP 入門「マスタと履歴」](../basics/03-master-rireki.md) §3.2）
- **トランザクションを入れた理由**: 製品の括り方の決定（D-09）で「MDM にはトランザクションも含む（例: 在庫）」と決まっている。マスタだけの表にすると、在庫の置き場所（MDM にどこまで上げるか〈Q-40〉）が表から消える
- **製品の括り方の決定（D-09）の読み方**: この決定は「ERP と HCM が共有するものが MDM」と定めている。例の在庫は、ERP の中の 3 アプリ（販売・生産・店舗）が共有するものである。そこで本書は、**ERP の中のアプリどうしで共有するもの（品目など）も MDM に含める**と解釈している（未確認）

### 1.2 横軸 — データの「主題」

| 主題 | 何の話か | 中心になるリソース |
|---|---|---|
| **自社組織** | 自分たちの会社の中のこと | 会社、組織（部門）、従業員、拠点、倉庫、店舗 |
| **取引先** | 外の会社・人とのこと | 取引先、取引先の拠点（請求先・納入先）、銀行口座 |
| **品目** | 売り買いし、作る物のこと | 品目、ロット |
| **横断** | 上の 3 つのどれにも属さないこと | 通貨、税率、カレンダー、勘定科目、コード対応表 |

**横断**の列を置くのは、税率や通貨が 3 つの主題すべてから使われ、どれか 1 つに入れると持ち主が分からなくなるためである。

### 1.3 もう 1 つの軸 — 誰の持ち物か（テナント）

GrowthNow は 1 つの製品を多くの会社（テナント）で使う。そのため、マスタには「製品が配るもの」と「顧客が持つもの」がある。

| 範囲 | 例 | 誰が更新するか |
|---|---|---|
| **製品（全テナント共通）** | 通貨、国、消費税率、祝日 | 製品の提供元。法令の改定などで、全テナントへ一度に配る |
| **製品標準 + テナント追加** | 単位、品目区分、勘定科目の体系（製品が標準を配り、テナントが足す） | 標準は提供元、追加は顧客 |
| **テナント** | 取引先、品目、従業員、組織 | 顧客 |

**ゴールデンマスタはテナントごとに作る。** 名寄せはテナントの中だけで行い、テナントをまたいで「同じ取引先だ」と結ぶことはしない。顧客のデータを他社の処理に使わないためである。これは**推奨で、マルチテナントの分離水準（Q-03）と、顧客 A だけ昨日に戻すか（Q-36）の決め方に依存する**。

**製品標準 + テナント追加のコードは 2 か所に分けて置く**（推奨）。

- 標準は製品共通の置き場所に置き、テナントが足した分だけをハブに置く。全テナントで共通のコードをどのスキーマに置くかは未決である（N1。案は [データの置き場所と管理](05-data-future.md) §2.4 の食い違い 1。案 a なら `ref`）
- テナントを作るときに、標準をハブへ写すことはしない。写すと、標準の改定を全テナントへ配り直すことになる
- [エンティティの一覧](14-entity-list.md) §2 の「置き場所（正本）」の列で「製品共通 + ハブ」と書いたものがこれに当たる

---

## 2. 汎化したデータモデル

主題が違っても、ゴールデンマスタは同じ型で作れる。

### 2.1 全体の配置

ゴールデンマスタはリソースと関係の段に集まり、ビジネスルールの段は多くが個別アプリに残る（図 A-04。件数は §3.4）。図の描き方の決まりは次のとおり。

- 升目に入れたのは、63 件のうち MDM の外の利用者・権限（X13）を除く 62 件である
- 個別アプリからハブへの線は、主なものだけを描いた
- 同じ升目の中の参照と、組織の階層（O12）・取引先どうしの関係（P8）のような自分の仲間への参照は、線にしていない
- **法人**の箱は §2.3 の推奨案 B で足したもので、63 件には数えない（自社の会社と取引先を法人の共通台帳で揃えるか〈N2〉は未決）

### 2.2 4 列に共通する型

変わらない ID 台帳を中心に置き、変わるもの（版・関係）と区分（共通コード）を外に出す。

**図 A-05** ゴールデンマスタの共通の型

品目を例にしたデータモデル図（ER 図）で、線の端の鳥の足は多、縦棒は 1 を表す。アプリの表に 1 品目あたり何行あるかは確かめていない（図では「多」で描いた）。

<!-- diagram:a-05 -->

<svg viewBox="0 -28 1084 568" class="fit" data-name="14" role="img" aria-label="ゴールデンマスタの持ち方の型。品目を例にした ER 図。hub スキーマの中心に全社 ID だけを持つ ID 台帳を置く。版（名称・基準単位・税区分・JAN と有効期間）は ID 台帳を指し、区分は共通コードのコード値で持つ。関係は 2 つの ID と種類と有効期間を持ち、別の ID 台帳と結ぶ。コード対応表は各アプリのコードと全社 ID を結ぶ。付帯ルール（単位換算・在庫の管理ルール）は品目 1 件に付く。販売・生産・拡張の各スキーマの表は、版ではなく ID 台帳を外部キーで指す。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aGPT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bGPT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="1" y="0" width="1082" height="324" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="622" y="32" width="220" height="129" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="616" y="36" width="220" height="129" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <path d="M220 80 L290 80" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M610 80 L540 80" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M830 80 L900 80" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M610 250 L500 250 L500 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M830 236 L900 236" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M240 250 L320 250 L320 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M360 390 L360 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M430 390 L430 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M920 390 L920 345 L470 345 L470 150" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="14" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">hub スキーマ — ゴールデンマスタ（品目の例）</text>
  <rect x="10" y="40" width="210" height="91" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="11" y="41" width="208" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="10" y1="66" x2="220" y2="66" stroke="var(--accent)" stroke-width="1"/>
  <text x="115" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">コード対応表</text>
  <text x="19" y="84" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">販売の商品コード</text>
  <text x="19" y="103" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID</text>
  <text x="19" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行期は必須</text>
  <rect x="290" y="40" width="250" height="110" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="291" y="41" width="248" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="290" y1="66" x2="540" y2="66" stroke="var(--accent)" stroke-width="1"/>
  <text x="415" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ID 台帳</text>
  <text x="299" y="84" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID</text>
  <text x="299" y="103" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">作った日</text>
  <text x="299" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">廃止した日</text>
  <text x="299" y="141" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">中身は変えない</text>
  <rect x="610" y="40" width="220" height="129" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="611" y="41" width="218" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="610" y1="66" x2="830" y2="66" stroke="var(--accent)" stroke-width="1"/>
  <text x="720" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">版</text>
  <text x="619" y="84" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID</text>
  <text x="619" y="103" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">名称・基準単位</text>
  <text x="619" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">税区分・JAN</text>
  <text x="619" y="141" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">有効期間（4/1〜）</text>
  <text x="619" y="160" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">版を足していく</text>
  <rect x="900" y="40" width="174" height="110" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="901" y="41" width="172" height="25" rx="3" fill="var(--bg2)"/><line x1="900" y1="66" x2="1074" y2="66" stroke="var(--muted)" stroke-width="1"/>
  <text x="987" y="58" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">共通コード</text>
  <text x="909" y="84" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">コード値</text>
  <text x="909" y="103" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">品目区分・単位・税区分</text>
  <text x="909" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">区分の名前が変わっても</text>
  <text x="909" y="141" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">版は直さない</text>
  <rect x="10" y="200" width="230" height="110" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="11" y="201" width="228" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="10" y1="226" x2="240" y2="226" stroke="var(--accent)" stroke-width="1"/>
  <text x="125" y="218" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">付帯ルール</text>
  <text x="19" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID</text>
  <text x="19" y="263" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">単位換算</text>
  <text x="19" y="282" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">在庫の管理ルール</text>
  <text x="19" y="301" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 件に付く値だけハブ（§3.2）</text>
  <rect x="610" y="200" width="220" height="110" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="611" y="201" width="218" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="610" y1="226" x2="830" y2="226" stroke="var(--accent)" stroke-width="1"/>
  <text x="720" y="218" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">関係</text>
  <text x="619" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ID・ID</text>
  <text x="619" y="263" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">種類</text>
  <text x="619" y="282" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">有効期間</text>
  <text x="619" y="301" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">品目 × 拠点、代替品など</text>
  <rect x="900" y="200" width="174" height="72" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.2"/><rect x="901" y="201" width="172" height="25" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="900" y1="226" x2="1074" y2="226" stroke="var(--accent)" stroke-width="1"/>
  <text x="987" y="218" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">別の ID 台帳</text>
  <text x="909" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">拠点・組織・取引先の ID</text>
  <text x="909" y="263" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">同じ型で作る</text>
  <text x="14" y="356" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">各アプリのスキーマ — アプリだけが使う属性</text>
  <rect x="130" y="390" width="260" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/><rect x="131" y="391" width="258" height="25" rx="3" fill="var(--bg2)"/><line x1="130" y1="416" x2="390" y2="416" stroke="var(--muted)" stroke-width="1"/>
  <text x="260" y="408" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">販売（sales）</text>
  <text x="139" y="434" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID（外部キー）</text>
  <text x="139" y="453" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">販売単位・標準売価</text>
  <text x="139" y="472" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">販売の可否</text>
  <rect x="405" y="390" width="260" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/><rect x="406" y="391" width="258" height="25" rx="3" fill="var(--bg2)"/><line x1="405" y1="416" x2="665" y2="416" stroke="var(--muted)" stroke-width="1"/>
  <text x="535" y="408" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産（production）</text>
  <text x="414" y="434" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID（外部キー）</text>
  <text x="414" y="453" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">部品表・工順</text>
  <text x="414" y="472" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">リードタイム</text>
  <rect x="790" y="390" width="260" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/><rect x="791" y="391" width="258" height="25" rx="3" fill="var(--bg2)"/><line x1="790" y1="416" x2="1050" y2="416" stroke="var(--muted)" stroke-width="1"/>
  <text x="920" y="408" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">拡張（ext）</text>
  <text x="799" y="434" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全社品目 ID（外部キー）</text>
  <text x="799" y="453" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">顧客が足した項目</text>
  <text x="255" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">対応</text>
  <path d="M220 86 L230 80 L220 74" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M283 74 L283 86" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="575" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ID を持つ</text>
  <path d="M610 74 L600 80 L610 86" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M547 86 L547 74" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="873" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">コード値</text>
  <path d="M830 86 L840 80 L830 74" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M893 74 L893 86" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="555" y="243" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ID を持つ</text>
  <path d="M610 244 L600 250 L610 256" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M494 156 L506 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="865" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">ID を持つ</text>
  <path d="M830 242 L840 236 L830 230" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M893 230 L893 242" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="280" y="243" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">1 件に付く</text>
  <path d="M240 256 L250 250 L240 244" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M314 156 L326 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M366 390 L360 380 L354 390" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M354 156 L366 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M436 390 L430 380 L424 390" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M424 156 L436 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M926 390 L920 380 L914 390" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M464 156 L476 156" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="486" y="368" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ID 台帳を指す（版は指さない）</text>
  <text x="10" y="524" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="512" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ハブの表（ゴールデンマスタ）</text>
  <rect x="268" y="512" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="300" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通コード</text>
  <rect x="378" y="512" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="410" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリの表（個別）</text>
  <path d="M536 520 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M560 514 L550 520 L560 526" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="566" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照する側（多）</text>
  <path d="M680 520 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M697 514 L697 526" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="710" y="524" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照される側（1）</text>
</svg>

<!-- /diagram:a-05 -->

| 部品 | 中身 | なぜ分けるか |
|---|---|---|
| **ID 台帳** | 全社 ID と、作った日・廃止した日だけを持つ。**中身は変えない** | 他のテーブルが外部キーで指す先を、変わらないものにするため。社名などが変わっても、業務のデータは同じ相手を指し続ける |
| **版** | 名称・住所・区分などの属性と、有効期間 | 社名変更や組織改編のたびに新しい版を足し、過去の版は残す |
| **関係** | 2 つの ID と、関係の種類と、有効期間 | 所属・役割・品目 × 倉庫を同じ形で持てる |
| **区分への参照** | 共通コード（リファレンス）のコード値 | 区分の名前が変わっても、データ側を直さずに済む |
| **アプリの属性** | 各アプリのスキーマに置き、全社 ID で ID 台帳を指す | アプリ固有の項目を増やしても、ハブを変えずに済む |

**ビジネスルールは汎化しない。** 価格表・部品表・取引条件を汎用の表 1 つにまとめる設計は採らない（§6.3）。

### 2.3 自社組織と取引先を「法人」で揃える

自社の会社も取引先も、どちらも**法人**である。グループ会社どうしの取引では、同じ会社が「自社の会社」でも「取引先」でもある。推すのは、法人だけを共通の台帳にする案 B である（**未決。N2**）。

| 案 | 中身 | 判断 |
|---|---|---|
| A 主題ごとに別の台帳 | 自社の会社と取引先を別々に持つ | グループ会社間の取引で、同じ法人を 2 回登録することになる |
| **B 法人だけ共通の台帳にする** | 法人（法人番号・正式名称・所在地）を 1 つの台帳に持ち、自社の会社・取引先はそれを指す | **推奨**。インボイス登録番号の確認も 1 か所で済む |
| C 当事者を 1 つに | 人と組織（従業員・取引先の担当者も含む）を「当事者」に統合する | 採らない。従業員の個人情報と取引先のデータが同じ台帳に混ざり、権限の切り分けが難しくなる |

---

## 3. 仕分け — ゴールデンマスタか、個別アプリか

エンティティを 4 つの区分に分け、5 つの問いで判定する。§3.2 の次が §3.4 なのは、間の節（63 件の一覧）を [エンティティの一覧](14-entity-list.md) へ移したためである。

### 3.1 4 つの区分

| 区分 | 何か | 正本の置き場所 | 更新のしかた |
|---|---|---|---|
| **ゴールデンマスタ** | 2 つ以上のアプリが同じ値を使い、**同じものだと識別する必要がある**リソースと関係。および、その 1 件ごとに付く値で、アプリ間でずれると結果が食い違うもの（**付帯ルール**。§3.2） | ハブ（`hub` スキーマ） | ハブの API 経由（現行の案。登録・変更する場所〈N26〉は未決）。取引先・品目は申請と承認を通す |
| **共通コード** | 2 つ以上のアプリが使う区分・コードの一覧と、テナントに 1 つずつの設定値（端数処理・採番など）。名寄せは要らない | 製品共通はハブの外（[データの置き場所と管理](05-data-future.md) §2.4 の食い違い 1）、テナント設定はハブ | 製品共通は提供元のリリース、テナント設定は管理画面 |
| **共通トランザクション** | **2 つ以上のアプリが書く**取引・残高 | データ HUB（下の箇条） | 各アプリが API で記録する（在庫・ロットはサービス HUB の API） |
| **個別アプリ** | 1 つのアプリの業務処理と一体のもの | そのアプリのスキーマ | そのアプリだけが更新する。**移行後は全社 ID を必ず持つ**（移行期の既存アプリはコード対応表 X7 で結ぶ。§6.2） |

**共通トランザクションの置き場所**

- 在庫・引当・ロットなど、サービス HUB とデータ HUB の「両方」で持つものは、即時はサービス HUB が受け、正本はデータ HUB である（両方で持つデータはデータ HUB が完全な正本〈D-13〉）
- 伝票の連結（X8）はデータ HUB だけに置く（サービス HUB で受けるかは N27）
- 共通トランザクションの範囲は**仮置き**である（MDM にどこまで上げるか〈Q-40〉）

### 3.2 判定のしかた

次の 5 つの問いを順に当てて、区分を決める。

**図 A-06** ゴールデンか個別かの判定

ひし形が問い、箱が答えである。

<!-- diagram:a-06 -->

<svg viewBox="0 -28 1084 496" class="fit" data-name="14" role="img" aria-label="ゴールデンマスタか個別アプリかの判断の流れ。2 つ以上のアプリが業務の処理中に同じ値を使わなければ個別アプリ（照会だけ・分析だけ・アプリごとに別の値は数えない）。使う場合、日々増える記録なら、2 つ以上のアプリが書くときは共通トランザクション、書かないときは個別アプリでハブには伝票の連結だけを置く。記録でない場合、同一と識別するか、ゴールデンマスタの 1 件に付く値ならゴールデンマスタ。違う場合、法令や標準で決まれば製品共通の共通コード、決まらなければテナント設定の共通コード。属性ごとに同じ問いを当てる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aMDC" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bMDC" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M210 84 L250 84" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M450 84 L490 84" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M690 84 L740 84" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M110 116 L110 320" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M350 116 L350 168" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M350 232 L350 320" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M250 200 L170 200 L170 320" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M590 116 L590 320" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M840 116 L840 176" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M940 84 L1064 84 L1064 353 L1044 353" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aMDC)"/>
  <path d="M110 52 L210 84 L110 116 L10 84 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="110" y="88.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">処理中に共有するか</text>
  <path d="M350 52 L450 84 L350 116 L250 84 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="350" y="88.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">日々増える記録か</text>
  <path d="M590 52 L690 84 L590 116 L490 84 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="590" y="88.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">同一と識別するか</text>
  <path d="M840 52 L940 84 L840 116 L740 84 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="840" y="88.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">法令・標準で決まるか</text>
  <path d="M350 168 L450 200 L350 232 L250 200 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="350" y="204.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">2 つ以上が書くか</text>
  <text x="110" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 つ以上のアプリが</text>
  <text x="110" y="34" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">同じ値を使うか</text>
  <text x="350" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受注・在庫の移動など</text>
  <text x="350" y="34" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">増えていく記録</text>
  <text x="590" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">名寄せが要るか、または</text>
  <text x="590" y="34" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">その 1 件に付く値か</text>
  <text x="840" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">法令や標準で</text>
  <text x="840" y="34" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決まる値か</text>
  <text x="118" y="142" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">照会だけ・分析だけ・</text>
  <text x="118" y="159" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">アプリごとに別の値は</text>
  <text x="118" y="176" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">数えない</text>
  <rect x="10" y="320" width="200" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="110" y="340.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">個別アプリ</text>
  <text x="110" y="357.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">そのアプリのスキーマ</text>
  <text x="110" y="374.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（全社 ID は持つ）</text>
  <rect x="250" y="320" width="200" height="66" rx="4" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="350" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">共通トランザクション</text>
  <text x="350" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブ。例: 在庫</text>
  <rect x="387.2" y="306" width="58.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="416.6" y="319.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">仮 Q-40</text>
  <rect x="490" y="320" width="200" height="66" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="590" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ゴールデンマスタ</text>
  <text x="590" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブ。申請と承認で更新</text>
  <rect x="740" y="176" width="200" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="840" y="201" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">共通コード（製品共通）</text>
  <text x="840" y="218" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">提供元が全テナントへ配る</text>
  <rect x="830" y="320" width="214" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="937" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">共通コード（テナント設定）</text>
  <text x="937" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハブ。顧客が管理画面で設定</text>
  <text x="230" y="77" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="470" y="77" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="715" y="77" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="102" y="200" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="358" y="146" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="358" y="282" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="244" y="192" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="178" y="272" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ハブには伝票の連結だけ</text>
  <text x="598" y="222" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="848" y="146" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="1058" y="220" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="10" y="414" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">1 つのエンティティを丸ごと仕分けるのではない。属性ごとに同じ問いを当てる（品目なら、税区分はゴールデン・部品表は個別。§4）。</text>
  <text x="10" y="452" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="440" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ゴールデンマスタ</text>
  <rect x="196" y="440" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="228" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通コード</text>
  <rect x="306" y="440" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="338" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">共通トランザクション</text>
  <rect x="476" y="440" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="508" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個別アプリ</text>
  <rect x="586" y="439" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="604" y="452.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">札</text>
  <text x="628" y="452" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仮・未決</text>
</svg>

<!-- /diagram:a-06 -->

| 問い | なぜこの問いか |
|---|---|
| **処理中に共有するか** | 2 つ以上のアプリが、業務の処理中に同じ値を使うか。1 つのアプリしか使わないなら、ハブに置く理由が無い |
| 日々増える記録か | マスタとトランザクションで、置き方も更新の頻度も違う |
| 2 つ以上のアプリが書くか | 在庫のように複数のアプリが増減させるものは、どれか 1 つの中に置けない（D-09） |
| **同一と識別するか** | 同じものだと識別する必要があるか。またはその 1 件ごとに付く値か |
| 法令や標準で決まるか | 決まるなら製品が全テナントへ配る。決まらないなら顧客の設定 |

**「処理中に共有する」に数えないもの**

- **照会・表示だけ、分析だけで使うもの。** 照会は持ち主のアプリの API で読めばよい。分析は分析基盤（DWH を何にするか〈Q-32〉）で、全社 ID を使って結べる
- **アプリごとに別の値を持つもの**

どちらも数えると、ほとんどのデータがハブに上がる。

**「同一と識別する」の例**

- 取引先・品目・従業員は、アプリごとにコードが違っても「同じ相手」と分かる必要がある
- 品目の単位換算のように**ゴールデンマスタの 1 件に付く値**も、同じ値で計算しないと食い違うので一緒に置く
- 区分のコード表やテナントに 1 つの設定値は、分かれば足りる

**2 つ以上のアプリが関わるのに、個別にしたもの（7 件）**

| # | エンティティ | 関わるアプリ | 個別にした理由 |
|---|---|---|---|
| O15 | 承認経路 | 全アプリ | **要判断**。共通の承認の仕組みを作るかで変わる（N3） |
| P6 | 取引先の担当者 | 販売・購買 | 営業の窓口と購買の窓口は別の人で、**同じ値を使わない** |
| P12 | 与信限度 | 販売（会計は照会） | 決めて判定に使うのは販売だけ。会計は**照会するだけ**なので販売の API で読む |
| P14 | 仕入・外注の単価と条件 | 購買・生産 | 購買が対象なら購買が持ち、生産は照会するだけ。対象外なら生産だけが使う（購買・在庫は対象か〈**Q-31**〉次第） |
| I7 | 取引先の品番 | 販売・購買 | 得意先品番は販売、仕入先品番は購買が持ち、**値が別** |
| I10 | 販売価格・価格表 | 販売・店舗 | 販売の価格表と店舗の売価は**別の値**（§4.1） |
| I12 | 生産・補充の条件 | 生産・店舗 | 生産の条件（リードタイム・ロット）と店舗の補充の条件は**別の値** |

**ルールの段で、ゴールデンにしたもの（3 件）**

| # | エンティティ | 付く先 | ゴールデンにした理由 |
|---|---|---|---|
| P11 | 取引条件 | 取引口座（P9） | 販売の請求と会計の債権で締め日・支払日がずれると、入金の予定が合わなくなる（**推奨**。取引条件をハブに置くか〈N4〉は未決） |
| I8 | 単位換算 | 品目（I3） | 販売で 1 箱と数えたものを在庫で何個と数えるかがずれると、在庫が合わなくなる |
| I9 | 在庫の管理ルール | 品目（I3） | 在庫を共通に置く場合（仮）、ロット・期限の扱いは在庫と一体 |

**同じルールの段でも、X9 採番の規則と X10 税の端数処理は共通コード（テナント設定）にした。** 1 件ごとに付く値ではなく、テナントに 1 つの設定だからだ。

### 3.4 集計

ゴールデンマスタはリソースと関係に集まり、ルールは 15 件中 10 件が個別である。価格・部品表・給与規程のように 1 つのアプリの業務処理と一体のものは、MDM に上げると各アプリが身動きできなくなるためである。ルールでゴールデンにした 3 件（P11・I8・I9）の理由は §3.2 にある。

| 区分 | 自社組織 | 取引先 | 品目 | 横断 | 計 |
|---|---|---|---|---|---|
| ゴールデンマスタ | 10 | 7 | 5 | 1 | **23** |
| 共通コード | 2 | 2 | 2 | 8 | **14** |
| 共通トランザクション | 0 | 0 | 3 | 1 | **4** |
| 個別アプリ | 6 | 7 | 6 | 2 | **21** |
| MDM の外 | 0 | 0 | 0 | 1 | **1** |
| 計 | 18 | 16 | 16 | 13 | **63** |

| 層 | ゴールデン | 共通コード | 共通トランザクション | 個別 | MDM の外 |
|---|---|---|---|---|---|
| リファレンス | 0 | 12 | 0 | 1 | 0 |
| リソース | 11 | 0 | 1 | 2 | 0 |
| 関係 | 9 | 0 | 0 | 2 | 0 |
| ビジネスルール | 3 | 2 | 0 | 10 | 0 |
| トランザクション・残高 | 0 | 0 | 3 | 6 | 0 |
| （層なし） | 0 | 0 | 0 | 0 | 1 |

---

## 4. 1 つのエンティティを縦に割る

**「品目マスタはどこに置くか」では粗すぎる。** 1 つのエンティティの属性を、決める人と使うアプリで割り振る（[システム構成](02-system.md) §1 の、項目ごとに決定権を割り当てる考え方を具体化したもの）。分けた属性は、全社 ID で結ぶ。

### 4.1 品目

| 置き場所 | 属性 | 決める | 理由 |
|---|---|---|---|
| **ハブ** | 全社品目 ID、正式名称、基準単位、品目区分、税区分、JAN | マスタ管理 | 全アプリが同じ値で使う。税区分がずれると請求と仕入で税額が食い違う |
| **ハブ** | 単位換算、在庫の管理ルール、品目 × 拠点 | マスタ管理・物流 | 在庫をハブに置く場合（仮）、在庫の数え方と一体 |
| 販売（`sales`） | 販売単位、標準売価、販売の可否 | 営業 | 販売の処理だけが使う |
| 生産（`production`） | 部品表、工順、リードタイム、ロットサイズ、内外製の区分 | 設計・生産技術・生産管理 | 所要量計算と一体 |
| 店舗 | 売場、棚、店舗での売価 | 店舗運営 | 店舗の運営だけが使う |
| 拡張（`ext`） | 顧客が足した項目（範囲は、顧客改修の線引き〈Q-01〉で決まる） | 顧客 | 本体のテーブルに列を足さない（[システム構成](02-system.md) §6） |

### 4.2 取引先

| 置き場所 | 属性 | 決める |
|---|---|---|
| **ハブ** | 全社取引先 ID、法人番号、正式名称、所在地、インボイスの登録番号 | 営業・購買が申請 → マスタ管理が承認 |
| **ハブ** | 役割（得意先・仕入先・外注先）、請求先・納入先・支払先、取引口座、取引条件、銀行口座 | 営業・購買・経理 |
| 販売 | 与信限度、得意先別の価格、担当営業、担当者 | 営業 |
| 購買（対象かは Q-31）・生産 | 仕入単価、外注の条件（取適法の明示事項） | 購買 |

### 4.3 従業員

| 置き場所 | 属性 | 決める |
|---|---|---|
| **ハブ** | 全社従業員 ID、氏名、所属（組織・役職・有効期間）、入社日・退職日 | 人事 |
| **ハブ** | 原価センタとの対応 | 経理 |
| HCM | 給与・評価・勤怠・家族・口座など | 人事 |

**給与や評価をハブに上げない理由**: 使うのは HCM だけで、しかも個人情報として最も厳しく扱うデータである。ハブに上げると、ハブを読む全アプリの権限設計に影響する。

---

## 6. 選択肢と、採らなかった案

推すのは、ゴールデンマスタの共通属性・共通コード・在庫と伝票の連結をハブに置く「中」の案である（**未決。Q-40**）。§4 の次が §6 なのは、間の章（取引）を [取引の仕分けと項目](15-transaction-items.md) へ移したためである。

### 6.1 MDM にどこまで上げるか（Q-40 の本体）

| 案 | ハブに置くもの | 長所 | 短所 | 判断 |
|---|---|---|---|---|
| 最小（ID と対応だけ） | 全社 ID とコード対応表だけ。名称や属性は各アプリ | 既存アプリの改修が最も少ない | **名称や税区分がアプリごとにずれたまま残る。** D-09（在庫を共通化）を満たせない | 採らない |
| **中（本書の案）** | ゴールデンマスタ 23 件の共通属性、共通コード、在庫と伝票の連結 | 統合の 3 要素（マスタ共有・伝票の連結・参照の整合）を満たし、アプリ固有の属性はアプリに残る | 在庫をハブに置くと、引当（I14）がどのサービスの仕事か決める必要がある | **推奨** |
| 最大（アプリの属性まで） | 品目の販売属性・生産属性、価格、部品表まで | 1 か所を見ればすべて分かる | ハブの変更がすべてのアプリに波及し、**各アプリが身動きできなくなる**（Q-40 の「上げすぎ」） | 採らない |

### 6.2 MDM の方式

一般に、MDM には「ID の対応だけを持つ」型から「すべての登録を MDM で行う」型まで、いくつかの方式があるとされる（**出典は未取得**。[確認事項一覧](../verification-items.md) の AR-04-5）。本書の案はそのうちの 2 つに当たる。

| 時期 | 方式 | 中身 |
|---|---|---|
| 移行期（B2） | **共存に近い形**: マスタの所有権は先にハブへ移す（[システム構成](02-system.md) §5）。既存アプリは自分のコードを持ち続け、コード対応表（X7）で全社 ID に結ぶ | 登録・変更はハブ経由に切り替える。既存アプリの画面からの登録をどう回すかは Q-37（既存アプリの組み込み方） |
| 移行後 | **集中**: 登録・変更はハブだけ。アプリは読む | [システム構成](02-system.md) §2.1 規則 2「マスタはハブが真」 |

### 6.3 ビジネスルールを汎用の表にするか

| 案 | 中身 | 判断 |
|---|---|---|
| 汎用の表 | 「対象・条件・値・有効期間」の 1 つの表に、価格も取引条件も部品表も入れる | **採らない。** 型と制約が DB で守れない（単価も員数も同じ文字列の列になる）。所要量計算のような重い処理が遅くなる。AI に作業させるとき、表の構造から意味が読み取れない |
| **ルールごとの専用の表** | 価格表・部品表・取引条件をそれぞれの表にする | **推奨**。汎化するのはリソースと関係だけ（§2.2） |

---

## 7. 用語

| 用語 | 本書での意味 |
|---|---|
| ゴールデンマスタ | テナントの中で「これが正しい」とする 1 件。全社 ID を持ち、ハブが正本。その 1 件に付く付帯ルール（取引条件・単位換算など。§3.1）も含める |
| MDM | マスタデータ管理。GrowthNow では、ERP と HCM が共有するデータ基盤の名前でもある（D-09） |
| ハブ | MDM の実体。`hub` スキーマとハブサービス |
| 全社 ID | ゴールデンマスタの識別子。アプリごとのコードとは別に持つ |
| 名寄せ | 別々に登録された同じ相手を、1 つの全社 ID にまとめること |
| ID 台帳 / 版 | 変わらない識別子の表 / 有効期間つきの属性の表（§2.2） |
| 共通コード | 区分・コードの一覧。名寄せは要らない |
| 共通トランザクション | 2 つ以上のアプリが書く取引・残高（在庫など）。[取引の仕分けと項目](15-transaction-items.md) §1 では、処理の途中で最新の値を読む取引も含める（§3.4 の 4 件と、同書 §5 の 6 件の違いはこのため） |
| 正本 | そのデータの正しい値を持つ場所。ほかの場所の値は写し |

7W2H は [取引の仕分けと項目](15-transaction-items.md) §2、汎化・引当・与信は同 §7 にある。「ハブ」と「データ HUB」「サービス HUB」の対応は、[データの置き場所と管理](05-data-future.md) §1.0 にある。

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2026-12-31 |
| ドキュメント種別 | アーキテクチャ（To-Be の案。v0.1 叩き台） |
| 文書 ID | **AR-04** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | C-4・D-2・E-1・G-1・G-4 |
| 対象 | **何を持つか**。汎化したデータモデルの枠組みと、MDM でゴールデンマスタとして扱うエンティティ／個別アプリだけで持つエンティティの仕分け（マスタ）。63 件の一覧と、複数のアプリにまたがる取引は、分けた 2 頁にある。**どこに置き・どう流すか**（2 つの HUB・スキーマ・読み書きの経路）は [データの置き場所と管理](05-data-future.md) |
| 決めたいこと | **Q-40「MDM にどこまで上げるか」（期限 12/19）**の判断材料。成果物 C-4（概念データモデル）の手前の整理 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [エンティティの一覧](14-entity-list.md) / [取引の仕分けと項目](15-transaction-items.md) / [アーキテクチャ全体像](00-overview.md) / [システム構成](02-system.md) / [データの置き場所と管理](05-data-future.md) / [データの意味の管理](13-data-meaning.md)（本書の仕分けをカタログにどう載せるか） / [インフラ構成](03-infrastructure.md)（スキーマの割り当て） / [ERP 入門「マスタと履歴」](../basics/03-master-rireki.md) / [成果物一覧](../requirements-deliverables.md)（C-4 概念データモデル） |

章と節の番号が飛ぶのは、2026-12-31 に頁を分けたためである（旧 §3.3 はエンティティの一覧へ、旧 §5 は取引の仕分けと項目へ移した）。
