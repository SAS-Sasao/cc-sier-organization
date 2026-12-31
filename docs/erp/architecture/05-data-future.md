# 05 データの置き場所と管理 — サービス HUB・データ HUB の役割と、読み書きの経路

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
  <rect x="518" y="170" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="189" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">データの置き場所と管理</text>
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

**渡す物**: 要件定義書へ「C-4 概念データモデル」、概要設計書へ「G-3 アーキテクチャ方針・確定版」。**この文書で受け持つ成果物**: 「E-1 アーキテクチャ方針」。

<!-- /diagram:o-01 -->

---

**目的**: 設計の担当とオーナーが、データをサービス HUB とデータ HUB のどちらに置き、どこから読み書きするかを決めるための頁である（素案）。

**背景**: アプリどうしを直接つなぐと線が絡まり、同じ値がアプリごとに食い違う。そこで、複数のアプリが使う共通の処理と、正式なデータを、2 つの HUB に分けて置く（オーナー方針）。

**伝えること**:

1. サービス HUB は、即時に読み書きするいまの値を持つ。データ HUB は、全社で 1 つの正式データを持つ。マスタは、読むのは直接、書くのは API 経由だけにする案である
2. 両方の HUB で持つデータの正本はデータ HUB（D-13）、個別の取引の正本は発生元のアプリである（D-14）
3. サービス HUB の作り方（N21）、マスタを登録する場所（N26）、データ HUB の置き場所（N27）は未決である

## 全体の見取り図

**図 A-23** サービス HUB とデータ HUB

オーナーのイメージ（2026-12-16）を図にした。左の列を上から下へ、利用者、業務アプリ、サービス HUB、同期、データ HUB の順に読む。右の列には、7 アプリをつなぐ線の数の比べと、持つ場所の 3 区分（中身は §1.0 の表）などを置いた。

<!-- diagram:a-23 -->

