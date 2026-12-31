# 図の棚卸し（5W2H）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 棚卸し（随時更新） |
| 文書 ID | **PM-05** |
| 領域 | PJ 運営 |
| 段階 | 常設 |
| 成果物 | —（図の一覧） |
| 対象 | GrowthNow 関連ドキュメント全体 |
| 表現手段 | インライン SVG（テーマ追従）。動きが要るものだけ JavaScript |
| 履歴・確認事項 | [改版履歴](revision-history.md) ・ [確認事項一覧](verification-items.md) ・ [未決事項台帳](open-questions.md) |
| 関連 | [PJ 運営ガイド](pj-operation-guide.md) / [システムインプリメント設計](system-implementation-design.md) |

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
  <text x="392" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">事前整理</text>
  <text x="859.5" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">要件定義</text>
  <text x="1012" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">概要設計</text>
  <text x="218" y="64" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">事前整理で作る設計の文書</text>
  <text x="228" y="96" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">ERP 製品</text>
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
  <text x="228" y="238" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AI 駆動開発</text>
  <text x="321.182" y="238" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">作り方</text>
  <a href="system-implementation-design.html"><title>システムインプリメント設計を開く</title>
  <rect x="226" y="248" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システムインプリメント設計</text>
  </a>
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
  <text x="12" y="163" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">入力と計画</text>
  <rect x="10" y="177" width="150" height="46" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="196" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GrowthNow</text>
  <text x="19" y="214" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ブループリント</text>
  <rect x="10" y="253" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プログラム計画</text>
  <a href="pre-project-plan.html"><title>事前整理の計画を開く</title>
  <rect x="10" y="317" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="339" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">事前整理の計画</text>
  </a>
  <text x="808" y="219" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">要件定義から先の文書</text>
  <rect x="806" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="815" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">要件定義書</text>
  <rect x="958" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="967" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">概要設計書</text>
  <text x="808" y="307" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どちらも 2 月の PJ 開始の後に書く</text>
  <text x="12" y="513" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">PJ 運営</text>
  <text x="12" y="530" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どの段階でも使う</text>
  <rect x="150" y="502" width="92.1" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="159" y="521" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">図の棚卸し</text>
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
  <text x="12" y="597" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">学習</text>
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

**受ける物・渡す物**: 決まった相手は無い。どの段階でも開いて使う。

<!-- /diagram:o-01 -->

---

## 0. なぜ図が要るか

文章と表だけでは、次の 2 つが伝わらない。

1. **関係** — 外部 IF・未決・成果物のうち、何と何が繋がっているか
2. **立ち位置** — どの文書が何を決めるのか（先頭の立ち位置図）

---

## 1. 立ち位置図（実装済み）

図は、この頁の先頭の「文書の立ち位置」にある。

| | |
|---|---|
| ID | O-01 |
| 載せる文書 | 全部の文書 |
| 種類 | 段階の流れと、文書のまとまり |
| 手段 | インライン SVG |

**基準文書は「どう進めるか / どう作るか / 何を出すか」の 3 つの問いで割れている。** 重なっているように見えたら、どちらかに寄せること。

---

## 2. 5W2H による棚卸し

凡例 — 優先度 **★★** 1 月必須 / **★** 1 月に素案 / ☆ 2 月以降
状態 ✅ 実装済み / ⬜ 未着手

### Why — なぜ作るのか

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **Y-01** | **目標 120 億への道筋** | 既存 18 万 Lic の何割が移れば届くか。移行率 30 / 50 / 69 / 100% と目標線 | [ビジネスアーキテクチャ](architecture/01-business.md) | SVG（棒） | ★★ | **✅** |
| **Y-02** | **価格と業務範囲のポジショニング** | D365 3 プラン（公式価格）と GrowthNow・現状クラウド。価格未確認の製品は置かない | [ERP 入門「世の中の ERP と GrowthNow の差別化」](basics/06-erp-landscape.md) | SVG（散布） | ★★ | **✅** |
| Y-03 | 市場規模 | 233 万社 / 163 万社 / 7,000 万人の関係 | 企画書 | SVG（入れ子） | ★ | ⬜ |
| **Y-04** | **機能カバー範囲の比較** | D365 BC / GEN / GrowthNow を 22 領域で比較。未確認を未確認として示す | ERP 入門「世の中の ERP と GrowthNow の差別化」 | SVG（マトリクス） | ★★ | **✅** |
| **Y-05** | **業務の流れと人手が挟まっている箇所** | モノとカネ / ヒト / 経営の 3 本。工程の間の 10 箇所を、GrowthNow を入れる前と入れた後で対比 | ビジネスアーキテクチャ | SVG | ★★ | **✅** |
| **Y-06** | **事業の全体と、GrowthNow への道筋** | 顧客 3 種（既存の勤怠・経費・明細の利用企業 / 案件の取引先 / 新規）→ 入口の事業 4 つ（一回・人月）→ GrowthNow（月額）。道筋と売り方の目安も示す（表の下の補い） | ビジネスアーキテクチャ §1 | SVG | ★★ | **✅** |
| **Y-07** | **DX レベルの判定と入口への振り分け** | DX 推進指標の成熟度レベル 0〜5 と狙う範囲。設問のレベルで 4 つの入口に振り分ける案（表の下の補い） | [DX レベルの判定](architecture/17-dx-level.md) | SVG（判断の流れ） | ★★ | **✅** |
| **Y-08** | **最終的なターゲット** | 条件を入れ子の枠で絞る。一番内側の入口と訴求、どこから当たるかを示す（表の下の補い） | ビジネスアーキテクチャ §2 | SVG（入れ子） | ★★ | **✅** |

