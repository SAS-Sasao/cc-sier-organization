# システムインプリメント設計（AI 駆動開発の標準化） — 要る仕組み 35 項目と、作る順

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
  <a href="architecture/00-overview.html"><title>アーキテクチャ全体像を開く</title>
  <rect x="226" y="106" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">アーキテクチャ全体像</text>
  </a>
  <a href="architecture/01-business.html"><title>ビジネスアーキテクチャを開く</title>
  <rect x="226" y="138" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ビジネスアーキテクチャ</text>
  </a>
  <a href="architecture/02-system.html"><title>システム構成を開く</title>
  <rect x="226" y="170" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="189" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システム構成</text>
  </a>
  <a href="architecture/03-infrastructure.html"><title>インフラ構成を開く</title>
  <rect x="518" y="106" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インフラ構成</text>
  </a>
  <a href="architecture/04-data.html"><title>データモデルを開く</title>
  <rect x="518" y="138" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データモデル</text>
  </a>
  <a href="architecture/05-data-future.html"><title>データの置き場所と管理を開く</title>
  <rect x="518" y="170" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="189" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データの置き場所と管理</text>
  </a>
  <text x="228" y="238" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">AI 駆動開発</text>
  <text x="321.182" y="238" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">作り方</text>
  <rect x="226" y="248" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="267" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">システムインプリメント設計</text>
  <a href="architecture/06-ai-driven-future.html"><title>AI 駆動開発の将来像を開く</title>
  <rect x="518" y="248" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の将来像</text>
  </a>
  <text x="228" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">システムインプリメント設計のサブ 10 本</text>
  <a href="implementation/01-claude-code.html"><title>AI 駆動開発の環境を開く</title>
  <rect x="226" y="304" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="323" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の環境</text>
  </a>
  <a href="implementation/02-knowledge-generation.html"><title>知識からデータモデル・アプリ構成を作るを開く</title>
  <rect x="226" y="336" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="355" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">知識からデータモデル・アプリ構成を作る</text>
  </a>
  <a href="implementation/03-github.html"><title>GitHubを開く</title>
  <rect x="226" y="368" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="387" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GitHub</text>
  </a>
  <a href="implementation/04-cloud.html"><title>クラウドを開く</title>
  <rect x="226" y="400" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="419" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">クラウド</text>
  </a>
  <a href="implementation/05-product-standards.html"><title>プロダクトの標準を開く</title>
  <rect x="226" y="432" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="451" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プロダクトの標準</text>
  </a>
  <a href="implementation/06-docs-generation.html"><title>ドキュメント生成を開く</title>
  <rect x="518" y="304" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="323" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ドキュメント生成</text>
  </a>
  <a href="implementation/07-change-intake.html"><title>顧客からの改修受付を開く</title>
  <rect x="518" y="336" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="355" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">顧客からの改修受付</text>
  </a>
  <a href="implementation/08-agent-teams.html"><title>エージェントチームとハーネスを開く</title>
  <rect x="518" y="368" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="387" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">エージェントチームとハーネス</text>
  </a>
  <a href="implementation/09-bdd-loop.html"><title>BDD のループを開く</title>
  <rect x="518" y="400" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="419" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">BDD のループ</text>
  </a>
  <a href="implementation/10-harness-lessons.html"><title>ハーネスの知見集を開く</title>
  <rect x="518" y="432" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="451" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ハーネスの知見集</text>
  </a>
  <text x="12" y="163" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">入力と計画</text>
  <rect x="10" y="177" width="150" height="46" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="196" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GrowthNow</text>
  <text x="19" y="214" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ブループリント</text>
  <rect x="10" y="253" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プログラム計画</text>
  <a href="pre-project-plan.html"><title>事前整理の計画を開く</title>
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
  <a href="diagram-inventory.html"><title>図の棚卸しを開く</title>
  <rect x="150" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">図の棚卸し</text>
  </a>
  <a href="open-questions.html"><title>未決事項台帳を開く</title>
  <rect x="250.1" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="259.1" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">未決事項台帳</text>
  </a>
  <a href="pj-operation-guide.html"><title>PJ 運営ガイドを開く</title>
  <rect x="364.62" y="502" width="117.191" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="373.62" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">PJ 運営ガイド</text>
  </a>
  <a href="requirements-deliverables.html"><title>成果物一覧を開く</title>
  <rect x="489.811" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="498.811" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">成果物一覧</text>
  </a>
  <a href="revision-history.html"><title>改版履歴を開く</title>
  <rect x="589.911" y="502" width="77.68" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="598.911" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">改版履歴</text>
  </a>
  <a href="verification-items.html"><title>確認事項一覧を開く</title>
  <rect x="675.591" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="684.591" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">確認事項一覧</text>
  </a>
  <text x="12" y="597" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)" class="nm">学習</text>
  <text x="12" y="614" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どの段階でも読む</text>
  <a href="basics/00-curriculum.html"><title>学習ロードマップを開く</title>
  <rect x="150" y="554" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">学習ロードマップ</text>
  </a>
  <a href="basics/01-erp-toha.html"><title>ERP とは何かを開く</title>
  <rect x="293.36" y="554" width="111.134" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="302.36" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ERP とは何か</text>
  </a>
  <a href="basics/02-kaikei.html"><title>会計の基本を開く</title>
  <rect x="412.494" y="554" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="421.494" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">会計の基本</text>
  </a>
  <a href="basics/03-master-rireki.html"><title>マスタと履歴を開く</title>
  <rect x="512.594" y="554" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="521.594" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">マスタと履歴</text>
  </a>
  <a href="basics/04-invoice-denchoho.html"><title>インボイス制度と電子帳簿保存法を開く</title>
  <rect x="627.114" y="554" width="236.3" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="636.114" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インボイス制度と電子帳簿保存法</text>
  </a>
  <a href="basics/05-data-tenant.html"><title>全データ保有とマルチテナントを開く</title>
  <rect x="150" y="586" width="221.88" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">全データ保有とマルチテナント</text>
  </a>
  <a href="basics/06-erp-landscape.html"><title>世の中の ERP と GrowthNow の差別化を開く</title>
  <rect x="379.88" y="586" width="283.598" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="388.88" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">世の中の ERP と GrowthNow の差別化</text>
  </a>
  <a href="basics/30-seisan-gyomu.html"><title>生産管理の業務を開く</title>
  <rect x="671.478" y="586" width="120.94" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="680.478" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務</text>
  </a>
  <a href="basics/31-seisan-kinou.html"><title>生産管理システムに必要な機能を開く</title>
  <rect x="800.418" y="586" width="221.88" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="809.418" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理システムに必要な機能</text>
  </a>
  <a href="basics/32-seisan-flow.html"><title>生産管理の業務フローを開く</title>
  <rect x="150" y="618" width="164.2" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務フロー</text>
  </a>
  <a href="basics/33-seisan-yogo.html"><title>生産管理の用語集を開く</title>
  <rect x="322.2" y="618" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="331.2" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の用語集</text>
  </a>
  <a href="basics/60-metadata-hub.html"><title>メタデータハブ入門を開く</title>
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">メタデータハブ入門</text>
  </a>
</svg>

**受ける物**: [事前整理の計画](pre-project-plan.md)。**渡す物**: サブの 10 本（図の「システムインプリメント設計」の下）。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」「E-5 AI 駆動開発標準」。

<!-- /diagram:o-01 -->

---

**目的**: 開発の仕組みを作る担当が、AI 駆動開発で案件を実装するのに要る仕組みと、受け持つ物、作る順を引くための頁である（素案）。

