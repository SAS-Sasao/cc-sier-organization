# インプリメント設計 17 汎用版と試しの結果 — 汎用版 0.2.0 に何を入れ、要件定義チームを試して何が分かったか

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

**この頁は、汎用版 0.2.0 の時点の記録である**（[growthnow-harness の PR #1](https://github.com/SAS-Sasao/growthnow-harness/pull/1)。2026-12-19 マージ）。以降の版で変わったことは[汎用版の改版履歴](https://sas-sasao.github.io/growthnow-harness/changelog.html)を見る。

**目的**: 開発の仕組みを作る担当が、ハーネスの汎用版の中身と、要件定義チームを試した結果を引くための頁である。

**背景**: 汎用版を作る前に、架空の案件で要件定義チームを回し、分かったことを 0.2.0 に入れた。

**伝えること**:

1. ハーネスの実体は汎用版のリポジトリ `SAS-Sasao/growthnow-harness` にあり、案件のリポジトリへ写して配る（D-20）
2. 試しでは要件定義チームを 1 回、上限で止まった所から再開して最後まで回した。レビューの 4 観点は、最後に合格の線（0.85）を超えた。承認の検査は、人の作業待ちのエラーが 105 件残った
3. 試しで分かった 10 点の直しは 0.2.0 に入れた。直した後に回し直して効いたかは確かめていない

## 全体の見取り図

| 見る所 | 中身 | 状況（汎用版 0.2.0 の時点） |
|---|---|---|
| §1.1 汎用版のリポジトリ | 案件のリポジトリの作り方・直しの届け方・置き場所 | 置いた。作成と同期のコマンドは手元の偽のリポジトリで回しただけで、GitHub では試していない（[確認事項一覧](../verification-items.md)の AI-08-44） |
| §1.2 0.2.0 で足したもの | 入口 `/pj`・改訂・PoC・技術選定の段・インフラのチームなど 9 項 | 入れた。Actions の `build-loop`・`poc-deploy` とインフラの反映は一度も動かしていない（確認事項一覧の AI-08-45） |
| §1.3 試しの結果 | 件数・レビューの点・承認の検査・時間と費用 | 汎用版を作る前のハーネスで試した（2026-12-19） |
| §1.4 試しで分かったこと | 10 点と直し方 | 直しは入れた。効いたかは確かめていない（確認事項一覧の AI-08-50） |

---

## 1. 汎用版のリポジトリと、試しで分かったこと

### 1.1 汎用版のリポジトリ

**ハーネスの実体は、汎用版のリポジトリ `SAS-Sasao/growthnow-harness` に置いた（D-20）。** 実行手順書は [GrowthNow ハーネス（GitHub Pages）](https://sas-sasao.github.io/growthnow-harness/) に置く。

| 向き | やり方 |
|---|---|
| 案件のリポジトリを作る | 汎用版の `/new-project` で作る。以降の作業は、案件のリポジトリのチームで行う |
| 汎用版の直しを案件へ届ける | `/sync-projects` で、当てるリポジトリを選んで同期の PR を出す（同期の比べ方は [ハーネスの部品](15-harness-parts.md) §1） |
| 案件の要望を汎用版へ戻す | 案件の `docs/00-project/harness-feedback.yaml` に書く。汎用版の担当が `bin/collect_feedback.py` で集めて汎用版を直し、`/sync-projects` で案件へ戻す |

| 置き場所（汎用版） | 中身 |
|---|---|
| `harness.yaml` | 何を配るか。同期で上書きするもの（`sync`）と、作るときに 1 度だけ写すもの（`template`）・置き換える値 |
| `payload/` | アプリのリポジトリに写すもの（担当・Skill・hooks・ルール・検査と生成のスクリプト・Actions・文書の目録・ひな形） |
| `payload-infra/` | インフラのリポジトリに写すもの（インフラのチーム・IaC の骨組み・反映の Actions） |
| `bin/`・`.claude/skills/` | 管理コマンド `/new-project`（Q&A でリポジトリ名・公開か非公開か・案件の種別（project_type）・インフラのリポジトリを作るかを聞く）と `/sync-projects` |
| `docs/` | 汎用版の設計と実行手順書（MD が原本。HTML を生成して Pages に出す） |

### 1.2 汎用版 0.2.0 で足したもの

どれも PR #1 で入れた（経緯は[改版履歴](../revision-history.md)）。

| 項目 | 中身 |
|---|---|
| 入口 `/pj` の Q&A | 案件の作業のメタ情報を聞く。要件の中身は聞かない（下） |
| 改訂の伝わり方 | 問合せの回答・議事録が来たら、決定（`DC-NNN`）を起こしてから要件を直す。`tools/impact.py` が版の間で変わった ID と、それを参照する下流（設計・仕様・単体テスト仕様）を出し、範囲に当たるチームだけを要件 → 設計 → テスト → 実装 → インフラの順に回す |
| PoC | 要件定義の途中で画面の動きを見せるため、凍結していない仕様で一部の機能だけを `poc/` に作り、Vercel + Neon に出す。顧客の反応は要望と決定として要件に戻す。本体へ持ち上げるかは人が決める |
| 技術選定の段（D-21） | 要件定義の `system-architect` がアーキテクチャ全体図と技術スタックの**案**を、設計の `system-architect` が設計に合わせて**確定**を書き、実装の `env-engineer` が開発の前に環境（Dockerfile・`compose.yaml`）を用意する。既定は開発が Ubuntu と Docker、RDB は PostgreSQL で、変えるときは理由を決定の記録に書く |
| インフラのチーム | インフラのリポジトリに `infra-architect`・`iac-engineer`・`infra-reviewer`・`deploy-engineer`。IaC を何で書くかは未決（N41）のため Terraform を仮置きにした。反映の止め方は [エージェントチームとハーネス](08-agent-teams.md) §6（AWS を人の承認なしで反映まで進めるかは未決 N54） |
| 画面 | `ux-designer` と画面を作る担当は Skill `frontend-design` に従い、決まりきった見た目を避ける。項目と動きの原本は設計の YAML |
| 原本の YAML の置き場所と `meta` | 要件と設計の YAML を工程の順に分けて置く。各 YAML の先頭の `meta.renders_to` に、どの文書の何章の元かを書く（下） |
| 決定の記録と実行の記録 | `docs/00-project/decisions.yaml`（`DC-NNN`。決めたこと・日・役割・根拠・影響する ID）と `docs/00-project/runs/`（入口・Q&A の答え・読んだ版・結果・PR）。要件と設計の行は `decided_by` で決定を指す |
| チームの終わり方 | 各チームの最後は、検査 → 人が読む形の生成 → コミット → ドラフトの PR まで進めて止まる |

- `/pj` の Q&A で聞くもの: 入口（初回・改訂・PoC・続き・壁打ち）・どのチームまで進めるか・環境（PoC は Vercel + Neon / AWS / 作らない）・入力のパス・実行時間の上限（**既定 180 分**）。答えは実行の記録に残し、次の起動の既定にする
- YAML の置き場所: 要件は `00-input`〜`04-plan` と `shared`、設計は `00-architecture`〜`05-modules`
- `meta.renders_to`: 複数の文書にまたがってよい。生成では文書の様式（`docs/documents.yaml`）の章の順に集め、文書から元の YAML を引く逆向きの目次も出す

### 1.3 試しの結果

**架空の案件（医療機器の卸の販売管理。BtoB・フルスクラッチ）の RFP で、要件定義チームをヘッドレスで回した**（2026-12-19）。汎用版を作る前に、試しのリポジトリ `growthnow-trial-app` に入れたハーネスで回した結果である。

| 見たもの | 結果 | 出典 |
|---|---|---|
| 出したもの | RFP 項目 80 → 要望 40・業務要件 24・業務フロー 9・機能要件 44・非機能要件 44・構成 25・問合せ 101・未決 18・用語の候補 41・WBS 69 行・見積もり 59 行 | 試しのリポジトリの YAML の件数（出典 1） |
| レビュー（4 観点） | 網羅 0.94／整合 0.73 → 0.84 → 0.90／顧客の言葉との対応 0.84 → 0.89／設計できる粒度 0.49 → 0.80 → 0.86。4 観点とも最後は合格の線（0.85）を超えた | 試しのセッションのレビュアーの出力（出典 2） |
| 承認の検査（`--release req`） | エラー 105 件（未回答の問合せ 78・候補のままの用語 27）。どちらも人の作業待ちで、想定どおり | `e273099` の中身で検査を回し直した数（出典 3） |
| 時間と費用 | 1 回目は上限 50 分で段 4 の途中で止まり、同じセッションを `--resume` で再開して約 17 分で終えた。費用は 1 回目の終わりで 26.64 USD、再開を足した累計で 41.97 USD（再開分は差の 15.33 USD） | コミットの本文と、試しのセッションの記録（出典 4） |

問合せの数は、数えた時点で違う。

| 件数 | 時点・条件 |
|---|---|
| **92 件** | 1 回目の終わり（コミット `ca93e37`。2026-12-19 18:11）。再開の起動の時点もこの中身だった |
| **101 件** | 再開して段 4 と再採点を終えた後（`e273099`。18:29） |
| **78 件** | 101 件のうち、止まるもの（`stage`）が「要件」か「設計」で、回答の無いもの（検査 R6 の条件） |

数の取り方は次のとおりである。試しのリポジトリのコミットと、試しのセッションの記録から取った。試しのリポジトリの PR #2 の本文は書き換わるため、出典にしない。

- 出典 1: 試しのリポジトリのコミット `e273099`（2026-12-19 18:29。段 4 と再採点の後）の `docs/01-requirements/*.yaml` の各一覧の件数（2026-12-21 に数えた。未決は `scope.yaml` の `Q-NN`）
- 出典 2: 試しのセッション（`8ceb6207`。手元の `~/.claude/projects/` の下の記録で、リポジトリには無い）。1 回目は 2026-12-19 17:55〜17:57、最後の採点は 18:27
- 出典 3: `e273099` の中身を取り出して `tools/spec_check.py --release req` を回し直し、同じ数（R6 78・T2 27）を得た（2026-12-21）。コミットの本文は、落ちる検査（R6・T2）だけを書き、件数は書いていない
- 出典 4: 上限 50 分はコミット `ca93e37` の本文。経過と費用は試しのセッションの記録の `cost-state` の 2 行（1 回目の終わり: 経過 2,962,605 ms・26.64 USD、再開の後: 3,974,914 ms・41.97 USD）。開始の時刻が同じで経過が足し上がっているため、後の行を累計と読んだ

### 1.4 試しで分かったこと

**10 点の直しを、汎用版 0.2.0 に入れた（PR #1）。** 直した後に要件定義チームを回し直して効いたかは確かめていない（確認事項一覧の AI-08-50）。

| # | 分かったこと | 直し方 |
|---|---|---|
| 1 | 担当に Bash が無く、終わりの条件の検査を自分で回せない。毎回リードが回した | 要件・設計の担当に検査を回させ、自分のファイルのエラーを 0 にしてから返す |
| 2 | 問合せの番号が二重になる（担当が仮の番号で返し、リードが振り直す往復） | 担当ごとの候補ファイルに書き、`tools/inquiries.py merge` が番号を振って参照を置き換える |
| 3 | 参照が両方向か（問合せの `blocks` と各行の `inquiry`）を検査が見ない。1 回目は 308 件ずれていた | 検査 B1 と `tools/inquiries.py link` |
| 4 | 用語集が空から始まり、「確定した用語だけで書く」を最初は守れない。候補の警告が 27 行並ぶ | 候補の警告を件数の 1 行にまとめる（承認のときは 1 件ずつエラー）。避ける語と「発注元」の言い方の衝突を直す |
| 5 | RFP の言葉を写した箇所にも、曖昧な言葉の警告（A2）が掛かる | 「」で囲んだ引用は A2 の対象外にする |
| 6 | YAML の形の決まりに穴がある（入力の整理・状態の遷移・計画の WBS 以外の欄・リスクの出典・`question` の形） | 形の定義に足す |
| 7 | 役割の曖昧さ（WBS をどの担当が書くか）。設計で止まる問合せまで要件の承認を止める | WBS は `pm-planner` が持つ。要件の承認を止めるのは stage が「要件」の問合せだけにする |
| 8 | 起動時の hooks の問合せの数が実際と違った（再開の起動で 52 件と表示、その時点の実際は 92 件） | YAML を読んで数える |
| 9 | 生成した文書の見出しが YAML のキー名のまま。入れ子の表が 1 つのセルにまとまる | 見出しを日本語にし、入れ子は小さな表で出す |
| 10 | 一時のスクリプトの置き場所・上限の時間・BR-000 の扱いが担当に伝わっていない | 置き場所を `.claude/state/tmp/` に決める。上限は Q&A で聞く。BR-000 をレビューの観点に書く |

確かめていないことは、確認事項一覧の AI-08-44〜52 に置く。

---

## 出典

この頁の数の出典は §1.3 にある。元の頁の出典の表に、この頁が使う行は無い。

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2027-01-01（エージェントチームとハーネスから分けた） |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-17** |
| 元の文書 | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | ハーネスの汎用版のリポジトリと、試しの案件で分かったこと |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（元の頁） / [インプリメント設計「ハーネスの部品」](15-harness-parts.md) / [インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) |