表の補い:

- 図 Y-06: AX マイグレーション・AX コンサルティングからの道筋と、既存顧客のアップセル（オーナー方針 2026-12-17）
- 図 Y-06: 案件の取引先の売り方の目安（置き換えは執筆者の読み、クロスセルはオーナーの見立て 2026-12-18）
- 図 Y-07: レベル 0〜1 は DX が進んでいない、2〜3 は既存システムの移行の対象、4〜5 は未決
- 図 Y-07: 戦略・体制の設問と IT システムの設問のレベルで、AX コンサルティング → AX マイグレーション / AX マイグレーション / AX コンサルティング / 既存システムの移行の 4 つに振り分ける案
- 図 Y-08: 入れ子の枠は、法人 233 万社 → 中小・年商 20 億円以上 → 製造・販売 → DX レベル 3 以下
- 図 Y-08: 一番内側をレベル 0〜1 / 2〜3 に分けて入口と訴求を示し、右にどこから当たるか（既存の利用企業 / 案件の取引先 / 新規）を置く

> **目標 120 億への道筋（図 Y-01）は、議論の道具として、移行率ごとの計算だけを描いてある。** @8,000 円を正当化する価値（Q-14）が未決のためである。
> 何割が移るかの見込みは、Q-14 が決まらないと描けない。旧 Q-13（移行対象か）は D-16 で決定した。

### What — 何を作るのか

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| T-01 | **製品全体像** | ブループリントの再描画 | 要件定義書 | SVG | ★★ | ⬜ |
| T-02 | スコープ境界 | 黄色 4 領域（対象）と対象外 | 要件定義書 | SVG | ★★ | ⬜ |
| T-03 | **外部 IF 関連図** | 内部 8 / 外部 11 / 商流 3 の接点 | 要件定義書 | SVG（必要なら JS で絞り込み） | ★★ | ⬜ |
| T-04 | ERP モジュール間のデータの流れ | 勤怠 → 給与 → 会計、経費 → AP | 要件定義書 | SVG | ★★ | ⬜ |
| T-05 | 概念データモデル | 主要エンティティと関連 | 概要設計書 | SVG（ER） | ★ | ⬜ |
| T-06 | **「全データ保有」と「アドオン拡張」の対立** | 両立方式の選択肢比較 | 概要設計書 | SVG | ★★ | ⬜ |

> **製品全体像（図 T-01）の優先度が高いのは、元の全体像が「画像 PDF の目視書き起こし」しかないためである。** 描き直して突き合わせる。

