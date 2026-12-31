# 32 — 生産管理の業務フロー（だれが・いつ・何を）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | ERP 入門（第 3 部 生産管理） |
| 文書 ID | **LB-32** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | B-3 |
| 対象 | 初学者（業務・エンジニア両方）。[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) を読んだ人 |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [ERP 入門「学習ロードマップ」](00-curriculum.md) / [ERP 入門「生産管理の業務」](30-seisan-gyomu.md) / [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) / [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) / [ビジネスアーキテクチャ](../architecture/01-business.md) / [未決事項台帳](../open-questions.md) |

> **この資料はモデルケースだ。** 特定の会社の実際の流れではなく、「注文を受けてから作る組立型の中小メーカー」を想定して組み立てた（§2.1）。
> GrowthNow の顧客の業務も、既存の生産管理アプリ（PoC レベル）の画面の流れも見ていない（[確認事項一覧](../verification-items.md) の LB-32-2・3）。

---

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
  <rect x="150" y="618" width="164.2" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="159" y="637" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産管理の業務フロー</text>
  <a href="../basics/33-seisan-yogo.html"><title>生産管理の用語集を開く</title>
  <rect x="322.2" y="618" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="331.2" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の用語集</text>
  </a>
  <a href="../basics/60-metadata-hub.html"><title>メタデータハブ入門を開く</title>
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">メタデータハブ入門</text>
  </a>
</svg>

**渡す物**: 要件定義書へ「B-3 To-Be 業務フロー」。

<!-- /diagram:o-01 -->

---

## 1. ひとことで

**生産管理の業務は 9 つの立場の間を、26 の工程が行き来する。大事なのは工程そのものより、立場をまたぐ「受け渡し」だ。**

[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) では流れを 8 つに丸めた。このトピックではそれを **26 工程**に開き、
それぞれについて「**だれが・いつ・何を見て・何をして・何を残すか**」を並べる。

| 見方 | 分かること |
|---|---|
| 縦（立場ごと） | その人の 1 日・1 か月の仕事 |
| 横（時間の順） | 1 つの注文が、どの順にだれの手を通るか |
| 矢印が立場をまたぐ箇所 | 待ち・連絡漏れ・二重入力が起きやすい場所 |

---

## 2. 業務の視点

### 2.1 想定した会社