<svg viewBox="0 -28 1560 736" class="fit" data-name="14" role="img" aria-label="サービス HUB とデータ HUB。上から利用者（L1）、業務アプリ（L3）、サービス HUB（L4）、同期、データ HUB（L5 の hub）の順。業務アプリは自分のデータを持ち（取引の正本はアプリ。D-14）、アプリどうしは直接つながず、同期 API でサービス HUB を通す。サービス HUB には在庫の照会・引当・移動・ロット、与信（候補）・採番・承認の受付（候補）、同期 API の受け口、イベントの中継、仕訳ゲートウェイ、取込がある。仕訳は仕訳ゲートウェイから会計へ渡す。アプリの確定した取引とサービス HUB の結果は、時間または日次でデータ HUB へ同期し、データ HUB はマスタと取引の正式なデータを 1 つだけ持つ。マスタは業務アプリ（読むだけ）とサービス HUB へ配信する案で、分析・AI・BI はデータ HUB を読む。右上は 7 アプリをつなぐ線の数の比べで、直接つなぐと 21 本、サービス HUB を通すと 7 本。右の列には、つながりの系と記録の系、持つ場所の 3 区分（中身は案）も並べる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA23" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="8" y="76" width="1224" height="122" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="8" y="224" width="1192" height="160" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="150" y="254" width="504" height="74" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="662" y="254" width="388" height="74" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="8" y="490" width="1224" height="138" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <line x1="1330.0" y1="32.0" x2="1358.1" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1330.0" y1="32.0" x2="1365.1" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1330.0" y1="32.0" x2="1345.6" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1330.0" y1="32.0" x2="1314.4" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1330.0" y1="32.0" x2="1294.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1330.0" y1="32.0" x2="1301.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1358.1" y1="45.6" x2="1365.1" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1358.1" y1="45.6" x2="1345.6" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1358.1" y1="45.6" x2="1314.4" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1358.1" y1="45.6" x2="1294.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1358.1" y1="45.6" x2="1301.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1365.1" y1="76.0" x2="1345.6" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1365.1" y1="76.0" x2="1314.4" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1365.1" y1="76.0" x2="1294.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1365.1" y1="76.0" x2="1301.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1345.6" y1="100.4" x2="1314.4" y2="100.4" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1345.6" y1="100.4" x2="1294.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1345.6" y1="100.4" x2="1301.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1314.4" y1="100.4" x2="1294.9" y2="76.0" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1314.4" y1="100.4" x2="1301.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1294.9" y1="76.0" x2="1301.9" y2="45.6" stroke="var(--warn)" stroke-width="1"/>
  <line x1="1486.0" y1="68" x2="1486.0" y2="32.0" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="1486.0" y1="68" x2="1514.1" y2="45.6" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="1486.0" y1="68" x2="1521.1" y2="76.0" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="1486.0" y1="68" x2="1501.6" y2="100.4" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="1486.0" y1="68" x2="1470.4" y2="100.4" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="1486.0" y1="68" x2="1450.9" y2="76.0" stroke="var(--accent)" stroke-width="1.8"/>
  <line x1="1486.0" y1="68" x2="1457.9" y2="45.6" stroke="var(--accent)" stroke-width="1.8"/>
  <path d="M324.333 56 L324.333 76" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M687 56 L687 76" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M1049.67 56 L1049.67 76" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M223.286 188 L223.286 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M377.857 188 L377.857 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M532.429 188 L532.429 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M687 188 L687 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M841.571 188 L841.571 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M996.143 188 L996.143 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <path d="M1138.71 254 L1138.71 188" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M360 384 L360 412" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M1216 198 L1216 412" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M766 470 L766 490" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M136 490 L136 198" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M122 490 L122 384" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <path d="M1232 595 L1256 595" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA23)"/>
  <text x="16" y="20" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <text x="16" y="40" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <text x="16" y="57" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">SoE の窓口（解釈）</text>
  <rect x="150" y="0" width="348.667" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>TypeScript</title><rect x="156.0" y="17.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,20.1) scale(0.65833) translate(-0,-0)"><g fill="#3178C6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g></g></g>
  <text x="338.333" y="24.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">社員・店舗・倉庫</text>
  <text x="338.333" y="41.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面（TypeScript）</text>
  <rect x="512.667" y="0" width="348.667" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(519.7,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="701" y="24.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">顧客</text>
  <text x="701" y="41.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">EC・店頭</text>
  <rect x="875.3" y="0.0" width="348.7" height="56.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M881.3,0.0 V56.0 M1218.0,0.0 V56.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="1049.67" y="16" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">外部</text>
  <text x="1049.67" y="33" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">他社の API（アドオンは</text>
  <text x="1049.67" y="50" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化）</text>
  <g transform="translate(468.7,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="16" y="96" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <text x="16" y="116" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務アプリ</text>
  <text x="16" y="134" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（取引の正本）</text>
  <text x="16" y="176" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">取引が起きる場所</text>
  <text x="150" y="96" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">それぞれ自分のデータを持つ（正本はアプリ。D-14）。アプリどうしは直接つながない</text>
  <rect x="150.0" y="114.0" width="146.6" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Python</title><rect x="156.0" y="140.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,143.1) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <text x="237.286" y="139" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">販売管理</text>
  <text x="237.286" y="156" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Python</text>
  <text x="237.286" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（仮置き）</text>
  <rect x="304.6" y="114.0" width="146.6" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Java</title><rect x="310.6" y="140.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(313.65,143.08) scale(0.66) translate(-0,-0)"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z" fill="#000000"/></g></g>
  <text x="391.857" y="139" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産管理</text>
  <text x="391.857" y="156" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Java</text>
  <text x="391.857" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（仮置き）</text>
  <rect x="459.1" y="114.0" width="146.6" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="532.429" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">店舗管理</text>
  <rect x="530.914" y="102" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="566.314" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="613.7" y="114.0" width="146.6" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="687" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">購買</text>
  <rect x="685.486" y="102" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="720.886" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="768.3" y="114.0" width="146.6" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="841.571" y="147.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">HCM</text>
  <text x="841.571" y="164.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存</text>
  <rect x="922.9" y="114.0" width="146.6" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="996.143" y="138.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">勤怠・経費・</text>
  <text x="996.143" y="156.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">明細</text>
  <text x="996.143" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">群は仮</text>
  <rect x="994.629" y="102" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1030.03" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="1077.4" y="114.0" width="146.6" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="1150.71" y="139" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">会計</text>
  <text x="1150.71" y="156" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">イベントで</text>
  <text x="1150.71" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受ける</text>
  <rect x="1149.2" y="102" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1184.6" y="115.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <text x="16" y="244" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <text x="16" y="264" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">すぐに要る</text>
  <text x="16" y="282" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の処理</text>
  <text x="16" y="302" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">SoE 側・整理と中継</text>
  <rect x="32.16" y="319" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="64.08" y="332.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N21</text>
  <text x="150" y="244" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">複数のアプリが使い、アプリごとに持つと項目が増えて絡まる共通を整理する</text>
  <text x="158" y="271" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">SoE・SCM の共通（在庫まわり。当てはめは案）</text>
  <rect x="158.0" y="280.0" width="116.0" height="42.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="216" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">在庫の照会</text>
  <text x="216" y="314.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-01</text>
  <rect x="282.0" y="280.0" width="116.0" height="42.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="340" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">引当</text>
  <text x="340" y="314.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-02</text>
  <rect x="406.0" y="280.0" width="116.0" height="42.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="464" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">在庫の移動</text>
  <text x="464" y="314.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-03</text>
  <rect x="530.0" y="280.0" width="116.0" height="42.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="588" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ロット</text>
  <text x="588" y="314.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-04</text>
  <text x="670" y="271" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">取引の共通</text>
  <rect x="670.0" y="280.0" width="118.7" height="42.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="729.333" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">与信</text>
  <text x="729.333" y="314.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-13・候補</text>
  <rect x="796.7" y="280.0" width="118.7" height="42.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="856" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">採番</text>
  <text x="856" y="314.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-71</text>
  <rect x="923.3" y="280.0" width="118.7" height="42.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="982.667" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">承認の受付</text>
  <text x="982.667" y="314.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TR-72・候補</text>
  <rect x="1060.0" y="254.0" width="132.0" height="74.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="1126" y="270" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">仕訳</text>
  <text x="1126" y="288" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ゲートウェイ</text>
  <text x="1126" y="305" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計へは 1 経路</text>
  <text x="1126" y="322" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（構成の規則 1）</text>
  <rect x="1060.0" y="336.0" width="132.0" height="40.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>AWS Transfer Family</title><rect x="1066.0" y="345.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1069.1,348.1) scale(0.24688) translate(-0,-0)"><g id="A23i0Icon-Architecture/48/Arch_AWS-Transfer-Family_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A23i0Icon-Architecture-BG/48/Migration-Transfer" fill="#01A88D"> <rect id="A23i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M51.924,21.3825 C51.77,21.7565 51.404,21.9995 51,21.9995 L47,21.9995 L47,27.9995 L49,27.9995 C49.553,27.9995 50,28.4475 50,28.9995 L50,51.9995 C50,52.5515 49.553,52.9995 49,52.9995 L15,52.9995 C13.346,52.9995 12,51.6535 12,49.9995 L12,21.9995 C12,21.4475 12.447,20.9995 13,20.9995 L24.076,20.9995 C24.386,20.9995 24.679,21.1435 24.868,21.3885 L26.884,23.9995 L31,23.9995 L31,25.9995 L26.393,25.9995 C26.083,25.9995 25.79,25.8565 25.601,25.6115 L23.585,22.9995 L14,22.9995 L14,49.9995 C14,50.5505 14.448,50.9995 15,50.9995 C15.552,50.9995 16,50.5505 16,49.9995 L16,28.9995 C16,28.4475 16.447,27.9995 17,27.9995 L31,27.9995 L31,29.9995 L18,29.9995 L18,49.9995 C18,50.3525 17.928,50.6855 17.816,50.9995 L48,50.9995 L48,29.9995 L47,29.9995 L45,29.9995 L43,29.9995 L43,27.9995 L45,27.9995 L45,20.9995 C45,20.4475 45.447,19.9995 46,19.9995 L48.586,19.9995 L43,14.4135 L37.414,19.9995 L40,19.9995 C40.553,19.9995 41,20.4475 41,20.9995 L41,25.9995 L41,29.9995 L41,31.9995 L45,31.9995 C45.404,31.9995 45.77,32.2435 45.924,32.6165 C46.079,32.9905 45.993,33.4205 45.707,33.7065 L37.707,41.7065 C37.512,41.9025 37.256,41.9995 37,41.9995 C36.744,41.9995 36.488,41.9025 36.293,41.7065 L28.293,33.7065 C28.007,33.4205 27.921,32.9905 28.076,32.6165 C28.231,32.2435 28.596,31.9995 29,31.9995 L33,31.9995 L33,25.9995 L35,25.9995 L35,32.9995 C35,33.5515 34.553,33.9995 34,33.9995 L31.414,33.9995 L37,39.5855 L42.586,33.9995 L40,33.9995 C39.447,33.9995 39,33.5515 39,32.9995 L39,29.9995 L39,25.9995 L39,21.9995 L35,21.9995 C34.596,21.9995 34.231,21.7565 34.076,21.3825 C33.921,21.0085 34.007,20.5785 34.293,20.2925 L42.293,12.2925 C42.684,11.9025 43.317,11.9025 43.707,12.2925 L51.707,20.2925 C51.993,20.5785 52.079,21.0085 51.924,21.3825" id="A23i0AWS-Transfer-Family_Icon-48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1140" y="352.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">取込</text>
  <text x="1140" y="369.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ファイル・SFTP</text>
  <rect x="154.0" y="336.0" width="434.0" height="40.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="150.0" y="351.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="587.0" y="351.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="371" y="352.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">同期 API の受け口</text>
  <text x="371" y="369.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">P2P でつながない線の集約点</text>
  <path d="M616.0,336.0 H1042.0 A8.0,20.0 0 0 1 1042.0,376.0 H616.0 A8.0,20.0 0 0 1 616.0,336.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M1042.0,336.0 A8.0,20.0 0 0 0 1042.0,376.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="826" y="352.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">イベントの中継</text>
  <text x="826" y="369.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アプリ → アプリの通り道</text>
  <text x="231.286" y="215" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">同期 API</text>
  <text x="1132.71" y="215" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳を渡す</text>
  <text x="16" y="425" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">同期</text>
  <text x="16" y="442" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3・L4 → L5</text>
  <text x="16" y="459" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">時間・日次</text>
  <text x="16" y="476" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（分の遅れは別）</text>
  <rect x="300" y="412" width="932" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="766" y="429" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">確定した取引とマスタの変更を送る</text>
  <text x="766" y="446" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">イベント（Outbox）と定時の同期。間隔は時間・日次</text>
  <text x="766" y="463" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伝票の連結 TR-70・操作の記録 TR-73 は分の遅れ（置き場所は §1.0）</text>
  <rect x="368.16" y="403" width="99.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="418.08" y="416.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">間隔は未決 N27</text>
  <text x="368" y="398" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">サービス HUB の結果（引当・移動など）</text>
  <text x="1209" y="398" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">アプリの確定した取引</text>
  <text x="16" y="510" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L5 データ基盤</text>
  <text x="16" y="530" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ HUB</text>
  <text x="16" y="548" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（唯一の</text>
  <text x="16" y="566" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">正式データ）</text>
  <g><title>Amazon Aurora</title><rect x="16.0" y="578.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(19.1,581.1) scale(0.24688) translate(-0,-0)"><g id="A23i1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A23i1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A23i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A23i1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="42.0" y="578.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(45.1,581.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="150" y="509" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">マスタも取引も、時間または日次で同期した「正式なデータ」を 1 つだけ持つ</text>
  <path d="M150.0,530.0 A130.5,7.0 0 0 1 411.0,530.0 V596.0 A130.5,7.0 0 0 1 150.0,596.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M150.0,530.0 A130.5,7.0 0 0 0 411.0,530.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="280.5" y="557.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">マスタ（MDM）</text>
  <text x="280.5" y="574.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 23・</text>
  <text x="280.5" y="591.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード 14</text>
  <rect x="343.16" y="511" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="375.08" y="524.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N26</text>
  <path d="M421.0,530.0 A130.5,7.0 0 0 1 682.0,530.0 V596.0 A130.5,7.0 0 0 1 421.0,596.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M421.0,530.0 A130.5,7.0 0 0 0 682.0,530.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="551.5" y="557.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">トランザクション</text>
  <text x="551.5" y="574.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全アプリの確定取引と</text>
  <text x="551.5" y="591.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス HUB の結果</text>
  <path d="M692.0,530.0 A130.5,7.0 0 0 1 953.0,530.0 V596.0 A130.5,7.0 0 0 1 692.0,596.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M692.0,530.0 A130.5,7.0 0 0 0 953.0,530.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="822.5" y="557.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">伝票の連結</text>
  <text x="822.5" y="574.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">元の取引 ↔ 先の取引</text>
  <text x="822.5" y="591.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（X8）</text>
  <path d="M963.0,530.0 A130.5,7.0 0 0 1 1224.0,530.0 V596.0 A130.5,7.0 0 0 1 963.0,596.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M963.0,530.0 A130.5,7.0 0 0 0 1224.0,530.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="1093.5" y="557.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">履歴</text>
  <text x="1093.5" y="574.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">追記のみ・基準日で引ける</text>
  <text x="1093.5" y="591.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">訂正・削除の記録</text>
  <text x="150" y="620" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">置き場所（同じ Aurora の別スキーマか別の DB か）は未決（N27）。L5 のほかの区画は図 A-19</text>
  <text x="774" y="485" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">時間・日次で同期</text>
  <text x="143" y="436" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">アプリへ配信（読むだけ）</text>
  <text x="143" y="454" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">サービス HUB へ配信（案）</text>
  <text x="1408" y="16" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">7 アプリをつなぐ線の数</text>
  <circle cx="1330.0" cy="32.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1358.1" cy="45.6" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1365.1" cy="76.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1345.6" cy="100.4" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1314.4" cy="100.4" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1294.9" cy="76.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1301.9" cy="45.6" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="1330" y="128" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">直接（P2P）: 21 本</text>
  <circle cx="1486.0" cy="32.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1514.1" cy="45.6" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1521.1" cy="76.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1501.6" cy="100.4" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1470.4" cy="100.4" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1450.9" cy="76.0" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1457.9" cy="45.6" r="6" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <circle cx="1486.0" cy="68.0" r="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="1486" y="128" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">サービス HUB: 7 本</text>
  <rect x="1256" y="148" width="304" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1408" y="165.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">SoE（つながりの系）</text>
  <text x="1408" y="182.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者の操作に応える側</text>
  <text x="1408" y="199.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">速さ・止まらないこと</text>
  <text x="1408" y="216.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（呼び方は解釈。未確認）</text>
  <rect x="1256" y="466" width="304" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1408" y="485.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">SoR（記録の系）</text>
  <text x="1408" y="502.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正式な記録を持つ側</text>
  <text x="1408" y="519.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正しさ・1 つであること</text>
  <text x="1408" y="536.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（呼び方は解釈。未確認）</text>
  <rect x="1256" y="562" width="304" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1408" y="583" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">分析・AI・BI</text>
  <text x="1408" y="600" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ HUB を</text>
  <text x="1408" y="617" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む（L6）</text>
  <text x="1256" y="256" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">持つ場所の</text>
  <text x="1334" y="256" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">3 区分（中身は案）</text>
  <rect x="1256" y="268" width="304" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1408" y="287.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">サービス HUB だけ</text>
  <text x="1408" y="304.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L5 のサービス HUB のデータ</text>
  <rect x="1256" y="320" width="304" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1408" y="339.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">両方</text>
  <text x="1408" y="356.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">いまの値は L4、正式は L5 の hub</text>
  <rect x="1256" y="372" width="304" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1408" y="391.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">データ HUB だけ</text>
  <text x="1408" y="408.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L5 の hub</text>
  <text x="1256" y="438" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">各区分の中身は §1.0 の表</text>
  <text x="1554" y="672" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置。太い枠がこの図の層</text>
  <rect x="691.12" y="681" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="739.56" y="696.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <rect x="792" y="681" width="64" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="824" y="696.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口バー</text>
  <rect x="860" y="681" width="108.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="914.44" y="696.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text>
  <rect x="972.88" y="681" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1021.32" y="696.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <rect x="1073.76" y="681" width="112.72" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1130.12" y="696.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L4 サービス HUB</text>
  <rect x="1190.48" y="681" width="96.88" height="22" rx="11" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1238.92" y="696.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">L5 データ基盤</text>
  <rect x="1291.36" y="681" width="96.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1339.8" y="696.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <rect x="1392.24" y="681" width="84.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1434.68" y="696.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L7 実行基盤</text>
  <rect x="1481.12" y="681" width="72.88" height="22" rx="11" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="1517.56" y="696.3" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="10" y="654" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="640.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,640.0 V660.0 M70.0,640.0 V660.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外のシステム</text>
  <rect x="172.0" y="640.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="204" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ・処理</text>
  <rect x="298.0" y="640.0" width="18.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="294.0" y="646.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="315.0" y="646.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="326" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">API</text>
  <path d="M369.2,640.0 H386.5 A4.3,10.0 0 0 1 386.5,660.0 H369.2 A4.3,10.0 0 0 1 369.2,640.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M386.5,640.0 A4.3,10.0 0 0 0 386.5,660.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="396.88" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント</text>
  <path d="M462.9,644.0 A13.0,4.0 0 0 1 488.9,644.0 V656.0 A13.0,4.0 0 0 1 462.9,656.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M462.9,644.0 A13.0,4.0 0 0 0 488.9,644.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="494.88" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB（データ）</text>
  <rect x="586.8" y="641" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="604.8" y="654.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="628.8" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <rect x="688.8" y="641" width="22" height="18" rx="3" fill="none" stroke="var(--muted)" stroke-width="1.2"/><path d="M670.8 650 L688.8 650" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA23)"/>
  <text x="716.8" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠に着く線 = 枠の中の全部が相手</text>
  <path d="M923.68 650 L957.68 650" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA23)"/>
  <text x="963.68" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">すぐにやり取り（同期 API は図 A-21）</text>
  <path d="M1207.28 650 L1241.28 650" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA23)"/>
  <text x="1247.28" y="654" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント、または時間・日次で写す</text>