### ERP 入門シリーズの図

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **B-01** | **ERP が解くこと** | 1 回入力 → 各部門が同じデータを見る | [ERP 入門「ERP とは何か」](basics/01-erp-toha.md) | SVG | ★★ | **✅** |
| **B-02** | **会計への仕訳の出どころ** | 販売・生産・経費・給与 → GL。既存／新規の別つき | ERP 入門「ERP とは何か」 | SVG | ★★ | **✅** |
| **B-03** | **消費税と仕入税額控除** | 受け取った税 − 払った税 = 納付額 | [ERP 入門「インボイス制度と電子帳簿保存法」](basics/04-invoice-denchoho.md) | SVG | ★★ | **✅** |
| **B-04** | **生産管理の業務の流れ** | 部門別に、需要 → 計画 → 手配 → 製造 → 検査 → 出荷 → 原価。ずれを計画へ戻す | [ERP 入門「生産管理の業務」](basics/30-seisan-gyomu.md) | SVG | ★★ | **✅** |
| **B-05** | **生産形態と注文の位置** | 見込・受注・受注仕様組立・個別受注設計で、注文を受けてから作り始める位置が違う | ERP 入門「生産管理の業務」 | SVG | ★★ | **✅** |
| **B-06** | **生産管理システムの機能の全体図** | 4 段・14 機能と、中核の 5 機能。つながる相手 | [ERP 入門「生産管理システムに必要な機能」](basics/31-seisan-kinou.md) | SVG | ★★ | **✅** |
| **B-07** | **所要量計算（さかのぼり）** | 出荷日からリードタイム分だけ前に着手日・発注日が決まる | ERP 入門「生産管理システムに必要な機能」 | SVG | ★★ | **✅** |
| **B-08** | **製造指図の状態** | 計画の段階／現場で進行中／締め、の 3 区間 | ERP 入門「生産管理システムに必要な機能」 | SVG | ★★ | **✅** |
| **B-09** | **原価の流れ** | 材料費・労務費・間接費 → 仕掛品 → 製品 → 売上原価 | ERP 入門「生産管理システムに必要な機能」 | SVG | ★★ | **✅** |
| **B-10** | **業務フロー（26 工程・立場別）** | 9 つの立場 × 工程 1〜26。計画する・注文を受ける・手配する・作る・出荷する・締める。遅れたら順番を見直す | [ERP 入門「生産管理の業務フロー」](basics/32-seisan-flow.md) | SVG | ★★ | **✅** |
| **B-11** | **業務フロー 後半（立場別）** | 9 つの立場 × 工程 13〜26。作る・出荷する・締める。遅れたら順番を見直す | ERP 入門「生産管理の業務フロー」 | SVG | ★★ | 図 B-10 に統合 |
| **B-12** | **周期で見る 26 工程** | 月次・週次・日次・随時の 4 段。自分たちで決める周期と、外から来る仕事 | ERP 入門「生産管理の業務フロー」 | SVG | ★★ | **✅** |
| **B-13** | **メタデータハブの全体像** | 役割 3 つ × Connect・Enrich・Discover・Power Agents。カタログに入る 4 種類の情報。アイコン付き | [ERP 入門「メタデータハブ入門」](basics/60-metadata-hub.md) | SVG | ★★ | **✅** |
| **B-14** | **デモ: Claude Code が純売上高に答えるまで** | 質問 → スキル → 検索 → 認定テーブル → 参照リンクの見本の SQL → Athena → 根拠つきの回答。見送った候補 3 つ | ERP 入門「メタデータハブ入門」 | SVG | ★★ | **✅** |
| **B-15** | **エージェントのためのデータ基盤（AWS ブログ）** | データベース・分析・ビジネスの文脈の 3 分野の新機能を、一般提供・プレビュー・予定で色分け。下段に GrowthNow で当たる場所（筆者の考え） | [ERP 入門「エージェントのためのデータ基盤」](basics/61-agent-data-platform.md) | SVG | ★★ | **✅** |
| **B-16** | **所属の履歴と基準日** | 10/1 の発令で営業部から管理部へ移る例。基準日を渡すと、その日の所属が返る | [ERP 入門「マスタと履歴」](basics/03-master-rireki.md) | SVG | ★★ | **✅** |

### Who — 誰が

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| H-01 | **人と AI の分担** | 決める / 確かめる / 作る / 回す | PJ 運営ガイド | SVG | ★★ | ⬜ |
| **H-02** | **体制図（仮置き）** | 誰が何を決めるか。未決台帳の「決める人」との対応は Q-25 で決める。2026-12-17 は役割の箱だけを置き、担当はすべて未定（Q-25）。AI と仕組みの帯つき | PJ 運営ガイド §2.1 | SVG | ★★ | **✅** |
| H-03 | 顧客像 | ターゲット企業の規模・業種 | 企画書 | SVG | ★ | ⬜ |

> **体制図（図 H-02）は、実際の体制（Q-25）が埋まるまで箱だけの仮置きにする。** 現在、未決の「決める人」の多くがオーナーになっている。

### When — いつ

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **N-01** | **週次スケジュール（事前整理）** | 12/16〜1/29 を P1〜P6 の矢羽に分け、3 本の柱（企画・アーキ・インプリ）とオーナーの判断を週ごとに。柱の中の流れ・柱をまたぐ依存・判断の効き先を矢印で結ぶ。2 月の PJ 開始へ（D-10） | 事前整理の計画 | SVG | ★★ | **✅** |
| N-02 | 未決の期限分布 | 12/12 に 7 件、12/19 に 19 件、12/26 に 6 件 | 未決事項台帳 | SVG（棒） | ★ | ⬜ |
| N-03 | プロダクトロードマップ | MVP から先の順序 | 企画書 | SVG | ★ | ⬜ |

### Where — どこに

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **E-01** | **システム全体構成（AWS サービスレベル）** | 使うサービス、入口 2 系統、データの流れ 13 本。前提 8 件を仮置き（表の下の補い） | [インフラ構成](architecture/03-infrastructure.md) | SVG | ★★ | **✅** |
| E-02 | **ドキュメント配置** | MD 原本 → HTML / Word / PowerPoint | PJ 運営ガイド | SVG | ★★ | ⬜ |
| **E-05** | **ドキュメントの変換** | Markdown 原本 → HTML / Word / PowerPoint。書き出し方の未決つき | [インプリメント設計「ドキュメント生成」](implementation/06-docs-generation.md) | SVG | ★★ | **✅** |
| E-03 | マルチテナント分離方式の比較 | 完全分離 / 共有 / 中間 | 概要設計書 | SVG | ★★ | ⬜ |

表の補い:

- 図 E-01 は、サービス HUB・データ HUB（hub スキーマ）・Claude（D-11）・本番 AWS（D-12）・Docker / Ubuntu を含む

