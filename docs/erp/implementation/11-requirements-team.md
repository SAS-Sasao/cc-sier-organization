# インプリメント設計 11 要件定義チーム — 誰が何を書き、どの順で進め、どこで人が承認するか（案）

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

**目的**: 要件定義を進める PM と、チームの担当（Subagent）を用意する人が、担当・出すもの・流れ・人の承認の場所を確かめる頁である（**全体が案**）。

**背景**: 要件定義・設計・実装と続く 3 つのチームの最初で、設計チームは承認した要件だけを読む。顧客の資料の読み方・問合せ・用語集は、[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) に分けた。

**伝えること**:

1. 担当の顔ぶれは PMBOK 第 8 版の領域（二次情報で確かめた）に合わせ、PMBOK に無い業務要件・システム要件・構成の担当を足した
2. 要件は、誰の業務をどう変えるかの業務要件と、それを実現するシステム要件に分け、システム要件の 1 行ずつに根拠の業務要件を持たせる
3. 承認と金額は人が決める。設計を止める問合せが未回答なら、要件のタグを打たない（PM が仮置きにした分を除く）

## 全体の見取り図

**図 A-30** 要件定義チームの構成（案）

上のリードから、担当、出すものとレビュー、人の関門の順に読む。

<!-- diagram:a-30 -->

