# インプリメント設計 06 ドキュメント生成 — 原本を 1 つに保ち、HTML と Word・Excel・PowerPoint をどう作るか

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
  <rect x="518" y="304" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="323" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">ドキュメント生成</text>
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

**受ける物**: [システムインプリメント設計](../system-implementation-design.md)。**この文書で受け持つ成果物**: 「E-4 ドキュメント運用ルール」。

<!-- /diagram:o-01 -->

---

**目的**: 文書を作る担当が、原本から HTML と Word・Excel・PowerPoint を作る流れと、人が読む形の図の粒度・様式を決めるための頁である（素案）。

**背景**: 顧客や社内に渡す形ごとに原本を持つと、どれが正しいか分からなくなる。そこで原本は 1 つにし、人が読む形はそこから作る。

**伝えること**:

1. 直すのは原本だけで、Office 側は直接編集しない。原本は Markdown で、AI 駆動開発の案件の要件定義書・設計書は YAML を原本にする案である
2. 本リポジトリで書き出せるのは HTML と Excel で、Word と PowerPoint の書き出しは無い（2026-12-07 実測）。汎用版での書き出しは [インプリメント設計「ハーネスの知見集」](10-harness-lessons.md) にある
3. 様式は、顧客の指定があればそれを使い、無ければ仮に公的な様式（デジタル庁・IPA）を使う案である。社内の標準の様式を作るかは未決である（N53）

## 全体の見取り図

**図 E-05** ドキュメントの変換

原本の Markdown から HTML・Word・PowerPoint への書き出しを、左から右へ読む。破線はまだ無い書き出しを示す。Excel は別の仕組みで作るため、図に無い（§2）。

<!-- diagram:e-05 -->

<svg viewBox="0 -28 1084 372" class="fit" data-name="14" role="img" aria-label="ドキュメントの変換。原本の Markdown から、HTML は仕組みがあり、Word と PowerPoint の書き出しはまだ無い（Q-10 / Q-11）。社内フォーマットを再現できるかは未検証（Q-12）。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aE05" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bE05" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M340 113 L480 113 L480 37 L620 37" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aE05)"/>
  <path d="M340 133 L620 133" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aE05)"/>
  <path d="M340 153 L480 153 L480 229 L620 229" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aE05)"/>
  <rect x="40" y="97" width="300" height="72" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="190" y="120.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Markdown</text>
  <text x="190" y="137.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本。Git で差分管理</text>
  <text x="190" y="154.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ここだけを編集する</text>
  <rect x="620" y="3" width="424" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="626.0" y="26.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(629.1,29.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="846" y="24.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">HTML</text>
  <text x="846" y="41.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む用・GitHub Pages</text>
  <text x="846" y="58.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕組みあり</text>
  <rect x="620" y="99" width="424" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="832" y="120.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">Word</text>
  <text x="832" y="137.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要件定義書・設計書</text>
  <text x="832" y="154.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">無し（未実装）</text>
  <rect x="969.2" y="87" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1004.6" y="100.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-10</text>
  <rect x="620" y="195" width="424" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="832" y="216.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">PowerPoint</text>
  <text x="832" y="233.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企画・投資判断資料</text>
  <text x="832" y="250.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">無し（未実装）</text>
  <rect x="969.2" y="183" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1004.6" y="196.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-11</text>
  <text x="190" y="194" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">Office 側は直接編集しない</text>
  <text x="190" y="211" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（原本が 2 つに割れる）</text>
  <text x="40" y="290" text-anchor="start" font-size="12" font-weight="700" fill="var(--warn)">社内フォーマットを、Markdown からの変換で再現できるかは未検証（Q-12）</text>
  <text x="10" y="330" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="318" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">原本</text>
  <rect x="124.0" y="318" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="156" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">まだ無い書き出し先</text>
  <rect x="282.0" y="317" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="300.0" y="330.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="324" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決。番号は台帳の番号</text>
  <path d="M474.0 326 L508.0 326" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aE05)"/>
  <text x="514" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">仕組みがある</text>
  <path d="M604.0 326 L638.0 326" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aE05)"/>
  <text x="644" y="330" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">まだ無い</text>