### How — どうやって

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| **O-01** | **ドキュメント立ち位置** | 本書 §1。入力と計画 → 事前整理で作る設計の文書 → 要件定義から先の文書、の流れと、どの段階でも使う文書。開いている文書だけを太い枠にする。文書の名前は各文書の管理の表から読む | 全部の文書 | SVG | ★★ | **✅** |
| O-02 | 開発プロセスとゲート | 7 フェーズと抜ける条件 | PJ 運営ガイド | SVG | ★★ | ⬜ |
| **E-04** | **前提とする構成** | 人 → Claude Code → GitHub → 本番 AWS・PoC Vercel（D-12）。手元の開発環境は Ubuntu と Docker（D-21） | [システムインプリメント設計](system-implementation-design.md) | SVG | ★★ | **✅** |
| O-03 | 3 層レビュー | L0 / L1 / L2 と致命軸 | PJ 運営ガイド | SVG | ★ | ⬜ |
| **O-04** | **顧客改修受付の仕組み** | 画面 → 受理 → CI → AI → 記録。安全の作りは頁の表 | [インプリメント設計「顧客からの改修受付」](implementation/07-change-intake.md) | SVG | ★★ | **✅** |
| **O-05** | **標準化の単位** | Claude Code の 12 の単位を、役割の 4 区分で並べる | [インプリメント設計「AI 駆動開発の環境」](implementation/01-claude-code.md) | SVG | ★★ | **✅** |
| **A-01** | **システムアーキテクチャ全体図** | 全体イメージ詳細（図 A-20）の「GrowthNow 本体」の段から絞った、アプリケーションの範囲の図。正本の所在と未決を示す（表の下の補い） | PJ 運営ガイド §1.2 / [アーキテクチャ全体像](architecture/00-overview.md) §1.2 | SVG | ★★ | **✅** |
| **A-02** | **モジュールの成熟度と欠けている連携** | 計画の根拠。アプリごとの出来上がりと、ほかのアプリとの連携 | [事前整理の計画](pre-project-plan.md) §2.4 | SVG | ★★ | **✅** |
| **A-03** | **製品構成（業務アプリと 2 つの HUB）** | 括り方と、2 つの HUB（サービス HUB・データ HUB）が持つもの | アーキテクチャ全体像 | draw.io → SVG | ★★ | 図 A-01 に統合 |
| **A-04** | **汎化したデータモデル（5 層 × 4 主題、ER 風）** | 63 件を層 × 主題の升目にまとめ、代表の名前で示す。参照の向きは線の端の形で示す（鳥の足 = 多）。ゴールデン / 共通コード / 共通トランザクション / 個別の仕分け | [データモデル](architecture/04-data.md) | SVG | ★★ | **✅** |
| **A-05** | **ゴールデンマスタの共通の型** | ID 台帳・版・関係・共通コード・アプリの属性の関係 | データモデル | SVG | ★★ | **✅** |
| **A-06** | **ゴールデンか個別かの判定** | 5 つの問いで 4 区分に振り分ける | データモデル | SVG | ★★ | **✅** |
| **A-07** | **データ管理の将来像** | 原本（GitHub）→ 反映（Actions）→ 意味の台帳（Glue Data Catalog）→ 使う側（人・Claude Code・AWS Context）と値の正本（Aurora） | [データの意味の管理](architecture/13-data-meaning.md) | SVG | ★★ | **✅** |
| **A-08** | **データモデルの 1 行がカタログでどう見えるか** | データモデルの列 → フォーム・用語集・参照リンク・リネージ | [データの意味の管理](architecture/13-data-meaning.md) | SVG | ★★ | **✅** |
| **A-09** | **データ管理の段階** | GitHub / AWS / Claude × データ管理の段階 1〜3 | [データの意味の管理](architecture/13-data-meaning.md) | SVG | ★★ | **✅** |
| **A-10** | **GrowthNow 専用の部品を作る流れ（案）** | 縦に人・AI（Claude Code）・ソリューション（GitHub・AWS）、横に 7 段階（依頼〜反映・還流・運用する）。各マスに使う製品・機能（表の下の補い） | [2 つのブループリントの読み方](architecture/09-blueprint-reading.md) §1・システムインプリメント設計 §2.2 | SVG | ★★ | **✅** |
| **A-11** | **知識のメタモデル（ER 風）** | 案件・要求・業務・用語・分類・アプリ・利用・エンティティ・属性・ルール・関連・決定・ADR の 13 個のつながり | AI 駆動開発の将来像 | SVG | ★★ | **✅** |
| **A-12** | **生成の流れ（9 手順）** | 人・GitHub・Claude Code・Actions の 4 レーン。始まりと終わり、承認の分かれ道、差し戻しと還流 | AI 駆動開発の将来像 | SVG | ★★ | **✅** |
| **A-13** | **Aurora・Glue への入口と経路（素案）** | 入口 5 つ（構造・リファレンス値・意味・業務の値・初期移行）。GitHub → Actions → OIDC → ECS の 1 回実行タスク → Aurora、Actions → Glue の API | [Aurora と Glue への反映](architecture/16-aurora-glue.md) | SVG | ★★ | **✅** |
| **A-14** | **スキーマ変更を反映する順番（素案）** | 人・Actions・Aurora・Glue × PR・開発・検証・本番・点検。下段に拡張 → 移行 → 縮約 | [Aurora と Glue への反映](architecture/16-aurora-glue.md) | SVG | ★★ | **✅** |
| **A-15** | **どこで何を管理するか** | 置き場所（製品共通・ハブ・各アプリ・ハブの外）× 区分。ハブの中にゴールデン・共通コード・共通トランザクション | [エンティティの一覧](architecture/14-entity-list.md) | SVG | ★★ | **✅** |
| **A-16** | **サービス HUB 案 A（今のハブを広げる）** | アプリ → 同期 API → ハブサービスのモジュール（在庫・マスタ・仕訳ゲートウェイ・採番・連結）→ Aurora 1 クラスタ。止まったときと強みは [サービス HUB の作り方](architecture/12-service-hub.md) §2 の表 | [サービス HUB の作り方](architecture/12-service-hub.md) | SVG | ★★ | **✅** |
| **A-17** | **サービス HUB 案 B（共通ごとにサービスに分け、入口を置く）** | アプリと外部 → API の入口 → 共通サービス 5〜6 → イベントの通り道 → サービスごとのスキーマ。サービス HUB 案 A（図 A-16）と同じ骨格 | [サービス HUB の作り方](architecture/12-service-hub.md) | SVG | ★★ | **✅** |
| **A-18** | **取引の時間の線引き** | 取引 23 件のうち 22 件を、許容する遅れ 4 段（即時・分・時間・日次以降）に並べる。方式（同期 API・イベント・定時）を対応づけ、線の位置は案（表の下の補い） | [取引の仕分けと項目](architecture/15-transaction-items.md) | SVG | ★★ | **✅** |
| **A-19** | **システム構成のレイヤー** | 7 層 + 入口バー + 横断 3 帯。同期は入口を通る・アプリは自分のスキーマだけ・仕訳はゲートウェイ 1 経路を線で示す | [システム構成](architecture/02-system.md) | SVG | ★★ | **✅** |
| **A-20** | **GrowthNow 全体イメージ詳細（素案）** | 誰に・何を・どう作り・何で稼ぐかを、6 段と右列の数字で 1 画面に収める。横に並べる版と縦に並べる版があり、頁のボタンで切り替える。技術のアイコンとつながりを付けた。図は目指す構成（表の下の補い） | アーキテクチャ全体像 §1.1・PJ 運営ガイド §1.1・事前整理の計画 §2.2 | SVG | ★★ | **✅** |
| **A-21** | **同期 API の技術（候補）** | 呼ぶ側 → 呼び方 → 認証 → 入口 → 業務アプリ → アプリからハブ → DB の 7 段に、推し・仮置き・候補を並べる。どの技術でも決める API の約束 6 点は名前だけを載せ、中身は [サービス HUB の作り方](architecture/12-service-hub.md) §4 の表 | [サービス HUB の作り方](architecture/12-service-hub.md) | SVG | ★★ | **✅** |
| **A-22** | **取引テーブルの汎化（素案）** | 上ほど汎化（取引ヘッダ・明細を 7W2H の列で）、中は 4 種（約定・移動・金銭・記録）、下は各アプリの個別テーブル 18 件。受注に 7W2H を当てた例は図の下の表 | [取引の仕分けと項目](architecture/15-transaction-items.md) | SVG | ★★ | **✅** |
| **A-23** | **サービス HUB とデータ HUB** | オーナーのイメージ。アプリ同士は直接つながずサービス HUB（SCM と取引の共通・中継）を通し、確定した取引とマスタは時間・日次でデータ HUB（唯一の正式データ）へ。P2P 21 本とハブ 7 本の比較つき | [データの置き場所と管理](architecture/05-data-future.md) | SVG | ★★ | **✅** |
| **A-24** | **ラインの素案（元の図）** | AI の自動ループを、両端を楕円の弧でつないだトラック型で描く。本番環境の操作は人へ回す例外（表の下の補い） | 2 つのブループリントの読み方 §2 | SVG | ★★ | **✅** |
| **A-25** | **環境のデータが回る流れ（直近の形。案）** | 作る流れ（IaC のコード → PR と検査 → Actions の反映 → AWS の環境）と、読む流れ（環境のデータ → Claude Code・AWS Ops Agent が読み取りで調べて案を出す → 人が判断）。直すのは IaC の PR、復旧の操作は人が承認したものだけ | [環境のコード化と、運用保守の AI との協業](architecture/11-env-and-operation.md) §1 | SVG（フロー） | ★ | **✅** |
| **A-26** | **3 つのエージェントチームと人の関門（案）** | 要件定義・設計・実装のチームと、間の関門 3 つ（要件の承認・設計の承認・受入）。チーム間はファイルとタグで渡す（表の下の補い） | [インプリメント設計「エージェントチームとハーネス」](implementation/08-agent-teams.md) | SVG | ★★ | **✅** |
| **A-27** | **BDD のループ（案）** | 読む → テストの仕様（設計で決めた単体テスト仕様）を読む → テストを先に書く → 実装 → 回す → AI のレビュー → E2E とエビデンス → 人の受入。落ちたら戻る・人を呼んで止める・ループの外で守る | [インプリメント設計「BDD のループ」](implementation/09-bdd-loop.md)・インプリメント設計「エージェントチームとハーネス」 | SVG | ★★ | **✅** |
| **A-28** | **GitHub のリポジトリと AWS の置き場所（案）** | 案件ごとのアプリとインフラの 2 つのリポジトリ、共通のハーネスと知識、Projects、AWS の置き場所（表の下の補い） | インプリメント設計「案件のリポジトリと AWS」 | SVG | ★★ | **✅** |
| **A-29** | **設計書のつながり（案）** | 要望 → 業務要件 → 機能 → 画面・API・バッチ・外部 IF → エンティティ、要件 → シナリオ → テスト。ID と外部キーでつなぎ、切れていないかを検査する | インプリメント設計「設計チーム」 | SVG | ★★ | **✅** |
| **A-30** | **要件定義チーム（案）** | PMBOK 第 8 版の領域から引いた 6 担当と、SIer の要件定義に固有の 4 担当（業務要件・システム要件の機能・非機能・構成）。入力（RFP と議事録などを MCP で読む）・出すもの 12 種と RFP 項目一覧・入力の整理表・問合せ一覧・要件の承認 | インプリメント設計「要件定義チーム」 | SVG | ★★ | **✅** |
| **A-31** | **設計チーム（案）** | 特許庁の設計書関連図・C4 モデル・arc42 から引いた 6 担当と BDD の 2 担当・単体テスト仕様の担当（test-designer）、ID のつながりの検査。書く順・出すもの・設計の承認 | インプリメント設計「設計チーム」 | SVG | ★★ | **✅** |
| **A-32** | **ハーネスの部品と hooks（案）** | 汎用版のリポジトリ（写して同期する）・アプリのリポジトリ・各人の手元に置くものと、hooks H1〜H13 がセッションのどの時点で効くか | インプリメント設計「ハーネスの部品」 | SVG | ★★ | **✅** |
| **A-33** | **案件の種別とチーム** | PJ 管理チームが種別を確定し、マイグレか混在のときだけマイグレのチーム（現行の解析・非互換と変換の材料の 2 担当）を呼ぶ。データ移行は別の印で決め、移行手順書は全種別で作る。主と副の決め方と受入 | インプリメント設計「マイグレーションのチーム」 | SVG | ★★ | **✅** |
| **A-34** | **現新比較（案）** | 同じ入力を現行と新に流し、揺れる値を伏せて 8 観点で比べ、差を一致・許容・意図・不一致に分ける。golden master は AI が直せない | インプリメント設計「マイグレーションのチーム」 | SVG | ★★ | **✅** |
| **A-35** | **DB の設計から DDL とマイグレーションまで（案）** | エンティティ定義の YAML → 生成器 → あるべき姿の DDL → Actions が次の版のマイグレーションを PR に足す → 検査・人の承認・反映。差分から作れないもの | インプリメント設計「設計チーム」 | SVG | ★★ | **✅** |
| **A-36** | **いまの汎用版の形** | 実装のループ・1 機能の周り・工場を良くする周りの 3 つの輪と、設備・知識・人の関わり方（表の下の補い） | AI 駆動開発の将来像 §2・システムインプリメント設計 §2 | SVG | ★★ | **✅** |
| **A-37** | **知識を AWS Glue へ渡す仕組み（将来の形）** | GitHub の知識 → 検査 → 人の承認 → Actions → Glue Data Catalog → 次の案件が検索して読む → 使った結果で原本を直す（表の下の補い） | AI 駆動開発の将来像 §3.4 | SVG | ★★ | **✅** |
| **A-38** | **将来の形（案）** | 図 A-36 と同じ配置・同じ 3 つの輪のまま、知識の置き場所を AWS の知識ベース（Glue Data Catalog・S3・Aurora）へ寄せる。変わる所だけを青で示す（表の下の補い） | AI 駆動開発の将来像 §2（図 A-36 と切り替え） | SVG | ★★ | **✅** |
| **O-07** | **開発のループ** | 誰が・いつ・どこで・何を使って。外側＝案件の周回／内側＝やり直しの周回 | PJ 運営ガイド | SVG | ★★ | **✅** |
| **O-08** | **標準化の 2 軸** | 開発環境（直せる）とプロダクト（直せない）の対比 | [インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md) | SVG | ★★ | **✅** |
| **O-09** | **インプリメント設計の親とサブ** | 親 1 本とサブ設計 10 本（ツールと内容の設計 9 本を 3 つのまとまりで、知見集 1 本は AI 駆動開発のまとまりに）。扱う仕組みの ID つき | システムインプリメント設計 | SVG | ★★ | **✅** |
| O-06 | 仕組み 35 項目の受け持ち | 汎用版・製品の側・専用の部品のどれが受け持つかの分布 | システムインプリメント設計 §4.2 | SVG（ヒートマップ） | ★ | ⬜ |
| **R-03** | **フェーズ × 成果物** | 横軸=フェーズ / 縦軸=成果物の系統 / 矢印=依存。束ね方と紐づきを統合 | 成果物一覧 | SVG | ★★ | **✅** |

