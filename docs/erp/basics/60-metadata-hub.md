# 60 — メタデータハブ入門（AWS Glue Data Catalog・re:Invent 2026 ANT313 を読む）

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
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">メタデータハブ入門</text>
</svg>

**受ける物・渡す物**: 決まった相手は無い。どの段階でも読む。

<!-- /diagram:o-01 -->

---

**目的**: データカタログを初めて聞く人が、データの意味を 1 か所に集めると何が変わるかをつかむ頁である。

**背景**: AWS re:Invent 2026 のセッション「ANT313: Architect your metadata hub with AWS Glue Data Catalog」のレポートを読み解いた。書いてあることは**記事の記述**で、AWS の公式ドキュメントで確かめたものではない（[確認事項一覧](../verification-items.md) の LB-60-1〜LB-60-10・16）。

**伝えること**:

1. **データの「ありか」「意味」「使い方」を 1 か所に集め、人も AI エージェントも同じ場所から探せるようにする仕組みがメタデータハブである。** AWS では Glue Data Catalog がその役を担う
2. セッションの例では、30 分の分析に 3 日かかった。探していたのは、データのありか・権限をくれる人・データの意味である
3. まず「この数字、どのテーブルから出しましたか？」とよく聞かれる集計を 1 つ選び、**使うテーブル・SQL・除く条件**と、**間違えやすいテーブルの使い道**を書くところから小さく試せる（記事の筆者の結び）

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §1 | カタログを使う 4 つの段 |
| §2 | なぜ「探す」のに 3 日かかるのか。情報が散らばると起きることと、3 つの役割 |
| §3.1〜§3.5 | 全体像（図 B-13）、カタログに入る 4 種類の情報、4 つの段の中身 |
| §3.6・§3.7 | デモ。Claude Code が純売上高に答えるまで（図 B-14）と、登録する側の手順 |
| §4 | GrowthNow ではどこに当たるか（筆者の考え）。定義の原本の置き場所（N7）、スチュワードを誰にするか（N14）、Aurora の取り込みをいつ始めるか（N19）は未決 |
| §5 | 言葉の意味 |

re:Invent と同じ週に出た続報の記事（AWS Context と、Aurora・Athena の新機能）は、[ERP 入門「エージェントのためのデータ基盤」](61-agent-data-platform.md) に分けた。

---

## 1. ひとことで

**つなぐ・足す・探す・渡すの 4 段で、データの意味を人と AI エージェントに届ける。**

| 段 | だれが | 何をするか |
|---|---|---|
| つなぐ（Connect） | 管理者 | データのある場所をつなぐ。AWS のサービスの技術的な情報は**自動で**集まる（§3.2） |
| 足す（Enrich） | 業務に詳しい人 | **説明・用語・フォーム**を足す（§3.3） |
| 探す（Discover） | 利用者 | **業務の言葉で検索**する（§3.4） |
| 渡す（Power Agents） | AI エージェント | **手順書へのリンク**をたどる（§3.5） |

---

## 2. 業務の視点 — なぜ「探す」のに 3 日かかるのか

### 2.1 30 分の分析に 3 日かかった話

セッションの冒頭に出てくる架空の話。分析そのものは 30 分で、残りの時間は、**データを使う前の「確認」**に消えている。

| 日 | 起きたこと | 本当に探していたもの |
|---|---|---|
| 火 | CEO から「木曜までに先四半期の純売上高を地域別に」と頼まれる。`revenue` で検索すると候補が数百件。財務はデータレイクにも、マーケティングは別のクラウドにも表を持っている | **データのありか** |
| 火〜水 | それらしい表にクエリを投げるとアクセス拒否。Slack で 2 時間かけて担当者を探し、水曜に権限をもらう | **権限をくれる人** |
| 木〜金 | 数字を報告。翌日、財務から「その表にはマーケットプレイス経由の注文が入っていない」と指摘される | **データの意味** |

### 2.2 情報が 3 か所に散らばっている

| 知りたいこと | どこにあるか |
|---|---|
| 表の名前・列・パーティション | クエリエンジンのカタログ |
| 指標の定義・分類・持ち主 | ガバナンスのツール、BI のツール |
| 財務報告で使う表と絞る列 | 社内 Wiki、または**担当者の頭の中** |

同じ表を複数のツールに登録していると、定義を変えるたびに全部を直す必要がある。どこかで漏れると、BI とガバナンスのツールで「売上」の意味がずれていく。これを**メタデータドリフト**と呼んでいた。

**人なら迷ったら担当者に聞きに行く。AI エージェントは聞きに行かず、推測で、数秒のうちに誤った数字を返しかねない。** これが、人と AI に同じ情報を見せる必要がある理由だ。

### 2.3 3 つの役割

| 役割 | どんな人か | 何をするか |
|---|---|---|
| **管理者** | 基盤の担当（Administrator） | データのある場所をつなぐ。誰が見られて誰が直せるかを決める。全社で入力してほしい項目をひな形（テンプレート）にする |
| **データスチュワード** | 担当業務に詳しい人（Data steward）。社内で「この表を使っていいですか？」とよく聞かれる人 | 表ごとに説明を書き、業務用語をひも付け、定義が変わったら直す |
| **利用者** | 分析担当**と AI エージェント**（Consumer） | どのデータを使えばよいか、そのデータが何を意味するかを知りたい |

---

## 3. エンジニアの視点 — 4 つのステップ

カタログに入るのはメタデータ（データについての情報）だけで、データを読む権限は元のサービスの側で管理する。

**図 B-13** メタデータハブの全体像

下の図は、カタログを中央に置き、上にデータのある場所、下に使う側を並べた。番号の ①〜④ は §3.2〜§3.5 の 4 つのステップだ。

<!-- diagram:b-13 -->