</svg>

<!-- /diagram:a-23 -->

サービス HUB を 1 つにまとめるか分けるかと、同期 API の技術は [サービス HUB の作り方](12-service-hub.md)、用語・持ち主・使い方（メタデータ）は [データの意味の管理](13-data-meaning.md) にある。

---

## 1. サービス HUB とデータ HUB

アプリどうしは直接つながず、サービス HUB を通す。正式なデータは、データ HUB に 1 つ持つ。§1.0 の次が §1.5 なのは、間の節を [サービス HUB の作り方](12-service-hub.md) へ移したためである。どの取引を共通にするか（洗い出し・仕分け・7W2H・汎化）は [取引の仕分けと項目](15-transaction-items.md) にある。

### 1.0 2 つの HUB

いま使う値はサービス HUB、正式な記録はデータ HUB、と役割で分ける。

| | サービス HUB | データ HUB |
|---|---|---|
| ねらい | アプリどうしを**直接（P2P）つながない**。n 個のアプリを直接つなぐと最大 n(n−1)/2 本、ハブを通すと n 本で済む（ハブ＆スポーク） | 正式なデータを**1 つ**にする |
| 系（呼び方は解釈） | SoE（利用者の操作に応える側。速さ・止まらないこと） | SoR（正式な記録の側。正しさ・1 つであること） |
| 持つもの | 複数のアプリが使い、アプリごとに持つと**項目が増える・複雑になる・食い違う**共通 | **マスタ（MDM〈マスタデータ管理〉のゴールデン）と取引の両方**。全アプリの確定した取引と、サービス HUB の結果 |
| アプリとの関係 | アプリは自分のデータを持ったまま、共通の部分だけをサービス HUB に聞く・書く | アプリとサービス HUB から、**時間または日次で同期**して受け取る。マスタは配信する |
| 時間 | 即時（同期 API。[取引の仕分けと項目](15-transaction-items.md) §3 の線 1）と、アプリ間のイベントの中継（配信の方式は未決。Q-33。イベントの基盤に何を使うかは Q-34） | 時間・日次（同期の間隔は未決。N27） |
| 技術 | 同期 API は [サービス HUB の作り方](12-service-hub.md) §4 | Aurora PostgreSQL の想定（仮置き。[インフラ構成](03-infrastructure.md) の DB に合わせた）。同じ DB の別スキーマか、別の DB かは未決（N27） |