表の補い:

- 図 A-01 に載るもの: 入口・業務アプリ・2 つの HUB（サービス HUB / データ HUB）・分析と横断 3 帯
- 図 A-10（GrowthNow 専用の部品を作る流れ）
   - IaC は、③ で書き、④ で差分を見て、⑥ で AWS の環境へ反映する
   - ⑦ 運用するでは、AWS Ops Agent と Claude Code が読み取りで調べる。人が判断・承認し、Issue と改善の PR が次の依頼になる
   - 最下段に各段階で扱うものを 1 語ずつ置く（細目は [2 つのブループリントの読み方](architecture/09-blueprint-reading.md) §1 の表）
   - 人と製品（Claude Code・GitHub・Actions・AWS）のアイコンを付ける
- 図 A-18: 取引のうち TR-52 は、他のアプリに出ないため注記にする
- 図 A-20 の 6 段: ユーザー企業・AX 化・本体（業務アプリ・サービス HUB・データ HUB・分析・横断）・作り方（データモデルと AI 駆動開発）・環境・請負・受託
- 図 A-20 の作り方の段には、データモデルの 5 段 × 4 列の表と AI 駆動開発の輪がある。右の列の収益源には、出どころの段の番号を付けた。図の補いと未決は[アーキテクチャ全体像](architecture/00-overview.md) §1.3 の表
- 図 A-24（ラインの素案）
   - ループの順: 投入口 → 設計 → 開発 → テスト → リリース → 段階反映 → 打鍵 → 運用 → 投入口。工程の間は AI が承認する
   - 設計で IaC も作り、リリースで IaC とアプリを反映する。運用・監視は AWS Ops Agent が調べてチケットにする
   - ループの内側に「作る → AI のレビュー → AI の承認／差し戻し」と、例外だけ人へ呼ぶ枠を置く
   - 上段は人の仕事（知識ベースの整理・仕様と事業・例外の判断・打鍵の結果の確認）
   - 左は知識ベース（AWS: S3・Glue Data Catalog・Aurora のアイコン）と、そこから投入口へ読む線
   - 下段は、設計・開発・テスト・リリースから実行の記録へ向かう矢印と、Actions × Claude Code の集計 → 改善案の PR → 人が取り込むループ
   - いちばん下に、全工程で使う土台（ハーネス・GitHub・Claude Code など 10 個）を置く
   - 知識の種類・土台の使い方・例外の一覧は [2 つのブループリントの読み方](architecture/09-blueprint-reading.md) §2、[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) §2・§5