</svg>

<!-- /diagram:e-05 -->

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| L-16 | ドキュメント生成 | 🔶 **Excel のみ** | `/company-sheet`（xlsx）。**Word / PowerPoint 無し**、実績も xlsx 1 本 |

---

## 2. 形式ごとの現状と方式

**本リポジトリに足りないのは、Word と PowerPoint の書き出しである（2026-12-07 実測）。**

| 形式 | 現状 | 必要なもの |
|---|---|---|
| HTML | ✅ 仕組みあり | — |
| Excel | ✅ `/company-sheet` | — |
| **Word** | ❌ **無し** | 要件定義書・設計書の書き出し |
| **PowerPoint** | ❌ **無し** | 企画・投資判断資料 |

### 2.1 方式の案

**原本を 1 つに保つことが要点である。** Office 側を直接編集すると原本が割れる（図 E-05）。

社内フォーマットが決まっている場合、Markdown からの変換では再現できない可能性がある。その場合は「中身は MD、体裁はテンプレート」の分離が要る。**未検証である。**

### 2.2 決めること

| # | 論点 |
|---|---|
| 1 | 社内フォーマット（表紙・改訂履歴・承認欄）の有無。仮の様式（デジタル庁・IPA）と Skill `doc-render` の案は §3（N53） |
| 2 | 変換で再現できるか。できないなら、どこまでを変換に任せるか |
| 3 | 承認後の版をどこに置くか（SharePoint か Git か） |
| 4 | 図をどう埋め込むか |
| 5 | YAML を原本にする案の文書（AI 駆動開発の案件の要件定義書・設計書。[設計チーム](13-design-team.md) §3）から、HTML と M365（Word・Excel・PowerPoint）への変換をどう作るか。様式への流し込みは §3 |

---

## 3. 人が読む形の表現 — 図の粒度と様式

**HTML はこの ERP PJ の文書の図と同じ粒度で描き、Word・Excel・PowerPoint は決まった様式に流し込む案である。** AI 駆動開発の案件では、原本はどちらも YAML である（[設計チーム](13-design-team.md) §3）。

### 3.1 HTML の図の粒度

本 PJ の図の実測に合わせる。実測は、`docs/erp` の MD の 69 枚（同じ図は 1 回と数えた）の SVG を、2026-12-19 に数えたものである。

| 見るところ | 本 PJ の図の実測 | 決まり（案） |
|---|---|---|
| 大きさ | 幅の中央値 1,180（最小 668・最大 1,960） | 横幅 1,180 前後で描き、画面に合わせて縮める |
| 箱の数 | 長方形の数の中央値 19（9 割が 49 以下） | 1 枚で 1 つの問いに答える（図の棚卸しの 5W2H のどれか）。描き込みすぎたら図を分ける |
| 文字 | 大きさは 10.5 がいちばん多く、次が 10・9.5（おおむね 9〜12）。1 行の字数の中央値 9 | 箱の中は短い語句で書き、説明は本文と図の説明文（`aria-label`）に回す |
| 題・凡例 | 上端に言い切りの題、下端に凡例と「案」「未確認」の注記 | 同じ |
| 色 | テーマ（明るい・暗い）に追従する変数の色。強調だけ固定色 | 同じ |
| 作り方 | 生成のスクリプト（`tools/visual/gen-erp-diagrams.py` の箱・メンバー・矢印・関門の部品）か、配置が込み入るものは draw.io を原本にして SVG に変換する。文字で図を描かない | 同じ部品を汎用版のリポジトリに移し、案件のリポジトリの生成で使う（移し方は N53） |

生成した HTML は、本 PJ と同じくブラウザで撮って崩れ（図の潰れ・はみ出し・文字の重なり）を見る（本リポジトリの `capture-visual.sh` と同じ形）。

### 3.2 Word・Excel・PowerPoint の様式

**使う順は、顧客の指定 → 社内の標準 → 仮の公的な様式である。** 顧客の指定を先にするのは、問合せ一覧の D-18 と同じ考えである。社内の標準はまだ無いので、指定が無ければ次の表の仮の様式を使う。