**サービス HUB に入れる共通の当てはめ（案）**: オーナーの言葉は「SCM 系の共通項目とトランザクション系の共通項目」である。SCM の共通を在庫の照会・引当・在庫の移動・ロット、取引の共通を与信・採番・承認の受付とした。

- 入れる基準は「直接つなぐと絡まるかどうか」で、[取引の仕分けと項目](15-transaction-items.md) §3 が使う、即時に要るかの基準より広い
- 同 §5 の仕分け（共通 6・候補 3）は、両方の基準で同じ結果になると見ている。共通の 6 件は、どれも複数のアプリが書くか、途中で読むためである（[確認事項一覧](../verification-items.md) の AR-05-31）
- どこまで上げるかは未決である（MDM にどこまで上げるか（Q-40）、与信と操作の記録（N22）、承認（N3））

**どちらの HUB で持つか — 3 区分**（区分はオーナー方針。各区分の中身は案）

| 区分 | 何を持つか（案） | 理由 |
|---|---|---|
| **サービス HUB だけ** | 採番の連番、冪等キー、流量の制御と認可の状態、イベントの中継の送り状態（Outbox。業務の更新と一緒に保存し、あとで送り出す方法） | 業務の記録ではなく、サービス HUB を動かすための状態。正式なデータとして残す意味が薄い |
| **両方** | 在庫の数・引当・ロット・与信の残り・承認の途中 | **いまの値（即時に読み書きする値）はサービス HUB、正式な記録はデータ HUB**。確定した分を時間または日次でデータ HUB へ同期する |
| **データ HUB だけ** | マスタのゴールデン（[エンティティの一覧](14-entity-list.md) の 23 件）・共通コード、個別アプリの確定した取引（受注・出荷・請求・仕訳・給与・勤怠・POS など）、伝票の連結（TR-70）、操作の記録（TR-73）、履歴、残高（アプリが計算した結果） | 即時には要らない正式な記録で、アプリどうしで即時にやり取りしないもの |