| 項目 | 想定 |
|---|---|
| 生産形態 | 受注生産。注文を受けてから作るが、共通の材料は先に手配しておく（[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §2.3） |
| 作る物 | 部品を組み立てる製品（組立型） |
| 手配の方式 | 所要量計算（MRP）で、品目ごとにまとめて手配する |
| 外注 | 一部の加工を外の会社に出している |
| 部門 | 営業・生産管理・購買・製造・品質管理・倉庫・経理が分かれている |

**小さな会社では、1 人が複数の立場を兼ねる**（社長が営業と生産管理、製造の班長が倉庫と品質、など）。
図の横の帯は「部署」ではなく「役割」と読むこと。

### 2.2 1 枚で見る 26 工程

**図 B-10** 生産管理の業務フロー。左から右へ時間が進み、横の帯が立場、箱が工程を表す。

<!-- diagram:b-10 -->

<svg viewBox="0 -28 1084 740" class="fit" data-name="14" role="img" aria-label="生産管理の業務フロー。9 つの立場の横の帯に、計画から月の締めまでの 26 工程を左から右へ並べた図。完成品検査に合格すれば製品入庫へ、不合格なら製造指図の追加へ戻る。進捗が遅れたら現場への指示を見直す。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aSF" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bSF" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="52" width="1084" height="62" fill="color-mix(in srgb,var(--warn) 7%,var(--bg3))" stroke="var(--border)"/>
  <rect x="0" y="52" width="94" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,74.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><rect x="12.32" y="-2.97" width="8.50" height="8.50" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="16.57" y="4.25" font-size="7.0" font-weight="700" text-anchor="middle" fill="#fff" class="mk">外</text></g>
  <rect x="0" y="114" width="1084" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="114" width="94" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,136.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="176" width="1084" height="62" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="176" width="94" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,198.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="238" width="1084" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="238" width="94" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,260.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="300" width="1084" height="62" fill="color-mix(in srgb,var(--warn) 7%,var(--bg3))" stroke="var(--border)"/>
  <rect x="0" y="300" width="94" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,322.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><rect x="12.32" y="-2.97" width="8.50" height="8.50" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="16.57" y="4.25" font-size="7.0" font-weight="700" text-anchor="middle" fill="#fff" class="mk">外</text></g>
  <rect x="0" y="362" width="1084" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="362" width="94" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,384.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="424" width="1084" height="62" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="424" width="94" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,446.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="486" width="1084" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="486" width="94" height="62" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,508.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="548" width="1084" height="108" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="548" width="94" height="108" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,593.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <path d="M112 4 H184 L193 25 L184 46 H112 L121 25 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M189.5 4 H339 L348 25 L339 46 H189.5 L198.5 25 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M344.5 4 H494 L503 25 L494 46 H344.5 L353.5 25 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M499.5 4 H726.5 L735.5 25 L726.5 46 H499.5 L508.5 25 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M732 4 H881.5 L890.5 25 L881.5 46 H732 L741 25 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M887 4 H1036.5 L1045.5 25 L1036.5 46 H887 L896 25 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M113 145 L122 145" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M170 83 L199.5 83" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M153 168 L153 184" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M230.5 106 L230.5 122" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M230.5 168 L230.5 184" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M261.5 207 L269 207 L269 145 L277 145" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M339 145 L346.5 145 L346.5 207 L354.5 207" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M153 230 L153 234 L385.5 234 L385.5 230" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M416.5 207 L432 207" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M416.5 207 L424 207 L424 269 L432 269" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M463 292 L463 308" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M463 354 L463 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M463 416 L463 432" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M494 207 L509.5 207" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M494 455 L501.5 455 L501.5 207 L509.5 207" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M540.5 230 L540.5 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M540.5 416 L540.5 494" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M571.5 517 L579 517 L579 455 L587 455" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M571.5 517 L579 517 L579 207 L587 207" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M618 184 L618 167 L548.5 167 L548.5 184" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M649 455 L664.5 455" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M695.5 431 L695.5 416" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M695.5 479 L695.5 500" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M726.5 393 L734 393 L734 145 L742 145" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M804 145 L811.5 145 L811.5 393 L819.5 393" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M850.5 370 L850.5 106" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M850.5 416 L850.5 589" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M959 393 L966.5 393 L966.5 612 L974.5 612" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M928 572 L928 589" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M1005.5 589 L1005.5 230" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M540.5 540 L540.5 644 L1005.5 644 L1005.5 635" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <path d="M1036.5 207 L1045.5 207" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aSF)"/>
  <text x="31" y="88" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">顧客</text>
  <text x="31" y="150" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">営業</text>
  <text x="31" y="212" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="31" y="274" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">購買</text>
  <text x="31" y="327.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">仕入先・</text>
  <text x="31" y="344.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">外注先</text>
  <text x="31" y="398" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">倉庫</text>
  <text x="31" y="460" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">品質管理</text>
  <text x="31" y="522" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">製造</text>
  <text x="31" y="607" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">経理</text>
  <text x="154.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">計画</text>
  <text x="154.5" y="39" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">月初</text>
  <text x="270.75" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受注</text>
  <text x="270.75" y="39" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">随時</text>
  <text x="425.75" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">手配</text>
  <text x="425.75" y="39" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">毎週</text>
  <text x="619.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">製造</text>
  <text x="619.5" y="39" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">毎日</text>
  <text x="813.25" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出荷</text>
  <text x="813.25" y="39" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">納期の日</text>
  <text x="968.25" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">締め</text>
  <text x="968.25" y="39" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">月末〜月初</text>
  <text x="6" y="30" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">いつ・誰が</text>
  <rect x="122" y="122" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="153" y="140.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">販売</text>
  <text x="153" y="158.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">見込み</text>
  <circle cx="128" cy="118" r="9" fill="var(--text)"/>
  <text x="128" y="122.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="122" y="184" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="153" y="211.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">生産計画</text>
  <circle cx="128" cy="180" r="9" fill="var(--text)"/>
  <text x="128" y="184.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="199.5" y="60" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="230.5" y="78.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">注文・</text>
  <text x="230.5" y="96.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">内示</text>
  <circle cx="205.5" cy="56" r="9" fill="var(--text)"/>
  <text x="205.5" y="60.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="199.5" y="122" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="230.5" y="149.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">受注登録</text>
  <circle cx="205.5" cy="118" r="9" fill="var(--text)"/>
  <text x="205.5" y="122.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="199.5" y="184" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="230.5" y="211.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">納期見積</text>
  <circle cx="205.5" cy="180" r="9" fill="var(--text)"/>
  <text x="205.5" y="184.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="277" y="122" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="308" y="149.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">納期回答</text>
  <circle cx="283" cy="118" r="9" fill="var(--text)"/>
  <text x="283" y="122.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="354.5" y="184" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="385.5" y="202.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">所要量</text>
  <text x="385.5" y="220.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">計算</text>
  <circle cx="360.5" cy="180" r="9" fill="var(--text)"/>
  <text x="360.5" y="184.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <rect x="432" y="184" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="463" y="202.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">製造指図</text>
  <text x="463" y="220.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">確定</text>
  <circle cx="438" cy="180" r="9" fill="var(--text)"/>
  <text x="438" y="184.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">8</text>
  <rect x="432" y="246" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="463" y="264.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">購買・</text>
  <text x="463" y="282.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">外注注文</text>
  <circle cx="438" cy="242" r="9" fill="var(--text)"/>
  <text x="438" y="246.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">9</text>
  <rect x="432" y="308" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="463" y="335.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">納入</text>
  <circle cx="438" cy="304" r="9" fill="var(--text)"/>
  <text x="438" y="308.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">10</text>
  <rect x="432" y="370" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="463" y="397.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">受入</text>
  <circle cx="438" cy="366" r="9" fill="var(--text)"/>
  <text x="438" y="370.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">11</text>
  <rect x="432" y="432" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="463" y="459.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">受入検査</text>
  <circle cx="438" cy="428" r="9" fill="var(--text)"/>
  <text x="438" y="432.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">12</text>
  <rect x="509.5" y="184" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="540.5" y="202.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">現場への</text>
  <text x="540.5" y="220.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">指示</text>
  <circle cx="515.5" cy="180" r="9" fill="var(--text)"/>
  <text x="515.5" y="184.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">13</text>
  <rect x="509.5" y="370" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="540.5" y="397.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">材料出庫</text>
  <circle cx="515.5" cy="366" r="9" fill="var(--text)"/>
  <text x="515.5" y="370.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">14</text>
  <rect x="509.5" y="494" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="540.5" y="512.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">製造・</text>
  <text x="540.5" y="530.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">実績記録</text>
  <circle cx="515.5" cy="490" r="9" fill="var(--text)"/>
  <text x="515.5" y="494.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">15</text>
  <rect x="587" y="184" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="618" y="211.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">進捗確認</text>
  <circle cx="593" cy="180" r="9" fill="var(--text)"/>
  <text x="593" y="184.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">16</text>
  <rect x="587" y="432" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="618" y="450.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">完成品</text>
  <text x="618" y="468.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">検査</text>
  <circle cx="593" cy="428" r="9" fill="var(--text)"/>
  <text x="593" y="432.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">17</text>
  <rect x="664.5" y="370" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="695.5" y="397.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">製品入庫</text>
  <circle cx="670.5" cy="366" r="9" fill="var(--text)"/>
  <text x="670.5" y="370.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">18</text>
  <path d="M695.5 431 L726.5 455 L695.5 479 L664.5 455 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="695.5" y="459.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">合格か</text>
  <rect x="742" y="122" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="773" y="149.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">出荷指示</text>
  <circle cx="748" cy="118" r="9" fill="var(--text)"/>
  <text x="748" y="122.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">19</text>
  <rect x="819.5" y="370" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="850.5" y="397.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">出荷</text>
  <circle cx="825.5" cy="366" r="9" fill="var(--text)"/>
  <text x="825.5" y="370.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">20</text>
  <rect x="819.5" y="60" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="850.5" y="87.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">検収</text>
  <circle cx="825.5" cy="56" r="9" fill="var(--text)"/>
  <text x="825.5" y="60.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">21</text>
  <rect x="819.5" y="589" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="850.5" y="607.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">売上計上</text>
  <text x="850.5" y="625.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">と請求</text>
  <circle cx="825.5" cy="585" r="9" fill="var(--text)"/>
  <text x="825.5" y="589.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">22</text>
  <rect x="897" y="370" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="928" y="397.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">棚卸</text>
  <circle cx="903" cy="366" r="9" fill="var(--text)"/>
  <text x="903" y="370.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">23</text>
  <rect x="897" y="589" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="928" y="616.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">支払</text>
  <circle cx="903" cy="585" r="9" fill="var(--text)"/>
  <text x="903" y="589.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">24</text>
  <rect x="974.5" y="589" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1005.5" y="607.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">原価計算</text>
  <text x="1005.5" y="625.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">と月締め</text>
  <circle cx="980.5" cy="585" r="9" fill="var(--text)"/>
  <text x="980.5" y="589.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">25</text>
  <rect x="974.5" y="184" width="62" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1005.5" y="211.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">振り返り</text>
  <circle cx="980.5" cy="180" r="9" fill="var(--text)"/>
  <text x="980.5" y="184.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">26</text>
  <circle cx="105" cy="145" r="8" fill="var(--text)"/>
  <circle cx="162" cy="83" r="8" fill="var(--text)"/>
  <text x="583.25" y="161" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">遅れたら見直す</text>
  <text x="701.5" y="429" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <circle cx="695.5" cy="511" r="11" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.4"/>
  <text x="695.5" y="515.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">8</text>
  <text x="701.5" y="488" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ（数が不足）</text>
  <text x="695.5" y="536" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">追加の指図</text>
  <circle cx="928" cy="561" r="11" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.4"/>
  <text x="928" y="565.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">11</text>
  <text x="680" y="638" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">作業の実績・材料の消費</text>
  <text x="891" y="513" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">作りかけは</text>
  <text x="891" y="530" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">製造が数える</text>
  <circle cx="1054.5" cy="207" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1054.5" cy="207" r="5" fill="var(--text)"/>
  <text x="10" y="696" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="692" r="9.5" fill="var(--text)"/><text x="59" y="696.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="696" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">§2.4 の表の番号</text>
  <g transform="translate(186.8,683.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><rect x="12.32" y="-2.97" width="8.50" height="8.50" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="16.57" y="4.25" font-size="7.0" font-weight="700" text-anchor="middle" fill="#fff" class="mk">外</text></g>
  <text x="212.8" y="696" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">社外</text>
  <circle cx="263.8" cy="692" r="8" fill="var(--text)"/>
  <text x="278.8" y="696" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="341.8" cy="692" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="341.8" cy="692" r="5" fill="var(--text)"/>
  <text x="356.8" y="696" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり（翌月の計画へ）</text>
  <path d="M520.8 683 L534.8 692 L520.8 701 L506.8 692 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="540.8" y="696" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">分かれ道</text>
  <circle cx="616.8" cy="692" r="9.5" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.4"/>
  <text x="632.8" y="696" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">その番号の工程へ飛ぶ・その番号の工程から来る</text>
