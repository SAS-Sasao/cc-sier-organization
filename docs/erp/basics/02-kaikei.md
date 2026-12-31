# 02 — 会計の基本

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
  <rect x="412.494" y="554" width="92.1" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="421.494" y="573" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">会計の基本</text>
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

**受ける物・渡す物**: 決まった相手は無い。どの段階でも読む。

<!-- /diagram:o-01 -->

---

**目的**: ERP を初めて扱う人が、仕訳・締め・監査証跡とは何か、それが設計に何を求めるかをつかむ頁である。

**背景**: 売上計上・原価計上の意味が分からないまま、販売管理の要件は書けない。会計の一般論は、一次情報と突き合わせていない（[確認事項一覧](../verification-items.md) の LB-02-1）。

**伝えること**:

1. 会計は、会社のお金の動きを、誰が後から見ても同じ結論になる形で記録する決まりごとである
2. 仕訳は消さず、書き換えず、足していく。誰が・いつ・何を変えたかも残す（監査証跡）
3. 締めは、ERP を使う会社（顧客）ごとに行う。そのため、テナントの分け方（Q-03。未決）に条件が付く

## 全体の見取り図

| 見る所 | 分かること |
|---|---|
| §2.1〜§2.3 | 仕訳の例、会計の主な言葉、月次締めから決算まで |
| §2.4 | 受注から入金まで（O2C）と、発注から支払まで（P2P）が、会計のどこに落ちるか |
| §3 | 追記だけの記録、守る条件 4 つ、監査証跡と職務分離、金額の扱い |
| §4 | GrowthNow で決めること。会計の正しさの担保（Q-18）、データが消えないことの代償、締めと分離の水準（Q-03） |
| §5 | 業務の言葉と技術の言葉の対応 |

---

## 1. ひとことで

**会計は ERP の背骨である。** 特別なのは、**他のモジュールの出来事が最終的にすべて会計に落ちる**ためだ。
販売しても、給与を払っても、経費を精算しても、最後は仕訳になる。

---

## 2. 業務の視点

### 2.1 仕訳と複式簿記

お金が動いたら、**必ず 2 面から記録する**。これが複式簿記だ。

> 例: 100 万円の商品を掛け（後払い）で売った

| | 勘定科目 | 金額 |
|---|---|---|
| 借方 | 売掛金 | 1,000,000 |
| 貸方 | 売上高 | 1,000,000 |

**借方の合計と貸方の合計は必ず一致する。** これが崩れたら、どこかが間違っている。
「合計が合う」という性質そのものが検算の仕組みになっている。

### 2.2 主要な登場人物

| 用語 | 意味 | GrowthNow で |
|---|---|---|
| **GL**（総勘定元帳） | すべての仕訳が集まる場所 | 会計の中心 |
| **AR**（売掛金） | 売ったがまだ入金されていないお金 | 入金消込が要る |
| **AP**（買掛金） | 仕入れたがまだ払っていないお金 | 経費精算から流れてくる |
| 勘定科目 | 取引の分類（売上高・旅費交通費 等） | マスタの 1 つ |
| 補助科目 / 部門 | 科目をさらに分ける軸 | 部門別の損益を出すのに要る |

### 2.3 月次締めと決算

| 工程 | 何をするか |
|---|---|
| 日々 | 取引のたびに仕訳が立つ |
| **月次締め** | 対象月の仕訳を確定させ、**以後は変更不可**にする |
| 試算表 | 締めた結果を一覧で確認する |
| 決算 | 年度の数字を確定させ、決算書を作る |

**締めたあとに間違いが見つかったら、過去を書き換えない。** 当月に訂正の仕訳（赤伝）を立てる。
これは会計の最重要ルールの 1 つである。

### 2.4 業務の 2 大サイクル

| 名前 | 流れ | 会計に落ちる場所 |
|---|---|---|
| **O2C**（Order to Cash） | 受注 → 出荷 → 請求 → 入金 | 売上計上・AR・入金消込 |
| **P2P**（Procure to Pay） | 発注 → 入荷 → 請求書受領 → 支払 | 費用計上・AP・支払 |

GrowthNow では、O2C を販売管理（既存アプリ）が担う。
購買を対象に含めるかは未確認である（店舗管理・購買・在庫の扱い。Q-31）。
そのため **P2P が外部システムから来るのか自社で持つのかは未確定**である（[確認事項一覧](../verification-items.md) の LB-01-1）。

---

## 3. エンジニアの視点

### 3.1 仕訳は「追記のみ」

**仕訳レコードを UPDATE / DELETE しない**のが原則である。

| よくある実装 | 会計で起きる問題 |
|---|---|
| 金額を UPDATE で直す | 元の金額が残らず、監査で説明できない |
| 間違いを DELETE する | 何が起きたか追えない |
| 論理削除フラグだけ立てる | 帳簿の数字と一致しなくなる |