「両方」の中身は、[取引の仕分けと項目](15-transaction-items.md) §5 の共通・共通の候補のうち、在庫の照会・引当・移動・ロット・与信・承認に当たる。

伝票の連結（TR-70）と操作の記録（TR-73）は、分の遅れでよい共通である（[取引の仕分けと項目](15-transaction-items.md) §3）。**サービス HUB で受けるか、データ HUB に直接送るか**は決めていない（N27）。

**決まったことと、残っていること**

| 決定 | 中身 | 残っていること |
|---|---|---|
| 「両方」で持つデータの正本（D-13） | **データ HUB が完全な正本**。正とするのは、同期が済んだ時点の値と読んでいる（解釈） | 同期の間は、サービス HUB の値のほうが新しい。まだ同期していない値（直近の引当など）の扱いと、突き合わせの手順（在庫の棚卸しのように差を出して直すか）は決めていない |
| 個別の取引の正本（D-14） | **発生元のアプリ**。データ HUB の取引は、そこから同期した写し | — |
| データ HUB に残すもの（D-15） | **個別アプリの業務ロジックの結果だけ**。データを算出する計算ロジックと、計算途中のデータはアプリが持つ | どこまでを「結果」とするか（明細の全項目か、ID・数量・金額だけか）は決めていない。計算途中のデータを残さなくてよいかの確認も残る（[確認事項一覧](../verification-items.md) の AR-05-36） |

「唯一の正式データ」は全社で参照・集計するときの唯一の場所、「正本」は取引を登録・訂正する場所、と分けて使う。