</svg>

<!-- /diagram:b-10 -->

- **始まりは 2 つある。** 月初の販売見込み（1）と、いつ来るか分からない注文（3）。所要量計算（7）で 1 つに合わさる
- **製造は 2 つがそろって始まる。** 確定した製造指図（8）と、受入検査に合格した材料（12）
- **戻る線は 2 本ある。** 進捗確認（16）で遅れていれば現場への指示（13）を見直す。完成品検査（17）で不合格になって数が足りなければ、製造指図（8）を追加する
- **手配は毎週回し、急ぎの注文があれば随時回す**

### 2.3 仕事が止まりやすい所

矢印が帯をまたぐ所が、立場の間の受け渡しだ。待ちと連絡漏れはここで起きる（§3.4）。

| 工程 | 気をつけること |
|---|---|
| 15 製造・実績記録 | 記録が遅れると、進捗確認（16）の判断と月締め（25）の両方が止まる |
| 18 製品入庫 → 20 出荷 | 間に営業の出荷指示（19）を 1 回はさむ |
| 22 売上計上・請求 | 起点は出荷か検収のどちらかで、会社によって違う |
| 23 棚卸 | 倉庫の在庫のほかに、製造が作りかけの物も数える |
| 24 支払 | 受入の記録（11）をもとに支払う |