- 図 A-26: 下にハーネス・GitHub（案件ごとにアプリとインフラの 2 つ）・AWS の帯を置く。マイグレのときに呼ぶチームは図 A-33
- 図 A-28
   - 2 つのリポジトリは、置き場所・タグ・承認・2 つをまたぐ決まりを示す
   - 共通のハーネスと知識は、案件のメンバーは触らない
   - ほかに Projects 1 枚と、AWS の検証環境・エビデンス・仕様のカタログを置く
- 図 A-36・A-38: 元は `tools/visual/erp_figs_now.py` の 1 つの関数で、2 枚の配置と輪は必ず同じになる。頁の絵が元とずれるか、実績の数や進み具合の印が入ると、`tools/visual/test_now.py` が止める
- 図 A-37: 原本は GitHub、Glue は反映先の案で描いた（原本の置き場所は未決。定義の分は N7）。S3 に置くのは、過去の案件の資料と、AWS から引く知識の本文で、図 A-38 と同じ

### How much — いくら

| ID | 図 | 伝えること | 載せる文書 | 手段 | 優先 | 状態 |
|---|---|---|---|---|---|---|
| M-01 | 価格比較 | D365 @20,000 / 現状 @400 / GrowthNow @8,000 | 企画書 | SVG（棒） | ★★ | ⬜（価格と業務範囲のポジショニング〈図 Y-02〉が同じ内容を扱うため、作るかは未定） |
| M-02 | 収益モデル | ライセンス / 初期移行 / 受託 / コンサルの構成 | 企画書 | SVG | ★ | ⬜ |
| M-03 | 開発費と回収 | 投資とリターンの時系列 | 企画書 | SVG | ★ | ⬜ |