**背景**: 案件を実装するには、要件定義から運用までの仕組みが要る。そこで、既存の仕組みを正解と置かずに、目指す姿から要る仕組みを挙げた。要件から実装までの仕組みは、案件によらず使う汎用版（[growthnow-harness](https://github.com/SAS-Sasao/growthnow-harness)）に置く。実装の詳細は、[汎用版のリポジトリの文書](https://sas-sasao.github.io/growthnow-harness/)にある。

**伝えること**:

1. 要る仕組みは 35 項目で、工程の 21 と、工程をまたぐ横断の 14 に分かれる（§3）
2. 要件から実装までは汎用版が、製品の決まりとデータの連携は製品の側が受け持つ（§4）
3. 作る順は §7 の案で、1/31 の期限（2 月に要件定義を始められる状態にする。D-10）に効く物から並べた

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §1 前提とする構成（図 E-04） | 手元の端末・GitHub・クラウドの実行環境のつながり |
| §2 いまの形（図 A-36）と目指す姿（図 A-10） | 汎用版の 3 つの輪と、[AI 駆動開発の将来像](architecture/06-ai-driven-future.md)の部品を、どの仕組みとサブ設計が受け持つか |
| §3 必要な仕組み | 35 項目の番号・名前・すること |
| §4 仕組みの受け持ち | 項目ごとに、何が受け持ち、どこに置くか |
| §5 サブ設計の構成（図 O-09） | ツールや内容ごとの詳しい設計が、どの頁にあるか |
| §6・§7 | 完了をどう判定するか、どの順で作るか |

基準文書は「どう進めるか / どう作るか / 何を出すか」の 3 つの問いで割れていて、本書は「どう作るか」にあたる。必要な図の一覧は[図の棚卸し](diagram-inventory.md)にある。

---

## 1. 前提とする構成

**Claude Code と GitHub（`gh` 操作）で作り、本番は AWS、PoC 段階は Vercel で動かす（D-12）。** 開発環境は Ubuntu と Docker である（D-21）。

**図 E-04** 前提とする構成

上から、手元の端末、GitHub、クラウドの実行環境の 3 段で、矢印の向きに読む。

<!-- diagram:e-04 -->

<svg viewBox="0 -28 1084 488" class="fit" data-name="14" role="img" aria-label="前提とする構成。手元のローカル端末でオーナーが決め、Claude Code が作る。gh コマンドで GitHub へ送り、本番は AWS、PoC 段階は Vercel の実行環境へデプロイする（D-12）。手元の開発環境は Ubuntu と Docker（D-21）。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aE04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bE04" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1084" height="166" rx="4" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="212" width="1084" height="92" rx="4" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="350" width="1084" height="110" rx="4" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M406 50 L478 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE04)"/>
  <path d="M618 166 L618 212" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE04)"/>
  <path d="M618 304 L618 350" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE04)"/>
  <text x="14" y="24" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">手元</text>
  <text x="14" y="42" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ローカル端末</text>
  <text x="14" y="59" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">オーナーの PC。</text>
  <text x="14" y="76" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ここで対話し、</text>
  <text x="14" y="93" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ここで AI が動く</text>
  <rect x="170" y="14" width="236" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(177.0,40.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="302" y="37.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">オーナー</text>
  <text x="302" y="54.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人 — 決める・確かめる</text>
  <text x="302" y="71.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">範囲 / 優先順位 / 受入判定</text>
  <rect x="478" y="14" width="592" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="484.0" y="39.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(487.1,42.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="788" y="37.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Claude Code</text>
  <text x="788" y="54.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI — 作る（調査・設計・実装・文書・図）</text>
  <text x="788" y="71.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill・Subagent・Rules・Memory・MCP</text>
  <text x="442" y="42" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">依頼</text>
  <rect x="478" y="96" width="592" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Ubuntu</title><rect x="484.0" y="101.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(487.1,104.6) scale(0.65833) translate(-0,-0)"><g fill="#E95420"><path d="M17.61.455a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zM12.92.8C8.923.777 5.137 2.941 3.148 6.451a4.5 4.5 0 0 1 .26-.007 4.92 4.92 0 0 1 2.585.737A8.316 8.316 0 0 1 12.688 3.6 4.944 4.944 0 0 1 13.723.834 11.008 11.008 0 0 0 12.92.8zm9.226 4.994a4.915 4.915 0 0 1-1.918 2.246 8.36 8.36 0 0 1-.273 8.303 4.89 4.89 0 0 1 1.632 2.54 11.156 11.156 0 0 0 .559-13.089zM3.41 7.932A3.41 3.41 0 0 0 0 11.342a3.41 3.41 0 0 0 3.41 3.409 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zm2.027 7.866a4.908 4.908 0 0 1-2.915.358 11.1 11.1 0 0 0 7.991 6.698 11.234 11.234 0 0 0 2.422.249 4.879 4.879 0 0 1-.999-2.85 8.484 8.484 0 0 1-.836-.136 8.304 8.304 0 0 1-5.663-4.32zm11.405.928a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41z"/></g></g></g>
  <g><title>Docker</title><rect x="484.0" y="126.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(487.1,129.6) scale(0.65833) translate(-0,-0)"><g fill="#6172FF"><path d="M20.5 5A2.5 2.5 0 0 0 18 7.5 2.5 2.5 0 0 0 15.5 5H12v2a3 3 0 0 0 3 3h1.5v1.5H15A4.5 4.5 0 0 1 10.5 7V5H4a4 4 0 0 0-4 4v6a4 4 0 0 0 4 4h11a4 4 0 0 0 4-4v-5h2a3 3 0 0 0 3-3V5Z"/></g></g></g>
  <text x="788" y="129.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">開発環境は Ubuntu と Docker（D-21）</text>
  <text x="14" y="236" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ソース管理と</text>
  <text x="14" y="254" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">自動実行</text>
  <text x="14" y="272" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">クラウド</text>
  <rect x="170" y="224" width="900" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="176.0" y="234.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(179.1,237.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>GitHub Actions</title><rect x="176.0" y="259.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(179.1,262.6) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="634" y="245.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">GitHub</text>
  <text x="634" y="262.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue・PR・Actions</text>
  <text x="634" y="279.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面操作に依存しない。AI も同じ経路で触れる</text>
  <text x="628" y="193" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">gh コマンドで送る</text>
  <text x="14" y="374" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">実行環境</text>
  <text x="14" y="392" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">クラウド</text>
  <rect x="170" y="362" width="420" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="176.0" y="379.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(179.1,382.1) scale(0.395) translate(-0,-0)"><g id="E04i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="E04i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="E04i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="394" y="386" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">AWS</text>
  <text x="394" y="403" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">本番（D-12）・基幹データ</text>
  <rect x="646" y="362" width="424" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Vercel</title><rect x="652.0" y="379.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(655.1,382.1) scale(0.65833) translate(-0,-0)"><g fill="#000000"><path d="m12 1.608 12 20.784H0Z"/></g></g></g>
  <text x="872" y="386" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Vercel</text>
  <text x="872" y="403" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC 段階（D-12）・画面</text>
  <text x="618" y="395" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">＋</text>
  <text x="628" y="331" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">デプロイ</text>
  <text x="170" y="445" text-anchor="start" font-size="12" font-weight="700" fill="var(--warn)">本番は AWS、PoC 段階は Vercel（D-12）。PoC から本番へ移す扱いと、Vercel を扱う標準は未決</text>
</svg>

<!-- /diagram:e-04 -->

---

## 2. 目指す姿 — 業務とデータの知識から、データモデルとアプリ構成を作る

**開発の仕組みは、ゼロから作らず、汎用版の 3 つの輪に足していく。** 将来の形との違いは、[AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §2 にある。

**図 A-36** いまの汎用版の形（AI 駆動開発の将来像の「いまの形」と同じ図）

<!-- diagram:a-36 -->

<svg viewBox="0 0 1866 772" class="fit" data-name="16.4" role="img" aria-label="いまの汎用版の形。内の輪は、シナリオの赤、単体の赤、実装の緑、別の担当のレビューと進み、不合格なら指摘を試験にして戻る。中の輪は、機能を 1 つずつ main へ入れる。外の輪は、案件の教訓で汎用版を直し、案件へ同期する。知識は GitHub に置く。人は仕様の確定・承認・例外で、輪の外から関わる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aAL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bAL" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M233 92 A155 311.5 0 0 0 233 715 H1633 A155 311.5 0 0 0 1633 92 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="24" stroke-linejoin="round"/>
  <path transform="translate(113.5,205.0) rotate(112.364)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(108.9,590.0) rotate(69.5974)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(1757.1,590.0) rotate(-69.5974)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <path transform="translate(1752.5,205.0) rotate(-112.364)" d="M-13 -11.05 L14.95 0 L-13 11.05 L-5.85 0 Z" fill="var(--accent)"/>
  <rect x="236" y="36" width="1394" height="106" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="246.0" y="42.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(248.8,44.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="182" y="170" width="1502" height="466" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="192.0" y="176.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(194.8,178.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <path d="M652 300 A85 98.0 0 0 0 652 496 H1418 V398.0 A85 98.0 0 0 0 1333 300 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="16" stroke-linejoin="round"/>
  <path transform="translate(760.0,300.0) rotate(180)" d="M-11 -9.35 L12.65 0 L-11 9.35 L-4.95 0 Z" fill="var(--accent)"/>
  <path transform="translate(1000.0,300.0) rotate(180)" d="M-11 -9.35 L12.65 0 L-11 9.35 L-4.95 0 Z" fill="var(--accent)"/>
  <rect x="672" y="346" width="656" height="280" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <path d="M846 406 A84 90.0 0 0 0 846 586 H1150 A84 90.0 0 0 0 1150 406 Z" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="11" stroke-linejoin="round"/>
  <path d="M672 496 H700 M1300 496 H1328" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="16" stroke-linejoin="round"/>
  <path transform="translate(930.0,406.0) rotate(180)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1080.0,406.0) rotate(180)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1005.0,586.0) rotate(0)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(776.2,546.0) rotate(58.0519)" d="M-7 -5.95 L8.05 0 L-7 5.95 L-3.15 0 Z" fill="var(--accent)"/>
  <path transform="translate(1219.8,546.0) rotate(-58.0519)" d="M-7 -5.95 L8.05 0 L-7 5.95 L-3.15 0 Z" fill="var(--accent)"/>
  <path transform="translate(781.8,438.0) rotate(128.189)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(1214.2,438.0) rotate(-128.189)" d="M-8 -6.8 L9.2 0 L-8 6.8 L-3.6 0 Z" fill="var(--accent)"/>
  <path transform="translate(1334.0,496.0) rotate(0)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1418.0,434.0) rotate(-90)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(600.5,476.0) rotate(41.2497)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(611.2,312.0) rotate(147.791)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <path transform="translate(1390.7,326.0) rotate(-133.208)" d="M-9 -7.65 L10.35 0 L-9 7.65 L-4.05 0 Z" fill="var(--accent)"/>
  <rect x="1518" y="256" width="158" height="250" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="440" y="660" width="1190" height="108" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <path transform="translate(424.0,715.0) rotate(0)" d="M-12 -10.2 L13.8 0 L-12 10.2 L-5.4 0 Z" fill="var(--accent)"/>
  <g><title>GitHub</title><rect x="450.0" y="666.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(452.8,668.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <path d="M328 244 L354 244" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M416 272 L416 293" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M416 349 L416 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M478 398 L500 398" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M1210 264 L1210 236 L1597 236 L1597 256" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M416 536 L416 426" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M672 592 L478 592" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAL)"/>
  <path d="M1518 578 L1505 578 L1505 385 L1492 385" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M930 142 L930 170" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M800 660 L800 636" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <path d="M1100 636 L1100 660" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAL)"/>
  <text x="1762" y="21" text-anchor="end" font-size="13.6" font-weight="400" fill="var(--muted)">GrowthNow の製品そのもの（2 つの HUB・アプリの連携・検証環境）は、この図に入れていない</text>
  <text x="1" y="62" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">外の輪:</text>
  <text x="1" y="85" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">工場を良くする周り</text>
  <text x="272" y="57" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">設備 = 汎用版のリポジトリ</text>
  <text x="516" y="57" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">輪を回す道具を 1 か所で持ち、直し、案件へ配る</text>
  <rect x="244" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(251.0,92.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="368.667" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">Skill</text>
  <text x="368.667" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">要件・設計・実装の手順</text>
  <rect x="475.333" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="481.3" y="91.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(484.4,94.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="600" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">担当</text>
  <text x="600" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">役割ごとのエージェント</text>
  <rect x="706.667" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(713.7,92.0)"><circle cx="5.83" cy="10.00" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00 10.00 H19.17 M15.83 10.00 V14.17 M19.17 10.00 V13.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="831.333" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">hooks</text>
  <text x="831.333" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">危ない操作を止める</text>
  <rect x="938" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(945.0,92.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1062.67" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">機械の検査</text>
  <text x="1062.67" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">ID・古さ・見た目・赤と緑</text>
  <rect x="1169.33" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1176.3,92.0)"><path d="M3.33 1.33 H12.67 L17.33 6.00 V18.67 H3.33 Z M12.67 1.33 V6.00 H17.33 M6.33 10.00 H14.33 M6.33 14.00 H14.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1294" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">文書の様式と道具</text>
  <text x="1294" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">原本から文書を書き出す</text>
  <rect x="1400.67" y="70" width="221.333" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="1406.7" y="91.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1409.7,94.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="1525.33" y="99.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">GitHub Actions</text>
  <text x="1525.33" y="119.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">起動・検査・公開</text>
  <text x="218" y="192" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">案件のリポジトリ</text>
  <text x="376" y="192" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">案件ごとに 1 つ</text>
  <rect x="196" y="216" width="132" height="210" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="262" y="290.3" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">入るもの</text>
  <text x="262" y="310.3" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">依頼</text>
  <text x="262" y="328.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">RFP・議事録</text>
  <text x="262" y="347.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">要件の問いへの</text>
  <text x="262" y="366.1" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">回答</text>
  <rect x="354" y="216" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="241.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">要件</text>
  <text x="416" y="261.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">文書を作る</text>
  <rect x="354" y="293" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="318.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">設計</text>
  <text x="416" y="338.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験の仕様まで</text>
  <rect x="354" y="370" width="124" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="416" y="395.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">仕様の確定</text>
  <text x="416" y="415.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人が確定する</text>
  <rect x="500" y="340" width="146" height="116" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="573" y="375.4" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">起動・機能を</text>
  <text x="573" y="396.4" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">1 つ取る</text>
  <text x="573" y="416.4" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人の起動か、</text>
  <text x="573" y="435" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">Issue から始まる</text>
  <rect x="1180" y="264" width="150" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="1186.0" y="289.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1189.1,292.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="1269" y="297.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">main に入る</text>
  <text x="1269" y="317.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">1 機能ずつ</text>
  <rect x="1344" y="352" width="148" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1418" y="382.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人の承認</text>
  <text x="1418" y="402.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">入れてよいかを決める</text>
  <rect x="1344" y="450" width="148" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1418" y="483.6" text-anchor="middle" font-size="16.4" font-weight="700" fill="var(--text)" class="nm">PR と自動の検査</text>
  <text x="1418" y="503" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">内の輪の合格の後。</text>
  <text x="1418" y="521.6" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">証跡を付ける</text>
  <text x="700" y="262" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">中の輪: 1 機能の周り</text>
  <text x="898" y="262" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">機能を 1 つずつ main へ入れる</text>
  <text x="700" y="328" text-anchor="start" font-size="13.6" font-weight="700" fill="var(--text)">次の機能へ</text>
  <text x="686" y="370" text-anchor="start" font-size="18" font-weight="700" fill="var(--accent)">内の輪: 実装のループ</text>
  <text x="884" y="370" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">合格するまで回す</text>
  <rect x="688" y="460" width="148" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="762" y="493.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">シナリオの赤</text>
  <text x="762" y="513.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">受け入れの試験が先</text>
  <rect x="854" y="552" width="142" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="925" y="582.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">単体の赤</text>
  <text x="925" y="602.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">部品の試験も先</text>
  <rect x="1014" y="552" width="142" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1085" y="582.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">実装の緑</text>
  <text x="1085" y="602.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験を通すコード</text>
  <rect x="1160" y="460" width="160" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1240" y="492.9" text-anchor="middle" font-size="16.4" font-weight="700" fill="var(--text)" class="nm">別の担当のレビュー</text>
  <text x="1240" y="512.3" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">仕様・安全・保守性</text>
  <text x="998" y="434" text-anchor="middle" font-size="13.6" font-weight="700" fill="var(--text)">不合格: 指摘を試験にして戻る</text>
  <text x="1597" y="279" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)">出るもの</text>
  <rect x="1526" y="292" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="319.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">動くアプリ</text>
  <text x="1597" y="339.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">画面・API・DB</text>
  <rect x="1526" y="362" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="389.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">設計書</text>
  <text x="1597" y="409.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">Web と Office の形</text>
  <rect x="1526" y="432" width="142" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1597" y="459.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">証跡</text>
  <text x="1597" y="479.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">試験の結果</text>
  <rect x="196" y="536" width="282" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(203.0,566.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="351" y="563.9" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人: 仕様と例外を決める</text>
  <text x="351" y="583.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">仕様の食い違いは、輪を止めて</text>
  <text x="351" y="602.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人に問い、答えを仕様へ戻す</text>
  <text x="424" y="486" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定する</text>
  <text x="575" y="583" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">例外で止めて呼ぶ</text>
  <rect x="1518" y="544" width="158" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1525.0,568.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1611" y="575.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">人: 承認</text>
  <text x="1611" y="595.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">PR を見る</text>
  <rect x="3" y="340" width="150" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="78" y="391.9" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">案件へ同期</text>
  <text x="78" y="411.9" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">直した設備を、</text>
  <text x="78" y="430.5" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">案件へ写す</text>
  <rect x="1713" y="340" width="150" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1788" y="382.6" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">汎用版を直す</text>
  <text x="1788" y="402.6" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">教訓から、決まり・</text>
  <text x="1788" y="421.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">検査・Skill を直し、</text>
  <text x="1788" y="439.8" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">人が取り込む</text>
  <rect x="236" y="676" width="170" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="321" y="712.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">次の案件</text>
  <text x="321" y="732.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">直した設備で始める</text>
  <text x="940" y="161" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">輪を回す</text>
  <text x="476" y="682" text-anchor="start" font-size="18" font-weight="700" fill="var(--text)">知識の置き場所 = GitHub</text>
  <text x="722" y="682" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--muted)">輪が読み、書き戻す</text>
  <rect x="448" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(455.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="605" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">案件の決定と記録</text>
  <text x="605" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">決めたことと、実行の記録</text>
  <rect x="744" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(751.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="901" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">気づき・要望</text>
  <text x="901" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">案件から汎用版へ返す物</text>
  <rect x="1040" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1047.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1197" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">過去の指摘と教訓</text>
  <text x="1197" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">知見集と、方法の台帳</text>
  <rect x="1336" y="696" width="286" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(1343.0,718.0)"><path d="M2.50 1.67 H17.50 V16.00 Q13.67 13.67 10.00 16.33 Q6.33 19.00 2.50 16.33 Z" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="1493" y="725.2" text-anchor="middle" font-size="17" font-weight="700" fill="var(--text)" class="nm">知見の索引</text>
  <text x="1493" y="745.2" text-anchor="middle" font-size="13.6" font-weight="400" fill="var(--muted)">集めた知見を引く目次</text>
  <text x="810" y="653" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="1110" y="653" text-anchor="start" font-size="13.6" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">記録・気づき・教訓を残す</text>
</svg>

<!-- /diagram:a-36 -->

**目指すのは、知識を読んだ Claude Code が案を作り、人が決める形である。** 何を作りたいかは [AI 駆動開発の将来像](architecture/06-ai-driven-future.md)にある。この章は、専用に作る部品を、本書の仕組み（§3 の L-NN / X-NN）とサブ設計に割り当てる。

その先には、AI の自動ループで回すラインの素案がある（[2 つのブループリントの読み方](architecture/09-blueprint-reading.md) §2 の図 A-24。違いは同書 §2.5）。**人へ回す例外の範囲（N33）など、どれも未決だ。** 開発の仕方の知識は K10（案）とし、記録と学習（X-09）を、AI が PR・Issue・Actions の結果を定期に集計して改善案を出す仕組みの入力に使う案である。

### 2.1 いまと目指す形

**AI に任せるのは提案まで**だ。区分の確定、未決の決定、main へのマージ、知識の削除は人が持つ（AI 駆動開発の将来像 §1.2）。ラインの素案には、人へ回す例外以外を、人を通さずに流してマージする案もある（同書 §1.2）。

入力・確かめ方などの、いまと目指す形の比較は、同書 §1.1 の表にある。過去の案件の知識は、人の記憶に残るだけにせず、顧客を特定できない形にして読ませる案である（**使ってよい範囲は未決。N31**。§2.3 の K9）。

### 2.2 ブループリント — 7 段階と、本書の仕組み

**7 段階のどれも、本書の仕組みとサブ設計が受け持つ。**

**図 A-10** GrowthNow 専用の部品を作る流れ（案。[2 つのブループリントの読み方](architecture/09-blueprint-reading.md) §1 と同じ図）

横が 7 つの段階、縦が人・AI・ソリューションと、各段階で扱うものである。段階ごとの担当・道具と、扱うもののファイルの名前は、[2 つのブループリントの読み方](architecture/09-blueprint-reading.md) §1 の表にある。

<!-- diagram:a-10 -->

<svg viewBox="0 -28 1084 730" class="fit" data-name="14" role="img" aria-label="GrowthNow 専用の部品を作る流れ（案）。上に 1 依頼する、2 知識を読む、3 作る、4 確かめる、5 決める、6 反映・還流、7 運用するの 7 段階、横の帯に人、AI（Claude Code）、ソリューション（GitHub・AWS）と扱うもの。PM が Issue に書き、Skill model-gen が Issue を読み、knowledge/ を読む範囲を決め、Subagent が台帳差分・ER・DDL と構成・ADR・IaC を作って PR を出す。手元の検査と Actions の L2 の結果を人が読み、承認か差し戻し。差し戻しは AI が直して push する。main にマージした差分は knowledge/ に還流し、次の案件で読まれる。AWS の環境への反映（Aurora の DDL、Glue Data Catalog の同期）と運用（CloudWatch・CloudTrail）は後で使う。運用では AWS Ops Agent と Claude Code が読み取りで調べ、人へ結果を返し、Issue と改善の PR を出す。運用で AI に任せる範囲は未決（N42）。プログラムを作る流れは、図 A-36 の輪が受け持つ。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA10" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M96 0 H227 L236 17 L227 34 H96 L105 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M237 0 H368 L377 17 L368 34 H237 L246 17 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M378 0 H509 L518 17 L509 34 H378 L387 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M519 0 H650 L659 17 L650 34 H519 L528 17 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M660 0 H791 L800 17 L791 34 H660 L669 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M801 0 H932 L941 17 L932 34 H801 L810 17 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M942 0 H1073 L1082 17 L1073 34 H942 L951 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="96" y="44" width="988" height="86" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="96" y="142" width="988" height="136" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="96" y="306" width="988" height="128" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="96" y="458" width="988" height="114" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="96" y="578" width="988" height="74" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="44" width="96" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(39.0,50.5)"><circle cx="9.00" cy="5.10" r="3.75" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.80 17.25 Q2.25 9.90 9.00 9.90 Q15.75 9.90 16.20 17.25" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="142" width="96" height="136" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="306" width="22" height="266" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="306" width="74" height="128" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="458" width="74" height="114" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="578" width="96" height="74" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M102 120 L102 314" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M168 314 L168 266" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M226 210 L239 210" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M293 314 L293 266" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M358 468 L358 266" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M363 210 L380 210" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M443 266 L443 314" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M504 370 L521 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M587 314 L587 266" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M587 154 L587 120" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M641 87 L662 87" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M722 120 L722 154" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M722 266 L722 300 L492 300 L492 314" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M791 120 L791 314" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M794 370 L809 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M933 314 L933 120" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M901 426 L901 468" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M841 426 L841 439 L293 439 L293 426" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M913 515 L942 515" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M1067 515 L1079 515 L1079 210 L1067 210" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M1004.5 154 L1004.5 120" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M1004.5 266 L1004.5 314" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <text x="168" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">① 依頼する</text>
  <text x="309" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">② 知識を読む</text>
  <text x="450" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">③ 作る</text>
  <text x="591" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">④ 確かめる</text>
  <text x="732" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">⑤ 決める</text>
  <text x="873" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">⑥ 反映・還流</text>
  <text x="1014" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">⑦ 運用する</text>
  <text x="48" y="85.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <text x="48" y="102.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決める・</text>
  <text x="48" y="119.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認する</text>
  <g><title>Claude</title><rect x="38.0" y="165.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(40.8,167.8) scale(0.6) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="48" y="200" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI</text>
  <text x="48" y="217" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code</text>
  <text x="48" y="234" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む・作る・</text>
  <text x="48" y="251" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確かめる</text>
  <text x="11" y="443.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)" transform="rotate(-90 11 439)">ソリューション</text>
  <g><title>GitHub</title><rect x="49.0" y="342.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(51.8,344.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="59" y="377" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="59" y="394" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">G1 から</text>
  <g><title>AWS</title><rect x="49.0" y="461.5" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(51.8,464.3) scale(0.36) translate(-0,-0)"><g id="A10i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A10i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A10i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="59" y="496.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS</text>
  <text x="59" y="513.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">G3 から</text>
  <text x="59" y="530.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（環境は</text>
  <text x="59" y="547.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検証環境</text>
  <text x="59" y="564.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">から）</text>
  <text x="48" y="619.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">扱うもの</text>
  <rect x="98" y="54" width="120" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="158" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">PM</text>
  <text x="158" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件・要求を</text>
  <text x="158" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue に書く</text>
  <rect x="239" y="54" width="120" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="299" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">業務の担当</text>
  <text x="299" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">用語・業務フローを</text>
  <text x="299" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PR で直す</text>
  <rect x="521" y="54" width="120" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="581" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">レビュー</text>
  <text x="581" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分と検査結果と</text>
  <text x="581" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未検証事項を読む</text>
  <rect x="662" y="54" width="136" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="730" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">承認</text>
  <text x="730" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ: スチュワード</text>
  <text x="730" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構成: アーキ担当</text>
  <rect x="803" y="54" width="136" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="871" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">次の案件</text>
  <text x="871" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">還流した知識から</text>
  <text x="871" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">始める</text>
  <rect x="944" y="54" width="136" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1012" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">運用の判断</text>
  <text x="1012" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原因判断・顧客連絡</text>
  <text x="1012" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">操作は1件ずつ承認</text>
  <rect x="110" y="154" width="116" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="116.0" y="199.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(119.1,202.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="182" y="180" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Skill</text>
  <text x="182" y="198" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">model-gen</text>
  <text x="182" y="215" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue を読み</text>
  <text x="182" y="232" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">gh でブランチ</text>
  <text x="182" y="249" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">を切る</text>
  <rect x="239" y="154" width="124" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="245.0" y="199.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(248.1,202.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="315" y="171.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">読む範囲を</text>
  <text x="315" y="189.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">決める</text>
  <text x="315" y="206.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CLAUDE.md・</text>
  <text x="315" y="223.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ルールも読む</text>
  <text x="315" y="240.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読んだ一覧を</text>
  <text x="315" y="257.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">記録</text>
  <rect x="380" y="154" width="130" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="386.0" y="199.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(389.1,202.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="459" y="180" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Subagent</text>
  <text x="459" y="198" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">が作る</text>
  <text x="459" y="215" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳差分・</text>
  <text x="459" y="232" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ER・DDL</text>
  <text x="459" y="249" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構成・ADR・IaC</text>
  <rect x="521" y="154" width="132" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="527.0" y="199.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(530.1,202.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="601" y="180.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Hooks・検査</text>
  <text x="601" y="197.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">V1〜V8 を手元で</text>
  <text x="601" y="214.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">claude-code-</text>
  <text x="601" y="231.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">action で</text>
  <text x="601" y="248.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 レビュー</text>
  <rect x="662" y="154" width="120" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="668.0" y="199.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(671.1,202.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="736" y="189" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">直す</text>
  <text x="736" y="206" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">指摘を反映</text>
  <text x="736" y="223" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自動は</text>
  <text x="736" y="240" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 回まで</text>
  <rect x="803" y="154" width="122" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="809.0" y="199.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(812.1,202.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="878" y="180.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">記録を残す</text>
  <text x="878" y="197.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">task-log・</text>
  <text x="878" y="214.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Memory</text>
  <text x="878" y="231.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読んだ版と</text>
  <text x="878" y="248.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未検証</text>
  <rect x="942" y="154" width="125" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="948.0" y="186.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(951.1,189.6) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <g><title>AWS</title><rect x="948.0" y="211.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(951.1,214.6) scale(0.395) translate(-0,-0)"><g id="A10i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A10i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A10i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="1018.5" y="180" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">原因と</text>
  <text x="1018.5" y="198" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">予防策を出す</text>
  <text x="1018.5" y="215" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Ops</text>
  <text x="1018.5" y="232" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Agent と</text>
  <text x="1018.5" y="249" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code</text>
  <rect x="98" y="314" width="122" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="104.0" y="359.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(107.1,362.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="173" y="340" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Issues</text>
  <text x="173" y="358" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Projects</text>
  <text x="173" y="375" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue</text>
  <text x="173" y="392" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">テンプレート・</text>
  <text x="173" y="409" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件ボード</text>
  <rect x="228" y="314" width="125" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="234.0" y="359.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(237.1,362.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="304.5" y="357.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">knowledge/</text>
  <text x="304.5" y="374.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">main が正本</text>
  <text x="304.5" y="391.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">タグで版</text>
  <rect x="380" y="314" width="124" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="386.0" y="359.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(389.1,362.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="456" y="340.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ブランチ・PR</text>
  <text x="456" y="357.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">proposals/</text>
  <text x="456" y="374.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">{案件}/</text>
  <text x="456" y="391.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">前提・未検証を</text>
  <text x="456" y="408.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">記す</text>
  <rect x="521" y="314" width="128" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="527.0" y="346.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(530.1,349.6) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>GitHub</title><rect x="527.0" y="371.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(530.1,374.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="599" y="340" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">GitHub</text>
  <text x="599" y="358" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Actions</text>
  <text x="599" y="375" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検査 V1〜V8・</text>
  <text x="599" y="392" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 の講評・</text>
  <text x="599" y="409" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IaC の差分</text>
  <rect x="662" y="314" width="132" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="668.0" y="359.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(671.1,362.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="742" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ルールセット</text>
  <text x="742" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS</text>
  <text x="742" y="383" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認と検査が</text>
  <text x="742" y="400" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">必須</text>
  <rect x="809" y="314" width="128" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="815.0" y="359.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(818.1,362.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="887" y="340.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">main・Pages</text>
  <text x="887" y="357.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージで</text>
  <text x="887" y="374.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識を更新</text>
  <text x="887" y="391.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳と ER を</text>
  <text x="887" y="408.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">公開</text>
  <rect x="942" y="314" width="125" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="948.0" y="359.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(951.1,362.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="1018.5" y="331.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Issue・</text>
  <text x="1018.5" y="349.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">改善 PR</text>
  <text x="1018.5" y="366.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IaC・コードを</text>
  <text x="1018.5" y="383.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">直す</text>
  <text x="1018.5" y="400.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">次の ① の</text>
  <text x="1018.5" y="417.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">依頼に</text>
  <rect x="241" y="468" width="132" height="94" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS Glue</title><rect x="247.0" y="504.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(250.1,507.1) scale(0.24688) translate(-0,-0)"><g id="A10i2Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A10i2Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A10i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A10i2AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="321" y="493.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Glue Data</text>
  <text x="321" y="511.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Catalog</text>
  <text x="321" y="528.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検索 API で引く</text>
  <text x="321" y="545.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">東京で使える</text>
  <rect x="795" y="468" width="118" height="94" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS</title><rect x="801.0" y="479.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(804.1,482.1) scale(0.395) translate(-0,-0)"><g id="A10i3Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A10i3Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A10i3Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon Aurora</title><rect x="801.0" y="504.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(804.1,507.1) scale(0.24688) translate(-0,-0)"><g id="A10i4Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A10i4Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A10i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A10i4Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS Glue</title><rect x="801.0" y="529.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(804.1,532.1) scale(0.24688) translate(-0,-0)"><g id="A10i5Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A10i5Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A10i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A10i5AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="868" y="485.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">AWS の環境</text>
  <text x="868" y="502.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IaC を反映</text>
  <text x="868" y="519.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Aurora に</text>
  <text x="868" y="536.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DDL を適用</text>
  <text x="868" y="553.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">カタログ同期</text>
  <rect x="942" y="468" width="125" height="94" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS</title><rect x="948.0" y="479.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(951.1,482.1) scale(0.395) translate(-0,-0)"><g id="A10i6Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A10i6Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A10i6Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon CloudWatch</title><rect x="948.0" y="504.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(951.1,507.1) scale(0.24688) translate(-0,-0)"><g id="A10i7Icon-Architecture/48/Arch_Amazon-CloudWatch_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A10i7Icon-Architecture-BG/48/Management-Governance" fill="#E7157B"> <rect id="A10i7Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M42.184,39.3811216 C42.184,37.1282698 40.347,35.2954581 38.089,35.2954581 C35.831,35.2954581 33.995,37.1282698 33.995,39.3811216 C33.995,41.6339735 35.831,43.4667852 38.089,43.4667852 C40.347,43.4667852 42.184,41.6339735 42.184,39.3811216 L42.184,39.3811216 Z M44.184,39.3811216 C44.184,42.7344587 41.45,45.4622252 38.089,45.4622252 C34.729,45.4622252 31.995,42.7344587 31.995,39.3811216 C31.995,36.0277846 34.729,33.3000181 38.089,33.3000181 C41.45,33.3000181 44.184,36.0277846 44.184,39.3811216 L44.184,39.3811216 Z M50.743,49.6157337 L45.846,45.2157884 C45.524,45.6398194 45.17,46.0379097 44.785,46.4050706 L49.671,50.8030205 C49.997,51.0953525 50.505,51.0714072 50.802,50.744155 C51.096,50.4179006 51.07,49.9110588 50.743,49.6157337 L50.743,49.6157337 Z M38.089,47.091502 C42.351,47.091502 45.818,43.6324067 45.818,39.3811216 C45.818,35.1298366 42.351,31.6707413 38.089,31.6707413 C33.829,31.6707413 30.362,35.1298366 30.362,39.3811216 C30.362,43.6324067 33.829,47.091502 38.089,47.091502 L38.089,47.091502 Z M52.081,48.1341194 C53.227,49.1667597 53.319,50.9357173 52.288,52.0801021 C51.735,52.6897091 50.971,53 50.205,53 C49.538,53 48.868,52.7655358 48.333,52.2866302 L43.172,47.6412457 C41.691,48.5521641 39.954,49.0869421 38.089,49.0869421 C32.725,49.0869421 28.362,44.7328919 28.362,39.3811216 C28.362,34.0293514 32.725,29.6753012 38.089,29.6753012 C43.454,29.6753012 47.818,34.0293514 47.818,39.3811216 C47.818,40.8447769 47.482,42.2286146 46.897,43.4757646 L52.081,48.1341194 Z M17.697,23.5383254 C17.697,23.9394088 17.72,24.3384968 17.767,24.722619 C17.802,25.0059715 17.713,25.2913194 17.524,25.5048315 C17.375,25.6714508 17.177,25.7831954 16.961,25.8241019 C15.084,26.3079961 12,27.7716514 12,32.1566309 C12,35.4800363 13.836,37.3138458 15.377,38.2676661 C16.049,38.6897017 16.64,38.9052092 17.138,38.9101978 L26.127,38.9101978 L26.127,40.9056378 L17.127,40.9056378 C16.243,40.8966584 15.3,40.577388 14.317,39.9588015 C12.708,38.9640747 10,36.6214281 10,32.1566309 C10,26.8876715 13.526,24.8642953 15.71,24.117003 C15.702,23.924443 15.697,23.7308853 15.697,23.5383254 C15.697,19.1603299 18.673,14.6217015 22.621,12.9784566 C27.232,11.0508615 32.119,12.0066773 35.687,15.5336176 C36.734,16.5672555 37.604,17.8084192 38.285,19.2361566 C39.203,18.5507229 40.304,18.1745825 41.459,18.1745825 C43.874,18.1745825 46.587,19.9684831 47.122,23.8895228 C50.58,24.7216213 54,27.27778 54,32.2174919 C54,35.1078868 52.864,37.4565197 50.713,39.0089721 L49.541,37.3926656 C51.173,36.2143583 52,34.4733368 52,32.2174919 C52,27.2388689 47.811,25.9997007 46.01,25.6983892 C45.743,25.6534918 45.505,25.5018384 45.351,25.2793468 C45.208,25.071821 45.15,24.8184001 45.186,24.5709656 C44.931,21.5319104 43.141,20.1700225 41.459,20.1700225 C40.402,20.1700225 39.409,20.6858438 38.734,21.5857873 C38.514,21.8791169 38.156,22.0297727 37.786,21.9748981 C37.422,21.9210212 37.118,21.6715912 36.993,21.3263801 C36.359,19.5743837 35.446,18.1027466 34.281,16.9513777 C32.851,15.5396039 28.933,12.506535 23.391,14.81925 C20.198,16.1492108 17.697,19.9784603 17.697,23.5383254 L17.697,23.5383254 Z" id="A10i7Amazon-CloudWatch_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS CloudTrail</title><rect x="948.0" y="529.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(951.1,532.1) scale(0.24688) translate(-0,-0)"><g id="A10i8Icon-Architecture/48/Arch_AWS-CloudTrail_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A10i8Icon-Architecture-BG/48/Management-Governance" fill="#E7157B"> <rect id="A10i8Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M20,41.9738788 L23,41.9738788 L23,39.9608181 L20,39.9608181 L20,41.9738788 Z M22,37.9477575 L28,37.9477575 L28,35.9346969 L22,35.9346969 L22,37.9477575 Z M46.96,30.0636056 C46.734,27.7294618 45.556,26.0133276 43.712,25.3922984 C42.238,24.8970855 40.629,25.1990446 39.351,26.1361243 C38.666,24.6927599 37.688,23.1115007 36.702,22.1331533 C33.472,18.9253412 29.741,18.1754761 25.616,19.9077148 C22.259,21.3118245 19.389,25.410416 19.036,29.1396108 C17.19,29.7938555 15.008,31.2412461 14.074,33.5411678 L15.926,34.3021047 C16.653,32.5114873 18.62,31.288553 20.247,30.8708429 C20.69,30.757105 21,30.3554994 21,29.895515 C21,26.8195584 23.566,22.9454232 26.385,21.7657697 C29.789,20.3354901 32.623,20.9092124 35.298,23.5664524 C36.359,24.6192831 37.535,26.7611796 38.06,28.2236682 C38.184,28.5719277 38.488,28.8225537 38.852,28.8779129 C39.222,28.9372982 39.579,28.783299 39.799,28.4873791 C40.616,27.3942872 41.929,26.9181984 43.078,27.3016864 C44.3,27.7123508 45,29.0248663 45,30.9020453 C45,31.3942387 45.354,31.8139618 45.836,31.8944842 C49.926,32.5789248 52,34.6151357 52,37.9477575 C52,43.7806007 46.611,43.9829133 46,43.9869394 L29,43.9869394 L29,46 L46,46 C48.767,46 54,44.3170813 54,37.9477575 C54,33.8421204 51.509,31.0661098 46.96,30.0636056 L46.96,30.0636056 Z M22,46 L26,46 L26,43.9869394 L22,43.9869394 L22,46 Z M25,41.9738788 L36,41.9738788 L36,39.9608181 L25,39.9608181 L25,41.9738788 Z M11,41.9738788 L18,41.9738788 L18,39.9608181 L11,39.9608181 L11,41.9738788 Z M13,37.9477575 L19,37.9477575 L19,35.9346969 L13,35.9346969 L13,37.9477575 Z M14,46 L20,46 L20,43.9869394 L14,43.9869394 L14,46 Z M10,46 L12,46 L12,43.9869394 L10,43.9869394 L10,46 Z" id="A10i8AWS-CloudTrail_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="1018.5" y="485.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">運用の AWS</text>
  <text x="1018.5" y="502.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CloudWatch・</text>
  <text x="1018.5" y="519.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CloudTrail</text>
  <text x="1018.5" y="536.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Ops</text>
  <text x="1018.5" y="553.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Agent</text>
  <rect x="1003.16" y="454" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1035.08" y="467.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N42</text>
  <text x="106" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">起票</text>
  <text x="173" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="297" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="362" y="453" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">G3 で検索</text>
  <text x="438" y="294" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">PR を出す</text>
  <text x="593" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">L2</text>
  <text x="593" y="140" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">結果</text>
  <text x="728" y="140" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">差し戻し</text>
  <text x="535" y="294" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">直して push</text>
  <text x="787" y="294" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認</text>
  <text x="929" y="140" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">次へ</text>
  <text x="905" y="453" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">反映</text>
  <text x="640" y="453" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">還流: 承認された差分が knowledge/ に入り、次の案件の ② で読まれる</text>
  <text x="927.5" y="509" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">使う</text>
  <text x="1075" y="294" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読み取り</text>
  <text x="1010.5" y="140" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">結果</text>
  <text x="999.5" y="294" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">Issue・PR</text>
  <rect x="98" y="585" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="166" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Issue</text>
  <rect x="239" y="585" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="307" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">知識の YAML</text>
  <rect x="380" y="585" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="448" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">差分・DDL・IaC</text>
  <rect x="521" y="585" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="589" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">検査と講評</text>
  <rect x="662" y="585" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="730" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">承認の記録</text>
  <rect x="803" y="585" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="871" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">知識・SQL・環境</text>
  <rect x="944" y="585" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1012" y="603.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">環境のデータ</text>
  <rect x="380" y="619" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="448" y="637.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">汎用版の輪が作る</text>
  <text x="10" y="682" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="670" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="82" y="682" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">後で使う（AWS）・別の図</text>
  <rect x="240.88" y="669" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="258.88" y="682.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="282.88" y="682" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決</text>
  <path d="M324.88 678 L358.88 678" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA10)"/>
  <text x="364.88" y="682" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
  <path d="M406.88 678 L440.88 678" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <text x="446.88" y="682" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">差し戻しと、後で使う流れ</text>
</svg>

<!-- /diagram:a-10 -->

| 段階 | 本書の仕組み | サブ設計 |
|---|---|---|
| ① 依頼する | 要求ヒアリング（L-02） | [「要件定義の入力・問合せ・用語集」](implementation/12-requirements-input.md) §1・§2 |
| ② 知識を読む | **知識の正本（X-13）** / **過去の知識の取り込み（X-14）** / Skill カタログ（X-02） | [「知識からデータモデル・アプリ構成を作る」](implementation/02-knowledge-generation.md) §2〜§4 |
| ③ 作る | 基本設計（L-05） / Subagent カタログ（X-01） / 共通データ構造（X-11） | 「知識からデータモデル・アプリ構成を作る」 §4、[「プロダクトの標準」](implementation/05-product-standards.md) |
| ④ 確かめる | 設計レビュー（L-07） / コードレビュー（L-11。検査 V1〜V8） | 「知識からデータモデル・アプリ構成を作る」 §5、[「GitHub」](implementation/03-github.md) |
| ⑤ 決める | 権限設計（X-07） / 完了判定（X-08） | 「GitHub」 §3、本書 §6 |
| ⑥ 反映・還流 | 知識の正本（X-13） / IaC（L-13） / 記録と学習（X-09） | 「知識からデータモデル・アプリ構成を作る」、[「クラウド」](implementation/04-cloud.md) §3 |
| ⑦ 運用する | 監視・障害対応（L-15） / IaC（L-13。直すのは IaC の PR） | 「クラウド」 §3。考え方は [環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §1・§2 |

- 環境を IaC で作り（⑥）、運用保守を AI と分担する（⑦）のは、生成の段階 G1 から入れる案である。始める時期は §7 の表の下にある。運用で AI に任せる範囲は未決である（[未決事項台帳](open-questions.md)の N42）
- **図 A-10 には、過去の知識（K9）を描いていない**

### 2.3 Claude Code に渡す知識（K1〜K9）

**知識の多くは、知識の正本（X-13）で受け持つ。** 知識ごとの中身・目標の形・持ち主は、[AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §3.1 にある。

| 知識 | 本書の仕組み |
|---|---|
| K1 業務（業務プロセス・用語）、K6 決定と未決 | 知識の正本（X-13） |
| K2 データの型 | 知識の正本（X-13） / 共通データ構造（X-11） |
| K3 エンティティ台帳 | 知識の正本（X-13） / 基本設計（L-05） |
| K4 判定ルール | 知識の正本（X-13） / 設計レビュー（L-07） |
| K5 アーキ標準 | 知識の正本（X-13） / 共通データ構造（X-11） / イベント定義（X-12） |
| K7 案件の入力 | 要求ヒアリング（L-02） |
| K8 実物の形（DB のスキーマ） | IaC（L-13） |
| **K9 過去の受託開発・SES の業務知識**（オーナー方針） | **過去の知識の取り込み（X-14）** |

K9 は、取り込む・取り込まないの線引きを、次の案で置く。

| K9 の項目 | 中身 |
|---|---|
| 目標の形（案） | `knowledge/past/*.yaml`。業務の流れ・用語・判定の決まり・つまずいた点を、**顧客を特定できない形**で置く |
| 取り込む（案） | 業種ごとの業務の流れ（例: 小売の発注〜検品） ／ 業務用語と、顧客ごとの言い換え ／ 判定の決まり・例外処理の型（例: 締め後の訂正の扱い） ／ つまずいた点と、その直し方 |
| 取り込まない（案） | 顧客名・案件名・担当者名 ／ 顧客から受け取った設計書・ソースコードそのもの ／ 顧客の業務データの値（取引・個人情報。AI 駆動開発の将来像 §3.3 と同じ） ／ 契約で持ち出しが禁じられているもの |
| 持ち主 | 未決（未起票。N31 とは別） |
| 使ってよい範囲 | **未決**（N31。台帳に未起票の候補）。どの範囲まで Claude Code に読ませてよいかは、受託・SES の契約（秘密保持）ごとに違うはずだ（確認事項一覧の AI-00-8） |

### 2.4 段階（G1〜G3）と、本書の作る順

**生成の段階 G1〜G3 は、本書の作る順（§7）の第 3 から第 6 に当たると見ている。** 段階ごとの時期・やること・前提は、AI 駆動開発の将来像 §6 にある。

| 生成の段階 | 本書の作る順（§7） |
|---|---|
| **G1**（データモデルの表を YAML 台帳にし、検査 V1〜V3 を動かせるまで。D-23） | 第 3（基本設計 L-05・設計レビュー L-07・**知識の正本 X-13**） |
| **G2**（`model-gen` と再現テスト、検査 V4〜V8） | 第 3〜第 4（受入判定 L-10・完了判定 X-08）。**この対応は筆者の当てはめ**（確認事項一覧の AI-00-11） |
| **G3**（汎用版のリポジトリから他案件へ（D-20）。DDL の適用、Glue Data Catalog への同期） | 第 5（ハーネスの配布 X-05）・第 6（リリース L-14、IaC L-13、監視・障害対応 L-15。IaC と監視の始まりは §7 の表の下） |
| （生成の段階なし）過去の受託・SES の知識の取り込み | 第 3 の後（**X-14**。N31 が決まってから） |

---

## 3. AI 駆動開発に必要な仕組み（網羅）

**要る仕組みは、工程の 21 項目（L-01〜L-21）と、横断の 14 項目（X-01〜X-14）である。** 番号は、全部のサブ設計で共通に使う。

### 3.1 工程の仕組み

| # | 仕組み | 何をするもの |
|---|---|---|
| L-01 | リポジトリ立ち上げ | 初期構成、規約、エージェント、接続設定の一括配置 |
| L-02 | 要求ヒアリング | 人から要求を引き出し、構造化する |
| L-03 | 要件定義 | 要求 → 要件化、スコープと対象外の確定 |
| L-04 | 見積もり | 規模・工数・コストの算定 |
| L-05 | 基本設計 | アーキ方針、データモデル、方式 |
| L-06 | 詳細設計 | 画面・IF・テーブル・処理 |
| L-07 | 設計レビュー | 多観点（アーキ / データ / セキュリティ） |
| L-08 | 実装 | コード生成、規約準拠 |
| L-09 | テスト設計・実装 | 単体 / 結合 / E2E |
| L-10 | **受入判定** | **受入条件に対する合否を証拠で判定** |
| L-11 | コードレビュー | 機械 / 構造 / 内容の多層 |
| L-12 | CI/CD | ビルド・テスト・デプロイ |
| L-13 | IaC | インフラのコード化 |
| L-14 | リリース・ロールバック | 手順と実行 |
| L-15 | 監視・障害対応 | 検知、切り分け、ポストモーテム |
| L-16 | ドキュメント生成 | HTML / Word / Excel / PowerPoint |
| L-17 | 図の生成 | 構成図、業務フロー、ER 図 |
| L-18 | **顧客からの改修受付** | 顧客操作を起点に安全に変更を起こす |
| **L-19** | **マスタ統合（データ HUB）** | 共通マスタの承認・配信（採番はサービス HUB） |
| **L-20** | **イベント連携基盤** | 確定した業務イベントを配り、取りこぼさない |
| **L-21** | **既存アプリの統合／連携** | 動いている販売・生産をどう組み込むか |

### 3.2 横断の仕組み

| # | 仕組み | 何をするもの |
|---|---|---|
| X-01 | Subagent カタログ | 役割の標準定義。命名・責務・権限 |
| X-02 | Skill カタログ | 工程手順の標準定義 |
| X-03 | ルール体系 | 守らせる制約。AI が読む |
| X-04 | Memory 運用 | 案件を越えて持ち越す事実 |
| X-05 | ハーネスの配布（D-20） | 他メンバー・他案件への展開（汎用版のリポジトリから写して同期する） |
| X-06 | 秘密情報管理 | トークン・鍵の扱い |
| X-07 | 権限設計 | AI に何を許すか／許さないか |
| X-08 | 完了判定の規律 | 主張ではなく証拠（[PJ 運営ガイド](pj-operation-guide.md) §12） |
| X-09 | 記録と学習 | 実行記録の蓄積と再利用 |
| X-10 | コスト管理 | AI 実行コストの制御 |
| **X-11** | **共通データ構造の標準** | 共通マスタ・共通トランザクションのスキーマと採番 |
| **X-12** | **イベント定義の版管理** | イベント名・項目・互換性の決まり |
| **X-13** | **知識の正本と版管理** | Claude Code に渡す知識のうち K1〜K6・K9 を `knowledge/` に項目の形で置き、承認と版（タグ）で管理する（K7 は Issue テンプレート、K8 はマイグレーションのファイル。§2.3） |
| **X-14** | **過去の受託・SES の知識の取り込み** | 過去の受託開発・SES で得た業務知識を、顧客を特定できない形にして K9 として取り込む（§2.3） |

---

## 4. 仕組みの受け持ち

**要件から実装までは汎用版が受け持ち、案件へ配る。製品の決まりとデータの連携は製品の側が、GrowthNow の知識は専用の部品が受け持つ。**

### 4.1 標準の置き場

**担当と Skill の標準は、汎用版に 1 つだけ置く。** リポジトリごとに担当と Skill を作ると、同じ役割に違う名前が付き、直した物がほかへ届かない。案件へは汎用版から写し、直しは汎用版で行って同期する（図 A-36 の外の輪）。

**採らなかった案**: decision-cockpit の Skill 構成（基本設計・詳細設計・設計レビューなど）を、標準の出発点にする。標準を汎用版に置き、案件へは写して配ると決めた（D-20）ためである。

### 4.2 仕組みごとの受け持ち

実装の詳細は、[汎用版のリポジトリの文書](https://sas-sasao.github.io/growthnow-harness/)にある。

| # | 仕組み | 受け持つ物 | 置く所 |
|---|---|---|---|
| L-01 | リポジトリ立ち上げ | `/new-project`（案件のリポジトリを作る） | 汎用版 |
| L-02 | 要求ヒアリング | `/req-team`（依頼と議事録から要求を抜き出し、足りない点を問う） | 汎用版 |
| L-03 | 要件定義 | `/req-team`（要件の文書を作り、人が確かめる） | 汎用版 |
| L-04 | 見積もり | `/estimate` | 汎用版 |
| L-05 | 基本設計 | `/design-team`（データモデル・画面・API） | 汎用版 |
| L-06 | 詳細設計 | `/design-team`（試験の仕様まで） | 汎用版 |
| L-07 | 設計レビュー | 作った担当とは別の担当が講評し、合格の線まで直す | 汎用版 |
| L-08 | 実装 | `/build-loop`（図 A-36 の内の輪） | 汎用版 |
| L-09 | テスト | `/build-loop` が、受け入れと部品の試験を先に書く。画面を通す試験は毎晩の検査で回す | 汎用版 |
| L-10 | **受入判定** | 試験の結果を証跡に残し、人が合否を決める | 汎用版と人 |
| L-11 | コードレビュー | 仕様・安全・保守性の 3 つの担当が、合格の線まで差し戻す | 汎用版 |
| L-12 | CI/CD | GitHub Actions（検査と、環境へ出す workflow） | 汎用版 |
| L-13 | IaC | インフラのリポジトリへ配る部品 | 汎用版 |
| L-14 | リリース | GitHub Actions（本番は AWS、PoC は Vercel） | 汎用版 |
| L-15 | 監視・障害 | 考え方だけ（[環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §2） | 決めていない |
| L-16 | ドキュメント生成 | 原本から HTML と Office の形を書き出す道具 | 汎用版 |
| L-17 | 図の生成 | `/company-diagram` ほか | 本リポジトリ |
| L-18 | 顧客改修受付 | decision-cockpit の card-review を参照実装にする（[インプリメント設計「顧客からの改修受付」](implementation/07-change-intake.md)） | 製品の側 |
| X-01 | Subagent カタログ | 役割ごとの担当の定義 | 汎用版 |
| X-02 | Skill カタログ | 工程ごとの手順の定義 | 汎用版 |
| X-03 | ルール体系 | `.claude/rules/` の決まり | 汎用版 |
| X-04 | Memory 運用 | 運用の基準 | 決めていない |
| X-05 | ハーネスの配布（D-20） | `/sync-projects`（直した設備を案件へ写す） | 汎用版 |
| X-06 | 秘密情報管理 | 標準の持ち方 | 決めていない |
| X-07 | 権限設計 | hooks と設定で、危ない操作と、確定した仕様への書き込みを止める | 汎用版 |
| X-08 | 完了判定 | 試験を先に書いた順の検査と、証跡（§6） | 汎用版 |
| X-09 | 記録と学習 | 決定・実行の記録・気づき・教訓を GitHub に残す（図 A-36 の知識の置き場所） | 汎用版と案件 |
| X-10 | コスト管理 | 担当ごとのモデルの選び方と、利用量の記録 | 汎用版 |
| L-19 | マスタ統合 | [システム構成](architecture/02-system.md)の方式案と、[インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md) | 製品の側 |
| L-20 | イベント連携 | インプリメント設計「プロダクトの標準」。基盤は未決（Q-34: イベント配信基盤に何を使うか） | 製品の側 |
| L-21 | 既存アプリ統合 | インプリメント設計「プロダクトの標準」。Q-29（既存アプリの中身）と Q-30（統合か連携か）が先 | 製品の側 |
| X-11 | 共通データ構造 | インプリメント設計「プロダクトの標準」 | 製品の側 |
| X-12 | イベント定義 | インプリメント設計「プロダクトの標準」 | 製品の側 |
| X-13 | 知識の正本 | `knowledge/`（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](implementation/02-knowledge-generation.md) §2 の構成案） | GrowthNow 専用 |
| X-14 | 過去の知識の取り込み | `knowledge/past/`（案。使ってよい範囲は N31） | GrowthNow 専用 |

---

## 5. サブ設計の構成

**ツールと内容で 9 本に分け、使って分かったことを知見集 1 本にまとめる。** 親（本書）は「何が要るか・何が受け持つか・どの順で作るか・どう完了を判定するか」だけを持ち、[サブ設計](implementation/index.html)がツールや内容ごとの設計を持つ。

**図 O-09** インプリメント設計の親とサブ

上の親から 3 つのまとまりに分かれる。各サブ設計の箱のいちばん下の行は、扱う仕組みの番号（名前は §3）を示す。

<!-- diagram:o-09 -->

<svg viewBox="0 -28 1336 506" class="fit" data-name="14" role="img" aria-label="インプリメント設計の構成。上に親のシステムインプリメント設計、その下にサブ 10 本が、左から AI 駆動開発（5 本）、ソリューション（2 本）、プロダクトと周辺（3 本）の 3 つのまとまりで並ぶ。各サブは扱う仕組みの ID を持つ。02 は承認と検査に 03 を、G3 の AWS に 04 を使う。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aO09" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bO09" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="112" width="636" height="304" rx="4" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="668" y="112" width="322" height="304" rx="4" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="1014" y="112" width="322" height="304" rx="4" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M829 72 L829 92 L318 92 L318 112" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO09)"/>
  <path d="M829 72 L829 112" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO09)"/>
  <path d="M829 72 L829 92 L1175 92 L1175 112" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO09)"/>
  <path d="M628 195 L676 195" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO09)"/>
  <path d="M628 219 L652 219 L652 289 L676 289" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO09)"/>
  <rect x="609" y="2" width="440" height="70" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="829" y="25" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">システムインプリメント設計（親）</text>
  <text x="829" y="42" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">必要な仕組み 35 項目（L-01〜L-21・X-01〜X-14）</text>
  <text x="829" y="59" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕組みの受け持ち・作る順・完了判定（L-10・X-08）</text>
  <text x="12" y="136" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発</text>
  <text x="12" y="155" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Claude Code に何を置き、何を読ませて作らせるか</text>
  <text x="680" y="136" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ソリューション</text>
  <text x="680" y="155" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">置く・つなぐ・守る（ブループリントの同名の段）</text>
  <text x="1026" y="136" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">プロダクトと周辺</text>
  <text x="1026" y="155" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">製品の決まりと、成果物・顧客との接点</text>
  <g><title>Claude</title><rect x="606.0" y="120.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(609.1,123.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="8" y="170" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="14.0" y="196.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(17.1,199.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="175" y="195" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">01 環境（Claude Code）</text>
  <text x="175" y="212" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CLAUDE.md・Skill・Subagent・Plugin ほか</text>
  <text x="175" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L-01 / X-01〜X-07 / X-10</text>
  <rect x="322" y="170" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="475" y="195" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">02 知識からの生成</text>
  <text x="475" y="212" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳・検査 V1〜V8・再現テスト</text>
  <text x="475" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L-05 / L-07 / X-13 / X-14</text>
  <rect x="8" y="252" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="161" y="277" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">08 エージェントチームとハーネス</text>
  <text x="161" y="294" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">3 チームと hooks（詳しくは 11〜17 の 7 頁）</text>
  <text x="161" y="311" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L-02〜L-04 / L-06 / L-13（IaC）/ X-09</text>
  <rect x="322" y="252" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="475" y="277" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">09 BDD のループ</text>
  <text x="475" y="294" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Gherkin の仕様書 → テスト → E2E → エビデンス</text>
  <text x="475" y="311" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L-08 / L-09 / L-10</text>
  <rect x="8" y="334" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="161" y="359" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">10 ハーネスの知見集</text>
  <text x="161" y="376" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">汎用版と試しの案件で分かったこと</text>
  <text x="161" y="393" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知見集（仕組みは持たない）</text>
  <rect x="676" y="170" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="682.0" y="183.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(685.1,186.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>GitHub Actions</title><rect x="682.0" y="208.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(685.1,211.6) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="843" y="186.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">03 GitHub</text>
  <text x="843" y="203.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue・PR・Actions・</text>
  <text x="843" y="220.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS・ルールセット</text>
  <text x="843" y="237.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L-11 / L-12</text>
  <rect x="676" y="252" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="682.0" y="265.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(685.1,268.6) scale(0.395) translate(-0,-0)"><g id="O09i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="O09i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="O09i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Vercel</title><rect x="682.0" y="290.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(685.1,293.6) scale(0.65833) translate(-0,-0)"><g fill="#000000"><path d="m12 1.608 12 20.784H0Z"/></g></g></g>
  <text x="843" y="277" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">04 クラウド（AWS / Vercel）</text>
  <text x="843" y="294" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">選び方・G3 で AWS を使うところ</text>
  <text x="843" y="311" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L-13 / L-14</text>
  <rect x="1022" y="170" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1175" y="195" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">05 プロダクトの標準</text>
  <text x="1175" y="212" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通マスタ・API・イベント・テナント・監査</text>
  <text x="1175" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">X-11 / X-12 / L-19〜L-21</text>
  <rect x="1022" y="252" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1175" y="277" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">06 ドキュメント生成</text>
  <text x="1175" y="294" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">MD 原本 → HTML・Word・PowerPoint</text>
  <text x="1175" y="311" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L-16</text>
  <rect x="1022" y="334" width="306" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1175" y="359" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">07 顧客からの改修受付</text>
  <text x="1175" y="376" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面 → CI → AI → 記録</text>
  <text x="1175" y="393" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L-18</text>
  <text x="676" y="352" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">02 から 03・04 への矢印 = 02 が使う設定・基盤</text>
  <text x="676" y="370" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">（承認と検査は 03、G3 の AWS は 04）</text>
  <text x="0" y="440" text-anchor="start" font-size="12" font-weight="700" fill="var(--warn)">サブ設計が無い仕組み: L-15・L-17（親 §5.2）</text>
  <text x="10" y="466" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="454" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="466" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">この文書（親）</text>
  <path d="M184.0 462 L218.0 462" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aO09)"/>
  <text x="224" y="466" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">親からまとまりへの分け・02 が使う先</text>
</svg>

<!-- /diagram:o-09 -->

| # | サブ設計 | 扱う仕組み |
|---|---|---|
| 01 | [AI 駆動開発の環境（Claude Code）](implementation/01-claude-code.md) | L-01 / X-01〜X-07 / X-10 |
| 02 | [知識からデータモデル・アプリ構成を作る](implementation/02-knowledge-generation.md) | L-05 / L-07 / X-13 / X-14（X-11 を適用する側） |
| 03 | [GitHub](implementation/03-github.md) | L-11 / L-12 |
| 04 | [クラウド（AWS / Vercel）](implementation/04-cloud.md) | L-13 / L-14 |
| 05 | [プロダクトの標準](implementation/05-product-standards.md) | X-11 / X-12 / L-19〜L-21 |
| 06 | [ドキュメント生成](implementation/06-docs-generation.md) | L-16 |
| 07 | [顧客からの改修受付](implementation/07-change-intake.md) | L-18 |
| 08 | [エージェントチームとハーネス](implementation/08-agent-teams.md) | L-02 / L-03 / L-04 / L-06 / L-13（IaC のリポジトリ）/ X-09（X-01〜X-03・X-07 の 3 チームの一覧）。この頁は全体と案内で、中身は 11〜17 にある |
| 09 | [BDD のループ](implementation/09-bdd-loop.md) | L-08 / L-09 / L-10（AI 用の設計書は L-06） |
| 10 | [ハーネスの知見集](implementation/10-harness-lessons.md) | —（仕組みを持たない。エージェントチームとハーネスを、汎用版と試しの案件で使って分かったこと） |
| 11 | [要件定義チーム](implementation/11-requirements-team.md) | L-02 / L-03 / L-04 |
| 12 | [要件定義の入力・問合せ・用語集](implementation/12-requirements-input.md) | L-02 |
| 13 | [設計チーム](implementation/13-design-team.md) | L-06 |
| 14 | [マイグレーションのチーム](implementation/14-migration-team.md) | —（親に項目なし。案件の種別がマイグレか混在のときだけ呼ぶ、別のチーム） |
| 15 | [ハーネスの部品](implementation/15-harness-parts.md) | X-09（X-01〜X-03・X-07 の 3 チームの一覧） |
| 16 | [案件のリポジトリと AWS](implementation/16-project-repo.md) | L-13（IaC のリポジトリ） |
| 17 | [汎用版と試しの結果](implementation/17-harness-trial.md) | —（仕組みを持たない） |

11〜17 は、08 の頁が長いため節の単位で分けた頁で、まとまりは元の頁と同じ（AI 駆動開発）だ。

### 5.1 分け方

**読む人が探す単位（ツールと内容）で分け、3 つのまとまりに置いた。**

| まとまり | サブ設計 | 分けた理由 |
|---|---|---|
| **AI 駆動開発** | AI 駆動開発の環境 / 知識からデータモデル・アプリ構成を作る / エージェントチームとハーネス / BDD のループ / ハーネスの知見集 | Claude Code に何を置き、何を読ませて何を作らせるか。要件定義・設計・実装のチームと、仕様書から E2E まで回すループ。[AI 駆動開発の将来像](architecture/06-ai-driven-future.md)の実装に当たる。知見集は、エージェントチームとハーネスを使って分かったことなので、ここに置く |
| **ソリューション** | GitHub / クラウド | 置く・つなぐ・守る場所。GrowthNow 専用の部品を作る流れ（図 A-10）の「ソリューション」の行と同じ切り方 |
| **プロダクトと周辺** | プロダクトの標準 / ドキュメント生成 / 顧客からの改修受付 | 製品そのものの決まりと、成果物・顧客との接点 |

採らなかった分け方:

| 案 | 採らなかった理由 |
|---|---|
| 1 本のまま | 900 行を超え、GitHub だけ・AWS だけを読みたい人が探せない。AI 駆動開発の将来像の実装を足すとさらに伸びる |
| 仕組みごとに 1 本 | 工程と横断の仕組み（L-NN / X-NN）ごとだと 35 本になり、中身の薄い頁が並ぶ。同じツールの設定が工程ごとに散らばる |

サブ設計どうしの参照は、番号でなく文書名で書く（例: 「知識からデータモデル・アプリ構成を作る」の承認の設定は インプリメント設計「GitHub」 §3）。

### 5.2 サブ設計が無い仕組み

**監視・障害対応（L-15）と図の生成（L-17）には、サブ設計が無い。** 監視・障害対応の考え方は [環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §2 にある。

ほかに、サブ設計の名前だけでは置き場所が分からない仕組みは、次の所に置く。

| 仕組み | 置き場所 |
|---|---|
| 完了判定の規律（X-08） | 本書 §6 |
| 受入判定（L-10。E2E のエビデンスと人の確認） | インプリメント設計「BDD のループ」 |
| 要件定義（L-03。§7 の作る順の第 1） | インプリメント設計「要件定義チーム」の要件定義チームとして作る |
| 過去の知識の取り込み（X-14） | インプリメント設計「知識からデータモデル・アプリ構成を作る」。使ってよい範囲（N31）が決まるまで中身は書かない |

---

## 6. 検証と完了判定（X-08）

**完了は、主張ではなく証拠で判定する。** [PJ 運営ガイド](pj-operation-guide.md) §12 のこの規律を、仕組みとして埋め込む。

| 仕組み | 内容 |
|---|---|
| 受入条件 | 設計時に書く。実装後に書かない |
| 受入判定 | 条件ごとに合否と**証拠**を出す（L-10）。仕組みはインプリメント設計「BDD のループ」 §6 |
| 完了報告 | 未検証事項の記載を必須にする |
| 記録 | 記載が無い完了を検出できるようにする |

---

## 7. 作る順

**一度には作れないため、1/31 の期限（2 月に要件定義を始められる状態にする。D-10）に効く順に作る。** 順番は見積もりである（確認事項一覧の AI-00-1）。

| 作る順 | 作るもの | 理由 |
|---|---|---|
| **第 1** | 要件定義（L-03） / Word・PowerPoint 書き出し（L-16） | **2 月の要件定義の開始に直結** |
| **第 2** | Subagent カタログ（X-01） / Skill カタログ整理（X-02） | 以降すべての土台 |
| **第 3** | 基本設計（L-05） / 設計レビュー（L-07） / **知識の正本（X-13）** | 概要設計に直結。知識の正本は、AI 駆動開発の将来像の G1（データモデルの表の YAML 化）と同じ作業 |
| **第 3 の後** | **過去の知識の取り込み（X-14）** | N31（使ってよい範囲）が決まってから。決まる前に取り込まない |
| **第 4** | 受入判定（L-10） / 完了判定（X-08） | **緑なのに使えない**を止める。BDD のループの通しの試し（1 機能を E2E まで通す。[BDD のループ](implementation/09-bdd-loop.md) §8）で作る |
| **第 5** | リポジトリ立ち上げ（L-01） / ハーネスの配布（X-05。D-20） | 横展開 |
| **第 6** | CI/CD（L-12） / IaC（L-13） / リリース（L-14） / 監視・障害対応（L-15） | 実装フェーズまでに。IaC の例外は表の下 |
| **第 7** | 顧客改修受付（L-18） | 製品機能。要件が固まってから |

- **IaC の例外**: IaC（L-13）のコードは、生成の段階 G1 から書く。環境への反映（L-13）と運用（L-15）は、AWS の検証環境ができたときから始める（[環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §1・§2）
- 表に載せていない仕組みの順は、決めていない

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（親・v0.2 素案）。詳細は [サブ設計 10 本と、08 を分けた 7 頁](implementation/index.html) |
| 文書 ID | **AI-00** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3・E-5 |
| 対象 | AI 駆動開発で案件を実装するための仕組み一式 |
| 前提 | Claude Code × GitHub（`gh` 操作） / 本番は AWS、PoC 段階は Vercel（D-12） / 開発環境は Ubuntu と Docker（D-21） |
| 履歴・確認事項 | [改版履歴](revision-history.md) ・ [確認事項一覧](verification-items.md) ・ [未決事項台帳](open-questions.md) |
| 関連 | [PJ 運営ガイド](pj-operation-guide.md) / [成果物一覧](requirements-deliverables.md) / [図の棚卸し（5W2H）](diagram-inventory.md) / [AI 駆動開発の将来像](architecture/06-ai-driven-future.md)（何を作りたいか） / [アーキテクチャ全体像](architecture/00-overview.md)（図 A-20 に、請負・受託・SES の業務の知識が「知識と記録」に入り、Claude Code へ戻る線がある） |
