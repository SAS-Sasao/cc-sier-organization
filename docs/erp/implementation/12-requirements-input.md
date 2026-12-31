# インプリメント設計 12 要件定義の入力・問合せ・用語集 — 顧客の資料をどう読み、何を聞き返し、言葉の意味を誰が決めるか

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

**目的**: PM と要件定義の担当が、顧客の資料の読ませ方・明確でないことの聞き方・言葉の意味の決め方を確かめる頁である。

**背景**: [インプリメント設計「要件定義チーム」](11-requirements-team.md) の材料は、顧客の RFP・議事録・チャット・チケットである。読ませ方・問合せの形・RFP の扱いは決まったが（D-17〜D-19）、顧客の情報の守り方と用語の検査は案である。汎用版に入れた分は [インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1 にある。

**伝えること**:

1. 入力は MCP か公式の Plugin・Skill で都度読み、原文はリポジトリに置かない（D-17・D-19）。RFP は伏せず、議事録・チャット・チケットは伏せて AI に渡す（伏せ方は未決。N50）
2. 明確でない要件は推測で埋めず、問合せ一覧にして PM が顧客に送る。既定は Excel である（D-18）
3. 用語の意味は人が用語集で決め、AI は確定した用語だけで書く

## 全体の見取り図

| 見る所 | 受け取るもの | 作るもの | 人がすること |
|---|---|---|---|
| §1 入力の取り込み | 顧客の RFP・議事録・チャット・チケット | RFP 項目一覧（`RFP-NNN`）・入力の整理表・要望一覧（`RQ`） | 読む範囲を案件の設定に書く。RFP の項目の数をページごとに見る |
| §2 問合せ一覧 | 明確でない要件・設計できない粒度の記載 | 問合せ一覧（`INQ-NNN`） | PM が確かめて顧客に送る |
| §3 用語集 | 顧客の言葉 | 用語集（`TM-NNN`） | PM と業務の担当が用語を確定する |

3 つはつながっている。取り込みで見つけた、顧客に聞くことは問合せの候補に、用語集に無い言葉は用語の候補になる。問合せの回答は §1 と同じ道で取り込み、要件に反映する。

**決まっていないこと**

| 未決 | 番号 | 効く所 |
|---|---|---|
| 契約の確認と、議事録の運用の形 | D-17 の残り | §1 |
| 伏せる範囲と人の書き方。RFP で取る AI 利用の合意が会議・チャットにも及ぶか | N50 | §1 |
| 回答期限の既定 | D-18 の残り | §2 |
| 用語集を共通の知識へ戻すか・検査で止めるか警告か・顧客にも承認してもらうか | N51 | §3 |

---

## 1. 入力の取り込み — RFP・議事録・チャット・チケット

**顧客の RFP・チャット・議事録・チケットは、人が貼り付けるのではなく MCP か公式の Plugin・Skill で読み、整理するところまで要件定義チームが受け持つ**（`req-elicitor` と Skill `req-extract`）。API での定期の取り込みは置かず（D-19）、MCP か公式の Plugin・Skill で読めないものが出たら、そのときに考える。

| 入力 | 取り方の候補 | 2026-12-19 に公式で確かめたこと |
|---|---|---|
| RFP・資料（SharePoint・OneDrive にある PDF・Word・PowerPoint・Excel） | claude.ai の Microsoft 365 のコネクタ（Anthropic が提供） | Word・Excel・PowerPoint（古い `.doc`・`.xls`・`.ppt` を含む）と PDF を読める。OneNote は読めない（Claude の公式ドキュメント） |
| RFP（メールの添付などで手元にあるファイル） | Claude Code の Read（PDF）と、Anthropic の公式の Plugin `document-skills`（docx・pdf・pptx・xlsx の Skill） | Read は、PDF が 10 ページを超えると 1 回 20 ページまでに分けて読む（ページを画像にする poppler が要る）。`document-skills` は Anthropic の skills のリポジトリから入れる（README） |
| 議事録・チャット（Microsoft 365・Teams） | claude.ai の Microsoft 365 のコネクタ。代わりに Microsoft の Work IQ MCP | コネクタは Teams のチャット・チャンネルと**会議の文字起こし**を読める。Work IQ MCP は 2026-06-16 に一般提供で、使った分の課金（Microsoft のブログ） |
| チャット（Slack） | Slack MCP Server | Slack の公式。メッセージの検索・取得ができ、送信の道具も持つ。MCP のクライアントはワークスペースの管理者が承認する |
| チケット（Backlog） | Backlog MCP Server（ヌーラボ） | Backlog の API を使う MCP サーバー。API キーで動く。課題の作成・更新・削除の道具も持つ（README） |
| チケット（Jira・Confluence） | Atlassian MCP Server | Atlassian の公式。v2 が出ており、2027-03-01 に v1 の利用は v2 の道具に切り替わる |
| チケット（GitHub Issues） | GitHub の MCP か `gh` | — |

- **コネクタの条件**: 仕事用のアカウントでは、組織の管理者が接続を用意し、Microsoft Entra の全体管理者が承認する。書き込み（ファイルの作成・削除、メールの送信）は管理者が許したときだけできる。文字起こしは Microsoft が既定でアプリに読ませないため、Teams の管理者の設定が要る（Claude の公式ドキュメント）
- **コネクタは手元の要件定義のセッション専用になる**: Claude Code に claude.ai のアカウントでログインしていれば自動で使えるが、**API キーや長期のトークンでのログインでは読み込まれず**（Claude Code の公式ドキュメント）、Actions の中では使えない
- MCP の設定は、チームメイトも案件のリポジトリの物を読む（公式ドキュメント）
- Word・PowerPoint・Excel を Markdown に変える道具には、Microsoft の MarkItDown もある（README）

**読み方と置き場所**（D-17・D-19）:

- 要る期間・チャンネル・チケット・RFP を都度読む。リポジトリに原文を置かず、要望一覧・RFP 項目一覧には出典（システム・ID・URL・ページ・取得日時）だけを残す。RFP の原本は案件の SharePoint などに置く
- RFP は、出す時点で AI を使うことの合意を顧客と取るため伏せない。そのため、手元のファイルを読む経路が hooks H13（MCP の道具だけが対象）を通らなくても構わない

**取ってくるときの守り（案。確認事項一覧の AI-08-27・AI-08-28）**

| 守り | 中身 |
|---|---|
| 読むだけ | 投稿・課題の作成・更新・削除・メールの送信・ファイルの変更の道具は、案件のリポジトリの `settings.json` の deny で止める。トークンも読み取りの権限に絞る。claude.ai のコネクタは、組織の設定で道具ごとに止められる（`blocked` にすると Claude Code は道具を見せない。公式ドキュメント） |
| 伏せ字 | 議事録・チャット・チケットの MCP の道具の出力を hooks H13 が受け、顧客名・個人の名前・メールアドレス・電話番号を置き換えてから AI に渡す（下） |
| 読む範囲 | 読むチャンネル・プロジェクト・期間を案件の設定に書き、それ以外は読まない |
| 認証情報 | `.mcp.json` には書かず、環境変数で渡す（`.mcp.json` は環境変数の展開に対応する。公式ドキュメント） |
| 記録 | どの道具で何を何件読んだかを実行の記録に残す（hooks H11） |

伏せ字の決まり（案）:

- hooks H13（`PostToolUse`）が、置き換えた出力を `updatedToolOutput` で返す（公式ドキュメント）。値は道具の出力の形に合わせる（合わないと元の出力が渡ることがある）
- **個人の名前は、案件の中で同じ人を同じ記号（例: `P-07`）に置き換え、記号と実名の対応表は AI が読めない場所に置く案**。要望を出した人・決めた人を記号で追えるようにするためである。役割で書く案もあり、どちらにするかと伏せる範囲は未決である（N50）
- **置き換わるのは Claude が見る出力だけで、OpenTelemetry のスパンなどの計測は置き換える前の元の出力を記録する**（公式ドキュメント）。計測と実行の記録（H11）に元の顧客情報が残らないかを確かめる

**RFP は 1 項目ずつに分ける。** `req-elicitor` が、要求・制約・前提・提出物・評価の基準を 1 項目ずつ `RFP-NNN` にし、出典（ファイル・ページ・スライド・シート とセル）を付ける。

- 表・結合したセル・画像の中の文字は読み落としやすいので、項目の数をページごとに人が見る（確認事項一覧の AI-08-33）
- **RFP の全項目が、要望・対象外（理由つき）・問合せのどれかに入っていることをプログラムで確かめる**（`spec-check`。[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §4）

**発言・チケットは、`req-elicitor` が次の順で整理し、入力の整理表と要望一覧にする。**

1. 同じ話をまとめる（チャットと議事録とチケットで重なるもの）
2. 種類に分ける: 要望・課題・決定・質問・前提
3. 出典（システム・ID・URL・取得日時）を付ける
4. 言い方の割れと、決まっていないことを分ける。決まっていないことは `scope-analyst` のプレースホルダへ、顧客に聞くことは問合せの候補としてリードへ回す（§2）
5. 決定は決定の記録へ回す（誰がいつ決めたかを出典から引く。人は記号か役割で書く）

---

## 2. 問合せ一覧 — 明確でない要件・設計できない粒度を顧客に聞く

**要件が明確でないものと、設計できない粒度の記載は、推測で埋めずに問合せ一覧にして顧客に聞く。** 候補はプログラムと AI が出し、問いの形に直すのはリード、送るのは PM である。

| 項目 | 中身 |
|---|---|
| ID | `INQ-NNN` |
| 出典 | どこから出た問いか（`RFP-NNN`・`RQ`・`FN`・`NF`、設計チームからなら設計書の ID） |
| 種類 | 不明確（言葉の意味が割れる）・粒度の不足（設計に要る項目が無い）・矛盾（RFP の中、RFP と議事録）・抜け（RFP に無いが要る） |
| 問い | 顧客が「はい・いいえ」か選択肢で答えられる形にし、こちらの推す案を添える |
| 止まるもの | 答えが無いと止まる要件の ID と段（要件 / 設計 / 見積もり） |
| 回答期限 | 止まるものの予定から逆算する。既定は決めていない |
| 状態 | 下書き → 送付済み → 回答済み → 反映済み。答えが来ないまま進めるときは「仮置き」（PM が前提として書き、リスク `RK` を立てる） |
| 回答と反映先 | 回答の出典（回答の Excel・議事録・メール）と、反映した要件の ID |

**やり取りの形（D-18）**: 既定は Excel で、顧客の指定があればその形式で対応する。やり取りは AI からも見られるようにする。置き場所の具体（GitHub で管理する / SharePoint を OneDrive で同期する など）は案件ごとに決める。

**候補の見つけ方（案）**: 機械で見つけられるものはプログラムで拾い、意味の判断だけを AI に任せる。

| 見つけ方 | 誰が | 中身（案） |
|---|---|---|
| 設計に要る項目の欠け | プログラム（`spec-check` の要件の検査） | 要件の種類ごとに設計に要る項目を決め、空なら候補にする。機能: 入力・出力・業務ルール・件数と頻度・権限・例外。帳票: 項目・出す契機・様式。外部 IF: 相手・方式・頻度・項目。非機能: 目標値と測り方 |
| 曖昧な言葉 | プログラム | 「適切に」「柔軟に」「迅速に」「など」「等」「必要に応じて」「随時」「容易に」のような言葉の辞書で拾う。辞書は案件ごとに育てる。拾うのは候補までで、問いにするかは AI と人が決める |
| 意味の割れ・矛盾・抜け | 各メンバーと `req-reviewer`（設計できる粒度の観点） | RFP と議事録の食い違い、RFP に無いが業務上要るものを候補にする |
| 設計できない | 設計チーム | 設計チームは顧客に直接聞かない。設計のリード（設計の担当）が候補を要件定義のリードに回し、回答を反映した要件の版（`req/vN+1`）を読む |

**回し方**

1. メンバー・設計チームが候補を出し、リードが重なりをまとめて問いの形に直す
2. PM が確かめて顧客に送る。人が読む形は、問合せ一覧の YAML から Excel を生成する（送るのは人。コネクタのメールの送信は止めておく）
3. 回答を取り込む。顧客が Excel に書いて返したものは RFP と同じく読み、会議で答えたものは議事録から取る（§1）
4. `req-elicitor` が回答を要件に反映し、状態を反映済みにする。決まったことは決定の記録にも残す
5. 要件のタグを打つ前に、「止まるもの」の段が「要件」の問合せが未回答で残っていないことを確かめる。段が「設計」「見積もり」の問合せは、残っていても止めない（D-24）
   - **タグは人が手で打たず、PM が起動する workflow（`req-release`）が `spec-check` の要件の検査を通したときだけ打つ。** 段が「要件」の問合せに未回答が残っていれば打たない（仮置きにした分を除く）
   - 人の手の push でタグを作れないよう、タグのルールセットで workflow の GitHub App だけを例外にする（GitHub のルールセットはタグにも効き、例外に GitHub App を指定できる。公式ドキュメント）

---

## 3. 用語集（ユビキタス言語） — 言葉の意味は人が決め、AI はそれに従う

**用語の意味は人（PM と業務の担当）が取りまとめて決め、AI は決まった用語だけで要件・Gherkin・設計の YAML を書く。** AI は、顧客の言い方と用語のずれを見つけて候補に上げるところまでを受け持ち、意味を決めない。

| 誰が | やること |
|---|---|
| 人（PM と業務の担当） | 用語を確定する。定義・文脈・使わない言い方を決める。**`glossary.yaml` を変える PR は PM か業務の担当の承認を必須にする**（CODEOWNERS。[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §4）。CODEOWNERS はファイル単位なので、候補を足すだけの PR にも承認が要る |
| `req-elicitor` | RFP・議事録を読むとき、顧客の言葉を用語に当てる。用語集に無い言葉・顧客の言い方が割れる言葉は、出典を付けて**候補**として足す。意味が分からないものは問合せ一覧へ（種類「不明確」。§2） |
| 要件定義・設計の各メンバー | 確定した用語だけで書く（Gherkin の決まりは [インプリメント設計「BDD のループ」](09-bdd-loop.md) §3.2 の 4）。新しい言葉が要るときは自分で定義せず、候補として要件定義のリードに回す |
| `req-reviewer` | 観点「顧客の言葉との対応」で、言い換えによって意味が変わっていないかを用語集に当てて見る |
| プログラム（`spec-check` の用語の検査） | 使わない言い方・顧客の言い方と、エンティティ名とのずれを指摘する。候補のままの用語を使った要件が残れば、要件のタグ（`req/vN`）を打たない（下） |
| 実装チーム | アプリのリポジトリの CLAUDE.md から用語集へのリンクをたどり（[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §2）、テーブル・クラスの名前を「対応するもの」に合わせる |

**用語集の項目（案）**

| 項目 | 中身 |
|---|---|
| ID | `TM-NNN` |
| 用語 | 要件・Gherkin・設計で使う言い方（1 つに決める） |
| 定義 | 何を指し、何を指さないか。数えられるもの（いつ発生し、いつ終わるか）まで書く |
| 文脈 | どの業務（`BP-NN`）での意味か。同じ言葉が業務によって意味を変えるなら、文脈ごとに別の行にする |
| 顧客の言い方 | 顧客が使う別の言い方。見つけたら用語に寄せる |
| 使わない言い方 | 紛らわしいので仕様書に書かない言い方 |
| 対応するもの | エンティティ・項目・状態の名前（設計の YAML の `entities/`、共通の知識の K3） |
| 例 | 当てはまる例と、当てはまらない例 |
| 出典 | 決めた根拠（`RFP-NNN`・議事録・`INQ-NNN` の回答） |
| 状態 | 候補 → 確定（確定にするのは人） |

**置き場所（案）**: アプリのリポジトリの `docs/01-requirements/glossary.yaml` を原本にし、人が読む形（HTML・Excel）は生成する（インプリメント設計「案件のリポジトリと AWS」 §2）。成果物一覧の B-6「用語集（ユビキタス言語）」にあたる。初めは共通の知識の K1（業務用語）から引き、案件で決めた用語は案件のリポジトリに置く。

**用語の検査**（案。確認事項一覧の AI-08-37）:

- 要件・Gherkin・設計の YAML に「使わない言い方」「顧客の言い方」が出たら指摘する
- 用語の「対応するもの」と、設計の YAML のエンティティ名がずれたら指摘する
- 検査するのは要件・Gherkin・設計の YAML の本文の項目である。顧客の言葉をそのまま写す RFP 項目一覧の本文・要望の原文・問合せの問いと回答は対象外にする
- 対象は案件の用語集である。製品の共通の知識 K1 に対する検査は、[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) §5 の V7（表・列の名前が業務用語集にあるか）が受け持つ

**未決（N51）**: 案件で決めた用語を共通の K1 へ戻すか、用語の検査で止めるか警告にとどめるか、顧客にも承認してもらうか。

**言葉の由来**: ユビキタス言語は、Eric Evans がドメイン駆動設計で使った言葉で、開発者と利用者のあいだで共通の厳密な言葉を作ることを指す。ソフトウェアのモデルに基づかせ、理解が深まるにつれて育てる。業務の専門家は伝わりにくい言葉に異を唱え、開発者は設計を誤らせる曖昧さや食い違いに目を光らせる（Fowler が引く Evans の言葉。[Martin Fowler「Ubiquitous Language」](https://martinfowler.com/bliki/UbiquitousLanguage.html)。Evans の原著は読んでいない。確認事項一覧の AI-08-36）。本書では、この「曖昧さを見つける」側を AI とプログラムに受け持たせる。

---

## 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| Claude Code 公式ドキュメント（agent-teams・sub-agents・hooks・skills・memory・headless・github-actions） | curl で Markdown を取得（2026-12-18） | §1・[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §3・[インプリメント設計「ハーネスの部品」](15-harness-parts.md) |
| [Ubiquitous Language（Martin Fowler の bliki、2006-10-31）](https://martinfowler.com/bliki/UbiquitousLanguage.html) | curl（1,705 字）。Evans の原著は読んでいない | §3 |
| [Backlog MCP Server（ヌーラボ、GitHub の README）](https://github.com/nulab/backlog-mcp-server) | curl（31,065 字。ナビゲーションを含む） | §1 |
| [Atlassian MCP server（Atlassian Support）](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/) | curl（6,950 字） | §1 |
| [Slack MCP Server（Slack の開発者向けドキュメント）](https://docs.slack.dev/ai/slack-mcp-server/) | curl（14,828 字） | §1 |
| [Microsoft 365 connector（Claude の公式ドキュメント）](https://claude.com/docs/connectors/microsoft/365) | curl（15,724 字） | §1・[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §7 |
| [Connect Claude Code to tools via MCP（Claude Code の公式ドキュメント）](https://code.claude.com/docs/en/mcp) | curl（197,878 字。claude.ai のコネクタの節と組織の道具の設定の節を読んだ） | §1 |
| [Tools reference（Claude Code の公式ドキュメント）](https://code.claude.com/docs/en/tools-reference) | curl（91,655 字。Read の PDF の節を読んだ） | §1 |
| [anthropics/skills（GitHub の README）](https://github.com/anthropics/skills) | curl（5,547 字） | §1・[インプリメント設計「ドキュメント生成」](06-docs-generation.md) §3 |
| [microsoft/markitdown（GitHub の README）](https://github.com/microsoft/markitdown) | curl（21,555 字） | §1 |
| [Work IQ MCP overview（Microsoft Learn）](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/work-iq/mcp/overview)・[Work IQ のブログ（2026-06-02）](https://devblogs.microsoft.com/microsoft365dev/work-iq-production-ready-intelligence-for-every-agent/) | curl（4,623 字・15,573 字） | §1 |
| [About rulesets（GitHub Docs）](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) | curl（10,377 字） | §2（ルールセットはタグにも効き、例外に GitHub App を指定できる） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2027-01-01（エージェントチームとハーネスから分けた） |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-12** |
| 元の文書 | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | — |
| 対象 | 要件定義の入力（RFP・議事録・チャット・チケット）の取り込み、問合せ一覧、用語集（ユビキタス言語） |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（元の頁） / [インプリメント設計「要件定義チーム」](11-requirements-team.md) / [インプリメント設計「ハーネスの部品」](15-harness-parts.md) / [インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) / [インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) |