---

## 3. 集計

| 観点 | 件数 | うち ★★ |
|---|---|---|
| Why | 8 | 7 |
| What | 6 | 5 |
| Who | 3 | 2 |
| When | 3 | 1 |
| Where | 4 | 4 |
| How | 48 | 45 |
| How much | 3 | 1 |
| ERP 入門シリーズ | 15 | 15 |
| **合計** | **90** | **80** |

**実装済みは 71 件**、**残り 19 件**。★★ 80 件のうち 70 件が実装済み。

実装済みの図:

- A-01・A-02・A-04〜A-38
- B-01〜B-10・B-12〜B-16
- E-01・E-04・E-05
- H-02 / N-01 / R-03
- O-01・O-04・O-05・O-07・O-08・O-09
- Y-01・Y-02・Y-04・Y-05・Y-06・Y-07・Y-08

---

## 4. 作る順

| 順 | 図 | 理由 |
|---|---|---|
| 第 1 | ドキュメント立ち位置（図 O-01）✅ / **製品全体像（図 T-01）** / **人と AI の分担（図 H-01）** | 読み手が迷わないための土台。製品全体像は、唯一の全体像が目視書き起こしのため |
| 第 2 | **外部 IF 関連図（図 T-03）** / ERP モジュール間のデータの流れ（図 T-04） / **ドキュメント配置（図 E-02）** / 開発プロセスとゲート（図 O-02） | 要件定義の本体に要る |
| 第 3 | 「全データ保有」と「アドオン拡張」の対立（図 T-06） / システム全体構成（図 E-01）✅ / マルチテナント分離方式の比較（図 E-03） / 顧客改修受付の仕組み（図 O-04）✅ / 標準化の単位（図 O-05）✅ | 概要設計に要る |
| 第 4 | 目標 120 億への道筋（図 Y-01）✅ / 価格と業務範囲のポジショニング（図 Y-02）✅ / 価格比較（図 M-01） | 投資判断資料。未決の Q-14（@8,000 円を正当化する価値）が決まってから（旧 Q-13 は D-16 で決定） |
| 第 5 | 残り | — |