**マスタの正式なデータもデータ HUB に置く（解釈）。** サービス HUB とアプリへは配信する案である。

- マスタを**登録・変更する場所**は未決である（N26）。候補は、データ HUB で登録して配信する形、サービス HUB で受けてデータ HUB に同期する形、各アプリで登録してデータ HUB で名寄せする形の 3 つ
- サービス HUB は品目・取引先を即時に引く必要がある。そのために**写しを持つなら、マスタは「両方」に移る**（N26 と一緒に決める）

**なぜ 2 つに分けるのか（解釈）**: SoE は止まらないこと、SoR は正しく 1 つであることが要求の中心で、求めるものが違う。同じ DB に置けば作りは小さく、別に置けば片方の負荷や障害がもう片方に響きにくい。どちらにするかは未決（N27）で、**費用は試算していない**。

**「ハブ」という言葉の対応**: 次の所の「ハブ」「`hub`」は、[インフラ構成](03-infrastructure.md) §4.1 の `hub` スキーマ（今のマスタ管理ハブ）を指す。

- [取引の仕分けと項目](15-transaction-items.md) §3〜§6
- [エンティティの一覧](14-entity-list.md)（どこで何を管理するか〈図 A-15〉を含む）
- サービス HUB 案 A・案 B（図 A-16・A-17）、取引の時間の線引き（図 A-18）、取引テーブルの汎化（図 A-22）

`hub` には、マスタ（本節ではデータ HUB）と、在庫の移動・残高（本節では両方）が同居している。2 つの HUB にどう分けるかは未決である（N27）。[システム構成](02-system.md) の「マスタはデータ HUB 方式」と、同 §4 の L5 のデータ HUB（`hub`）は、本節のデータ HUB に当たると読んでいる（未確認）。

### 1.5 決めること

正本の 2 つ（D-13・D-14）と、データ HUB に残すもの（D-15）は決まった。残る論点は次の 6 つで、選択肢は [未決事項台帳](../open-questions.md) にある。

| 決めること | 番号 | 判断材料がある所 |
|---|---|---|
| サービス HUB の方式 | N21 | [サービス HUB の作り方](12-service-hub.md) §2・§3 |
| リアルタイムの線をどこに引くか | N20 | [取引の仕分けと項目](15-transaction-items.md) §3 |
| 与信・操作の記録を共通にするか | N22 | [取引の仕分けと項目](15-transaction-items.md) §5 |
| ハブが止まったときの受注の扱い | N25 | [サービス HUB の作り方](12-service-hub.md) §2 |
| マスタを登録・変更する場所 | N26 | §1.0 |
| データ HUB の置き場所と、同期の間隔 | N27 | §1.0 |

---

## 2. アーキテクチャに当てはめる（マスタのスキーマと読み書きの経路）

マスタは `hub` に置き、読むのは直接、書くのは API 経由だけにする案である。本章の `hub` は今のマスタ管理ハブを指す。2 つの HUB（§1.0）との関係は、データ HUB の置き場所（N27）で決める。

### 2.1 スキーマとの対応

[インフラ構成](03-infrastructure.md) §4.1 のスキーマの割り当てに、[データモデル](04-data.md) の区分を当てはめると次のようになる。

| 区分 | スキーマ | 読み方 | 書き方 |
|---|---|---|---|
| ゴールデンマスタ | `hub` | 各アプリが読み取り専用のロールで直接読む（配信方式の段階 1。表の下） | ハブの API 経由。取引先・品目は申請と承認 |
| 共通コード（テナント設定） | `hub` | 同上 | 管理画面からハブの API 経由 |
| 共通コード（製品共通） | **未定**（§2.4 の食い違い 1） | 全テナントが読む | 製品のリリースでのみ更新 |
| 共通トランザクション | `hub`（仮。Q-40: MDM にどこまで上げるか） | 同上 | 各アプリがハブの API で記録 |
| 個別アプリ | `sales` / `production` / `hcm` / `accounting` ほか | そのアプリだけ | そのアプリだけ |
| 顧客の拡張項目 | `ext` | 拡張機構 | 拡張機構 |

- **配信方式は未決である**（Q-33: マスタの配信方式）。表は [システム構成](02-system.md) §3 の段階案の、段階 1 に従った
- アプリのテーブルからハブの ID 台帳へは、**同じ DB の中で外部キーを張れる**。版のテーブルを指さないのは、版が有効期間ごとに増えて一意にならないためである（[データモデル](04-data.md) §2.2）
- アプリが別のクラスタに分かれる段階（配信方式の段階 2。論理レプリケーションで射影する）では、外部キーはハブ本体でなく**射影した写し**に張る。そのときの整合の取り方は未検討である（[確認事項一覧](../verification-items.md) の AR-04-6）

### 2.2 読み書きの経路

照会には基準日を必ず付け、登録・変更はハブの API だけにする案である。マスタを登録・変更する場所（N26）と、基準日を強制する方法は決まっていない。

| 経路 | データモデルの整理での扱い | 根拠 |
|---|---|---|
| ゴールデンマスタの照会 | **基準日を必ず付ける**。ハブは「ある日時点の版」を返すビューまたは関数を用意する | [システム構成](02-system.md) §2.1 規則 3 |
| 基準日の強制 | 直接読む経路で基準日を強制する方法は**未定**。ビューを経由させても、ロールが表を読めれば迂回できる | [インフラ構成](03-infrastructure.md) §2 の 4 |
| ゴールデンマスタの登録・変更 | ハブの API だけ（現行の案。登録・変更する場所（N26）は未決）。取引先・品目は申請 → 承認を通す | [システム構成](02-system.md) §1 |
| 変更の通知 | **配信方式の段階 1 では通知しない**（各アプリが `hub` を直接読むので要らない。配信方式は未決。Q-33） | [システム構成](02-system.md) §3 の配信方式 |
| 伝票を確定したとき | 宛名・住所・税率・品名・単価は**確定時の値を伝票に写す**（スナップショット） | [システム構成](02-system.md) §2 の 3、[ERP 入門「マスタと履歴」](../basics/03-master-rireki.md) §3.3 |