### 2.4 26 工程の一覧

図 B-10 の箱と同じ番号・同じ名前で並べた。「機能」の列は [ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) §2.2 の番号だ。括弧つきは生産管理の外（販売管理・会計）の仕事だ。

#### 計画する（月次。週次で見直す）

| # | 工程 | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|---|
| 1 | **販売見込み** | 月初 | 営業 | 向こう数か月に、何がいくつ売れそうかを出す | 過去の受注、商談、内示 | 販売見込み | 5 |
| 2 | **生産計画** | 月初。毎週見直す | 生産管理 | 製品ごとの生産量を、月別・週別に決める | 販売見込み、受けている注文、在庫、設備と人の能力 | 生産計画 | 5・7 |

#### 注文を受ける（随時）

| # | 工程 | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|---|
| 3 | **注文・内示** | 随時 | 顧客 | 注文する。先に予告（内示）が来て、あとで確定することもある | — | 注文書、内示 | — |
| 4 | **受注登録** | 注文が届いたとき | 営業 | 受注を登録し、希望の納期を生産管理へ伝える | 注文書 | 受注 | （販売管理） |
| 5 | **納期見積** | 受注の登録を受けて。当日〜翌日 | 生産管理 | 希望の納期で作れるかを見積もる | 製品と材料の在庫、設備と人の負荷、材料が届くまでの日数 | 回答する納期 | 7・11・14 |
| 6 | **納期回答** | 見積もりを受けて | 営業 | 顧客に納期を回答し、合意する | 回答する納期 | 納期の決まった受注 | （販売管理） |

#### 手配する（週次。急ぎは随時）

| # | 工程 | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|---|
| 7 | **所要量計算** | 毎週。急ぎの注文があれば随時 | 生産管理 | 所要量計算を回し、出てきた手配の案を確かめる | 生産計画、受注、部品表、在庫、注文済みで未着の数 | 手配の案（作る物・買う物の一覧） | 6 |
| 8 | **製造指図確定** | 案を確かめたあと | 生産管理 | 社内で作る分を、製造指図として確定する | 手配の案、工程の順序、負荷 | 製造指図 | 8 |
| 9 | **購買・外注注文** | 案を確かめたあと | 購買 | 買う物・外に出す物を注文する。取適法の対象になる外注では、内容・金額・支払期日などを書面や電子データで示す | 手配の案、仕入先ごとの単価と納入までの日数 | 注文書 | 9 |
| 10 | **納入** | 注文した納期 | 仕入先・外注先 | 納入する | 注文書 | 納品書 | — |
| 11 | **受入** | 納入のつど | 倉庫 | 受け取り、品目と数量を注文と照らし合わせる | 注文書、納品書 | 受入の記録 | 9・11 |
| 12 | **受入検査** | 受入のあと | 品質管理 | 受入検査をする。合格して初めて、使える在庫になる | 検査の基準 | 検査の記録、入庫 | 12・11 |

#### 作る（毎日）

| # | 工程 | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|---|
| 13 | **現場への指示** | 作る日の前日まで | 生産管理 | 材料が揃ったことを確かめ、指図を現場へ出す。どの順に、どの設備で作るかを決める | 製造指図、材料の在庫、設備の空き | 作業の指示（作業票） | 8・7 |
| 14 | **材料出庫** | 前日〜当日の朝 | 倉庫 | 指図に必要な材料を揃えて、現場へ出す | 出庫の指示 | 出庫の記録 | 11 |
| 15 | **製造・実績記録** | 当日 | 製造 | 作る。始めた時刻・終えた時刻・できた数・不良の数を記録する | 作業票、図面 | 作業の実績 | 10 |
| 16 | **進捗確認** | 毎日（夕方など） | 生産管理 | 進み具合を確かめる。遅れていれば、順番の入れ替え・残業・外注への振り替えを決める | 作業の実績、指図の予定 | 見直した予定 | 14・7 |
| 17 | **完成品検査** | 完成のつど | 品質管理 | 完成品を検査する | 検査の基準 | 検査の記録 | 12 |
| 18 | **製品入庫** | 検査に合格したあと | 倉庫 | 製品を倉庫へ入れる。ここで製品の在庫が増える | 検査の記録 | 入庫の記録 | 11 |

#### 出荷する（納期の日）