---

## 5. 表現手段の使い分け

| 手段 | 使う場面 | 注意 |
|---|---|---|
| **インライン SVG** | 既定。構造・流れ・比較 | 配色は CSS 変数（`var(--text)` 等）でテーマに追従させる |
| JavaScript | 絞り込み・切り替えが要るもの（外部 IF 関連図〈図 T-03〉等） | **外部 CDN を使わない**。素の DOM 操作で書く |
| Markdown の表 | 一覧・集計 | 関係を表すのには向かない |
| 生成スクリプト（SVG） | インフラ構成（システム全体構成。図 E-01） | ほかの図と同じ部品で描き、線の端や字の重なりを機械で確かめられる |

### 文字で図を描かない

**囲み罫線や矢印で作る「文字の図」は使わない。** 視認性が低く、折り返しで崩れ、検索もできないためである。

| 用途 | 使うもの |
|---|---|
| 関係・流れ・比較 | **SVG** |
| ディレクトリ構成 | コードブロック（これは図ではなく構造の列挙） |
| 式・コマンド | コードブロック |

### リンクは必ずクリックできる形にする

| 書き方 | 結果 |
|---|---|
| `[表示文字](URL)` | ✅ クリックできる |
| URL をコードスパンに入れる | ❌ クリックできない |
| 裸の URL | ❌ クリックできない |
| 全角 `【表示文字】(URL)` | ❌ **リンクにならない** |

公開前の機械の検査（L0 の検査 H）が、この 3 つを警告する。

### 種別は形で表す

何がアプリで何がデータかを形で区別する。

| 種別 | 形 |
|---|---|
| アプリ | 四角 |
| 画面 | 窓の枠（上に帯） |
| データベース | 円柱 |
| ストレージ | フォルダ |
| API | 四角と左右の端子 |
| イベント・キュー | 横向きの円柱 |
| バッチ | 縁が二重の四角 |
| 外部システム | 両端に二重の縦線 |

### 図は拡大できる

各図の右上の「⤢ 拡大」ボタン（または図そのもの）をクリックすると全画面表示になり、＋／−／等倍で倍率を変えられる（Esc または背景クリックで閉じる）。

### 形と色の使い分け

「どこで動くか」を形で区別する。

| 対象 | 形 |
|---|---|
| 手元（ローカル端末） | 見出しの付いた帯 |
| 繰り返す工程 | 左から右の工程と、**前へ戻る線**（直線だけだと「終わる」と言ってしまう） |
| クラウド | 見出しの付いた帯か枠 |
| 文書 | **書類の形**（下辺が波打つ） |
| 文書群 | 書類を**重ねる** |
| 担い手 | 箱か帯の見出しに**アイコン**（人・製品のロゴ） |

アイコンは頁の中に埋め込む（外部アセットを読まない方針のため）。

### 書き方の決まり

1. `<svg viewBox="...">` を**行頭から**書く（生成器が素通しする条件）
2. `role="img"` と `aria-label` を付ける
3. `style="width:100%;height:auto;max-width:NNNpx"` で横はみ出しを防ぐ
4. 色は `var(--text)` `var(--muted)` `var(--border)` `var(--bg2)` `var(--bg3)` `var(--accent)` を使う
5. 強調だけ固定色を使ってよい（締切の赤、未決の橙）

---

## 関連

- [PJ 運営ガイド](pj-operation-guide.md)
- [システムインプリメント設計](system-implementation-design.md)
- [未決事項台帳](open-questions.md)
- [成果物一覧](requirements-deliverables.md)