正しくは **訂正の仕訳を新しく立てる**（元を打ち消す仕訳＋正しい仕訳）。
設計としては **追記専用（append-only）のテーブル**になる。

### 3.2 不変条件（守らないと会計として成立しない）

| 会計の決まり | 実装上の意味 |
|---|---|
| 借方と貸方の合計が合う（借方合計 = 貸方合計） | 仕訳ヘッダ単位でのチェック制約 |
| 締めた月は直せない（締めた期間は変更不可） | 期間ロック。**アプリ層だけでなく DB 側にも置く** |
| 会計に載せる日と入力した日は別（計上日と入力日） | 2 つの日付を持つ。片方しか持たないと遡及訂正が表現できない |
| 記録は消さない（削除しない） | 物理削除の権限を**誰にも与えない** |

### 3.3 監査証跡と職務分離

| 概念 | 内容 | なぜ要るか |
|---|---|---|
| **監査証跡** | 誰が・いつ・何を・どう変えたかの記録 | 監査で聞かれたときに答えるため |
| **職務分離** | 申請する人と承認する人を分ける | 1 人で完結させない（不正防止） |

職務分離は「権限管理」とは別物だ。**同じ人が両方の権限を持てないこと**を仕組みで
保証する必要があり、ロール設計の段階で織り込まないと後から入れられない。

### 3.4 数値の扱い

| 項目 | 注意 |
|---|---|
| 金額 | **浮動小数点を使わない**。10 進数の固定小数（DECIMAL）を使う |
| 端数処理 | 切り捨て / 四捨五入のどちらかを**明示的に決める**。税計算で結果が変わる |
| 通貨 | 複数通貨を扱うなら、金額と通貨コードを常にセットで持つ |

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 「AI で速く作る」が最も効きにくい領域

会計は、**速く書けても正しさが担保されない**典型だ。

| 速さが効くもの | 速さが効かないもの |
|---|---|
| 画面を作る | 締め処理の整合を保証する |
| CRUD を書く | 監査証跡を設計する |
| 帳票レイアウトを変える | 職務分離を成立させる |

→ 会計の正しさをどう担保するか（**Q-18**。期限 1/9）の本体はここだ。
「テストで担保する」と書くだけでは足りない。**何を不変条件として機械で検査するか**を決める必要がある。

### 4.2 追記専用は「全データを保有」と相性がよい

仕訳が追記専用であることは、**データが消えない**ことを意味する。
これはブループリントの「全データを保有」という主張と、技術的には整合する。

ただし次が付いてくる。

| 良いこと | 代償 |
|---|---|
| 過去のどの時点も再現できる | データ量が単調増加する |
| 監査に答えられる | 顧客が「消してほしい」と言ったとき応じられない |
| 分析の素材が揃う | 保存コストと検索性能の設計が要る |

**「消せない」は法令上の要請でもある**（[ERP 入門「インボイス制度と電子帳簿保存法」](04-invoice-denchoho.md)）。

### 4.3 締めの単位がマルチテナントに効く

月次締めは**顧客ごと**に行われる。顧客 A が締めている最中に顧客 B の処理が走る。

→ マルチテナントの分離水準（**Q-03**）を決めるとき、
**「締め処理が他テナントに影響しないこと」**を条件に入れる必要がある
（[ERP 入門「全データ保有とマルチテナント」](05-data-tenant.md)）。

---

## 5. 用語（業務用語 ↔ 技術用語）

| 業務用語 | 技術的には | 注意 |
|---|---|---|
| 仕訳 | 追記専用の取引レコード（借方・貸方の組） | UPDATE しない |
| 計上日 | 会計上の発生日 | 入力日と別の列で持つ |
| 締め | 期間のロック | フラグではなく制約として実装する |
| 赤伝 / 逆仕訳 | 打ち消しのための追加レコード | 元を消すのではない |
| 消込 | 売掛と入金の突き合わせ | 部分消込・一括消込がある |
| 勘定科目 | マスタ（分類コード） | 顧客ごとに体系が違う |
| 試算表 | 集計ビュー | 締め後は不変であるべき |
| 監査証跡 | 変更履歴（誰が・いつ・何を） | ログとは別。業務データとして保持する |

---

## 6. 出典

| 内容 | 出典 |
|---|---|
| 会計の一般論 | 複式簿記・締め・監査証跡。**外部の一次情報を取得していない**。モデルの知識に基づく記述 |
| GrowthNow での論点 | 分離水準（Q-03）と会計の正しさの担保（Q-18）。[未決事項台帳](../open-questions.md) |
| 「消せない」の法令側の根拠 | [ERP 入門「インボイス制度と電子帳簿保存法」](04-invoice-denchoho.md)（国税庁の原文を取得済み） |

---

## この文書の管理

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-08 |
| 更新日 | 2027-01-01 |
| ドキュメント種別 | ERP 入門 |
| 文書 ID | **LB-02** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ロードマップ](00-curriculum.md) / [ERP とは何か](01-erp-toha.md) |