| # | 工程 | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|---|
| 19 | **出荷指示** | 納期の前 | 営業 | 出荷を指示する | 受注、製品の在庫 | 出荷の指示 | （販売管理） |
| 20 | **出荷** | 出荷日 | 倉庫 | 梱包して出荷する。ここで製品の在庫が減る | 出荷の指示 | 出荷の記録、納品書 | 11・（販売管理） |
| 21 | **検収** | 届いた日 | 顧客 | 受け取り、中身を確かめる（検収） | 納品書 | 検収 | — |
| 22 | **売上計上・請求** | 出荷または検収のあと | 経理 | 売上を計上し、請求する | 出荷の記録 | 請求書、売上の仕訳 | （販売管理・会計） |

#### 締める（月末〜月初）

| # | 工程 | いつ | だれが | 何をする | 見るもの | 残るもの | 機能 |
|---|---|---|---|---|---|---|---|
| 23 | **棚卸** | 月末 | 倉庫・製造 | 現物を数えて、帳簿の数と合わせる。作りかけの物も数える | 帳簿上の在庫 | 棚卸しの結果、差の調整 | 11 |
| 24 | **支払** | 支払日。取適法の対象になる外注では、受け取った日から 60 日以内 | 経理 | 仕入先・外注先へ支払う | 受入の記録、請求書 | 支払の記録 | （会計） |
| 25 | **原価計算・月締め** | 月末〜月初 | 経理 | 製品ごとの原価を計算し、月を締める | 作業の実績、材料の消費、棚卸しの結果 | 原価、仕訳 | 13 |
| 26 | **振り返り** | 締めのあと | 生産管理 | 予定と実績の差（納期・数量・時間・原価）を振り返り、次の計画に反映する | 計画、実績、原価 | 見直した計画と標準 | 14 |

### 2.5 周期で見る — 月・週・日・随時

同じ 26 工程を「いつやるか」で並べ直すと、4 つの周期に分かれる。

**図 B-12** 26 工程の周期（1 か月の例）。随時の行は、箱の位置が日付を表さない。

<!-- diagram:b-12 -->

<svg viewBox="0 -28 1084 358" class="fit" data-name="13" role="img" aria-label="26 工程を、月次・週次・日次・随時の 4 つの周期に分けた図。横は 1 か月の時間。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aSC" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bSC" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="152" y="4" width="227" height="28" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="383" y="4" width="227" height="28" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="614" y="4" width="227" height="28" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="845" y="4" width="227" height="28" rx="4" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="0" y="40" width="1084" height="68" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="112" width="1084" height="68" rx="4" fill="var(--bg2)" stroke="none"/>
  <rect x="0" y="184" width="1084" height="68" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="256" width="1084" height="68" rx="4" fill="var(--bg2)" stroke="none"/>
  <text x="265.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">第 1 週（月初）</text>
  <text x="496.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">第 2 週</text>
  <text x="727.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">第 3 週</text>
  <text x="958.5" y="23" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">第 4 週（月末）</text>
  <text x="10" y="71" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">月次</text>
  <text x="10" y="89" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">日程が決まっている</text>
  <text x="10" y="143" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">週次</text>
  <text x="10" y="161" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">変化をまとめて反映</text>
  <text x="10" y="215" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">日次</text>
  <text x="10" y="233" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">現場が毎日回す</text>
  <text x="10" y="287" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">随時</text>
  <text x="10" y="305" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">注文と納期しだい</text>
  <rect x="156" y="45" width="219" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="265.5" y="70" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">計画</text>
  <text x="265.5" y="87" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 販売見込み・2 生産計画</text>
  <rect x="849" y="45" width="219" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="958.5" y="61" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)" class="nm">締め</text>
  <text x="958.5" y="77" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">23 棚卸・24 支払・25 月締め</text>
  <text x="958.5" y="94" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">26 振り返り（締めの後）</text>
  <rect x="156" y="117" width="219" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="265.5" y="133" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)" class="nm">手配</text>
  <text x="265.5" y="149" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 計画の見直し・7 所要量計算</text>
  <text x="265.5" y="166" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">8 製造指図確定・9 注文</text>
  <rect x="387" y="117" width="219" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="496.5" y="133" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)" class="nm">手配</text>
  <text x="496.5" y="149" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 計画の見直し・7 所要量計算</text>
  <text x="496.5" y="166" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">8 製造指図確定・9 注文</text>
  <rect x="618" y="117" width="219" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="727.5" y="133" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)" class="nm">手配</text>
  <text x="727.5" y="149" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 計画の見直し・7 所要量計算</text>
  <text x="727.5" y="166" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">8 製造指図確定・9 注文</text>
  <rect x="849" y="117" width="219" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="958.5" y="133" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)" class="nm">手配</text>
  <text x="958.5" y="149" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 計画の見直し・7 所要量計算</text>
  <text x="958.5" y="166" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">8 製造指図確定・9 注文</text>
  <rect x="156" y="192" width="912" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="612" y="214" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">製造（毎日くり返す）</text>
  <text x="612" y="231" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">13 現場への指示 → 14 材料出庫 → 15 製造・実績記録 → 16 進捗確認 → 17 完成品検査 → 18 製品入庫</text>
  <rect x="156" y="264" width="312" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="312" y="286" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">注文が来たとき</text>
  <text x="312" y="303" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">3 注文 → 4 受注登録 → 5 納期見積 → 6 納期回答</text>
  <rect x="480" y="264" width="252" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="606" y="286" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">納入されたとき</text>
  <text x="606" y="303" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">10 納入 → 11 受入 → 12 受入検査</text>
  <rect x="744" y="264" width="312" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="900" y="286" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)" class="nm">出荷するとき</text>
  <text x="900" y="303" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">19 出荷指示 → 20 出荷 → 21 検収 → 22 請求</text>