<svg viewBox="0 -28 1084 614" class="fit" data-name="14" role="img" aria-label="メタデータハブの全体像。管理者がデータのある場所（S3・Redshift・MSK・DynamoDB・SageMaker AI などの AWS のサービスと、Snowflake・Databricks の外部カタログ）をつなぎ、自動検出と定期同期で AWS Glue Data Catalog に情報が集まる。データスチュワードが業務の意味を足し、人の分析担当と AI エージェントが同じカタログから探す。AI エージェント（Claude Code）は見本の SQL を Athena で実行して答える。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aB13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bB13" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1084" height="132" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="462" width="1084" height="90" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="268" y="176" width="814" height="246" rx="4" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M218 66 L300 66" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M218 270 L280 270" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M575.5 120 L575.5 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M774.5 120 L774.5 224" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M346.5 316 L346.5 474" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M973.5 316 L973.5 474" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <rect x="10" y="33" width="208" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(17.0,56.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="128" y="53.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">管理者</text>
  <text x="128" y="70.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">場所をつなぐ</text>
  <text x="128" y="87.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">権限とひな形を決める</text>
  <rect x="300" y="12" width="366" height="108" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="306.0" y="17.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(309.1,20.6) scale(0.395) translate(-0,-0)"><g id="B13i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="B13i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="B13i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon S3</title><rect x="306.0" y="42.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(309.1,45.6) scale(0.24688) translate(-0,-0)"><g id="B13i1Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B13i1Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="B13i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="B13i1Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="B13i1Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>Amazon Redshift</title><rect x="306.0" y="67.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(309.08,70.58) scale(0.2475) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M40.419 28.025c-.7 0-1.271-.569-1.271-1.269a1.271 1.271 0 0 1 2.542 0c0 .7-.571 1.269-1.271 1.269m-3.784 9.063c-.7 0-1.27-.569-1.27-1.268a1.27 1.27 0 0 1 2.54 0 1.27 1.27 0 0 1-1.27 1.268m-9.081-1.511c-.7 0-1.27-.568-1.27-1.268a1.27 1.27 0 0 1 2.54 0c0 .7-.57 1.268-1.27 1.268m-3.783 8.308a1.27 1.27 0 0 1-1.271-1.267 1.271 1.271 0 0 1 2.541 0 1.27 1.27 0 0 1-1.27 1.267m16.648-20.392a3.27 3.27 0 0 0-3.271 3.263c0 1.04.499 1.957 1.259 2.555l-1.301 3.293c-.155-.023-.31-.047-.471-.047a3.27 3.27 0 0 0-3.022 2.026l-2.826-.642a3.26 3.26 0 0 0-6.503.368c0 .79.293 1.504.762 2.07l-1.273 2.974h-.002a3.27 3.27 0 0 0-3.271 3.265 3.27 3.27 0 0 0 6.541 0c0-1.087-.54-2.045-1.36-2.638l1.075-2.516c.257.064.521.109.798.109 1.222 0 2.278-.68 2.839-1.674l3.076.698a3.27 3.27 0 0 0 3.166 2.487 3.27 3.27 0 0 0 3.27-3.264c0-.917-.383-1.744-.996-2.337l1.373-3.476c.046.002.09.014.137.014a3.27 3.27 0 0 0 3.271-3.265 3.27 3.27 0 0 0-3.271-3.263M32 52.004c-8.055 0-13-2.376-13-4.08V19.354c2.768 1.946 7.991 2.972 13 2.972s10.232-1.026 13-2.972v28.568c0 1.705-4.945 4.081-13 4.081m0-40.008c8.055 0 13 2.428 13 4.168s-4.945 4.167-13 4.167-13-2.427-13-4.167 4.945-4.168 13-4.168m15 4.168C47 12.16 39.272 10 32 10c-7.271 0-15 2.16-15 6.164l.002.02H17v31.74C17 51.87 24.729 54 32 54c7.272 0 15-2.13 15-6.077v-31.74h-.002z" fill="#fff"/></g></g>
  <g><title>Amazon DynamoDB</title><rect x="306.0" y="92.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(309.1,95.6) scale(0.24688) translate(-0,-0)"><g id="B13i2Icon-Architecture/48/Arch_Amazon-DynamoDB_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B13i2Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="B13i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M46.5858287,25.2492763 L43.0008475,25.2492763 C42.6728493,25.2492763 42.3658509,25.086523 42.1788519,24.8145936 C41.9918528,24.5416533 41.9488531,24.1939071 42.0648525,23.8835638 L44.5578394,17.162156 L35.6448862,17.162156 L31.5539077,26.2601663 L36.0008843,26.2601663 C36.3218827,26.2601663 36.6238811,26.4158434 36.8128801,26.6806966 C36.9998791,26.943528 37.0518788,27.2821762 36.9488794,27.5904976 L33.2888986,38.6910812 L46.5858287,25.2492763 Z M49.7068123,24.9530855 L31.7079069,43.1491063 C31.5159079,43.3442081 31.2589093,43.4452971 31.0009106,43.4452971 C30.8189116,43.4452971 30.6379125,43.3957635 30.4759134,43.2946744 C30.0809155,43.0480173 29.9049164,42.5597574 30.0529156,42.1149658 L34.6128916,28.2819464 L30.0009159,28.2819464 C29.6609177,28.2819464 29.3449193,28.1070624 29.1599203,27.8189588 C28.9769213,27.5288333 28.9499214,27.1659238 29.0909207,26.8525479 L34.0908944,15.7327574 C34.2528935,15.3718697 34.6078917,15.1403759 35.0008896,15.1403759 L46.0008318,15.1403759 C46.32883,15.1403759 46.6358284,15.3031292 46.8228274,15.5750586 C47.0098265,15.8479989 47.0528262,16.1957451 46.9378268,16.5060883 L44.44384,23.2274962 L48.999816,23.2274962 C49.4038139,23.2274962 49.769812,23.4741534 49.9238111,23.8512154 C50.0788103,24.2292882 49.9928108,24.663971 49.7068123,24.9530855 L49.7068123,24.9530855 Z M41.0008581,44.2196388 C38.2908723,46.1059597 33.3138985,47.1016863 28.5329236,47.1016863 C23.7169489,47.1016863 18.6959753,46.0928181 15.9999895,44.1781923 L16.0009895,47.9943023 C16.0009895,49.6582273 20.7689644,51.9782199 28.5329236,51.9782199 C36.0278842,51.9782199 41.0008581,49.2761108 41.0008581,47.4888572 L41.0008581,44.2196388 Z M43.0648472,40.9504204 C43.0648472,41.1374351 43.0328474,41.3173735 43.0008475,41.4963011 L43.0008475,47.4888572 C43.0008475,51.0795387 36.5108817,54 28.5329236,54 C21.6299599,54 14.6619965,52.1106465 14.0599997,48.4997473 L14.001,48.4997473 L14,43.4452971 L14,30.3037265 L14,16.1512659 L14.001,16.1512659 C14.001,12.1552176 21.4879606,10 28.5329236,10 C32.4739029,10 36.262883,10.6398934 38.9298689,11.755916 L38.163873,13.6240408 C35.7318858,12.6050636 32.2209042,12.0217801 28.5329236,12.0217801 C20.7689644,12.0217801 16.0009895,14.4266875 16.0009895,16.1512659 C16.0009895,17.8758443 20.7689644,20.2807517 28.5329236,20.2807517 C28.7279226,20.2807517 28.9319215,20.2817626 29.1289205,20.2736755 L29.2069201,22.2934338 C28.9819212,22.3025318 28.7579224,22.3025318 28.5329236,22.3025318 C23.7159489,22.3025318 18.6959753,21.2936636 15.9999895,19.3790378 L15.9999895,23.7369848 L16.0009895,23.7369848 L16.0009895,23.7541699 C16.0059895,24.2838763 16.4899869,24.8974866 17.3649823,25.4736939 C19.3469719,26.7615678 22.9149531,27.642053 26.9039322,27.8250241 L26.8129326,29.8447824 C22.6869543,29.6547351 19.0629734,28.7762717 16.7269857,27.4287552 C16.4169873,27.7269678 16.0009895,28.4851353 16.0009895,28.8955567 C16.0009895,30.6201351 20.7689644,33.0250425 28.5329236,33.0250425 C29.2709197,33.0250425 29.9979159,32.9997703 30.6949122,32.9502366 L30.8359115,34.9669623 C30.0919154,35.0205394 29.3169195,35.0468226 28.5329236,35.0468226 C23.7159489,35.0468226 18.6959753,34.0379543 15.9999895,32.1233286 L15.9999895,35.7928594 L16.0009895,35.7928594 C16.0059895,36.339751 16.4899869,36.9533612 17.3649823,37.5295685 C19.6329704,39.0044571 23.9139479,39.9233562 28.5329236,39.9233562 L28.8629219,39.9233562 L28.8629219,41.9451362 L28.5329236,41.9451362 C23.7549487,41.9451362 18.6729754,40.9372789 16.0009895,39.4017369 C15.6789912,39.6999495 16.0009895,40.4126269 16.0009895,40.9504204 C16.0009895,42.6749989 20.7689644,45.0799063 28.5329236,45.0799063 C36.2978828,45.0799063 41.0648577,42.6749989 41.0648577,40.9504204 C41.0648577,40.3408537 40.4658609,39.7757662 39.9728635,39.4118458 C39.5638656,39.658503 39.113868,39.8950512 38.6008707,40.1113817 L37.8328747,38.2442678 C38.3638719,38.0208611 38.8228695,37.7812802 39.1968675,37.5326012 C40.2978617,36.798695 41.0008581,35.7544456 41.0008581,35.3581767 L43.0008475,35.3581767 C43.0008475,36.2983045 42.3798508,37.3051509 41.583855,38.1330699 C42.7758487,39.1732757 43.0648472,40.2114598 43.0648472,40.9504204 L43.0648472,40.9504204 Z M17.1419835,48.3885494 C17.9329793,48.796949 18.8579745,49.1608694 19.893969,49.4691908 L20.457966,47.5292928 C19.5419709,47.2573634 18.7319751,46.9399439 18.0519787,46.5881542 L17.1419835,48.3885494 Z M19.893969,37.3385103 L20.457966,35.3996232 C19.5419709,35.1266829 18.7319751,34.8102743 18.0519787,34.4584846 L17.1419835,36.2578689 C17.9329793,36.6672793 18.8579745,37.0301889 19.893969,37.3385103 L19.893969,37.3385103 Z M17.1419835,24.1281992 L18.0519787,22.3278041 C18.7319751,22.6795938 19.5419709,22.9960024 20.457966,23.2689427 L19.893969,25.2088407 C18.8579745,24.9005192 17.9329793,24.5365988 17.1419835,24.1281992 L17.1419835,24.1281992 Z" id="B13i2Amazon-DynamoDB_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="497" y="36.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">AWS のサービス</text>
  <text x="497" y="53.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Amazon S3・Amazon Redshift</text>
  <text x="497" y="70.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Amazon DynamoDB</text>
  <text x="497" y="87.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Amazon MSK（Kafka のトピック）</text>
  <text x="497" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Amazon SageMaker AI など</text>
  <rect x="694" y="12" width="386" height="108" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS Secrets Manager</title><rect x="700.0" y="55.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(703.1,58.1) scale(0.24688) translate(-0,-0)"><g id="B13i3Icon-Architecture/48/Arch_AWS-Secrets-Manager_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B13i3Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="B13i3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M31.24,34.64 C31.24,35.059 31.581,35.4 32,35.4 C32.419,35.4 32.76,35.059 32.76,34.64 C32.76,34.221 32.419,33.88 32,33.88 C31.581,33.88 31.24,34.221 31.24,34.64 L31.24,34.64 Z M29.24,34.64 C29.24,33.118 30.478,31.88 32,31.88 C33.521,31.88 34.76,33.118 34.76,34.64 C34.76,35.808 34.027,36.804 33,37.205 L33,40 L31,40 L31,37.205 C29.972,36.803 29.24,35.808 29.24,34.64 L29.24,34.64 Z M39,31 L25,31 L25,41 L39,41 L39,39 L37,39 L37,37 L39,37 L39,35 L37,35 L37,33 L39,33 L39,31 Z M27,29 L36.999,29 L37,25 C37,24.135 36.424,23.141 35.457,22.341 C34.443,21.501 33.152,21 32.003,21 L32.001,21 C29.618,21 27.001,23.093 27,25 L27,29 Z M39,25 L38.999,29 L40,29 C40.553,29 41,29.448 41,30 L41,42 C41,42.552 40.553,43 40,43 L24,43 C23.447,43 23,42.552 23,42 L23,30 C23,29.448 23.447,29 24,29 L25,29 L25,25 C25.001,21.971 28.469,19 32.001,19 L32.003,19 C33.628,19 35.351,19.657 36.732,20.801 C38.174,21.994 39.001,23.525 39,25 L39,25 Z M15.489,43.95 L17.11,42.777 C15.029,39.902 13.859,36.538 13.676,33 L16,33 L16,31 L13.678,31 C13.871,27.483 15.04,24.14 17.11,21.281 L15.489,20.108 C13.172,23.311 11.873,27.058 11.678,31 L10,31 L10,33 L11.676,33 C11.861,36.962 13.16,40.731 15.489,43.95 L15.489,43.95 Z M42.747,46.918 C39.88,48.993 36.527,50.162 33,50.35 L33,48 L31,48 L31,50.35 C27.471,50.162 24.118,48.994 21.25,46.918 L20.078,48.538 C23.289,50.862 27.049,52.161 31,52.35 L31,54 L33,54 L33,52.35 C36.951,52.16 40.709,50.862 43.919,48.538 L42.747,46.918 Z M21.25,17.14 C24.118,15.064 27.471,13.895 31,13.707 L31,16 L33,16 L33,13.707 C36.527,13.896 39.88,15.065 42.747,17.14 L43.919,15.52 C40.709,13.196 36.951,11.897 33,11.707 L33,10 L31,10 L31,11.707 C27.048,11.897 23.289,13.196 20.078,15.52 L21.25,17.14 Z M52.319,31 C52.125,27.058 50.826,23.311 48.509,20.108 L46.887,21.281 C48.958,24.14 50.127,27.483 50.319,31 L48,31 L48,33 L50.322,33 C50.138,36.538 48.969,39.902 46.887,42.777 L48.509,43.95 C50.838,40.731 52.136,36.962 52.322,33 L54,33 L54,31 L52.319,31 Z M45.026,20.416 L51.185,14.256 L49.771,12.842 L43.612,19.002 L45.026,20.416 Z M18.971,43.642 L12.811,49.802 L14.225,51.216 L20.386,45.056 L18.971,43.642 Z M23.246,21.833 L11.586,10.173 L10.172,11.587 L21.832,23.247 L23.246,21.833 Z M43.303,41.89 L53.826,52.413 L52.412,53.827 L41.888,43.304 L43.303,41.89 Z" id="B13i3AWS-Secrets-Manager_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="901" y="45" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">外部のカタログ</text>
  <text x="901" y="62" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Snowflake Horizon Catalog</text>
  <text x="901" y="79" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Databricks Unity Catalog</text>
  <text x="901" y="96" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読み取り用の認証情報は AWS Secrets Manager</text>
  <rect x="10" y="230" width="208" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(17.0,260.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="128" y="248.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">データ</text>
  <text x="128" y="266.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">スチュワード</text>
  <text x="128" y="283.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務に詳しい人</text>
  <text x="128" y="300.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">説明・用語を書く</text>
  <rect x="280" y="224" width="193" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="376.5" y="257.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">ビジネスメタデータ</text>
  <text x="376.5" y="274.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">説明・用語集・フォーム</text>
  <text x="376.5" y="291.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">例: 純売上高の定義</text>
  <rect x="479" y="224" width="193" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="575.5" y="257.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">テクニカルメタデータ</text>
  <text x="575.5" y="274.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スキーマ・パーティション数</text>
  <text x="575.5" y="291.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自動で入る（手で書かない）</text>
  <rect x="678" y="224" width="193" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="774.5" y="249" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">リネージ</text>
  <text x="774.5" y="266" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どの列を、どのジョブで</text>
  <text x="774.5" y="283" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">加工したか。OpenLineage で</text>
  <text x="774.5" y="300" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">dbt・Airflow からも取り込む</text>
  <rect x="877" y="224" width="193" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="973.5" y="257.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">参照リンク</text>
  <text x="973.5" y="274.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">手順書の場所を指す</text>
  <text x="973.5" y="291.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL（Golden query）</text>
  <rect x="479" y="334" width="392" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon S3</title><rect x="485.0" y="361.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(488.1,364.1) scale(0.24688) translate(-0,-0)"><g id="B13i4Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B13i4Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="B13i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="B13i4Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="B13i4Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="689" y="359.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">システムテーブル（SQL で点検する）</text>
  <text x="689" y="376.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">S3 Tables の読み取り専用の Iceberg</text>
  <text x="689" y="393.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">例: 持ち主フォームの無い表、PII に書いたジョブ</text>
  <text x="314" y="202" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AWS Glue Data Catalog</text>
  <g><title>AWS Glue</title><rect x="282.0" y="185.0" width="24.0" height="24.0" rx="4.8" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(285.4,188.4) scale(0.27031) translate(-0,-0)"><g id="B13i5Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B13i5Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="B13i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="B13i5AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="10" y="474" width="208" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(17.0,497.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="128" y="494.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">利用者</text>
  <text x="128" y="511.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人も AI エージェントも</text>
  <text x="128" y="528.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">同じカタログから探す</text>
  <rect x="300" y="474" width="366" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(307.0,497.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="497" y="494.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">分析担当（人）</text>
  <text x="497" y="511.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の言葉で探す（net revenue）</text>
  <text x="497" y="528.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認定済みの表と参照リンクの 2 件</text>
  <rect x="694" y="474" width="386" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="700.0" y="483.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(703.1,486.6) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <g><title>Amazon Athena</title><rect x="700.0" y="508.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(703.1,511.6) scale(0.24688) translate(-0,-0)"><g id="B13i6Icon-Architecture/48/Arch_Amazon-Athena_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B13i6Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="B13i6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M30.6919231,23.1561559 C33.6551407,23.1561559 35.5337621,23.7464926 36.1138949,24.1516646 C35.5337621,24.5568366 33.6551407,25.1471732 30.6919231,25.1471732 C27.7287055,25.1471732 25.8500841,24.5568366 25.2699512,24.1516646 C25.8500841,23.7464926 27.7287055,23.1561559 30.6919231,23.1561559 L30.6919231,23.1561559 Z M29.9624691,28.6672918 C29.9624691,28.3208547 30.2479954,28.0401213 30.597084,28.0401213 C30.6999945,28.0401213 30.7928158,28.0699866 30.8785745,28.1117979 L30.3166024,29.2217901 C30.1097724,29.1182572 29.9624691,28.9111914 29.9624691,28.6672918 L29.9624691,28.6672918 Z M34.7689957,35.2237116 C34.4047732,35.496481 33.2364361,36.0977682 31.1963864,36.0977682 C28.7386411,36.0977682 27.0870281,35.617933 26.6279665,35.320276 L25.4505491,26.4174422 C26.924591,26.9261472 28.8849354,27.1381905 30.6919231,27.1381905 C32.4989107,27.1381905 34.4592552,26.9261472 35.9332971,26.4174422 L35.4974407,29.7185489 C34.4199071,29.3143724 33.1304988,28.7608696 31.8844744,28.174515 C31.6816801,27.6648146 31.1832704,27.3024494 30.597084,27.3024494 C29.8343354,27.3024494 29.2148545,27.9146872 29.2148545,28.6672918 C29.2148545,29.4198963 29.8343354,30.0311386 30.597084,30.0311386 C30.7373248,30.0311386 30.871512,30.0042599 30.9986368,29.965435 C32.7864548,30.8205769 34.1757468,31.4029495 35.2260395,31.7643191 L34.7689957,35.2237116 Z M23.1340535,24.2800852 L24.640381,35.6826411 C24.7725504,38.0210909 30.5335216,38.0887855 31.1963864,38.0887855 C34.3472644,38.0887855 36.5790101,36.8702829 36.7364027,35.7284345 L37.1924375,32.2770061 C37.3942229,32.3038848 37.5778475,32.321804 37.7332222,32.321804 C38.5433903,32.321804 38.768381,31.9823355 38.9429253,31.7185257 C39.1174696,31.4547159 39.1689248,31.1321711 39.0882107,30.8086308 C38.9409074,30.2163032 38.2064088,29.499537 37.6242581,29.0107422 L38.2497927,24.2800852 L38.2437391,24.2790897 C38.2467659,24.2362828 38.258873,24.1964625 38.258873,24.1516646 C38.258873,21.9476085 34.1828093,21.1651387 30.6919231,21.1651387 C27.2010369,21.1651387 23.1249732,21.9476085 23.1249732,24.1516646 C23.1249732,24.1964625 23.1370803,24.2362828 23.1401071,24.2790897 L23.1340535,24.2800852 Z M30.4669324,17.0785757 C37.4214639,17.0785757 43.0785156,22.6603926 43.0785156,29.5224337 C43.0785156,36.3834792 37.4214639,41.9662916 30.4669324,41.9662916 C23.5134099,41.9662916 17.8553493,36.3834792 17.8553493,29.5224337 C17.8553493,22.6603926 23.5134099,17.0785757 30.4669324,17.0785757 L30.4669324,17.0785757 Z M12.02678,33.1112423 L12.02678,35.1022596 L16.9765741,35.1022596 C19.1941949,40.2988147 24.4053011,43.9573089 30.4669324,43.9573089 C38.5333011,43.9573089 45.0963689,37.4815252 45.0963689,29.5224337 C45.0963689,21.5623466 38.5333011,15.0875585 30.4669324,15.0875585 C23.9462395,15.0875585 18.4122768,19.3204612 16.5296196,25.1471732 L12.02678,25.1471732 L12.02678,27.1381905 L16.0544152,27.1381905 C15.9444422,27.7892531 15.8758352,28.4522619 15.8576745,29.1292078 L9,29.1292078 L9,31.120225 L15.932335,31.120225 C16.0090135,31.8011529 16.1452186,32.4621707 16.3147183,33.1112423 L12.02678,33.1112423 Z M52.3424802,51.3788258 C51.5222228,52.1881743 50.1006452,52.1941473 49.2813967,51.3857943 L41.9434731,44.14546 C43.0986942,43.2624439 44.1510047,42.2569801 45.068119,41.1370329 L52.3515605,48.3584526 C52.7591669,48.7606381 52.9831486,49.2972172 52.9821431,49.8676437 C52.9811308,50.4390656 52.7541223,50.9746493 52.3424802,51.3788258 L52.3424802,51.3788258 Z M53.7802007,46.9517989 L46.2606703,39.4954392 C48.136265,36.6124462 49.2390218,33.194865 49.2390218,29.5224337 C49.2390218,19.3085151 40.817511,11 30.4669324,11 C23.155241,11 16.4579858,15.2378803 13.4029559,21.7962912 L15.2361757,22.6275409 C17.9622955,16.7729546 23.9411948,12.9910173 30.4669324,12.9910173 C39.7056738,12.9910173 47.2211685,20.4065611 47.2211685,29.5224337 C47.2211685,38.6373107 39.7056738,46.0528546 30.4669324,46.0528546 C24.4143814,46.0528546 18.8128206,42.814465 15.8465763,37.5999907 L14.0870082,38.5745937 C17.4094037,44.4152429 23.6859364,48.0438718 30.4669324,48.0438718 C34.0566935,48.0438718 37.4012853,47.0274575 40.2555389,45.296268 L47.8557833,52.794439 C48.6437551,53.5719313 49.6910209,54 50.804876,54 C51.9237756,54 52.977095,53.5689448 53.7660757,52.788466 C54.559092,52.0119693 54.9979751,50.9756448 55,49.8706302 C55.0020108,48.7676066 54.5681724,47.7302866 53.7802007,46.9517989 L53.7802007,46.9517989 Z" id="B13i6Amazon-Athena_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="901" y="494.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">AI エージェント（Claude Code）</text>
  <text x="901" y="511.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL を Athena で実行して集計し、</text>
  <text x="901" y="528.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">根拠を添えて答える</text>
  <text x="256" y="58" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">① Connect</text>
  <text x="244" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">②</text>
  <text x="244" y="262" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">Enrich</text>
  <text x="583.5" y="158" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">自動検出（数分で反映）</text>
  <text x="782.5" y="158" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">接続して定期同期（デモは毎日）</text>
  <text x="354.5" y="448" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">③ Discover</text>
  <text x="965.5" y="448" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">④ Power Agents</text>
  <text x="542" y="574" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">カタログに入るのはメタデータだけ。データを読む権限は、元のサービス（Amazon MSK・AWS Lake Formation）の側で管理する</text>
</svg>

<!-- /diagram:b-13 -->

### 3.1 カタログに入る 4 種類の情報

注文データを例にした整理。

| 情報 | 注文データでの例 | 誰が入れるか |
|---|---|---|
| **テクニカルメタデータ** | 表のスキーマ、Kafka のトピックのパーティション数 | サービスから**自動で**入る |
| **ビジネスメタデータ** | 純売上高の定義、担当チーム、集計から除く注文 | スチュワード |
| **リネージ** | どの入力列を、どのジョブで加工して、売上の列を作ったか | ジョブやツールから取り込む |
| **参照リンク** | 財務部門が使う集計 SQL を書いた資料の場所 | スチュワード |

### 3.2 Connect — データのある場所をつなぐ

- **自動検出**（Auto-discovery）をアカウント × リージョンごとに有効にすると、対象の AWS サービスからリソースの情報がカタログに届く。登壇者によると、多くのリソースは作成・変更が**数分以内**に反映され、リソースを消すとカタログの情報も消える。**クローラを定期的に動かす必要はない**
- **リソースとアセットは別物だ。** たとえば Amazon MSK のトピック `orders-events` がリソースで、それをカタログ上で説明するレコードがアセットだ。アセットの ID はトピックの ARN で、パーティション数 12・レプリケーション係数 3・保持 7 日といった値は MSK が知っている情報で、人が入力したものではない
- **カタログで見つけられても、データを読めるとは限らない。** イベントを読む権限は MSK 側で管理する
- **外部のカタログも取り込める。** Snowflake と Databricks のカタログを Glue の接続でマウントし、同期の間隔（デモでは 1 日）を決める。接続先の読み取り用の認証情報は Secrets Manager に置き、**同期できる範囲はその認証情報で見える範囲**で決まる。同期するのはメタデータで、データを読むときは AWS Lake Formation が出す一時的な認証情報を使う
- 外部カタログを作ると、アセット用とリネージ用の**システム管理のクローラ**が 2 つ増える。実行履歴は見られるが、利用者が編集・削除することはできない

### 3.3 Enrich — 業務の意味を足す

スチュワードがアセットに意味を足す方法は 3 つある。

| 方法 | 何を登録するか | スライドに出た API |
|---|---|---|
| 説明を付ける | そのアセットの業務上の名前と説明 | `UpdateAsset` |
| **用語集**（Glossary） | 複数のアセットで共有する用語（「個人識別情報（PII）」「アクティブユーザー」など） | `AssociateGlossaryTerms` |
| **メタデータフォーム** | 持ち主・利用上の注意など、アセットごとに値が変わる項目 | `PutFormType`、`PutAttachment` |

フォームは「ひな形を定義する操作」と「個々のアセットに値を入れる操作」に分かれる。項目の型は文字列・数値・日付・真偽値・用語集の用語など。**これらの API をパイプラインから呼べば、データの変更に合わせて説明も更新できる**と紹介されていた。

**間違えて使いそうなデータにも説明を書く。** 注文イベントのトピックには、次のように書いていた。

| 項目 | 書いた内容 |
|---|---|
| 説明 | チェックアウト時に発生する注文イベント。注文ごとに 1 件 |
| 担当チーム | Checkout |
| 対象範囲 | マーケットプレイス経由の注文を除く |
| 売上集計に使う場合 | 認定済みの純売上高テーブルを参照する |

売上を調べている人が先にこのトピックを見つけても、注意書きを読めば別の表を探すべきだと分かる。

### 3.4 Discover — 業務の言葉で探す

- **セマンティック検索**: 物理名を知らなくても、業務の言葉で候補を探せる。`customer orders with net revenue` で検索すると、MSK のトピック・Glue のテーブル・Snowflake のテーブルが同じ結果に並んだ。絞り込んだら `GetAsset` で持ち主・用語・フォームを確かめる
- **リネージ**: EMR や Glue のジョブ、SageMaker AI のモデル、外部カタログの表が 1 つのグラフにつながる。OpenLineage 形式で Spark・dbt・Airflow からも取り込める。たとえば表 `customer_features` に `GetLineageNode` を呼ぶと、上流に書き込んだ EMR のジョブ `build-features`、下流に読み込んだ SageMaker AI のジョブ `train-churn` が返る。列の単位では、**Direct**（金額・返品・値引きのように値が計算に使われる）と **Indirect**（WHERE 句の絞り込みのように、値は出力に入らないが結果に影響する）を分けて見せる。「どの注文を除いたか」は計算式だけ見ても分からないので、Indirect が効く
- **SQL で点検する**: カタログの中身を S3 Tables に出すと、読み取り専用の Iceberg テーブルとして Athena などから引ける。例は 2 つで、「**持ち主のフォームが付いていない表**」（そのままスチュワードの作業リストになる）と、「過去 30 日に PII を含む表へ書き込んだジョブ」だった

### 3.5 Power Agents — 集計の手順を AI に渡す

正しい表が見つかっても、**どのキーで結合し、どの行を除くか**までは分からない。そこで**参照リンク**を使う。手順書（Markdown など）の場所を指すアセットを作り（`PutAsset`）、対象の表に結び付ける（`PutAttachment`）。**カタログが持つのはリンクだけ**で、手順書の本体は Git リポジトリや社内 Wiki に置ける。

### 3.6 デモ — Claude Code が純売上高に答えるまで

**図 B-14** デモ: Claude Code が純売上高に答えるまで

下の図は、担当ごとの横の帯にデモの流れを番号順で並べた。太い枠は、認定で表を選ぶところと、根拠を添えて答えるところだ。

<!-- diagram:b-14 -->

<svg viewBox="0 -28 1084 452" class="fit" data-name="14" role="img" aria-label="デモ: Claude Code が先四半期の純売上高を地域別に答えるまで。質問を受け、カタログの使い方を書いたスキルを読み、AWS CLI で Glue Data Catalog を検索して候補 4 つから財務部門が認定した表を選び、詳細と参照リンクの見本の SQL を読み、Athena で集計して、根拠を添えて答える。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aB14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bB14" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="2" width="1084" height="100" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="2" width="140" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,43.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="102" width="1084" height="92" fill="var(--bg4)" stroke="var(--border)"/><rect x="0" y="102" width="140" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="194" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/><rect x="0" y="194" width="140" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="286" width="1084" height="92" fill="var(--bg4)" stroke="var(--border)"/><rect x="0" y="286" width="140" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M162 52 L176 52" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M200 81 L200 148 L263 148" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M369 148 L446 148 L446 203" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M512 240 L550 240 L550 177" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M603 148 L667 148 L667 211" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M720 240 L784 240 L784 295" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M837 332 L848 332" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M901 295 L901 91" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M1030 53 L1051 53" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <text x="31" y="57" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分析担当</text>
  <g><title>Claude</title><rect x="6.0" y="137.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,140.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="32" y="144.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="32" y="161.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（AI）</text>
  <g><title>AWS Glue</title><rect x="6.0" y="229.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,232.1) scale(0.24688) translate(-0,-0)"><g id="B14i0Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B14i0Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="B14i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="B14i0AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="32" y="236.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Glue</text>
  <text x="32" y="253.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Data Catalog</text>
  <g><title>Amazon S3</title><rect x="6.0" y="308.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,311.6) scale(0.24688) translate(-0,-0)"><g id="B14i1Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B14i1Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="B14i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="B14i1Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="B14i1Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>Amazon Athena</title><rect x="6.0" y="333.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,336.6) scale(0.24688) translate(-0,-0)"><g id="B14i2Icon-Architecture/48/Arch_Amazon-Athena_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B14i2Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="B14i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M30.6919231,23.1561559 C33.6551407,23.1561559 35.5337621,23.7464926 36.1138949,24.1516646 C35.5337621,24.5568366 33.6551407,25.1471732 30.6919231,25.1471732 C27.7287055,25.1471732 25.8500841,24.5568366 25.2699512,24.1516646 C25.8500841,23.7464926 27.7287055,23.1561559 30.6919231,23.1561559 L30.6919231,23.1561559 Z M29.9624691,28.6672918 C29.9624691,28.3208547 30.2479954,28.0401213 30.597084,28.0401213 C30.6999945,28.0401213 30.7928158,28.0699866 30.8785745,28.1117979 L30.3166024,29.2217901 C30.1097724,29.1182572 29.9624691,28.9111914 29.9624691,28.6672918 L29.9624691,28.6672918 Z M34.7689957,35.2237116 C34.4047732,35.496481 33.2364361,36.0977682 31.1963864,36.0977682 C28.7386411,36.0977682 27.0870281,35.617933 26.6279665,35.320276 L25.4505491,26.4174422 C26.924591,26.9261472 28.8849354,27.1381905 30.6919231,27.1381905 C32.4989107,27.1381905 34.4592552,26.9261472 35.9332971,26.4174422 L35.4974407,29.7185489 C34.4199071,29.3143724 33.1304988,28.7608696 31.8844744,28.174515 C31.6816801,27.6648146 31.1832704,27.3024494 30.597084,27.3024494 C29.8343354,27.3024494 29.2148545,27.9146872 29.2148545,28.6672918 C29.2148545,29.4198963 29.8343354,30.0311386 30.597084,30.0311386 C30.7373248,30.0311386 30.871512,30.0042599 30.9986368,29.965435 C32.7864548,30.8205769 34.1757468,31.4029495 35.2260395,31.7643191 L34.7689957,35.2237116 Z M23.1340535,24.2800852 L24.640381,35.6826411 C24.7725504,38.0210909 30.5335216,38.0887855 31.1963864,38.0887855 C34.3472644,38.0887855 36.5790101,36.8702829 36.7364027,35.7284345 L37.1924375,32.2770061 C37.3942229,32.3038848 37.5778475,32.321804 37.7332222,32.321804 C38.5433903,32.321804 38.768381,31.9823355 38.9429253,31.7185257 C39.1174696,31.4547159 39.1689248,31.1321711 39.0882107,30.8086308 C38.9409074,30.2163032 38.2064088,29.499537 37.6242581,29.0107422 L38.2497927,24.2800852 L38.2437391,24.2790897 C38.2467659,24.2362828 38.258873,24.1964625 38.258873,24.1516646 C38.258873,21.9476085 34.1828093,21.1651387 30.6919231,21.1651387 C27.2010369,21.1651387 23.1249732,21.9476085 23.1249732,24.1516646 C23.1249732,24.1964625 23.1370803,24.2362828 23.1401071,24.2790897 L23.1340535,24.2800852 Z M30.4669324,17.0785757 C37.4214639,17.0785757 43.0785156,22.6603926 43.0785156,29.5224337 C43.0785156,36.3834792 37.4214639,41.9662916 30.4669324,41.9662916 C23.5134099,41.9662916 17.8553493,36.3834792 17.8553493,29.5224337 C17.8553493,22.6603926 23.5134099,17.0785757 30.4669324,17.0785757 L30.4669324,17.0785757 Z M12.02678,33.1112423 L12.02678,35.1022596 L16.9765741,35.1022596 C19.1941949,40.2988147 24.4053011,43.9573089 30.4669324,43.9573089 C38.5333011,43.9573089 45.0963689,37.4815252 45.0963689,29.5224337 C45.0963689,21.5623466 38.5333011,15.0875585 30.4669324,15.0875585 C23.9462395,15.0875585 18.4122768,19.3204612 16.5296196,25.1471732 L12.02678,25.1471732 L12.02678,27.1381905 L16.0544152,27.1381905 C15.9444422,27.7892531 15.8758352,28.4522619 15.8576745,29.1292078 L9,29.1292078 L9,31.120225 L15.932335,31.120225 C16.0090135,31.8011529 16.1452186,32.4621707 16.3147183,33.1112423 L12.02678,33.1112423 Z M52.3424802,51.3788258 C51.5222228,52.1881743 50.1006452,52.1941473 49.2813967,51.3857943 L41.9434731,44.14546 C43.0986942,43.2624439 44.1510047,42.2569801 45.068119,41.1370329 L52.3515605,48.3584526 C52.7591669,48.7606381 52.9831486,49.2972172 52.9821431,49.8676437 C52.9811308,50.4390656 52.7541223,50.9746493 52.3424802,51.3788258 L52.3424802,51.3788258 Z M53.7802007,46.9517989 L46.2606703,39.4954392 C48.136265,36.6124462 49.2390218,33.194865 49.2390218,29.5224337 C49.2390218,19.3085151 40.817511,11 30.4669324,11 C23.155241,11 16.4579858,15.2378803 13.4029559,21.7962912 L15.2361757,22.6275409 C17.9622955,16.7729546 23.9411948,12.9910173 30.4669324,12.9910173 C39.7056738,12.9910173 47.2211685,20.4065611 47.2211685,29.5224337 C47.2211685,38.6373107 39.7056738,46.0528546 30.4669324,46.0528546 C24.4143814,46.0528546 18.8128206,42.814465 15.8465763,37.5999907 L14.0870082,38.5745937 C17.4094037,44.4152429 23.6859364,48.0438718 30.4669324,48.0438718 C34.0566935,48.0438718 37.4012853,47.0274575 40.2555389,45.296268 L47.8557833,52.794439 C48.6437551,53.5719313 49.6910209,54 50.804876,54 C51.9237756,54 52.977095,53.5689448 53.7660757,52.788466 C54.559092,52.0119693 54.9979751,50.9756448 55,49.8706302 C55.0020108,48.7676066 54.5681724,47.7302866 53.7802007,46.9517989 L53.7802007,46.9517989 Z" id="B14i2Amazon-Athena_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="32" y="328.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">S3 と</text>
  <text x="32" y="345.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Athena</text>
  <rect x="176" y="23" width="250" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="301" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">CEO からの質問</text>
  <text x="301" y="65" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">「先四半期の純売上高を地域別に」</text>
  <circle cx="182" cy="19" r="9" fill="var(--text)"/>
  <text x="182" y="23.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="263" y="119" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="316" y="135.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">スキルを読む</text>
  <text x="316" y="152.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">カタログの</text>
  <text x="316" y="169.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使い方</text>
  <circle cx="269" cy="115" r="9" fill="var(--text)"/>
  <text x="269" y="119.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="380" y="203" width="132" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="386.0" y="229.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(389.1,232.1) scale(0.395) translate(-0,-0)"><g id="B14i3Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="B14i3Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="B14i3Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="460" y="219" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">候補を探す</text>
  <text x="460" y="236" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS CLI で</text>
  <text x="460" y="253" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SearchAssets</text>
  <text x="460" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">net revenue</text>
  <circle cx="386" cy="199" r="9" fill="var(--text)"/>
  <text x="386" y="203.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="497" y="119" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="550" y="135.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">候補を選ぶ</text>
  <text x="550" y="152.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">4 つのうち</text>
  <text x="550" y="169.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">3 つを見送り</text>
  <rect x="614" y="211" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="667" y="227.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">詳細を見る</text>
  <text x="667" y="244.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GetAsset</text>
  <text x="667" y="261.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認定・持ち主</text>
  <circle cx="620" cy="207" r="9" fill="var(--text)"/>
  <text x="620" y="211.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="731" y="295" width="106" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon S3</title><rect x="737.0" y="321.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(740.1,324.1) scale(0.24688) translate(-0,-0)"><g id="B14i4Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B14i4Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="B14i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="B14i4Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="B14i4Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="798" y="311" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">参照リンク</text>
  <text x="798" y="328" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL</text>
  <text x="798" y="345" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">を読む</text>
  <text x="798" y="362" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（S3）</text>
  <circle cx="737" cy="291" r="9" fill="var(--text)"/>
  <text x="737" y="295.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="848" y="295" width="106" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Athena</title><rect x="854.0" y="321.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(857.1,324.1) scale(0.24688) translate(-0,-0)"><g id="B14i5Icon-Architecture/48/Arch_Amazon-Athena_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B14i5Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="B14i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M30.6919231,23.1561559 C33.6551407,23.1561559 35.5337621,23.7464926 36.1138949,24.1516646 C35.5337621,24.5568366 33.6551407,25.1471732 30.6919231,25.1471732 C27.7287055,25.1471732 25.8500841,24.5568366 25.2699512,24.1516646 C25.8500841,23.7464926 27.7287055,23.1561559 30.6919231,23.1561559 L30.6919231,23.1561559 Z M29.9624691,28.6672918 C29.9624691,28.3208547 30.2479954,28.0401213 30.597084,28.0401213 C30.6999945,28.0401213 30.7928158,28.0699866 30.8785745,28.1117979 L30.3166024,29.2217901 C30.1097724,29.1182572 29.9624691,28.9111914 29.9624691,28.6672918 L29.9624691,28.6672918 Z M34.7689957,35.2237116 C34.4047732,35.496481 33.2364361,36.0977682 31.1963864,36.0977682 C28.7386411,36.0977682 27.0870281,35.617933 26.6279665,35.320276 L25.4505491,26.4174422 C26.924591,26.9261472 28.8849354,27.1381905 30.6919231,27.1381905 C32.4989107,27.1381905 34.4592552,26.9261472 35.9332971,26.4174422 L35.4974407,29.7185489 C34.4199071,29.3143724 33.1304988,28.7608696 31.8844744,28.174515 C31.6816801,27.6648146 31.1832704,27.3024494 30.597084,27.3024494 C29.8343354,27.3024494 29.2148545,27.9146872 29.2148545,28.6672918 C29.2148545,29.4198963 29.8343354,30.0311386 30.597084,30.0311386 C30.7373248,30.0311386 30.871512,30.0042599 30.9986368,29.965435 C32.7864548,30.8205769 34.1757468,31.4029495 35.2260395,31.7643191 L34.7689957,35.2237116 Z M23.1340535,24.2800852 L24.640381,35.6826411 C24.7725504,38.0210909 30.5335216,38.0887855 31.1963864,38.0887855 C34.3472644,38.0887855 36.5790101,36.8702829 36.7364027,35.7284345 L37.1924375,32.2770061 C37.3942229,32.3038848 37.5778475,32.321804 37.7332222,32.321804 C38.5433903,32.321804 38.768381,31.9823355 38.9429253,31.7185257 C39.1174696,31.4547159 39.1689248,31.1321711 39.0882107,30.8086308 C38.9409074,30.2163032 38.2064088,29.499537 37.6242581,29.0107422 L38.2497927,24.2800852 L38.2437391,24.2790897 C38.2467659,24.2362828 38.258873,24.1964625 38.258873,24.1516646 C38.258873,21.9476085 34.1828093,21.1651387 30.6919231,21.1651387 C27.2010369,21.1651387 23.1249732,21.9476085 23.1249732,24.1516646 C23.1249732,24.1964625 23.1370803,24.2362828 23.1401071,24.2790897 L23.1340535,24.2800852 Z M30.4669324,17.0785757 C37.4214639,17.0785757 43.0785156,22.6603926 43.0785156,29.5224337 C43.0785156,36.3834792 37.4214639,41.9662916 30.4669324,41.9662916 C23.5134099,41.9662916 17.8553493,36.3834792 17.8553493,29.5224337 C17.8553493,22.6603926 23.5134099,17.0785757 30.4669324,17.0785757 L30.4669324,17.0785757 Z M12.02678,33.1112423 L12.02678,35.1022596 L16.9765741,35.1022596 C19.1941949,40.2988147 24.4053011,43.9573089 30.4669324,43.9573089 C38.5333011,43.9573089 45.0963689,37.4815252 45.0963689,29.5224337 C45.0963689,21.5623466 38.5333011,15.0875585 30.4669324,15.0875585 C23.9462395,15.0875585 18.4122768,19.3204612 16.5296196,25.1471732 L12.02678,25.1471732 L12.02678,27.1381905 L16.0544152,27.1381905 C15.9444422,27.7892531 15.8758352,28.4522619 15.8576745,29.1292078 L9,29.1292078 L9,31.120225 L15.932335,31.120225 C16.0090135,31.8011529 16.1452186,32.4621707 16.3147183,33.1112423 L12.02678,33.1112423 Z M52.3424802,51.3788258 C51.5222228,52.1881743 50.1006452,52.1941473 49.2813967,51.3857943 L41.9434731,44.14546 C43.0986942,43.2624439 44.1510047,42.2569801 45.068119,41.1370329 L52.3515605,48.3584526 C52.7591669,48.7606381 52.9831486,49.2972172 52.9821431,49.8676437 C52.9811308,50.4390656 52.7541223,50.9746493 52.3424802,51.3788258 L52.3424802,51.3788258 Z M53.7802007,46.9517989 L46.2606703,39.4954392 C48.136265,36.6124462 49.2390218,33.194865 49.2390218,29.5224337 C49.2390218,19.3085151 40.817511,11 30.4669324,11 C23.155241,11 16.4579858,15.2378803 13.4029559,21.7962912 L15.2361757,22.6275409 C17.9622955,16.7729546 23.9411948,12.9910173 30.4669324,12.9910173 C39.7056738,12.9910173 47.2211685,20.4065611 47.2211685,29.5224337 C47.2211685,38.6373107 39.7056738,46.0528546 30.4669324,46.0528546 C24.4143814,46.0528546 18.8128206,42.814465 15.8465763,37.5999907 L14.0870082,38.5745937 C17.4094037,44.4152429 23.6859364,48.0438718 30.4669324,48.0438718 C34.0566935,48.0438718 37.4012853,47.0274575 40.2555389,45.296268 L47.8557833,52.794439 C48.6437551,53.5719313 49.6910209,54 50.804876,54 C51.9237756,54 52.977095,53.5689448 53.7660757,52.788466 C54.559092,52.0119693 54.9979751,50.9756448 55,49.8706302 C55.0020108,48.7676066 54.5681724,47.7302866 53.7802007,46.9517989 L53.7802007,46.9517989 Z" id="B14i5Amazon-Athena_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="915" y="311" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">集計する</text>
  <text x="915" y="328" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Athena で</text>
  <text x="915" y="345" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL</text>
  <text x="915" y="362" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">を実行</text>
  <circle cx="854" cy="291" r="9" fill="var(--text)"/>
  <text x="854" y="295.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="496" y="15" width="534" height="76" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Claude</title><rect x="502.0" y="42.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(505.1,45.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="777" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">根拠を添えた回答（マーケットプレイス経由の注文を除く）</text>
  <text x="777" y="57.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">北米 940 万・欧州 670 万・アジア太平洋 380 万・中南米 190 万ドル</text>
  <text x="777" y="74.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">合計 2,180 万ドル（2026 年第 3 四半期。数字はデモ用）</text>
  <circle cx="502" cy="11" r="9" fill="var(--text)"/>
  <text x="502" y="15.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <circle cx="154" cy="52" r="8" fill="var(--text)"/>
  <circle cx="1060" cy="53" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1060" cy="53" r="5" fill="var(--text)"/>
  <text x="681" y="134" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">採用: prod_txn_fact_v2</text>
  <text x="681" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">財務部門が認定した表</text>
  <text x="681" y="170" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">名前に revenue は無い</text>
  <text x="10" y="406" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="402" r="9.5" fill="var(--text)"/><text x="59" y="406.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">デモの順番</text>
  <circle cx="161.0" cy="402" r="8" fill="var(--text)"/>
  <text x="176" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="239.0" cy="402" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="239.0" cy="402" r="5" fill="var(--text)"/>
  <text x="254" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="308.0" y="394" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="340" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">この図の要（認定で選ぶ・根拠を添える）</text>
  <path d="M586.0 402 L620.0 402" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aB14)"/>
  <text x="626" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">次の手順</text>
</svg>

<!-- /diagram:b-14 -->

検索で出た候補 4 つのうち、Claude Code は 3 つを見送り、財務部門が認定した表を採った（理由は Claude Code が表示した内容）。

| 候補の表 | 理由 | 判断 |
|---|---|---|
| `revenue_final` | 廃止済み。返品などの処理が欠けている | 見送り |
| `mktg_revenue_attribution` | 施策への売上の帰属。財務に使うと二重計上 | 見送り |
| `revenue_do_not_use` | 使われなくなったテスト用の抽出 | 見送り |
| `prod_txn_fact_v2` | 財務部門が認定している | **採用** |

名前で選ぶと `revenue_final` が有力に見える。認定されていたのは、名前に revenue すら入っていない `prod_txn_fact_v2` だった。

- 図の 2 の**スキル**は、Claude Code に作業の手順を教える指示書で、カタログの使い方が書いてある。図の 3 の検索は AWS CLI の `SearchAssets` で、検索語は `net revenue by region` だった
- 図の 5 の**見本の SQL**（Golden query）は、`GetAsset` で取った詳細にひも付いた**参照リンク**の先にある
- 回答には、地域別の数字（デモ用）に加えて、**マーケットプレイス経由の注文を除いたこと・参照した表・認定した部門・持ち主**が並んだ。手元の数字と違ったら、まず集計の条件を比べ、それでも違えば誰に聞けばよいかまで分かる

**スキルと参照リンクの役割は別だ。** スキルが教えるのは「カタログの操作のしかた」、参照リンクが教えるのは「この会社での純売上高の計算のしかた」。集計方法を変えたら直すのは参照リンクの先だ。

### 3.7 デモ — 登録する側の手順

| 手順 | 何をしたか |
|---|---|
| 1 | 自動検出をオンにすると、カタログの一覧に S3・MSK・DynamoDB・SageMaker AI などのサービス名が並ぶ |
| 2 | Snowflake への接続を選び、メタデータとリネージの同期間隔を「毎日」にしてカタログを作る |
| 3 | 財務のスチュワードがフォーム「Finance Certification」を作る。項目ごとに型・必須か・検索の対象にするかを決める |
| 4 | `prod_txn_fact_v2` にフォームを付け、4 つの項目を入れる（中身は表の下） |
| 5 | 用語集「Finance」に Net revenue を登録し（計算式と、自社チャネル = Web・モバイルアプリ・店舗）、表にひも付ける |
| 6 | `revenue` で検索すると 9 件（廃止済みの表も出る）。`net revenue` で検索すると、**認定済みの表と参照リンクの 2 件**になる。検索は関連を 1 段先までたどる（登壇者の説明） |

手順 4 で入れた項目は次のとおりだ。

- Status（状態）: 財務部門が認定済み
- Owner（持ち主）: 担当者の名前
- Metric Definition（指標の定義）: 総額 − 値引き − 返金（自社チャネルのみ）
- Caveats（注意）: マーケットプレイス経由を除く

**表が持つ注文の範囲と、純売上高に含める注文の範囲は違う。** 表の説明には「マーケットプレイスを含む各チャネルの注文」とあり、だから認定済みの表を選んだあとも集計の条件（見本の SQL）が要る。

---

## 4. データドリブンな ERP を作る立場からの論点

**一番効きそうなのは、記事の結びの「小さく試す」だ。** GrowthNow なら、「品目の正式名称はどの表から引くか」のように**いつも聞かれる問い**を 1 つ選び、答え（使う表・SQL・除く条件）と、間違えやすい表の注意書きを書くところから始められる。

GrowthNow のアーキテクチャ文書（Aurora と Glue への反映・[データモデル](../architecture/04-data.md)・エンティティの一覧・[データの置き場所と管理](../architecture/05-data-future.md)・データの意味の管理・AI 駆動開発の将来像）と照らし合わせる。**ここに書く当てはめは筆者の考えで、試していない。** 続報の記事の分（10〜14）は、[ERP 入門「エージェントのためのデータ基盤」](61-agent-data-platform.md) §4 にある。

| # | 記事のポイント | GrowthNow ではどこに当たるか | 論点 |
|---|---|---|---|
| 1 | フォームで項目を揃える（Finance Certification） | [エンティティの一覧](../architecture/14-entity-list.md) §2 の列を、そのままフォームの項目にする案（列と案の中身は表の下） | フォームの項目名と値の一覧を誰が決めるか。スチュワードを誰にするか（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) の N14）と同じ論点 |
| 2 | 参照リンクで手順書を指す。本体は Git に置ける | 定義の原本を GitHub に置く案。Glue へは Actions で同期（[Aurora と Glue への反映](../architecture/16-aurora-glue.md) §3） | 原本を GitHub に置くかは未決（[データの意味の管理](../architecture/13-data-meaning.md) §3.1 の N7）。決まれば記事の形と揃う |
| 3 | 見本の SQL（Golden query） | データモデルの「照会の規則」（基準日を付けて読む等）を、見本の SQL にして参照リンクで渡す | 基準日を強制する方法がまだ無い（データの置き場所と管理 §2.2） |
| 4 | **間違えやすいデータにも注意書き** | データ HUB と各アプリに似た名前の表ができる場合は、**写しの側に「正式な値はデータ HUB」と書く**想定 | どの写しに注意書きを付けるかの一覧が無い |
| 5 | 自動検出（数分で反映、クローラ不要） | Aurora の取り込みは**プレビュー**（東京は対象） | 一般提供を待つか、[Aurora と Glue への反映](../architecture/16-aurora-glue.md) §3 のクローラ案で始めるかは保留（N19）。記事の「数分」は登壇者の説明で、Aurora で同じかは不明 |
| 6 | システムテーブルで「フォームの無い表」を抜く | [Aurora と Glue への反映](../architecture/16-aurora-glue.md) §4 の点検の段（スキーマ変更を反映する順番。図 A-14）と同じ使い方 | 記事の SQL の例で、そのまま始められそう |
| 7 | AI の回答に根拠を添える | [2 つのブループリントの読み方](../architecture/09-blueprint-reading.md)の「読んだ知識の版と未検証事項を残す」と同じ考え | GrowthNow の製品の中の AI にも同じ形を求めるか |
| 8 | 3 つの役割 | 管理者 = アーキテクチャ担当・運用、利用者 = 開発者と Claude Code。スチュワードは**未決**（AI 駆動開発の将来像の N14） | スチュワードが決まらないと Enrich が回らない |
| 9 | カタログはアカウント × リージョン単位 | GrowthNow は 1 つの DB を多数のテナントで共有する。**顧客ごとの用語・指標は製品の中に別に持つ**想定（[データの意味の管理](../architecture/13-data-meaning.md) §5.2） | 記事は「社内の分析」の話で、マルチテナントの製品の話ではない |

表に入りきらない理由は次のとおりだ。

- **フォームの項目（1）**: 列は置き場所・区分・決める人・履歴・範囲だ。案は [データの意味の管理](../architecture/13-data-meaning.md) §2 の図 A-08（データモデルの 1 行がカタログでどう見えるか）
- **注意書き（4）**: 似た名前の表ができるのは、次の 2 つの場合だ。各アプリにマスタのローカルコピーを持たせる場合（データの置き場所と管理 §2.4 の N6、**未決**）。配信方式の段階 2（[システム構成](../architecture/02-system.md) §3）で別の DB に写す場合

---

## 5. 用語（業務用語 ↔ 技術用語）

この頁と、[ERP 入門「エージェントのためのデータ基盤」](61-agent-data-platform.md) で使う言葉を並べる。

| 業務の言い方 | 技術用語 | 意味 |
|---|---|---|
| データの説明書き | メタデータ | データそのものではなく、データについての情報 |
| 表の形 | テクニカルメタデータ | スキーマ・列・パーティション数など。システムが知っている |
| 業務上の意味 | ビジネスメタデータ | 定義・担当・使い方の注意。人が書く |
| どこから来たか | リネージ | どの入力を、どの処理で加工したかのつながり |
| 計算の列 / 絞り込みの列 | Direct / Indirect | 値が出力に入る関係 / 値は入らないが結果に効く関係 |
| 手順書へのリンク | 参照リンク（Reference link） | カタログに置くのはリンクだけ。本体は Git・Wiki・S3 |
| 実物 / カタログ上の記録 | リソース / アセット | MSK のトピックがリソース、それを説明するレコードがアセット |
| 自動で集める | 自動検出（Auto-discovery） | アカウント × リージョンで有効にする。クローラ不要 |
| 他社のカタログを取り込む | 外部カタログ（フェデレーション） | Snowflake・Databricks を接続でマウントし、定期同期 |
| 用語集 | Glossary | 複数のアセットで共有する言葉 |
| 記入フォーム | メタデータフォーム | ひな形（フォームの型）と、アセットごとの値 |
| 言葉で探す | セマンティック検索 | 物理名でなく業務の言葉で探す |
| カタログを SQL で見る | システムテーブル | S3 Tables に出した読み取り専用の Iceberg テーブル |
| その業務に詳しい人 | データスチュワード | 説明を書き、定義の変更を反映する役割 |
| 意味のずれ | メタデータドリフト | ツールごとに説明が更新されず、同じ言葉の意味がずれること |
| 見本の SQL | Golden query | 決まった定義どおりに集計するための SQL |
| AWS の住所 | ARN（Amazon Resource Name） | AWS のリソースを一意に指す名前 |
| SQL で集計するサービス | Amazon Athena | S3 などに置いたデータに、サーバーを用意せず SQL を投げるサービス |
| 分析用の表の形式・置き場所 | Apache Iceberg / S3 Tables | 表としてデータを置くための形式と、それを置く S3 の機能 |
| イベントの通り道・分割 | Kafka のトピック / パーティション | イベントを流す名前つきの通り道と、それを並行して処理するための分割 |
| リネージの共通形式 | OpenLineage | ジョブやツールの間でリネージを受け渡すための共通の形式 |
| AI への手順書 | スキル（Skill） | Claude Code に作業の手順を教える指示書。デモではカタログの使い方を書いた |
| 業務の意味の地図 | コンテキストグラフ（AWS Context） | 用語・ルール・ポリシー・データのつながりをグラフにしたもの。エージェントが問い合わせる |
| 分野の言葉の決まり | オントロジー | 用語とその関係を形式的に定めたもの。AWS Context では専門家が直接足す（プレビュー） |
| 本番の試し用コピー | データベースブランチング | 本番の DB から分けた複製。セキュリティ設定・アクセス制御・マスキングのポリシーを引き継ぐ |
| 業務のデータを入れる DB | Amazon Aurora | AWS のデータベースのサービス。PostgreSQL と MySQL に互換 |
| 集計・大量処理の基盤 | Amazon Redshift / Amazon EMR | 分析用のデータベース / Spark などで大量のデータを処理するサービス |
| DB の中の区画 | データグループ（Aurora） | 1 つのクラスタの中で、暗号鍵・復元・移動を別にできる単位 |
| 1 台で速く集計する DB | DuckDB | 1 台のサーバーを使い切るように作られたオープンソースの分析エンジン |
| 試してよい段階 / 正式に提供 | プレビュー / 一般提供（GA） | プレビューは仕様が変わり得る段階 |

---

## 6. 出典

| 内容 | 出典 | 取得 |
|---|---|---|
| §1〜§3.7 | [【レポート】AWS Glue Data Catalog をメタデータハブとして活用する 〜データの自動検出から AI エージェントの活用まで〜（ANT313）](https://dev.classmethod.jp/articles/reinvent-2026-ant313-aws-glue-data-catalog-metadata-hub/)（クラスメソッド DevelopersIO、2026-12-13） | 2026-12-16 / **curl** / 本文 13,451 字を抽出して全文を読んだ |
| セッションの動画 | [AWS Events の公式動画](https://www.youtube.com/watch?v=7963gOK0xAg) | **見ていない** |
| 記事が挙げた公式ドキュメント | [自動検出](https://docs.aws.amazon.com/glue/latest/dg/catalog-auto-discovery.html) / [業務文脈](https://docs.aws.amazon.com/glue/latest/dg/catalog-business-context.html) / [セマンティック検索](https://docs.aws.amazon.com/glue/latest/dg/catalog-semantic-search.html) / [システムテーブル](https://docs.aws.amazon.com/glue/latest/dg/catalog-system-tables.html) / [参照リンク](https://docs.aws.amazon.com/glue/latest/dg/catalog-reference-links.html) | **今回は取得していない**（リンクの記載のみ） |
| 一般提供の発表 | [自動取り込み・注釈・セマンティック検索](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/) / [Snowflake・Databricks との連携](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/) | **今回は取得していない** |
| 図のアイコン | AWS のアイコンは [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)（2026-07-31 の版。Redshift だけ npm の aws-icons 3.3.0）。Claude のロゴは [Simple Icons](https://simpleicons.org/)（v16.41.0、CC0-1.0）。人は自作 | 2026-12-19（Redshift は取得日の記録が無い） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-16 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | ERP 入門（第 6 部 横断テーマ） |
| 文書 ID | **LB-60** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方）。データカタログを初めて聞く人 |
| 根拠 | クラスメソッド DevelopersIO のセッションレポート（本文 13,451 字）を **curl で取得**。AWS の公式ドキュメントと動画は読んでいない |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [学習ロードマップ](00-curriculum.md) / [ERP 入門「エージェントのためのデータ基盤」](61-agent-data-platform.md)（続報の記事） / [データの意味の管理](../architecture/13-data-meaning.md) / [データの置き場所と管理](../architecture/05-data-future.md) / [Aurora と Glue への反映](../architecture/16-aurora-glue.md) / [データモデル](../architecture/04-data.md) / [エンティティの一覧](../architecture/14-entity-list.md) / [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) |