変更の通知に Outbox → EventBridge を使うのは、配信方式の段階 3（PostgreSQL 以外のアプリが出たとき）である。**マスタ変更のイベントは、[インフラ構成](03-infrastructure.md) §2 の 6 の「確定した事実」にまだ入っていない。**

### 2.3 履歴の持ち方（Q-05）

次の表は推奨で、決まっていない。どこまでを「有効期間 + 記録した日時」にするかも、Q-05（マスタの履歴の持ち方）で決める。

| 対象 | 持ち方 | 理由 |
|---|---|---|
| ゴールデンマスタ全般 | 有効期間（いつからいつまで） | 過去の伝票を当時の値で説明するため |
| 組織・組織の階層・所属 | **有効期間 + 記録した日時**（遡及訂正に備える） | 4/1 付の異動を 6/15 に登録する、といった訂正で、部門別の損益が過去に遡って変わるため（[ERP 入門「マスタと履歴」](../basics/03-master-rireki.md) §2.3） |
| 税率 | 有効期間（必須） | 法令の改定日で切り替わる |
| 共通トランザクション | 追記のみ。訂正も新しい記録として足す | 在庫と会計の数字を後から説明できるようにするため |

### 2.4 既存の文書と食い違う点

[データモデル](04-data.md) の整理と、システム構成・インフラ構成の間で、5 点が食い違っていた。5 は解消し、1〜4 は揃っていない。

| # | 食い違い | データモデルの整理での扱い | 揃えるには |
|---|---|---|---|
| 1 | [インフラ構成](03-infrastructure.md) §4.1 は「**全テーブルに `tenant_id`**」としている。しかし税率・通貨・祝日のような**全テナント共通のコード**は、どのテナントにも属さない | 置き場所を**未定**とし、案を 2 つ挙げた（下の表） | 全テナント共通のコードの置き場所（候補 N1）を決めて、インフラ構成 §4.1 にスキーマを足す |
| 2 | [システム構成](02-system.md) と[インフラ構成](03-infrastructure.md) で、ハブが持つ取引の範囲が違う（下の 2） | インフラ構成に合わせ、**ハブには伝票の連結（ID・数量・関係）だけ**を置いた（P15・I15・X8） | MDM にどこまで上げるか（Q-40）で決め、システム構成の §1 と §5 の両方を直す |
| 3 | （配信方式の段階 1 を前提にした指摘。配信方式は Q-33 で未決）[システム構成](02-system.md) §2 の 1 はマスタの**ローカルコピー**を持たせるとしているが、配信方式の段階 1 は**同じ DB の `hub` スキーマを直接読む** | 段階 1 では**ローカルコピーは要らない**と判断した。止まるのは登録・変更だけ | システム構成 §2 の 1 を「配信方式の段階 2 以降」と限定する。各アプリにマスタのローカルコピーを持たせるか（N6）で決める |
| 4 | [システム構成](02-system.md) §5 は、勘定科目・税区分の真の持ち主をハブとしている。データモデルでは税区分・税率を**製品共通**とした | 税率は法令で決まり全テナント共通なので、テナントの中のハブとは分けた | 食い違い 1 と一緒に決める |
| 5 | 顧客が足した項目の置き場所が、[システム構成](02-system.md) §5 では**ハブの拡張格納域**、[インフラ構成](03-infrastructure.md) §4.1 では独立した **`ext` スキーマ**（持ち主は拡張機構）だった | インフラ構成に合わせ `ext` とした（[データモデル](04-data.md) §4.1、ゴールデンマスタの共通の型（図 A-05）） | 解消（システム構成 §5 も `ext`）。拡張の線引きは、顧客改修の線引き（Q-01）で決める |

表の中の補い:

- 2: システム構成 §5 は、受注・出荷・請求／製造指示・原価の**正規化コピーをハブへ**とし、§1.1 の表はハブが受注明細 ID・数量・確定と取消の履歴、製造指図 ID・完了数量、**仕訳 ID・計上日・金額・計上ステータス**まで持つとする。インフラ構成 §4.1 のハブは、伝票どうしの連結と在庫だけ
- 3: システム構成 §2 の 1 がローカルコピー（承認済みのマスタ）を持たせるのは、ハブが止まっても続けられるようにするためである。配信方式の段階 1 では、ハブサービスが止まっても DB が動いていれば読める。これは**システム構成の、本番で先に決める 3 点を覆す**ので、N6 で決める
- 4: 勘定科目は、製品が標準の体系を配り、テナントが足す（製品共通 + ハブ。X6・[データモデル](04-data.md) §1.3）

食い違い 1 の案は 2 つある。**推奨は a**（決まっていない）。

| 案 | 中身 | 長所 | 短所 |
|---|---|---|---|
| **a 別のスキーマ** | 製品共通用のスキーマを別に置く。例えば `ref`。`tenant_id` を持たず、全テナントが読み取り専用で読む | 行レベルセキュリティ（[インフラ構成](03-infrastructure.md) §10）に例外を作らない。税率の改定を 1 回の更新で全テナントへ配れる | スキーマが 1 つ増える。[インフラ構成](03-infrastructure.md) §4.1 の「全テーブルに `tenant_id`」の例外になる |
| b ハブの中に置く | `tenant_id` を空にし、行レベルセキュリティに「空なら全員が読める」規則を足す | スキーマが増えない | **セキュリティの規則に例外が入る。** 規則を誤ると、他社のデータが読める事故につながる |