<svg viewBox="0 -28 1084 740" class="fit" data-name="14" role="img" aria-label="要件定義チームの構成の案。リードが上、担当 10 人がその下、出すものと 4 観点のレビュアーがさらに下。要件の承認を通ると設計チームへ渡る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aRT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bRT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="208" y="80" width="876" height="292" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="480" y="400" width="604" height="152" rx="4" fill="var(--bg2)" stroke="var(--muted)"/>
  <path d="M646 56 L646 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M180 226 L208 226" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M419 220 L443 220" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M317.5 260 L317.5 272 L759.5 272 L759.5 260" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M332 372 L332 400" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M782 372 L782 400" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M822 600 L928 600" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M782 552 L782 578" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <rect x="208" y="0" width="876" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="214.0" y="17.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(217.1,20.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="660" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">リード: PM のセッション（Claude Code） + Skill req-team</text>
  <text x="660" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">計画・割り振り・突き合わせ。問合せ一覧（INQ）をまとめ、PM が顧客に送る</text>
  <rect x="0" y="80" width="180" height="292" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="90" y="171" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">入力（MCP で読む）</text>
  <text x="90" y="188" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RFP（PDF・Word・</text>
  <text x="90" y="205" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PPT・Excel）</text>
  <text x="90" y="222" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">議事録・チャット（M365）</text>
  <text x="90" y="239" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">チケット（Backlog・Jira）</text>
  <text x="90" y="256" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">議事録などは H13 で</text>
  <text x="90" y="273" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伏せ字にして渡す</text>
  <text x="90" y="290" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">過去案件の型（K9）</text>
  <rect x="216" y="90" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355.333" y="109" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">req-elicitor</text>
  <text x="355.333" y="126" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RFP・入力の取り込み</text>
  <text x="355.333" y="143" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RFP 項目（RFP）・要望一覧（RQ）</text>
  <text x="355.333" y="160" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: スコープ（引き出し）</text>
  <rect x="506.667" y="90" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="109" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">stakeholder-analyst</text>
  <text x="646" y="126" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ステークホルダー</text>
  <text x="646" y="143" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決める人・関心・会議体</text>
  <text x="646" y="160" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: ステークホルダー</text>
  <rect x="797.333" y="90" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="936.667" y="109" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">scope-analyst</text>
  <text x="936.667" y="126" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スコープと WBS</text>
  <text x="936.667" y="143" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">対象・対象外・未決（Q）</text>
  <text x="936.667" y="160" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: スコープ（定義・構造）</text>
  <rect x="216" y="180" width="203" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="317.5" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">biz-analyst</text>
  <text x="317.5" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務要件</text>
  <text x="317.5" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">誰の業務をどう変えるか</text>
  <text x="317.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SIer 固有（BR）</text>
  <rect x="443" y="180" width="203" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="544.5" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">fr-analyst</text>
  <text x="544.5" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">システム要件: 機能</text>
  <text x="544.5" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能・画面・帳票・IF</text>
  <text x="544.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SIer 固有（FN）</text>
  <rect x="658" y="180" width="203" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="759.5" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">nfr-analyst</text>
  <text x="759.5" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">システム要件: 非機能</text>
  <text x="759.5" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非機能要求グレード</text>
  <text x="759.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SIer 固有（NF）</text>
  <rect x="873" y="180" width="203" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="974.5" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">system-architect</text>
  <text x="974.5" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構成と利用技術</text>
  <text x="974.5" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハード・OS・ミドル</text>
  <text x="974.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SIer 固有</text>
  <rect x="216" y="284" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355.333" y="303" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">pm-planner</text>
  <text x="355.333" y="320" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PJ 計画書・日程</text>
  <text x="355.333" y="337" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">体制・会議体・変更管理</text>
  <text x="355.333" y="354" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: ガバナンス・日程・資源</text>
  <rect x="506.667" y="284" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="303" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">risk-manager</text>
  <text x="646" y="320" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">課題とリスク</text>
  <text x="646" y="337" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">影響・対応・期限・持ち主</text>
  <text x="646" y="354" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: リスク</text>
  <rect x="797.333" y="284" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="936.667" y="303" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">estimator</text>
  <text x="936.667" y="320" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見積もり（案）</text>
  <text x="936.667" y="337" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">工数・金額。過去案件が根拠</text>
  <text x="936.667" y="354" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: ファイナンス</text>
  <rect x="208" y="400" width="248" height="152" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="332" y="446.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">req-reviewer ×4</text>
  <text x="332" y="463.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">新しい文脈で採点だけする</text>
  <text x="332" y="480.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">網羅・整合・顧客の言葉との</text>
  <text x="332" y="497.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">対応・設計できる粒度か</text>
  <text x="332" y="514.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">0.85 未満なら 1 回だけ直す</text>
  <text x="496" y="424" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">出すもの（docs/01-requirements/）</text>
  <text x="496" y="448" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">RFP 項目一覧・入力の整理表</text>
  <text x="496" y="466" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要望一覧（RQ）・スコープ定義</text>
  <text x="496" y="484" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決の一覧（Q）・問合せ一覧（INQ）</text>
  <text x="496" y="502" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ステークホルダー一覧・会議体</text>
  <text x="496" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">WBS・スケジュール</text>
  <text x="496" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">課題・リスク管理表（IS・RK）</text>
  <text x="786" y="448" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">PJ 計画書</text>
  <text x="786" y="466" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">業務要件（BR・BP。誰の業務か）</text>
  <text x="786" y="484" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">システム要件: 機能（FN）・非機能（NF）</text>
  <text x="786" y="502" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">構成の全体イメージ・利用技術</text>
  <text x="786" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">見積もり（工数・金額）</text>
  <text x="786" y="538" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">用語集（TM。確定は人）</text>
  <path d="M782 578 L822 600 L782 622 L742 600 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="782" y="604.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">承認</text>
  <text x="730" y="588" text-anchor="end" font-size="14" font-weight="700" fill="var(--text)">要件の承認（人の関門）</text>
  <text x="730" y="606" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">顧客と読み合わせ・設計を止める問合せは回答済み</text>
  <text x="730" y="623" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">金額は人が決める → タグ req/vN</text>
  <rect x="928" y="574" width="156" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1006" y="596" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">設計チームへ</text>
  <text x="1006" y="613" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">req/vN を読む</text>
  <text x="0" y="656" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全体が案。メンバーどうしは直接メッセージで食い違いを指摘し合う（Agent Teams）</text>
  <text x="0" y="674" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">「PMBOK:」は PMBOK ガイド第 8 版の領域から引いた担当、「SIer 固有」は PMBOK に無い担当。領域の名前は二次情報で、PMI の原文では確かめていない</text>
  <text x="10" y="704" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M64 691 L78 700 L64 709 L50 700 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="84" y="704" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">人の関門</text>
  <path d="M150.0 700 L184.0 700" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aRT)"/>
  <text x="190" y="704" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">渡す</text>
</svg>

<!-- /diagram:a-30 -->