| 文書 | 形式 | 仮の様式 | 出典と使用条件 |
|---|---|---|---|
| 要件定義書（業務要件・機能要件・非機能要件） | Word | デジタル庁「要件定義書標準テンプレート」 | [DS-120 の各種テンプレート](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/9117f22a/20260715_resources_standard_guidelines_guideline_07.zip)。公共データ利用規約（PDL1.0）: 出典を書き、加工したら加工した旨と主体を書く |
| 非機能要件の詳細 | Excel | IPA「非機能要求グレード 2018」の活用シート | [IPA](https://www.ipa.go.jp/archive/digital/iot-en-ci/jyouryuu/hikinou/ent03-b.html)。Excel 形式は改変・再配布を許す。使用条件を添え、著作権表示を書く |
| WBS・スケジュール | Excel | デジタル庁「WBS例」 | DS-120 の各種テンプレート（PDL1.0） |
| 課題・リスク管理表 | Excel | デジタル庁「課題管理の書式例」。リスクは「リスク分析の検討事項」を観点として使う（リスク管理表そのものの公的な様式は見つけていない） | 同上 |
| PJ 計画書 | Word | デジタル庁「プロジェクト計画書テンプレート例」 | 同上 |
| 現状分析（As-Is の業務） | Word | デジタル庁「現状分析結果報告書テンプレート例」 | 同上 |
| 受入テスト計画書 | Word | デジタル庁「受入テスト計画書テンプレート例」 | 同上 |
| 問合せ一覧 | Excel | 公的な様式は見つけていない。[要件定義の入力・問合せ・用語集](12-requirements-input.md) §2 の列で作る | — |
| 説明の資料 | PowerPoint | 公的な説明資料の様式は見つけていない。DS-120 の ZIP に PowerPoint のファイルはあるが、様式として使えるかは確かめていない | — |

- デジタル庁の様式は政府の情報システムの調達向けで、ISMAP など政府向けの項目を含む。民間の案件では、その項目を削るか置き換えて使う（加工した旨を書く）
- 様式の置き場所（案）は、共通・仮の物が汎用版の文書の目録（`docs/documents.yaml`）と `templates/`、顧客の指定の物が案件のリポジトリの `docs/templates/` である
- 書き出し方（案）は、Skill `doc-render` が YAML の原本を様式に流し込み、Anthropic の公式の Plugin `document-skills`（docx・xlsx・pptx）で書き出す。体裁をテンプレートに任せるかは §2 と合わせる
- 社内の標準の様式を作るか、図の部品をどう汎用版に移すかは未決である（N53）。様式で確かめた範囲は、[確認事項一覧](../verification-items.md)の AI-08-41〜43 にある

---

## 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| [DS-120 の各種テンプレート（ZIP、2026-07-15 更新）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/9117f22a/20260715_resources_standard_guidelines_guideline_07.zip) | curl（7,963,827 バイト）。中のファイル名と、要件定義書標準テンプレート（docx）の見出しを抜き出して読んだ。中身の本文は読んでいない。使用条件はデジタル庁のサイトの利用規約（公共データ利用規約 PDL1.0） | §3・[要件定義チーム](11-requirements-team.md) §5 |
| [非機能要求グレード（IPA）](https://www.ipa.go.jp/archive/digital/iot-en-ci/jyouryuu/hikinou/ent03-b.html) | curl でページと一括ダウンロードの ZIP（10,081,446 バイト）を取得し、ファイル名と使用条件のページを読んだ。活用シート（xls）の中身は開いていない | §3 |
| [anthropics/skills（GitHub の README）](https://github.com/anthropics/skills) | curl（5,547 字） | §3・[要件定義の入力・問合せ・用語集](12-requirements-input.md) §1 |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-06** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-4 |
| 対象 | Markdown を原本にした HTML / Word / Excel / PowerPoint の書き出しと、人が読む形の図の粒度・様式 |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [成果物一覧](../requirements-deliverables.md) / [インプリメント設計「設計チーム」](13-design-team.md) / [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md)（§3 の元の頁） |