### 2.5 既存アプリとの関係（B2）

[システム構成](02-system.md) §5 の推奨 B2（サービス HUB で包み、マスタの所有権を先にハブへ移す）を取る場合、ゴールデンマスタ 23 件の扱いは次のようになる。

| 今の持ち主（想定） | ゴールデンマスタ | 移すときに起きること |
|---|---|---|
| HCM（ほぼ完成） | 組織・組織の階層・所属・従業員（O6・O7・O12・O13） | **HCM がいま正本を持っていると想定される。** 人事の画面は HCM のまま残し、保存先をハブに変える形になる。HCM の改修が要る（既存アプリの組み込み方を決める Q-37 の「所有権をハブへ移す合意」） |
| 販売管理（ベータ版） | 取引先・取引先の拠点・品目（P3・P4・I3） | 販売管理の得意先・商品のコードを、コード対応表（X7）で全社 ID に結ぶ |
| 生産管理（PoC） | 品目・倉庫（I3・O8） | これから作るので、最初からハブの全社 ID を使える |
| どこにも無い | 会社・原価センタ・取引口座・取引条件ほか | 新しく作る |

**「想定」は、既存アプリの中身（Q-29）と既存 DB の 6 項目（Q-35）を見ていない箇所**である。

### 2.6 分析基盤との関係（Q-32）

**ゴールデンマスタの全社 ID が、分析の共通の軸になる。** 分析基盤は、ハブから品目・取引先・組織の版を取り込み、各アプリの取引と全社 ID で結ぶ。

逆に言えば、**分析で横断して見たいだけのデータは、MDM に上げなくても分析基盤で結べる。** [データモデル](04-data.md) §3.2 の判定で、分析だけで使うものを数えないのはこのためである。

---

## 3. 全体のブループリントへの影響

サービス HUB の形（N21）が決まると、次の文書と図を直す。

| 文書・図 | 案 A・折衷案で変わること | 案 B で変わること |
|---|---|---|
| [アーキテクチャ全体像](00-overview.md) のシステムアーキテクチャ全体図（図 A-01） | ハブの中に「共通トランザクションの API」と「外部向けの入口」（折衷案）を書き足す | ハブのところを、**入口と共通サービス群**（サービス HUB をサービスに分けた形）に描き替える。MDM はその後ろの 1 サービスになる |
| [システム構成](02-system.md) §2 連携のしかた | 同期 API の用途に「共通トランザクション（即時）」を足す | 「各モジュールはハブを直接呼ばない。入口を通す」を規則に足す |
| [インフラ構成](03-infrastructure.md) | ハブのコンテナの中身が増える。外部向けの入口（折衷案）を足す | 入口（API Gateway か ALB か未定）と、サービスごとのコンテナ、イベントの通り道を足す |
| [エンティティの一覧](14-entity-list.md) §2 | 与信・操作の記録を足すか（N22）、承認経路を共通にして承認を足すか（N3） | 同じ。加えて、置き場所の列を「ハブ」から「各サービス」に分ける |
| [AI 駆動開発の将来像](06-ai-driven-future.md) | 変わらない | 知識（K5 アーキ標準）に、サービスの境界の決まりを足す |

- **取引の正本は、どの案でも各アプリのままである**（[システム構成](02-system.md) §1 のとおり。D-14）。変わるのは、ハブが持つ取引の範囲である。システム構成の §1・§5 は、確定した取引の結果の写し（正規化コピー）をハブに持たせており、業務ロジックの結果だけを残す決定（D-15）と考え方は同じだが、対象が全アプリの確定した取引に広がる
- **システムアーキテクチャ全体図（図 A-01）**（[アーキテクチャ全体像](00-overview.md) §1.2）は、サービス HUB に「未決 N21」の札を付け、両案に共通する機能（同期 API・共通トランザクション・イベント・仕訳ゲートウェイ）だけを並べている。サービスの切り方・入口の位置・MDM と同じサービスか別かは、N21 の後に描き足す
- [インフラ構成](03-infrastructure.md) は、N21 とデータ HUB の置き場所（N27）が決まってから直す

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2026-12-31 |
| ドキュメント種別 | アーキテクチャ（素案。**方式は未決**。v0.1 叩き台） |
| 文書 ID | **AR-05** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | C-4・E-1・G-3 |
| 対象 | [データモデル](04-data.md)と[取引の仕分けと項目](15-transaction-items.md)で仕分けたマスタと取引を、**どこに置き・どう流すか**（リアルタイムの共通はサービス HUB、唯一の正式データはデータ HUB。スキーマと読み書きの経路）。サービス HUB の作り方と、意味（メタデータ）の管理は、分けた 2 頁にある |
| 決めたいこと | データ HUB の置き場所（N27）とマスタを登録する場所（N26）の判断材料。**決定ではない** |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [サービス HUB の作り方](12-service-hub.md) / [データの意味の管理](13-data-meaning.md) / [データモデル](04-data.md) / [エンティティの一覧](14-entity-list.md) / [取引の仕分けと項目](15-transaction-items.md) / [アーキテクチャ全体像](00-overview.md) / [システム構成](02-system.md) / [インフラ構成](03-infrastructure.md) / [AI 駆動開発の将来像](06-ai-driven-future.md) / [事前整理の計画](../pre-project-plan.md)（柱 2 の 2-1） |

§1 の節の番号が飛ぶのは、2026-12-31 に頁を分けたためである（旧 §1.1〜§1.4・§1.6 はサービス HUB の作り方へ、旧 §4〜§11 はデータの意味の管理へ移した）。