構成の拠りどころは §1、担当は §2、出すものと ID は §3、流れは §4、業務要件とシステム要件の分け方は §5 にある。架空の案件で試した結果（Agent Teams でなく、ヘッドレスの Subagent で回した）は [インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1 にある。

**決まっていないこと**

| 未決 | 番号 | 効く所 |
|---|---|---|
| 業務要件を誰が書き、誰が確定するか。読み合わせを要件の承認とは別の関門にするか | N52 | §4・§5 |
| 議事録・チャット・チケットの伏せ方（伏せる範囲。人を記号で書くか、役割で書くか） | N50 | §3・§4 |
| 過去の案件の知識を、どの範囲まで AI に読ませてよいか | N31 | §2 の `estimator` |

---

## 1. PMBOK 第 8 版から引いた構成

**7 つのパフォーマンス領域のそれぞれに担当を当て、PMBOK に無いものには別の担当を足した。**

| パフォーマンス領域（第 8 版） | 要件定義で効くプロセス（二次情報の名前） | 受け持つメンバー（§2） |
|---|---|---|
| ガバナンス | 立ち上げ（Initiate Project or Phase）・計画の統合（Integrate and Align Project Plans）・調達の方針（Plan Sourcing Strategy） | `pm-planner` |
| スコープ | 要求の引き出しと分析（Elicit and Analyze Requirements）・スコープの定義・スコープの構造（WBS の後継） | `req-elicitor`・`scope-analyst` |
| スケジュール | スケジュールの作成（作業の定義・順序・期間の見積もりを 1 つに統合） | `pm-planner` |
| ファイナンス | コストの見積もり・予算の作成 | `estimator` |
| ステークホルダー | ステークホルダーの特定・関与の計画・コミュニケーションの管理 | `stakeholder-analyst` |
| 資源 | 体制・要員（チームと物的資源） | `pm-planner` |
| リスク | リスクの特定・分析（定性と定量を 1 つに）・対応の計画 | `risk-manager` |

- **PMBOK に無い、SIer の要件定義に固有のもの**（業務要件・機能要件・非機能要件・システム構成の全体像・利用技術）は、`biz-analyst`・`fr-analyst`・`nfr-analyst`・`system-architect` が受け持つ
- 非機能要件は、IPA の非機能要求グレードの大項目（可用性・性能拡張性・運用保守性・移行性・セキュリティ・システム環境とエコロジー）で漏れを見る案である（確認事項一覧の AI-08-2）
- PMBOK ガイド第 8 版（2025）は **6 つの原則と 7 つのパフォーマンス領域**を持ち、第 7 版で外した具体のプロセスを戻して、**40 のプロセス**を領域の中に置いた。**領域の名前と 40 のプロセスは二次情報**で、PMI の原文では確かめていない（公式ページは自動取得を拒んだ。確認事項一覧の AI-08-1）

---

## 2. メンバー

**リードが割り振り、10 の担当が書き、`req-reviewer` が新しい文脈で採点する。**

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| リード（PM のセッション + Skill `req-team`） | 計画を立て、チームメイトに割り振り、出したものを突き合わせる。**問合せ一覧を持ち、メンバーと設計チームから上がった候補をまとめて問いの形にする** | `/company` の秘書が近い |
| `req-elicitor` | **顧客の RFP を読み、出典つきの RFP 項目一覧にする。** 議事録・チケット・チャットも取り込み、出典つきの要望一覧にする（下） | 無し |
| `stakeholder-analyst` | ステークホルダー一覧（誰が何を決め、何に関心があるか）・会議体・コミュニケーション計画 | 無し |
| `scope-analyst` | 要望を対象・対象外・**プレースホルダ（決まっていないこと）**に分ける。WBS（スコープの構造） | `project-manager` の一部 |
| `biz-analyst` | **業務要件**: 誰の業務を、どう変えたいか（項目は §5） | 無し |
| `fr-analyst` | **システム要件の機能要件**: 業務要件から機能・画面・帳票・情報（データ）・外部 IF を取り出す | 無し |
| `nfr-analyst` | **システム要件の非機能要件**: 可用性・性能・運用・移行・セキュリティ・環境の要求と目標値。業務の量と場面を根拠にする | 無し |
| `system-architect` | システム構成の全体イメージ・利用技術（ハード・OS・ミドルウェア・ソフトウェア）の案と選んだ理由。確定するのは設計チーム（D-21） | あり（`.claude/agents/`） |
| `pm-planner` | PJ 計画書・スケジュール | `project-manager` を直して使う |
| `risk-manager` | 課題・リスク管理表（影響・確からしさ・対応・期限・持ち主） | 無し |
| `estimator` | 工数・金額の見積もり。**過去案件の型（K9）を項目で引いて根拠にする**。金額は案で、決めるのは人 | 無し |
| `req-reviewer`（観点ごとに 4 つ） | 新しい文脈で採点する（観点は下） | `/company-erp` の L2 と同じ形 |

`req-elicitor` のやること（取り込みの中身は [インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §1）:

- RFP（PDF・Word・PowerPoint・Excel）を 1 項目ずつに分け、出典（ファイル・ページ・スライド・シート とセル）を付ける
- 議事録・チケット・チャットを MCP で取り込み、整理して要望を抜き出し、**出典**を付けて要望一覧にする
- 言い方の割れと、決まっていないことを分ける
- 問合せの回答を要件に反映する
- **顧客の言葉を用語集に当て、無い言葉・割れる言葉を出典つきで用語集の候補に足す**（同 §3）

`req-reviewer` の 4 つの観点:

- 網羅: RFP の項目と要望が要件のどこに入ったか
- 整合: 文書どうしの食い違い
- 顧客の言葉との対応: 言い換えで意味が変わっていないか
- **設計できる粒度か**: 設計チームが聞き返さずに設計できるか。足りなければ問合せの候補にする

`estimator` が引ける過去の知識の範囲は未決である（N31）。似た文の検索はしない（[ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) §3・§8）。

---

## 3. 出すもの（要件定義書一式）

**1 件ずつ ID を付け、次のチームが ID で引けるようにする。** 置き場所はアプリのリポジトリの `docs/01-requirements/` である（[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §2）。

| 出すもの | 中身 | ID の付け方（案） | 書くメンバー |
|---|---|---|---|
| RFP 項目一覧 | RFP を 1 項目ずつに分けたもの: 本文・出典・種類（要求・制約・前提・提出物・評価の基準）・行き先（要望 `RQ` / 対象外と理由 / 問合せ `INQ`） | `RFP-NNN` | `req-elicitor` |
| 入力の整理表 | 取り込んだ発言・チケットを、要望・課題・決定・質問・前提に分けた一覧と出典 | — | `req-elicitor` |
| 要望一覧 | 要望・出典・要望を出した人（記号か役割。N50）・扱い（要件にした／対象外／未決） | `RQ-001` | `req-elicitor` |
| スコープ定義 | 対象・対象外・前提・制約 | — | `scope-analyst` |
| 未決の一覧（プレースホルダ） | 決まっていないこと・決める人・期限・止まるもの | `Q-NN`（本案件の未決事項台帳と同じ形） | `scope-analyst` |
| 問合せ一覧 | 顧客に聞くこと。人が読む形は YAML から Excel を生成する | `INQ-NNN` | リード（候補はメンバー・設計チーム） |
| 用語集（ユビキタス言語） | 用語の意味と、使わない言い方 | `TM-NNN` | 人が確定する（候補は `req-elicitor`） |
| ステークホルダー一覧・会議体 | 決める人・関心・連絡の頻度 | — | `stakeholder-analyst` |
| WBS・スケジュール | 作業の分解と日程 | WBS 番号（本リポジトリの WBS の拡張スキーマと同じ形） | `scope-analyst`・`pm-planner` |
| 課題・リスク管理表 | 課題とリスク・影響・対応・期限 | `IS-NN`・`RK-NN` | `risk-manager` |
| PJ 計画書 | 目的・体制・日程・会議体・成果物・変更管理 | — | `pm-planner` |
| 業務要件 | 誰の業務を、どう変えたいか（項目は §5。業務フローは BPMN） | 業務要件 `BR-NNN`・業務 `BP-NN` | `biz-analyst` |
| 機能要件（システム要件） | 業務要件を実現する機能・画面・帳票・情報（データ）・外部 IF。1 行ずつ根拠の業務要件 ID（1 つ以上。多対多）を持つ | 機能 `FN-NNN` | `fr-analyst` |
| 非機能要件（システム要件） | 大項目ごとの要求と目標値。根拠の業務要件 ID を持つ | `NF-NN` | `nfr-analyst` |
| システム構成の全体イメージ・利用技術 | 構成図・ハード・OS・ミドル・ソフトと理由 | — | `system-architect` |
| 見積もり | 工数（WBS ごと）・金額・前提・根拠にした過去案件 | — | `estimator` |

- RFP 項目一覧と入力の整理表の作り方、問合せ一覧と用語集の項目は、インプリメント設計「要件定義の入力・問合せ・用語集」 §1・§2・§3 にある
- **業務要件 ID・業務 ID・機能 ID は設計チームがそのまま使う**（[インプリメント設計「設計チーム」](13-design-team.md) §4 の設計書のつながりの根）

---

## 4. 流れ

**業務要件を顧客の業務の担当と読み合わせてからシステム要件に進み、最後に PM が顧客と読み合わせて承認する（案）。**

1. PM が Issue（案件の入力。K7）を立て、Skill `req-team` を起動する
2. `req-elicitor` が RFP と入力を MCP で読み、RFP 項目一覧・整理表・要望一覧を作る。**議事録・チャット・チケットの顧客名・個人の名前は hooks H13 で伏せてから読む**（読ませる範囲は未決事項台帳の D-17、RFP を伏せないのは D-19、伏せ方は未決で N50）
3. リードが段階ごとにチームメイトを 3〜5 人立てる（案）。メンバーは互いの出したものを読み、食い違いをメッセージで指摘する（段は下の表）
4. `req-reviewer` が 4 観点で採点する。0.85 未満なら 1 回だけ直す（本リポジトリの L2 と同じ決まり）。**要件の段ごとに、リードが問合せ一覧をまとめ、PM が顧客に送る**
5. PM が顧客と読み合わせ、承認したら要件のタグ（`req/v1` など）を打つ。**設計できない粒度の問合せ（止まるものが設計）が未回答のままなら打たない**（PM が仮置きにした分を除く。インプリメント設計「要件定義の入力・問合せ・用語集」 §2）。**承認していない版を設計チームは読まない**

| 段（3 の中） | 決めること | 立てるチームメイト |
|---|---|---|
| 段 1 | 何を作るか | `req-elicitor`・`stakeholder-analyst`・`scope-analyst` |
| 段 2 | 業務要件: 誰の業務を、どう変えるか。顧客の業務の担当と読み合わせる（別の関門にするかは未決。N52） | `biz-analyst`・`stakeholder-analyst`・`scope-analyst` |
| 段 3 | システム要件と構成 | `fr-analyst`・`nfr-analyst`・`system-architect` |
| 段 4 | 計画・リスク・見積もり | `pm-planner`・`risk-manager`・`estimator` |

---

## 5. 業務要件とシステム要件を分ける

**業務要件で「誰の、どの業務を、どう変えたいか」を決め、システム要件でそれを機能と非機能に整理する。** 公的な手引きも、この順で分けている（この節の終わり）。

| | 業務要件 | システム要件 |
|---|---|---|
| 問い | 誰の、どの業務を、どう変えたいか（PJ で達成したいこと・改善したいこと） | 業務要件を、システムの機能と非機能でどう実現するか |
| 書く中身 | 下の「業務要件の項目」 | 機能要件は、機能・画面・帳票・情報（データ）・外部 IF の 5 つ（DS-120 第 3 編第 5 章 Step.5）。非機能要件は、本書では IPA の非機能要求グレードの大項目で書く |
| 書くメンバー | `biz-analyst` | 機能は `fr-analyst`、非機能は `nfr-analyst`（構成と利用技術は `system-architect`） |
| ID | 業務要件 `BR-NNN`・業務フロー `BP-NN` | 機能 `FN-NNN`・非機能 `NF-NN` |
| 定義できる人 | 業務を行う当事者。本書の案では、`biz-analyst` が RFP・議事録から原案を書き、顧客の業務の担当が読み合わせで確かめる | 要件定義チームが書き、顧客と読み合わせる |

- **誰が書き誰が確定するかは未決である**（N52）。DS-120 は、業務要件定義書を発注者が作るものとし、初案を事業者が作るかどうかなど作業の役割を調達仕様書に明示するとしている。本書の案では、原案を当社が書くことを契約（調達仕様）に書いておく
- **対応は多対多で持つ。** 1 つの業務要件は複数の機能に分かれ、1 つの機能が複数の業務要件に使われることもあるためである（DS-120 第 3 編第 5 章 Step.5）。機能要件の行に、根拠の業務要件 ID を 1 つ以上並べる
- 業務の量と場面（規模・時期・場所）は、非機能要件（性能・規模・運用）の根拠になる

**業務要件の項目（案）**

| 項目 | 中身 | 拠りどころ |
|---|---|---|
| 目的 | PJ で達成したいこと・改善したいこと。経営の目標とのつながり | IPA の WBS の例（KGI・KPI の作成） |
| 改善の対象（誰の業務か） | 業務を行う人の役割・部署・人数。ステークホルダー一覧の誰にあたるか | DS-120（業務をどういう役割の職員が行うか）・要件定義書標準テンプレート（業務の実施に必要な体制） |
| 今の業務と困りごと | As-Is の業務フローと、問題・改善したい点 | IPA の WBS の例（As-Is 業務フロー・業務改善要求） |
| あるべき業務 | To-Be の業務フロー（BPMN）と、変わる点（Before / After） | DS-120（新しい業務実施手順）・IPA の WBS の例（To-Be 業務フロー・現新比較表） |
| 業務の量と場面 | 規模（件数・人数）・時期と時間・場所・入出力の情報とその量 | DS-120・要件定義書標準テンプレート（入出力情報項目及び取扱量） |
| 管理する指標 | 改善できたかを測る指標と目標値 | DS-120（目標として管理すべき指標） |
| 業務ルール | 計算・判定・例外の決まり | 筆者の案（確認事項一覧の AI-08-39） |
| システム化の範囲 | 業務の段ごとに、システムでやるか・人がやるか・対象外か。例外の業務の扱い | DS-120（システム化の範囲）・IPA の WBS の例（例外業務のシステム化対応範囲） |
| 業務の継続 | システムが止まったときに業務をどう続けるか | 要件定義書標準テンプレート（業務の継続の方針等） |
| 業務用語 | 用語集（インプリメント設計「要件定義の入力・問合せ・用語集」 §3）の用語で書く | IPA の WBS の例（業務用語集の作成） |

**つながりの検査**（案。`spec-check` の要件の検査に足す。**作っていない**。確認事項一覧の AI-08-40）

| 検査 | 落ちるとき |
|---|---|
| 要望 → 業務要件 | 要望一覧で「要件にした」の行が、どの業務要件にもつながっていない |
| 業務要件 → 誰の業務か | 改善の対象が空か、ステークホルダー一覧に無い |
| 業務要件 → システム要件 | システム化の範囲で「システムでやる」とした業務要件が、どの機能要件・非機能要件にもつながっていない |
| システム要件 → 業務要件 | 根拠の業務要件を持たない機能要件・非機能要件がある（誰の業務も良くしない機能）。ただし、セキュリティ・法令・移行・保守など全体に効く非機能要件は、根拠に `BR-000`（全体）か制約の出典（`RFP-NNN` など）を置けば通す（案） |

**公的な手引きでの分け方**（確かめた範囲は確認事項一覧の AI-08-38）

| 手引き | 分け方 |
|---|---|
| デジタル庁「デジタル・ガバメント推進標準ガイドライン 実践ガイドブック」（DS-120、2026-06-12） | 要件定義は業務要件・機能要件・非機能要件の 3 種類（第 3 編第 5 章 Step.1）。機能要件と非機能要件は、既に定めた業務要件を満たすために情報システムに求める要件（同 Step.5・Step.6） |
| デジタル庁「要件定義書標準テンプレート」（DS-120 の各種テンプレート、2026-07-15 更新） | 章が「業務要件定義」「機能要件定義」「非機能要件定義」の 3 つ。業務要件定義の節は、業務実施手順（業務範囲・業務フロー・業務の実施に必要な体制・入出力情報項目及び取扱量・管理対象情報一覧）・業務の規模・業務実施の時期・時間・業務の実施場所等・業務観点で管理すべき指標・情報システム化の範囲・業務の継続の方針等・情報セキュリティ対策の方針等 |
| IPA「ユーザのための要件定義ガイド 第 2 版」（2019）の解説資料（2020） | ビジネス要求定義（BR）で経営や業務に貢献する要求を見極め、要求を実現する新しい業務を作り上げる。システム化要求定義（SR）で要求仕様を抜け・漏れ・あいまいなくシステム開発につなげる（資料の 27 枚目）。WBS の例も「ビジネス要件」と「システム要件」に分ける（49・50 枚目） |

- DS-120 の業務要件は、業務フローや、業務をいつ・どういう役割の職員が行うのかといった業務の姿そのもので、実際に業務を行う人の視点に立たないと定義できない（第 3 編第 4 章 Step.7。発注者が作るとするのは同じ Step のコラム）
- DS-120 も、業務要件を関係者と共有し、変更の要望を反映してから後の工程へ渡すとしている（同じ Step.7）
- DS-120 の 2026 年版の非機能要件は、目次では「ユーザビリティ及びアクセシビリティ」から「保守」までの 18 項目で「データマネジメント」が加わったが、本文は「17 個の内容（A～Q まで）」のままで食い違っている

---

## 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| [Project Management Body of Knowledge（Wikipedia）](https://en.wikipedia.org/wiki/Project_Management_Body_of_Knowledge) | curl（15,782 字） | 第 8 版（2025）が 6 つの原則と 7 つのパフォーマンス領域を持つこと |
| [PMBOK Guide 7th vs 8th Edition（BrainBOK）](https://www.brainbok.com/blog/pmp/pmbok-guide-7th-vs-8th-edition-what-has-changed) | curl（28,839 字）。**二次情報** | 7 つの領域の名前・40 のプロセスと旧プロセスとの対応 |
| [デジタル・ガバメント推進標準ガイドライン 実践ガイドブック（DS-120、デジタル庁、2026-06-12）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) | curl で PDF を取得（460 ページ・24,998,886 バイト）。pypdf で抜き出して読んだのは第 3 編第 4 章 Step.7（PDF の 182〜184 ページ）、第 3 編第 5 章 Step.1・Step.5・Step.6（PDF の 189・202〜203・223 ページ）と、非機能要件の目次（PDF の 187 ページ）。先に 2024-05-31 版で読み、2026 年版で同じ文があることを確かめた | §5 |
| [DS-120 の各種テンプレート（ZIP、2026-07-15 更新）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/9117f22a/20260715_resources_standard_guidelines_guideline_07.zip) | curl（7,963,827 バイト）。中のファイル名と、要件定義書標準テンプレート（docx）の見出しを抜き出して読んだ。中身の本文は読んでいない。使用条件はデジタル庁のサイトの利用規約（公共データ利用規約 PDL1.0。出典を書き、加工したら加工した旨と主体を書く） | §5・[インプリメント設計「ドキュメント生成」](06-docs-generation.md) §3 |
| [非機能要求グレード（IPA）](https://www.ipa.go.jp/archive/digital/iot-en-ci/jyouryuu/hikinou/ent03-b.html) | curl でページと一括ダウンロードの ZIP（10,081,446 バイト）を取得し、ファイル名と使用条件のページを読んだ。活用シート（xls）の中身は開いていない | §1・§5・[インプリメント設計「ドキュメント生成」](06-docs-generation.md) §3 |
| [ユーザが自ら実践！最新事例で学ぶ要件定義の勘どころ 第一部 全体概要（IPA、2020）](https://www.ipa.go.jp/files/000085749.pdf) | curl で PDF を取得（76 枚・39,688 字）。「ユーザのための要件定義ガイド 第 2 版」の解説資料で、ガイドの本体（498 ページ）は読んでいない | §5 |
| PMI の公式ページ（`pmi.org/standards/pmbok`） | curl を拒まれた（エラーのページだけ） | — |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2027-01-01（エージェントチームとハーネスから分けた） |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-11** |
| 元の文書 | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 要件定義チームの構成（PMBOK 第 8 版から引いた構成・メンバー）、出すもの、流れ、業務要件とシステム要件の分け方 |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（元の頁） / [インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) / [インプリメント設計「設計チーム」](13-design-team.md) / [インプリメント設計「ハーネスの部品」](15-harness-parts.md) |