</svg>

<!-- /diagram:b-12 -->

| 周期 | 工程 | 特徴 |
|---|---|---|
| **月次** | 1・2（月初）、23・24・25・26（月末〜月初） | 日程が決まっている。締めに間に合わせる必要がある |
| **週次** | 2 の見直し、7・8・9 | 「先週からの変化」をまとめて反映する |
| **日次** | 13・14・15・16・17・18 | 現場が毎日回す。記録の遅れが翌日の判断を狂わせる |
| **随時** | 3・4・5・6、10・11・12、19・20・21・22 | 注文や納期に合わせて起きる。注文（3）はいつ来るか分からない。納入（10）と出荷（19）は日付を約束済みだが、相手の都合や遅れでずれる |

> **周期の長さは会社によって違う。** 所要量計算を毎日回す会社も、月に 1 度の会社もある。
> ここで押さえたいのは「**自分たちで決められる周期の仕事**」と「**注文や納期に合わせて起きる随時の仕事**」が混ざっている、という点だ。

### 2.6 予定どおりに進まないとき

実際の仕事の多くは、上の流れから外れたときの対応だ（[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §2.2）。

| 起きること | だれが気づく | だれが決める | やり直す工程 |
|---|---|---|---|
| 材料の納入が遅れる | 購買・倉庫 | 生産管理 | 作る順番の入れ替え（13）。間に合わなければ納期の再回答（5 → 6） |
| 不良が出て数が足りない | 製造・品質管理 | 生産管理 | 追加の指図（8）と、材料の手配（7 → 9） |
| 急ぎの注文が割り込む | 営業 | 生産管理（営業と相談） | 納期の見積もり（5）、ほかの指図の順番（13） |
| 設備が止まる | 製造 | 生産管理 | 別の設備・外注への振り替え（16）、日程の見直し |
| 注文の数量や納期が変わる | 営業 | 生産管理 | 所要量計算のやり直し（7）、確定済みの指図・注文の見直し（8・9） |
| 設計が変わる | 設計（図に無い立場） | 生産管理・購買 | 部品表の改版、注文済みの材料の扱い、指図の作り直し |

**どの行も「決める人」は生産管理だ。** 気づいた人から生産管理へ、どれだけ早く・正確に伝わるかが、対応の速さを決める。

### 2.7 立場ごとに見ると

| 立場 | 担当する工程 | 仕事の性格 |
|---|---|---|
| 営業 | 1・4・6・19 | 顧客との窓口。納期を約束する |
| 生産管理 | 2・5・7・8・13・16・26 | **計画を立て、ずれを直す。全体の調整役** |
| 購買 | 9 | 買う・外に出す。納入の催促 |
| 製造 | 15（と 23） | 作って、記録する |
| 品質管理 | 12・17 | 合否を判定する |
| 倉庫 | 11・14・18・20・23 | 物の出し入れを記録する。数を合わせる |
| 経理 | 22・24・25 | お金に直す。月を締める |

生産管理は 26 工程のうち 7 つを担当し、§2.6 のすべての行で判断役になる。

---

## 3. エンジニアの視点

### 3.1 工程ごとに、どのデータが生まれて、どう変わるか

| 工程 | 生まれる・変わるデータ | 状態の変化（[ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) §3.4） |
|---|---|---|
| 1・2 | 販売見込み、生産計画 | — |
| 4 | 受注 | 登録 |
| 6 | 受注 | 納期が確定 |
| 7 | 計画オーダ（手配の案） | 再計算のたびに作り直される |
| 8 | 製造指図 | 作成 → 見積 → 日程確定 |
| 9 | 購買の注文 | 確定 |
| 11・12 | 受入、検査、在庫の移動（入庫） | 注文の未着の数が減り、在庫が増える |
| 13 | 製造指図 | **リリース** |
| 14 | 在庫の移動（出庫） | 材料が倉庫から現場の置き場へ移る |
| 15 | 実績（時間・完成数・不良）、材料の消費 | 指図が着手。材料と作業時間の消費を計上し、作りかけ（仕掛品）が増える |
| 17・18 | 検査、在庫の移動（入庫） | 指図が**完了報告**。製品の在庫が増える |
| 20 | 在庫の移動（出庫）、出荷 | 製品の在庫が減る |
| 23 | 棚卸し、在庫の移動（調整） | 帳簿が現物に合う |
| 25 | 原価、仕訳 | 指図が**終了**。月が締まる |

### 3.2 「だれが」は、権限の設計になる

図の横の帯は、そのまま「だれがどのデータを作れるか」の表になる。

| データ | 作る・確定する | 見るだけ |
|---|---|---|
| 受注 | 営業 | 生産管理、経理 |
| 生産計画、製造指図 | 生産管理 | 営業、製造、購買 |
| 購買の注文 | 購買 | 生産管理、倉庫、経理 |
| 作業の実績 | 製造 | 生産管理、経理 |
| 検査の記録 | 品質管理 | 製造、生産管理 |
| 在庫の移動 | 倉庫 | 全員 |
| 原価、仕訳 | 経理 | 生産管理 |

**役割と人を 1 対 1 に固定しないこと。** §2.1 のとおり、小さな会社では 1 人が複数の役割を持つ。
逆に、同じ人に「注文する」と「受け入れる」と「支払う」を全部持たせると、不正を防げない。
兼ねてよい組み合わせと、兼ねてはいけない組み合わせを分けて持つ必要がある。

### 3.3 「いつ」は、処理の種類になる

| 周期（§2.5） | システムの処理 | 設計で気にすること |
|---|---|---|
| 随時 | 画面からの登録と、その場での更新 | 速さ。ほかの人の画面にすぐ反映されること |
| 日次 | 一覧と集計（今日の作業、進み具合） | 記録が当日中に入る前提で作れるか |
| 週次 | 所要量計算のような、まとめて回す計算 | 計算の途中で受注や在庫が変わったらどうするか |
| 月次 | 締めの処理（棚卸し、原価、仕訳） | 締めたあとの訂正をどう扱うか（[ERP 入門「会計の基本」](02-kaikei.md)） |

### 3.4 帯をまたぐ矢印が、通知と連携になる

図 B-10 で、矢印が横の帯をまたぐ箇所は、**ある人の作業が終わったことを、別の人が知る必要がある箇所**だ。

| 工程 | 立場 | 伝わらないと何が起きるか | システムでの形 |
|---|---|---|---|
| 4 → 5 | 営業 → 生産管理 | 納期の回答が遅れる | 受注の登録を生産管理の一覧に出す |
| 7 → 9 | 生産管理 → 購買 | 手配が漏れる | 手配の案を購買の一覧に出す |
| 12 → 13 | 品質 → 生産管理 | 材料が揃ったことに気づかず、着手が遅れる | 指図ごとに「材料が揃ったか」を見せる |
| 15 → 16 | 製造 → 生産管理 | 遅れに気づくのが翌日以降になる | 実績を入れた時点で進み具合に反映する |
| 18 → 19 | 倉庫 → 営業 | 完成しているのに出荷されない | 製品が入庫したことを受注の側に見せる |
| 15・23 → 25 | 製造・倉庫 → 経理 | 原価が出ない。月が締まらない | 締めの前に、未入力の実績を一覧にする |

**画面を 1 つずつ作るだけでは、この受け渡しは良くならない。** 「相手の一覧に自動で出る」ところまで作って初めて、連絡の手間が減る。

---

## 4. データドリブンな ERP を作る立場からの論点

### 4.1 これは To-Be 業務フローの下敷きで、成果物そのものではない

要件定義の成果物に「To-Be 業務フロー」（B-3）がある。**本トピックの図はその下敷きにはなるが、成果物ではない。**
一般的なモデルケースであって、GrowthNow の対象とする生産形態（[ERP 入門「生産管理の業務」](30-seisan-gyomu.md) §4.2。未起票）が決まっていないためだ。

| | 本トピックの図 | 成果物 B-3 |
|---|---|---|
| 対象 | モデルケース（受注生産・組立型） | GrowthNow が相手にする生産形態 |
| 立場 | 一般的な 9 つ | 顧客の実際の体制 |
| 根拠 | 一般的な知識 | 既存アプリと顧客の確認（Q-29: 既存アプリの中身 / Q-15: 現状クラウドサービスは何のサービスか） |

なお、[成果物一覧](../requirements-deliverables.md) の B-3 の説明は「O2C / P2P / 月次決算 / 給与サイクル」で、**生産の流れが入っていない**（販売管理・生産管理は、対象モジュールの決定（D-07）で対象に入った）。B-3 に生産のシナリオを足すかは未決だ。

### 4.2 モジュールの境目は、図の中にある

26 工程をモジュールに割り振ると、境目が見える。

| モジュール | 工程 | 未決との関係 |
|---|---|---|
| 販売管理 | 1・3・4・6・19・20・21・22 | ベータ版あり（D-08: 各モジュールはどこまでできているか） |
| 生産管理 | 1・2・5・7・8・12・13・15・16・17・25・26 | PoC レベル（D-08: 各モジュールはどこまでできているか） |
| 購買 | 9・10・11・24 | **対象かどうかが未決**（Q-31） |
| 在庫（共有する層） | 11・14・18・20・23 | **対象かどうか**（Q-31）と、**どこまで上げるか**（Q-40）が未決 |
| 会計 | 22・24・25 | **対象かどうかが未決**（Q-39: 会計・勤怠・経費・明細をどの群に置くか、対象外か） |

1 つの工程が複数のモジュールにまたがるものがある。

| 工程 | またがり方 |
|---|---|
| 1 | 販売見込みは営業が出し（販売管理）、生産計画の入力になる（生産管理） |
| 11 | 注文に対する受入の確認は購買、在庫が増える記録は在庫 |
| 12 | 受入検査は品質の機能（[ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) §2.2 の 12）として生産管理に置いた。購買に置く製品もある |
| 20 | 出荷の指示と記録は販売管理、製品の在庫が減る記録は在庫 |
| 22 | 売上と請求は販売管理、売上の仕訳は会計 |
| 24 | 支払の予定は購買、支払と仕訳は会計 |
| 25 | 製品ごとの原価計算は生産管理（ERP 入門「生産管理システムに必要な機能」§2.2 の 13）、仕訳と月の締めは会計 |

**この割り振りは本書の整理だ。** どのモジュールに何を持たせるかは、GrowthNow では決まっていない。

[ビジネスアーキテクチャ](../architecture/01-business.md) §4.1 が挙げた受け渡しのうち、生産に関わる 3 つは次の箇所に当たる。

| ビジネスアーキテクチャの箇所 | 本トピックの工程 |
|---|---|
| 1 受注 → 製造指示 | 4 → 5 → 7 → 8 |
| 2 製造・在庫 → 出荷 | 18 → 19 → 20 |
| 3 出荷 → 請求 | 20 → 22 |

**連携機能はどのモジュールでも未実装**（D-08: 各モジュールはどこまでできているか）なので、いまはこの 3 か所が人の手で繋がれていると想定される（確認はしていない）。

### 4.3 周期が、連携の方式を決める材料になる

モジュールの間でデータをどう渡すか（Q-33）は未決だ。§2.5 の周期は、その判断材料になる。

| 工程 | 受け渡し | 周期 | 要る速さ |
|---|---|---|---|
| 4 → 5 | 受注 → 生産管理 | 随時 | すぐ。納期の回答を待たせている |
| 18 → 19 | 完成 → 在庫 → 販売管理 | 随時 | すぐ。出荷できるかの判断に使う |
| 15 → 25 | 実績 → 原価 → 会計 | 月次 | 締めに間に合えばよい |

**すべてを即時にする必要はない。** ただし「どれが随時で、どれが月次でよいか」は、対象の生産形態と顧客の運用で変わる。上の表はモデルケースでの整理だ。

### 4.4 役割を人に固定しない

§3.2 のとおり、顧客が小さな会社であれば 1 人が複数の役割を持つ。権限の設計（成果物 C-3）で、
「役割を部署に固定する」作りにすると、こうした会社で使えない。**既存 830 社の規模の分布を確認していない**（台帳に無い問い。前提になる「830 社は何のサービスの顧客か」は Q-15）ため、どちらに寄せるべきかは分かっていない。

### 4.5 生産形態が変わると、図のどこが変わるか

| 生産形態 | 図の変わる箇所 |
|---|---|
| 見込生産 | 3〜6 が流れの先頭ではなくなる。1 → 2 → 7 が主役になり、注文は「在庫から出す」だけになる |
| 個別受注設計 | 4 と 7 の間に「設計」が入る。部品表が注文ごとにできる。7 は品目ごとではなく注文ごとの手配になる |
| プロセス型 | 15 で複数の製品が同時にできる。12・17 の検査の結果で、ロットごとに使い道が変わる |

---

## 5. 用語

このトピックで初めて出る言葉は少なく、ほとんどは [ERP 入門「生産管理の業務」](30-seisan-gyomu.md)・[ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) に出てきたものだ。
**まとめて調べるときは [ERP 入門「生産管理の用語集」](33-seisan-yogo.md) を使う。**

| 業務用語 | 技術的には | 注意 |
|---|---|---|
| 作業票 | 現場へ出す作業の指示。指図をリリースした結果 | 紙でも画面でも役割は同じ |
| 検収 | 受け取った物が注文どおりだと認めること | 納入とは別の時点。多くの会社が支払や売上計上の起点にする。ただし取適法の対象になる外注では、支払期日は検収ではなく受け取った日から数える |
| 受入 | 届いた物を受け取り、数量を確かめること | 検査の前。まだ使える在庫ではない |
| 納期の回答 | 生産管理が見積もった「いつ納められるか」 | 顧客の希望納期とは別のデータ |
| 締め | その月の数字を確定させること | 締めたあとは原則として動かさない |
| 役割 | 業務上の立場。権限の単位 | 部署や人と 1 対 1 ではない |

---

## 6. 出典

| 出典 | 使った内容 | 取得方法 |
|---|---|---|
| [JIS Z 8141:2001](https://kikakurui.com/z8/Z8141-2001-01.html) | 日程計画（月別・部門別・日々）、進捗管理、作業伝票の種類（作業票・出庫票・移動票・検査票）、内示、棚卸し | JIS Z 8141:2001 生産管理用語。kikakurui.com の転載。curl で原文取得（46,227 字）。**旧版** |
| [MS Learn 製造の概要](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview) | 指図のリリース・着手・完了報告・終了という状態と、品質検査・入庫がそのあとに続くこと | Production process overview。curl で原文取得（13,718 字、英語版） |
| [e-Gov 取適法](https://laws.e-gov.go.jp/law/331AC0000000120) | 外注先への明示と、受け取りから 60 日以内の支払期日（取適法 第 3・4 条） | 昭和三十一年法律第百二十号。法令 API で条文を取得（11,715 字） |
| [未決事項台帳](../open-questions.md) | D-07 / D-08 / Q-15 / Q-29 / Q-31 / Q-33 / Q-39 / Q-40 | — |
| [成果物一覧](../requirements-deliverables.md) | 成果物 B-3・C-3 | — |
| 一次情報なし | **§2.1 の想定、26 工程の区切り方と順序、だれが担当するか、いつ行うか（周期）、§2.4 の「機能」列の対応付け、§2.6、§2.7、§3、§4.2 のモジュールへの割り振り、§4.3、§4.5、§5 の説明** | モデルの知識と、こちらの整理に基づく記述 |

出典の原文は [ERP 入門「生産管理の業務」](30-seisan-gyomu.md)・[ERP 入門「生産管理システムに必要な機能」](31-seisan-kinou.md) と同じだ。
