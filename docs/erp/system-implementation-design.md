# システムインプリメント設計（AI 駆動開発の標準化）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 方式設計（親・v0.2 素案）。詳細は [サブ設計 10 本](implementation/index.html) |
| 文書 ID | **AI-00** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3・E-5 |
| 更新日 | 2026-12-16 |
| 対象 | AI 駆動開発で案件を実装するための仕組み一式 |
| 前提 | Claude Code × GitHub（`gh` 操作） / 本番は AWS、PoC 段階は Vercel（D-12） / 開発環境は Ubuntu と Docker（D-21） |
| 履歴・確認事項 | [改版履歴](revision-history.md) ・ [確認事項一覧](verification-items.md) ・ [未決事項台帳](open-questions.md) |
| 関連 | [PJ 運営ガイド](pj-operation-guide.md) / [未決事項台帳](open-questions.md) |

---

## 0. このドキュメントの方針

**既存の仕組みを正解と置かずに書く。** 手元の Skill 群は組織運営（日次配信・ダッシュボード・レポート）に寄っており、**案件を実装する工程はほとんど埋まっていない**。そこで、**目指す姿**（§2）→ **必要な仕組み**（§3）→ **実測での突き合わせ**（§4）→ **作る順**（§7）の順に書く。

**本書は親だ。** 目指す姿・必要な仕組み・現状・作る順・完了判定だけを持ち、ツール（Claude Code・GitHub・AWS）や内容（製品の標準・文書の書き出し・改修受付）ごとの設計は [サブ設計](implementation/index.html)（§5）に置く。

---

### 文書の立ち位置

左から右へ段階が進む。矢印は、枠の中の文書をまとめて次へ渡す流れ。太い枠がこの文書で、ほかの文書は名前を押すと開く。

<!-- diagram:o-01 -->

<svg viewBox="0 -28 1084 690" role="img" aria-label="文書の立ち位置。左から、入力と計画、事前整理で作る設計の文書、要件定義から先の文書。下はどの段階でも使う文書。太い枠がこの文書" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;font-family:inherit">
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
  <rect x="226" y="248" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="267" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">システムインプリメント設計</text>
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

**受ける物**: [事前整理の計画](pre-project-plan.md)。**渡す物**: サブの 10 本（図の「システムインプリメント設計」の下）。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」「E-5 AI 駆動開発標準」。

<!-- /diagram:o-01 -->


**基準文書は「どう進めるか / どう作るか / 何を出すか」の 3 つの問いで割れている。**
本書は「どう作るか」にあたる。必要な図の一覧は[図の棚卸し](diagram-inventory.md)を参照すること。

---

## 1. 前提とする構成

<!-- diagram:e-04 -->

<svg viewBox="0 0 900 610" role="img" aria-label="前提とする構成。手元のローカル端末でオーナーが決め Claude Code が作り、クラウドの GitHub で回し、本番は AWS、PoC 段階は Vercel の実行環境に載せる（D-12）。手元の開発環境は Ubuntu と Docker（D-21）。" style="width:100%;height:auto;min-width:min(100%,738px);max-width:900px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arS" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAS" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWS" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNS" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shS" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlS" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <rect x="20" y="26" width="860" height="196" rx="18" fill="url(#gAS)" stroke="var(--border2)" stroke-width="1.6" stroke-dasharray="7 5"/>
  <circle cx="52" cy="52" r="16" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.88" stroke-linejoin="round"><rect x="45.452799999999996" y="45.452799999999996" width="13.0944" height="9.1264" rx="1.3888"/><path d="M42.873599999999996,57.1584 H61.126400000000004 l-1.5872,2.5792 H44.4608 Z"/></g>
  <text x="76" y="51" font-size="12.5" font-weight="700" fill="var(--text)">手元（ローカル端末）</text>
  <text x="76" y="67" font-size="10.5" fill="var(--muted)">オーナーの PC。ここで対話し、ここで AI が動く。開発環境は Ubuntu と Docker（D-21）</text>
  <rect x="44" y="90" width="230" height="112" rx="13" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2" filter="url(#shS)"/>
  <circle cx="78" cy="128" r="19" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.59" stroke-linecap="round"><circle cx="78" cy="123.0524" r="4.0052"/><path d="M70.6964,136.4816 a7.303599999999999,6.832399999999999 0 0 1 14.607199999999999,0"/></g>
  <text x="108" y="123" font-size="14.5" font-weight="700" fill="var(--text)">オーナー</text>
  <text x="108" y="143" font-size="11" fill="var(--muted)">人 — 決める・確かめる</text>
  <text x="68" y="174" font-size="10.5" fill="var(--muted)">範囲 / 優先順位 / 受入判定</text>
  <line x1="282" y1="146" x2="316" y2="146" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#arAS)"/>
  <text x="299" y="136" text-anchor="middle" font-size="9.5" fill="var(--muted)">依頼</text>
  <rect x="324" y="90" width="532" height="112" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2" filter="url(#shS)"/>
  <circle cx="358" cy="128" r="19" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.12" stroke-linecap="round"><circle cx="358" cy="128" r="7.303599999999999"/><path d="M350.6964,128 h14.607199999999999"/><path d="M358,120.6964 v14.607199999999999"/><circle cx="358" cy="128" r="2.1203999999999996" fill="var(--accent)" stroke="none"/></g>
  <text x="388" y="123" font-size="14.5" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="388" y="143" font-size="11" fill="var(--muted)">AI — 作る（調査・設計・実装・文書・図）</text>
  <rect x="348" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="1.98" stroke-linejoin="round"><path d="M359.28,157.2 h7.48 l3.96,3.96 v13.64 h-11.440000000000001 Z"/><path d="M361.92,166.44 h6.16"/><path d="M361.92,169.96 h6.16"/></g>
  <text x="404" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Skill</text>
  <rect x="450" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="2.42" stroke-linecap="round"><circle cx="467" cy="161.38" r="3.74"/><path d="M460.18,173.92 a6.82,6.38 0 0 1 13.64,0"/></g>
  <text x="506" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Subagent</text>
  <rect x="552" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="1.98" stroke-linejoin="round"><path d="M569,157.2 l6.82,2.8600000000000003 v5.5 a9.9,9.9 0 0 1 -6.82,9.24 a9.9,9.9 0 0 1 -6.82,-9.24 v-5.5 Z"/></g>
  <text x="608" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Rules</text>
  <rect x="654" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="1.98"><ellipse cx="671" cy="160.5" rx="7.260000000000001" ry="2.8600000000000003"/><path d="M663.74,160.5 v11.0 a7.260000000000001,2.8600000000000003 0 0 0 14.520000000000001,0 v-11.0"/><path d="M663.74,166 a7.260000000000001,2.8600000000000003 0 0 0 14.520000000000001,0"/></g>
  <text x="710" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Memory</text>
  <rect x="756" y="144" width="94" height="44" rx="9" fill="var(--bg3)" stroke="var(--border2)"/>
  <g fill="none" stroke="var(--accent)" stroke-width="1.98" stroke-linecap="round"><path d="M767.5,158.3 v5.5 a5.5,5.5 0 0 0 11.0,0 v-5.5"/><path d="M770.58,156.76 v3.3"/><path d="M775.42,156.76 v3.3"/><path d="M773,169.3 v5.5"/></g>
  <text x="812" y="170" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">MCP</text>
  <line x1="450" y1="222" x2="450" y2="254" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arS)"/>
  <text x="462" y="244" font-size="10.5" fill="var(--muted)">gh コマンドで送る</text>
  <path d="M20,52 a16,16 0 0,1 2,-31 a22,22 0 0,1 41,-6 a17,17 0 0,1 20,17 a15,15 0 0,1 -3,20 Z" transform="translate(-13.6,245.5) scale(9.0909,3.1250)" fill="color-mix(in srgb,var(--ok) 8%,var(--bg2))" stroke="var(--ok)" stroke-width="2" vector-effect="non-scaling-stroke" filter="url(#shlS)"/>
  <circle cx="300" cy="318" r="21" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="2.47" stroke-linecap="round"><circle cx="293.49" cy="310.839" r="2.9946"/><circle cx="293.49" cy="326.0724" r="2.9946"/><circle cx="307.5516" cy="310.839" r="2.9946"/><path d="M293.49,313.8336 V323.0778"/><path d="M307.5516,313.8336 v4.1664 a5.859,5.859 0 0 1 -5.859,5.859 h-2.3436"/></g>
  <text x="334" y="312" font-size="15" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="334" y="331" font-size="10.5" fill="var(--muted)">クラウド / ソース管理・自動実行</text>
  <rect x="480" y="300" width="66" height="26" rx="13" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)"/>
  <text x="513" y="317" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">Issue</text>
  <rect x="554" y="300" width="66" height="26" rx="13" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)"/>
  <text x="587" y="317" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">PR</text>
  <rect x="628" y="300" width="66" height="26" rx="13" fill="color-mix(in srgb,var(--ok) 14%,transparent)" stroke="var(--ok)"/>
  <text x="661" y="317" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">Actions</text>
  <text x="480" y="350" font-size="10" fill="var(--muted)">画面操作に依存しない。AI も同じ経路で触れる</text>
  <line x1="450" y1="404" x2="450" y2="436" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#arS)"/>
  <text x="462" y="426" font-size="10.5" fill="var(--muted)">デプロイ</text>
  <path d="M20,52 a16,16 0 0,1 2,-31 a22,22 0 0,1 41,-6 a17,17 0 0,1 20,17 a15,15 0 0,1 -3,20 Z" transform="translate(-13.6,427.5) scale(9.0909,3.1250)" fill="color-mix(in srgb,var(--info) 8%,var(--bg2))" stroke="var(--info)" stroke-width="2" vector-effect="non-scaling-stroke" filter="url(#shlS)"/>
  <text x="450" y="478" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--text)">実行環境（クラウド）</text>
  <rect x="224" y="492" width="180" height="62" rx="12" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6" filter="url(#shS)"/>
  <circle cx="256" cy="523" r="17" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.79"><rect x="247.7788" y="514.3572" width="16.4424" height="4.426799999999999" rx="1.1594"/><circle cx="250.5192" cy="516.5706" r="0.7378" fill="var(--info)" stroke="none"/><rect x="247.7788" y="520.6812000000001" width="16.4424" height="4.426799999999999" rx="1.1594"/><circle cx="250.5192" cy="522.8946000000001" r="0.7378" fill="var(--info)" stroke="none"/><rect x="247.7788" y="527.0052000000001" width="16.4424" height="4.426799999999999" rx="1.1594"/><circle cx="250.5192" cy="529.2186" r="0.7378" fill="var(--info)" stroke="none"/></g>
  <text x="282" y="517" font-size="13.5" font-weight="700" fill="var(--text)">AWS</text>
  <text x="282" y="535" font-size="9.5" fill="var(--muted)">本番（D-12）・基幹データ</text>
  <rect x="496" y="492" width="180" height="62" rx="12" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6" filter="url(#shS)"/>
  <circle cx="528" cy="523" r="17" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.90" stroke-linecap="round"><path d="M522.73,515.622 v5.27 a5.27,5.27 0 0 0 10.54,0 v-5.27"/><path d="M525.6812,514.1464 v3.1619999999999995"/><path d="M530.3188,514.1464 v3.1619999999999995"/><path d="M528,526.162 v5.27"/></g>
  <text x="554" y="517" font-size="13.5" font-weight="700" fill="var(--text)">Vercel</text>
  <text x="554" y="535" font-size="9.5" fill="var(--muted)">PoC 段階（D-12）・画面</text>
  <text x="450" y="528" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--muted)">＋</text>
  <text x="450" y="574" text-anchor="middle" font-size="10.5" fill="var(--warn)">本番は AWS、PoC 段階は Vercel（D-12）。PoC から本番へ移す扱いと、Vercel を扱う標準は未整備</text>
</svg>

<!-- /diagram:e-04 -->



---

## 2. 目指す姿 — 業務とデータの知識から、データモデルとアプリ構成を作る

**何を作りたいかは [AI 駆動開発の将来像](architecture/06-ai-driven-future.md) にある。** 本節はその要約と、同書の部品を本書の仕組み（§3 の L-NN / X-NN）とサブ設計に割り当てた表だ。**過去の受託開発・SES の業務知識**も Claude Code で使う（§2.3 の K9）。

近い将来の姿は、**AI の自動ループで回すソフトウェアファクトリー**だ（AI 駆動開発の将来像 §2.2、GrowthNow のソフトウェアファクトリー（図 A-24））。工程ごとのレビュー・差し戻し・承認も基本は AI が行い、AI が設計 → 開発 → テスト → リリース → 打鍵 → 運用を回す。人は知識ベースの整理（過去案件・AI の改善案のチェック）・次のアプリの仕様と事業・打鍵の結果の確認・例外の判断を受け持つ。開発の仕方の知識は K10（案）とし、X-09（記録と学習）を、AI が PR・Issue・Actions の結果を定期に集計して改善案を出す仕組みの入力に使う案だ。**人へ回す例外の範囲（N33）など、どれも未決だ。**

### 2.1 いまと目指す形

| | いま（2026-12-16） | 目指す形 |
|---|---|---|
| 入力 | 人の頭の中と、既存のアーキテクチャ文書（アーキテクチャ全体像〜AI 駆動開発の将来像） | `knowledge/` の**項目に分かれた知識**（K1〜K9）+ 案件の入力（Issue） |
| データモデル | 人と Claude Code が対話で書く（[データモデル](architecture/04-data.md)の 63 行） | Claude Code が台帳の差分として**提案**し、人が決める |
| 確かめ方 | L2 の独立レビュー | 機械検査 V1〜V8 + L2 + 人の承認（CODEOWNERS） |
| 次の案件 | 文書を読み直す | **承認済みの知識をそのまま読む**（還流） |
| 過去の案件 | 人の記憶に残るだけ | 顧客を特定できない形にして K9 として読ませる（**使ってよい範囲は未決。N31**） |

**AI に任せるのは提案まで**だ。区分の確定、未決の決定、main へのマージ、知識の削除は人が持つ（AI 駆動開発の将来像 §1.2）。

### 2.2 ブループリント — 7 段階と、本書の仕組み

**図 A-10** AI 駆動開発のブループリント（AI 駆動開発の将来像 §2 と同じ図）

<!-- diagram:a-10 -->

<svg viewBox="0 0 1460 1032" role="img" aria-label="AI 駆動開発のブループリント。縦に観点（人・AI＝Claude Code・ソリューション＝GitHub と AWS）、横に段階（1 依頼する、2 知識を読む、3 作る、4 確かめる、5 決める、6 反映・還流、7 運用する）を取った表。PM が Issue に書き、Skill が Issue と knowledge/ を読み、Subagent がデータモデル案と構成案を作り PR を出す。Actions が検査 V1〜V8 と L2 を走らせ、人が結果を読んで承認するか差し戻す。差し戻しは AI が直して同じ PR に push する。承認はルールセットと CODEOWNERS で必須にし、main にマージされた差分が knowledge/ に還流して次の案件で読まれる。Subagent は構成と一緒に IaC も書き、Actions が IaC の差分を出し、承認されたものを AWS の環境へ反映する（検証環境から）。7 運用するでは、AWS Ops Agent と Claude Code が CloudWatch・CloudTrail などの環境のデータを読み取りで読み、障害の原因と予防策を出して人へ結果を返し、Issue と IaC・コードの改善の PR にする（次の 1 の依頼になる）。人は原因を判断し、環境の操作を 1 件ずつ承認する。AWS（Glue Data Catalog の検索、AWS の環境、Aurora への DDL 適用とカタログ同期、運用の AWS）は G3 から点線で示す。最下段は各段階で扱うもの（オブジェクト）。1 は Issue とテンプレート、2 は knowledge/ の YAML（業務・台帳・判定・標準・決定）と CLAUDE.md、3 は台帳の差分 entities-diff.yaml・ER 図・DDL 案・arch.md と adr.md・IaC のコード（インフラのリポジトリ）、プログラム（API・画面・テスト）は点線で未設計、4 は検査 tools/validate/・schemas/・チェック結果・L2 の講評・IaC の差分、5 は CODEOWNERS と承認の記録、6 は knowledge/ とタグ・db/migrations/ の版番号つき SQL・db/reference/・台帳と ER の HTML・task-log と Memory・環境（IaC で反映した状態）、7 は環境のデータ（状態・ログ・CloudTrail・費用）・調査の記録・Issue。人・Claude Code・GitHub・GitHub Actions・AWS とオブジェクトの種類をアイコンで示す。" style="width:100%;height:auto;min-width:min(100%,1197px);max-width:1460px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA100" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA101" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA102" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA103" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA10" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <rect x="14" y="80" width="1432" height="122" rx="3.66" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3"/>
  <rect x="14" y="232" width="1432" height="140" rx="4.2" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3"/>
  <rect x="14" y="402" width="1432" height="268" rx="8.04" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3"/>
  <rect x="14" y="700" width="1432" height="254" rx="7.62" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3"/>
  <text x="20" y="24.7" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent2)">知識と環境は GitHub のコードに置き、作るのは AI、決めるのは人。承認された差分だけが知識と環境に戻り、運用で見つけたことは次の依頼になる</text>
  <rect x="20" y="40" width="120" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="80" y="59.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">観点 ＼ 段階</text>
  <rect x="160" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="235" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">① 依頼する</text>
  <rect x="346" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="421" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">② 知識を読む</text>
  <rect x="532" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="607" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">③ 作る</text>
  <rect x="718" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="793" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">④ 確かめる</text>
  <rect x="904" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="979" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">⑤ 決める</text>
  <rect x="1090" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1165" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">⑥ 反映・還流</text>
  <rect x="20" y="90" width="120" height="102" rx="10.2" fill="var(--bg3)" stroke="var(--warn)" stroke-width="2"/><g transform="translate(60,97) scale(1.66667,1.66667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="80" y="162.1" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">人</text><text x="80" y="178.4" text-anchor="middle" font-size="11.2" fill="var(--muted)">決める・承認する</text>
  <rect x="20" y="242" width="120" height="120" rx="12" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="2"/><g transform="translate(60,249) scale(1.66667,1.66667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="80" y="315.8" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">AI</text><text x="80" y="332.1" text-anchor="middle" font-size="11.2" fill="var(--muted)">Claude Code</text><text x="80" y="348.4" text-anchor="middle" font-size="11.2" fill="var(--muted)">読む・作る・確かめる</text>
  <rect x="20" y="412" width="120" height="248" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="2"/><text x="80" y="432.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ソリューション</text><text x="80" y="448.3" text-anchor="middle" font-size="11.2" fill="var(--muted)">置く・つなぐ・守る</text>
  <rect x="30" y="452" width="100" height="64" rx="6.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3"/><g transform="translate(69,459) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" fill="var(--text)"/></g><text x="80" y="491.7" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">GitHub</text><text x="80" y="506.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">いま使える</text>
  <rect x="30" y="558" width="100" height="70" rx="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><g transform="translate(65,565) scale(1.25,1.25) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="80" y="588.8" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">AWS</text><text x="80" y="603.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">G3（点線）</text><text x="80" y="618.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">検証環境から</text>
  <rect x="160" y="90" width="150" height="102" rx="10.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(224,97) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="235" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">PM</text><text x="235" y="148.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">案件・要求を</text><text x="235" y="162.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">Issue に書く</text>
  <rect x="346" y="90" width="150" height="102" rx="10.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(410,97) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="421" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">業務の担当</text><text x="421" y="148.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">用語・業務フローを</text><text x="421" y="162.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">knowledge/ に PR で直す</text>
  <rect x="718" y="90" width="150" height="102" rx="10.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(782,97) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="793" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">レビュー</text><text x="793" y="148.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">差分と検査結果、</text><text x="793" y="162.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">未検証事項を読む</text>
  <rect x="904" y="90" width="150" height="102" rx="10.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(968,97) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="979" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">承認</text><text x="979" y="148.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">データ: スチュワード</text><text x="979" y="162.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">構成: アーキ担当</text>
  <rect x="1090" y="90" width="150" height="102" rx="10.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(1154,97) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="1165" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">次の案件</text><text x="1165" y="148.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">還流した知識から</text><text x="1165" y="162.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">始める</text>
  <rect x="196" y="242" width="114" height="120" rx="11.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(242,249) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="253" y="285.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Skill model-gen</text><text x="253" y="300.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">Issue を読み</text><text x="253" y="314.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">ブランチを切る</text><text x="253" y="329.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">（gh コマンド）</text>
  <rect x="346" y="242" width="150" height="120" rx="12" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(410,249) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="421" y="285.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Skill が読む範囲を決める</text><text x="421" y="300.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">CLAUDE.md・ルール</text><text x="421" y="314.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">読んだ一覧を記録</text>
  <rect x="532" y="242" width="150" height="120" rx="12" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(596,249) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="607" y="284.0" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Subagent が作る</text><text x="607" y="297.6" text-anchor="middle" font-size="9.2" fill="var(--muted)">data-architect:</text><text x="607" y="311.2" text-anchor="middle" font-size="9.2" fill="var(--muted)">台帳差分・ER・DDL</text><text x="607" y="324.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">system-architect:</text><text x="607" y="338.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">構成・ADR・IaC</text>
  <rect x="718" y="242" width="150" height="120" rx="12" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(782,249) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="793" y="285.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Hooks・検査</text><text x="793" y="300.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">V1〜V8 を手元で</text><text x="793" y="314.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">claude-code-action</text><text x="793" y="329.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">で L2 レビュー</text>
  <rect x="944" y="242" width="110" height="120" rx="11" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(988,249) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="999" y="285.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">直す</text><text x="999" y="300.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">指摘を反映</text><text x="999" y="314.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">自動は 1 回まで</text>
  <rect x="1090" y="242" width="110" height="120" rx="11" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(1134,249) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="1145" y="285.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">記録</text><text x="1145" y="300.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">task-log・Memory に</text><text x="1145" y="314.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">読んだ知識の版と</text><text x="1145" y="329.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">未検証事項</text>
  <rect x="160" y="412" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(224,419) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g><text x="235" y="455.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Issues・Projects</text><text x="235" y="470.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">Issue テンプレート</text><text x="235" y="484.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">案件ボード</text>
  <rect x="346" y="412" width="120" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(395,419) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g><text x="406" y="455.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">knowledge/</text><text x="406" y="470.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">main が正本</text><text x="406" y="484.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">タグで知識の版</text>
  <rect x="532" y="412" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(596,419) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g><text x="607" y="455.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">ブランチ・PR</text><text x="607" y="470.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">proposals/{案件}/</text><text x="607" y="484.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">本文に前提・未検証</text>
  <rect x="718" y="412" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(782,419) scale(0.916667,0.916667) translate(-0,-0)" fill="#2088ff"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z" fill="#2088ff"/></g><text x="793" y="455.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">GitHub Actions</text><text x="793" y="470.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">validate（V1〜V8）</text><text x="793" y="484.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">review（L2）</text><text x="793" y="499.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">IaC の差分を出す</text>
  <rect x="904" y="412" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(968,419) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g><text x="979" y="455.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">ルールセット</text><text x="979" y="470.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">CODEOWNERS</text><text x="979" y="484.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">承認と検査合格が必須</text>
  <rect x="1090" y="412" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(1154,419) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g><text x="1165" y="455.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">main・Pages</text><text x="1165" y="470.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">知識の更新</text><text x="1165" y="484.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">台帳と ER を公開</text>
  <rect x="376" y="552" width="120" height="90" rx="9" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA10)"/><g transform="translate(425,559) scale(0.34375,0.34375) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M26.99 18.043h1v-1.006h-1zm-1.997 1.005v-3.016c0-.555.447-1.005.999-1.005h2.997c.552 0 .998.45.998 1.005v3.016c0 .555-.446 1.005-.998 1.005h-2.997c-.552 0-.999-.45-.999-1.005m7.99-6.032h1v-1.005h-1zm-1.997 1.005v-3.016c0-.555.447-1.005 1-1.005h2.996c.552 0 .999.45.999 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.552 0-.999-.45-.999-1.006m3.996 7.038h.999v-1.006h-1zm-1-3.016h2.997c.553 0 1 .45 1 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.553 0-1-.45-1-1.006v-3.016c0-.555.447-1.005 1-1.005m-10.361 8.436c-.339-.055-.644-.111-.94-.168l8.137 12.286c.11.165.168.36.168.558v2.283c1.047.286 2.024.29 2.997.015v-2.298c0-.199.059-.394.169-.559l8.163-12.286c-.3.057-.61.114-.95.169-2.446.388-5.681.61-8.88.61-3.198 0-6.43-.222-8.864-.61m-4.112-1.33c-.341-.305-.509-.653-.509-1.067 0-1.285 2.112-2.838 12.172-2.948l.021 2.01c-4.632.051-7.763.514-9.3.929 1.763.477 5.517 1.005 10.592 1.005 4.813 0 8.443-.473 10.317-.929-.827-.192-2.056-.413-3.798-.627l.243-1.996c6.245.768 6.753 1.612 6.753 2.556 0 .413-.169.76-.51 1.065L35.98 39.46v2.71c0 .41-.247.78-.626.933a7.4 7.4 0 0 1-2.813.563c-.943 0-1.905-.184-2.9-.553a1.01 1.01 0 0 1-.652-.943V39.46zm18.387 22.656c.158.369.083.796-.19 1.089l-4.494 4.791a1 1 0 0 1-1.455 0l-4.494-4.791a1.01 1.01 0 0 1-.19-1.089 1 1 0 0 1 .917-.607h1.997v-2.01h1.998v3.015c0 .555-.446 1.006-.999 1.006h-.68l2.179 2.322 2.178-2.322h-.68c-.553 0-1-.45-1-1.006v-3.016h1.999v2.01h1.997c.399 0 .76.24.917.608" fill="#fff"/></g><text x="436" y="595.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Glue Data Catalog</text><text x="436" y="610.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">検索 API で引く</text><text x="436" y="624.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">（東京は未確認）</text>
  <rect x="1120" y="552" width="120" height="90" rx="9" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA10)"/><g transform="translate(1169,559) scale(0.34375,0.34375) translate(-0,-0)" fill="#c925d1" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#c925d1"/><path d="M36.213 16.011h-2.016v-2.005h2.016V12h2.017v2.006h2.016v2.005H38.23v2.006h-2.017zm9.074 8.023h-2.016v-2.006h2.016v-2.005h2.016v2.005h2.017v2.006h-2.017v2.006h-2.016v-2.006m-3.434 22.64c-1.495-3.292-4.482-6.263-7.792-7.75 3.31-1.487 6.297-4.459 7.792-7.75 1.494 3.291 4.482 6.263 7.791 7.75-3.31 1.487-6.297 4.458-7.79 7.75m12.139-8.753c-5.202 0-11.13-5.898-11.13-11.071 0-.555-.452-1.003-1.009-1.003s-1.008.448-1.008 1.003c0 5.173-5.93 11.071-11.13 11.071-.558 0-1.009.448-1.009 1.003s.45 1.003 1.008 1.003c5.202 0 11.13 5.898 11.13 11.07 0 .554.452 1.003 1.01 1.003.556 0 1.007-.45 1.007-1.003 0-5.172 5.93-11.07 11.13-11.07.558 0 1.009-.45 1.009-1.003 0-.555-.45-1.003-1.008-1.003m-31.39-19.904c6.85 0 10.587 1.988 10.587 3.008s-3.737 3.009-10.586 3.009-10.587-1.988-10.587-3.009 3.737-3.008 10.587-3.008m-.35 15.15c-5.012 0-8.62-1.063-10.236-2.19v-7.113c2.367 1.433 6.487 2.176 10.587 2.176s8.22-.743 10.586-2.176v6.484c-1.016 1.406-5.247 2.819-10.936 2.819M33.19 45.975c0 1.435-4.126 3.52-10.59 3.52-6.46 0-10.583-2.085-10.583-3.52v-4.407c2.258 1.354 6.014 2.192 10.276 2.192 2.942 0 5.786-.413 8.01-1.166l-.651-1.898c-2.019.682-4.633 1.058-7.359 1.058-5.39 0-9.252-1.402-10.276-2.76v-5.707c2.411 1.176 6.113 1.885 10.237 1.885 3.92 0 8.34-.725 10.936-2.269v2.162h2.016v-14.04c0-3.292-6.34-5.014-12.602-5.014S10 17.733 10 21.025v24.95c0 3.59 6.49 5.526 12.598 5.526 6.112 0 12.607-1.937 12.607-5.526v-2.887h-2.016z" fill="#fff"/></g><text x="1180" y="595.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">AWS の環境</text><text x="1180" y="610.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">IaC を Actions で反映</text><text x="1180" y="624.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">DDL・カタログ同期</text>
  <text x="182" y="220.6" text-anchor="start" font-size="10" fill="var(--muted)">起票</text>
  <text x="258" y="398.6" text-anchor="start" font-size="10" fill="var(--muted)">読む</text>
  <text x="411" y="398.6" text-anchor="start" font-size="10" fill="var(--muted)">読む</text>
  <text x="486" y="537.6" text-anchor="start" font-size="10" fill="var(--muted)">G3 で検索</text>
  <text x="587" y="398.6" text-anchor="start" font-size="10" fill="var(--muted)">PR を出す</text>
  <text x="773" y="398.6" text-anchor="start" font-size="10" fill="var(--muted)">L2</text>
  <text x="823" y="220.6" text-anchor="start" font-size="10" fill="var(--muted)">結果</text>
  <text x="1009" y="220.6" text-anchor="start" font-size="10" fill="var(--warn)">差し戻し</text>
  <text x="657" y="395.6" text-anchor="start" font-size="10" fill="var(--warn)">直して push</text>
  <text x="928" y="220.6" text-anchor="start" font-size="10" fill="var(--muted)">承認</text>
  <text x="1056" y="457.2" text-anchor="start" font-size="9" fill="var(--muted)">マージ</text>
  <text x="1185" y="537.6" text-anchor="start" font-size="10" fill="var(--muted)">反映</text>
  <text x="532" y="651.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--accent2)">還流: 承認された差分が knowledge/ に入り、次の案件の ② で読まれる</text>
  <text x="1194" y="220.6" text-anchor="start" font-size="10" fill="var(--muted)">次へ</text>
  <rect x="20" y="710" width="120" height="234" rx="12" fill="var(--bg3)" stroke="var(--border2)" stroke-width="2"/><g transform="translate(63,717) scale(1.41667,1.41667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="80" y="897.8" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">もの</text><text x="80" y="914.1" text-anchor="middle" font-size="11.2" fill="var(--muted)">知識・DDL・</text><text x="80" y="930.4" text-anchor="middle" font-size="11.2" fill="var(--muted)">プログラム・記録</text>
  <rect x="160" y="710" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(167,719) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20z M12 4a8 8 0 1 1 0 16a8 8 0 1 1 0-16z"/><path d="M12 9.5a2.5 2.5 0 1 0 0 5a2.5 2.5 0 1 0 0-5z"/></g><text x="186" y="724.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Issue</text><text x="186" y="736.9" text-anchor="start" font-size="8.7" fill="var(--muted)">ラベル ai:model-gen</text>
  <rect x="160" y="750" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(167,759) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="186" y="764.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">case-intake</text><text x="186" y="776.9" text-anchor="start" font-size="8.7" fill="var(--muted)">Issue テンプレート</text>
  <rect x="346" y="710" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(353,719) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="372" y="724.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">business/*.yaml</text><text x="372" y="736.9" text-anchor="start" font-size="8.7" fill="var(--muted)">業務・用語（K1）</text>
  <rect x="346" y="750" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(353,759) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="372" y="764.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">model/entities/*.yaml</text><text x="372" y="776.9" text-anchor="start" font-size="8.7" fill="var(--muted)">台帳 1 件 1 ファイル（K3）</text>
  <rect x="346" y="790" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(353,799) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="372" y="804.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">rules/ arch/ decisions/</text><text x="372" y="816.9" text-anchor="start" font-size="8.7" fill="var(--muted)">判定・標準・決定（K4〜K6）</text>
  <rect x="346" y="830" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(353,839) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="372" y="844.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">CLAUDE.md・.claude/</text><text x="372" y="856.9" text-anchor="start" font-size="8.7" fill="var(--muted)">AI の規約・手順</text>
  <rect x="346" y="870" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(353,879) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="372" y="884.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">読んだファイルの一覧</text><text x="372" y="896.9" text-anchor="start" font-size="8.7" fill="var(--muted)">PR 本文に載せる</text>
  <rect x="532" y="710" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(539,719) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="558" y="724.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">entities-diff.yaml</text><text x="558" y="736.9" text-anchor="start" font-size="8.7" fill="var(--muted)">台帳の差分と判定の根拠</text>
  <rect x="532" y="750" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(539,759) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--info)"><path d="M2 3h8v6H2z"/><path d="M14 3h8v6h-8z"/><path d="M14 15h8v6h-8z"/><path d="M5.2 9h1.6v6.2H14v1.6H5.2z"/><path d="M10 5.2h4v1.6h-4z"/></g><text x="558" y="764.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">ER 図</text><text x="558" y="776.9" text-anchor="start" font-size="8.7" fill="var(--muted)">proposals/{案件}/</text>
  <rect x="532" y="790" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(539,799) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--info)"><path d="M12 2c-4.4 0-8 1.3-8 3v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3z"/></g><text x="558" y="804.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">DDL 案（.sql）</text><text x="558" y="816.9" text-anchor="start" font-size="8.7" fill="var(--muted)">表・列・制約・RLS</text>
  <rect x="532" y="830" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(539,839) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="558" y="844.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">arch.md・adr.md</text><text x="558" y="856.9" text-anchor="start" font-size="8.7" fill="var(--muted)">構成と決定（別の PR）</text>
  <rect x="532" y="870" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><g transform="translate(539,879) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="558" y="884.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">プログラム</text><text x="558" y="896.9" text-anchor="start" font-size="8.7" fill="var(--muted)">API・画面・テスト（未設計）</text>
  <rect x="718" y="710" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(725,719) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="744" y="724.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">tools/validate/</text><text x="744" y="736.9" text-anchor="start" font-size="8.7" fill="var(--muted)">検査 V1〜V8</text>
  <rect x="718" y="750" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(725,759) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="744" y="764.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">schemas/</text><text x="744" y="776.9" text-anchor="start" font-size="8.7" fill="var(--muted)">JSON Schema（V1）</text>
  <rect x="718" y="790" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(725,799) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="744" y="804.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">チェック結果</text><text x="744" y="816.9" text-anchor="start" font-size="8.7" fill="var(--muted)">PR に表示</text>
  <rect x="718" y="830" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(725,839) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="744" y="844.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">L2 の講評</text><text x="744" y="856.9" text-anchor="start" font-size="8.7" fill="var(--muted)">PR のコメント</text>
  <rect x="904" y="710" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(911,719) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="930" y="724.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">CODEOWNERS</text><text x="930" y="736.9" text-anchor="start" font-size="8.7" fill="var(--muted)">承認する人の割り当て</text>
  <rect x="904" y="750" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(911,759) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="930" y="764.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">承認の記録</text><text x="930" y="776.9" text-anchor="start" font-size="8.7" fill="var(--muted)">PR のレビュー</text>
  <rect x="1090" y="710" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1097,719) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="1116" y="724.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">knowledge/ + タグ</text><text x="1116" y="736.9" text-anchor="start" font-size="8.7" fill="var(--muted)">承認された知識の版</text>
  <rect x="1090" y="750" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1097,759) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--info)"><path d="M12 2c-4.4 0-8 1.3-8 3v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3z"/></g><text x="1116" y="764.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">db/migrations/</text><text x="1116" y="776.9" text-anchor="start" font-size="8.7" fill="var(--muted)">版番号つき SQL（インフラ構成 §8）</text>
  <rect x="1090" y="790" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1097,799) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="1116" y="804.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">db/reference/</text><text x="1116" y="816.9" text-anchor="start" font-size="8.7" fill="var(--muted)">リファレンス値（インフラ構成 §8）</text>
  <rect x="1090" y="830" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1097,839) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--info)"><path d="M2 3h8v6H2z"/><path d="M14 3h8v6h-8z"/><path d="M14 15h8v6h-8z"/><path d="M5.2 9h1.6v6.2H14v1.6H5.2z"/><path d="M10 5.2h4v1.6h-4z"/></g><text x="1116" y="844.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">台帳・ER の HTML</text><text x="1116" y="856.9" text-anchor="start" font-size="8.7" fill="var(--muted)">Pages で公開</text>
  <rect x="1090" y="870" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1097,879) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="1116" y="884.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">task-log・Memory</text><text x="1116" y="896.9" text-anchor="start" font-size="8.7" fill="var(--muted)">読んだ版・未検証事項</text>
  <rect x="20" y="968" width="124" height="24" rx="2.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3"/><g transform="translate(27,972) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="50" y="983.6" text-anchor="start" font-size="10" fill="var(--text)">人</text>
  <rect x="160" y="968" width="124" height="24" rx="2.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><g transform="translate(167,972) scale(0.666667,0.666667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z" fill="#d97757"/></g><text x="190" y="983.6" text-anchor="start" font-size="10" fill="var(--text)">AI（Claude Code）</text>
  <rect x="300" y="968" width="124" height="24" rx="2.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3"/><g transform="translate(307,972) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" fill="var(--text)"/></g><text x="330" y="983.6" text-anchor="start" font-size="10" fill="var(--text)">GitHub</text>
  <rect x="440" y="968" width="124" height="24" rx="2.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4"/><g transform="translate(447,972) scale(0.666667,0.666667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="470" y="983.6" text-anchor="start" font-size="10" fill="var(--text)">AWS（G3）</text>
  <text x="590" y="982.6" text-anchor="start" font-size="10" fill="var(--muted)">実線 = 流れ　橙の点線 = 差し戻し　紫の太線 = 還流　青の点線 = G3（AWS を使う段階）</text>
  <rect x="20" y="1000" width="140" height="22" rx="2.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(27,1004) scale(0.583333,0.583333) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="44" y="1014.4" text-anchor="start" font-size="9.5" fill="var(--text)">知識・定義（YAML）</text>
  <rect x="170" y="1000" width="140" height="22" rx="2.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(177,1004) scale(0.583333,0.583333) translate(-0,-0)" fill="var(--info)"><path d="M12 2c-4.4 0-8 1.3-8 3v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3z"/></g><text x="194" y="1014.4" text-anchor="start" font-size="9.5" fill="var(--text)">DB（DDL・SQL）</text>
  <rect x="320" y="1000" width="140" height="22" rx="2.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(327,1004) scale(0.583333,0.583333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="344" y="1014.4" text-anchor="start" font-size="9.5" fill="var(--text)">プログラム・検査</text>
  <rect x="470" y="1000" width="140" height="22" rx="2.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(477,1004) scale(0.583333,0.583333) translate(-0,-0)" fill="var(--info)"><path d="M2 3h8v6H2z"/><path d="M14 3h8v6h-8z"/><path d="M14 15h8v6h-8z"/><path d="M5.2 9h1.6v6.2H14v1.6H5.2z"/><path d="M10 5.2h4v1.6h-4z"/></g><text x="494" y="1014.4" text-anchor="start" font-size="9.5" fill="var(--text)">図・公開物</text>
  <rect x="620" y="1000" width="140" height="22" rx="2.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(627,1004) scale(0.583333,0.583333) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="644" y="1014.4" text-anchor="start" font-size="9.5" fill="var(--text)">文書・設定</text>
  <rect x="770" y="1000" width="140" height="22" rx="2.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(777,1004) scale(0.583333,0.583333) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="794" y="1014.4" text-anchor="start" font-size="9.5" fill="var(--text)">記録・結果</text>
  <rect x="920" y="1000" width="140" height="22" rx="2.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(927,1004) scale(0.583333,0.583333) translate(-0,-0)" fill="var(--ok)"><path d="M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20z M12 4a8 8 0 1 1 0 16a8 8 0 1 1 0-16z"/><path d="M12 9.5a2.5 2.5 0 1 0 0 5a2.5 2.5 0 1 0 0-5z"/></g><text x="944" y="1014.4" text-anchor="start" font-size="9.5" fill="var(--text)">Issue</text>
  <text x="1074" y="1014.6" text-anchor="start" font-size="10" fill="var(--muted)">点線の札 = AI 駆動開発の将来像の流れでは未設計</text>
  <rect x="1276" y="40" width="150" height="30" rx="3" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><text x="1351" y="59.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">⑦ 運用する</text>
  <rect x="1276" y="90" width="150" height="102" rx="10.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(1340,97) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="1351" y="133.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">運用の判断</text><text x="1351" y="148.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">原因の判断・顧客への連絡</text><text x="1351" y="162.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">環境の操作は</text><text x="1351" y="177.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">1 件ずつ承認</text>
  <rect x="1276" y="242" width="150" height="120" rx="12" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(1340,249) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="1351" y="285.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">調べて案を出す</text><text x="1351" y="300.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">AWS Ops Agent・</text><text x="1351" y="314.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">Claude Code（読み取り）</text><text x="1351" y="329.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">障害の原因・予防策</text>
  <rect x="1276" y="412" width="150" height="104" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA10)"/><g transform="translate(1340,419) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g><text x="1351" y="455.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">Issue・改善の PR</text><text x="1351" y="470.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">調査の結果を Issue に</text><text x="1351" y="484.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">直すのは IaC・コードの PR</text><text x="1351" y="499.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">（① の依頼になる）</text>
  <rect x="1276" y="552" width="150" height="90" rx="9" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA10)"/><g transform="translate(1340,559) scale(0.916667,0.916667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="1351" y="595.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">運用の AWS</text><text x="1351" y="610.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">CloudWatch・CloudTrail</text><text x="1351" y="624.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">AWS Ops Agent</text>
  <text x="1250" y="591.6" text-anchor="start" font-size="10" fill="var(--muted)">使う</text>
  <text x="1384" y="383.6" text-anchor="start" font-size="10" fill="var(--muted)">読み取り</text>
  <text x="1320" y="220.6" text-anchor="start" font-size="10" fill="var(--muted)">結果</text>
  <text x="1328" y="394.6" text-anchor="start" font-size="10" fill="var(--muted)">Issue・PR</text>
  <rect x="532" y="910" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(539,919) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="558" y="924.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">IaC のコード</text><text x="558" y="936.9" text-anchor="start" font-size="8.7" fill="var(--muted)">インフラのリポジトリ（N41）</text>
  <rect x="718" y="870" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(725,879) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="744" y="884.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">IaC の差分</text><text x="744" y="896.9" text-anchor="start" font-size="8.7" fill="var(--muted)">反映の前に何が変わるか</text>
  <rect x="1090" y="910" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1097,919) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="1116" y="924.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">環境（AWS）</text><text x="1116" y="936.9" text-anchor="start" font-size="8.7" fill="var(--muted)">IaC で反映した状態</text>
  <rect x="1276" y="710" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1283,719) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="1302" y="724.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">環境のデータ</text><text x="1302" y="736.9" text-anchor="start" font-size="8.7" fill="var(--muted)">状態・ログ・CloudTrail・費用</text>
  <rect x="1276" y="750" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1283,759) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="1302" y="764.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">調査の記録</text><text x="1302" y="776.9" text-anchor="start" font-size="8.7" fill="var(--muted)">原因・対処・予防策</text>
  <rect x="1276" y="790" width="150" height="34" rx="3.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(1283,799) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20z M12 4a8 8 0 1 1 0 16a8 8 0 1 1 0-16z"/><path d="M12 9.5a2.5 2.5 0 1 0 0 5a2.5 2.5 0 1 0 0-5z"/></g><text x="1302" y="804.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Issue</text><text x="1302" y="816.9" text-anchor="start" font-size="8.7" fill="var(--muted)">障害・改善（① へ）</text>
  <path d="M178,192 L178,412" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M253,412 L253,362" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M310,302 L346,302" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M406,412 L406,362" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M481,552 L481,362" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA101)"/>
  <path d="M496,302 L532,302" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M582,362 L582,412" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M682,464 L718,464" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M768,412 L768,362" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M818,242 L818,192" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M868,141 L904,141" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M1004,192 L1004,242" fill="none" stroke="var(--warn)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA103)"/>
  <path d="M1024,362 L1024,381 L652,381 L652,412" fill="none" stroke="var(--warn)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA103)"/>
  <path d="M924,192 L924,412" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M1054,464 L1090,464" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M1180,516 L1180,552" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA101)"/>
  <path d="M1105,516 L1105,658 L361,658 L361,516" fill="none" stroke="var(--accent2)" stroke-width="2.5" marker-end="url(#arA100)"/>
  <path d="M1220,412 L1220,192" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA101)"/>
  <path d="M1240,597 L1276,597" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA101)"/>
  <path d="M1440,597 L1440,302 L1426,302" fill="none" stroke="var(--ok)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA102)"/>
  <path d="M1316,242 L1316,192" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA102)"/>
  <path d="M1386,362 L1386,412" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA102)"/>
</svg>

<!-- /diagram:a-10 -->

| 段階 | 誰が | 本書の仕組み | サブ設計 | いま |
|---|---|---|---|---|
| ① 依頼する | PM | L-02 要求ヒアリング | [「エージェントチームとハーネス」](implementation/08-agent-teams.md) | 🔶 |
| ② 知識を読む | Claude Code（Skill） | **X-13 知識の正本** / **X-14 過去の知識の取り込み** / X-02 Skill | [「知識からデータモデル・アプリ構成を作る」](implementation/02-knowledge-generation.md) §2〜§4 | ❌ |
| ③ 作る | Claude Code（data-architect・system-architect） | L-05 基本設計 / X-01 Subagent / X-11 共通データ構造 | 「知識からデータモデル・アプリ構成を作る」 §4、[「プロダクトの標準」](implementation/05-product-standards.md) | ❌ |
| ④ 確かめる | GitHub Actions | L-07 設計レビュー / L-11 コードレビュー（検査 V1〜V8） | 「知識からデータモデル・アプリ構成を作る」 §5、[「GitHub」](implementation/03-github.md) | ❌ |
| ⑤ 決める | 人 | X-07 権限設計 / X-08 完了判定 | 「GitHub」 §3、本書 §6 | ❌ |
| ⑥ 反映・還流 | GitHub・Actions | X-13 / L-13 IaC（環境は AWS の検証環境から IaC で作る案。DDL の適用は G3） / X-09 記録と学習 | 「知識からデータモデル・アプリ構成を作る」、[「クラウド」](implementation/04-cloud.md) §3 | ❌ |
| ⑦ 運用する | 人・AWS Ops Agent・Claude Code | L-15 監視・障害対応 / L-13 IaC（直すのは IaC の PR） | [AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §9.10・§9.11、「クラウド」 §3 | ❌ |

「いま」は、その段階の仕組みがすべて揃っているかで付けている（§4.2 の判定。① は L-02 が 🔶、他は ❌ を含む）。**AI 駆動開発のブループリント（図 A-10）には K9（過去の知識）を描いていない。** ⑦ 運用する（IaC と運用保守を直近から入れる案）は AI 駆動開発の将来像 §9.10・§9.11。

### 2.3 Claude Code に渡す知識（K1〜K9）

| # | 知識 | 目標の形（案） | 本書の仕組み | 持ち主 |
|---|---|---|---|---|
| K1 | 業務（業務プロセス・用語） | `knowledge/business/*.yaml` | X-13 | 業務の担当 |
| K2 | データの型（5 層 × 4 主題） | `knowledge/model/metamodel.yaml` | X-13 / X-11 | アーキ担当 |
| K3 | エンティティ台帳（63 行） | `knowledge/model/entities/*.yaml` | X-13 / L-05 | データスチュワード |
| K4 | 判定ルール | `knowledge/rules/*.yaml` + 検査 | X-13 / L-07 | アーキ担当 |
| K5 | アーキ標準 | `knowledge/arch/` | X-13 / X-11 / X-12 | アーキ担当 |
| K6 | 決定と未決 | `knowledge/decisions/` | X-13 | PM |
| K7 | 案件の入力 | Issue テンプレート | L-02 | PM |
| K8 | 実物の形（DB のスキーマ） | マイグレーションのファイル、G3 で Glue Data Catalog | L-13 | 開発 |
| **K9** | **過去の受託開発・SES の業務知識**（オーナー方針） | `knowledge/past/*.yaml`（案）。業務の流れ・用語・判定の決まり・つまずいた点を、**顧客を特定できない形**で | **X-14** | 未決（未起票。N31 とは別） |

K1〜K8 は [AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §3.1 のままだ。**K9 で取り込むもの・取り込まないもの（案）**は次のとおり。

| 区分 | 中身 |
|---|---|
| 取り込む（案） | 業種ごとの業務の流れ（例: 小売の発注〜検品） ／ 業務用語と、顧客ごとの言い換え ／ 判定の決まり・例外処理の型（例: 締め後の訂正の扱い） ／ つまずいた点と、その直し方 |
| 取り込まない | 顧客名・案件名・担当者名 ／ 顧客から受け取った設計書・ソースコードそのもの ／ 顧客の業務データの値（取引・個人情報。AI 駆動開発の将来像 §3.3 と同じ） ／ 契約で持ち出しが禁じられているもの |

**使ってよい範囲は未決だ（N31: 過去の受託・SES の業務知識を、どの範囲まで Claude Code に読ませてよいか。台帳に未起票の候補）。** 受託・SES の契約（秘密保持）ごとに、社内の知識にしてよい範囲が違うはずだ（確認事項一覧の AI-00-8）。

### 2.4 段階（G1〜G3）と、本書の作る順

| 生成の段階 | やること（AI 駆動開発の将来像 §6） | 本書の作る順（§7） |
|---|---|---|
| **G1**（事前整理中〜1 月） | データモデルの表を YAML 台帳に。V1〜V3 を Actions で。CODEOWNERS を仮の承認者で | 第 3（L-05・L-07・**X-13**） |
| **G2**（要件定義後半〜概要設計） | `model-gen` と再現テスト。L2 を Actions で。V4〜V8 | 第 3〜第 4（L-10・X-08）。**この対応は筆者の当てはめ**（確認事項一覧の AI-00-11） |
| **G3**（概要設計以降） | 汎用版のリポジトリから他案件へ（D-20）。DDL の適用、Glue Data Catalog への同期 | 第 5（X-05）・第 6（L-14。L-13 IaC と L-15 監視・障害対応は、IaC のコードを G1 から書き、環境への反映と運用は AWS の検証環境ができたときから。AI 駆動開発の将来像 §9.10・§9.11） |
| （生成の段階なし） | 過去の受託・SES の知識の取り込み | 第 3 の後（**X-14**。N31 が決まってから） |

---

## 3. AI 駆動開発に必要な仕組み（網羅）

工程順に、**何が必要か**を先に列挙する。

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

## 4. 現状との突き合わせ（実測 2026-12-07。X-13・X-14 は 2026-12-16）

### 4.1 手元の資産

| | cc-sier-organization | decision-cockpit |
|---|---|---|
| Skill | 18 | 8 |
| Subagent | 20 | 11 |
| ルール | 9 | 11 |
| 性格 | **組織運営**（配信・レポート・ダッシュボード） | **開発工程**（基本設計→詳細設計→レビュー→受入検証） |
| **共通 Subagent** | **0 件** | |

**同じ人が同じツールで回している 2 リポジトリで、31 エージェント中の共通はゼロだ。** 命名も `-developer` と `-engineer` で割れている。

> **decision-cockpit 側の Skill 構成（`basic-design` / `detailed-design` / `design-review` / `verify-acceptance` / `add-migration`）は、本書が必要とする工程の形に近い**ため、標準の出発点はこちらに置く案だ。

### 4.2 必要な仕組みの充足状況

| # | 仕組み | 状況 | 根拠（実測） |
|---|---|---|---|
| L-01 | リポジトリ立ち上げ | 🔶 一部 | `/company-spawn` はあるが初期構成の標準が未定義 |
| L-02 | 要求ヒアリング | 🔶 一部 | `/company-sheet` の前半が壁打ち型。汎用化されていない |
| L-03 | 要件定義 | ❌ **無し** | 要件定義を通す Skill が無い |
| L-04 | 見積もり | ❌ **無し** | AWS コスト概算のみ |
| L-05 | 基本設計 | ❌ 本リポジトリに無し | decision-cockpit に `basic-design` あり |
| L-06 | 詳細設計 | ❌ 本リポジトリに無し | decision-cockpit に `detailed-design` あり |
| L-07 | 設計レビュー | ❌ 本リポジトリに無し | decision-cockpit に多観点レビュアー 3 種あり |
| L-08 | 実装 | ❌ 標準無し | 役割エージェントはあるが工程手順が無い |
| L-09 | テスト | ❌ 標準無し | — |
| L-10 | **受入判定** | ❌ **無し** | 「受入 / acceptance」を含む Skill **0 件** |
| L-11 | コードレビュー | 🔶 一部 | 3 層レビューは**成果物（図・文書）向け**。コード向けでない |
| L-12 | CI/CD | 🔶 一部 | Actions は 8 本あるが運営自動化。案件用テンプレ無し |
| L-13 | IaC | 🔶 一部 | AWS 用 MCP はあるが標準手順が無い |
| L-14 | リリース | ❌ **無し** | 「デプロイ」Skill **0 件**、Vercel 関連 **0 件** |
| L-15 | 監視・障害 | ❌ 無し | 役割エージェントのみ |
| L-16 | ドキュメント生成 | 🔶 **Excel のみ** | `/company-sheet`（xlsx）。**Word / PowerPoint 無し**、実績も xlsx 1 本 |
| L-17 | 図の生成 | ✅ あり | `/company-diagram` 他 3 種 |
| L-18 | 顧客改修受付 | 🔶 参照実装あり | decision-cockpit の card-review（[インプリメント設計「顧客からの改修受付」](implementation/07-change-intake.md)） |
| X-01 | Subagent カタログ | ❌ 不整合 | **共通 0 件**、命名規則なし |
| X-02 | Skill カタログ | 🔶 一部 | 台帳はあるが **3 件が真ソース未同期** |
| X-03 | ルール体系 | ✅ あり | 9 本。ただし変更に人のレビューが無い |
| X-04 | Memory 運用 | 🔶 一部 | 8 件。運用基準が未定義 |
| X-05 | ハーネスの配布（D-20） | 🔶 一部 | 汎用版のリポジトリに版（`.harness/lock.yaml`）と作成・同期のコマンドがある。GitHub を実際に使う作成と同期は試していない |
| X-06 | 秘密情報管理 | 🔶 一部 | 個別対応。標準なし |
| X-07 | 権限設計 | ❌ 無し | AI に許す操作の定義が無い |
| X-08 | 完了判定 | ❌ **機能していない** | `completed` 237 件中 **92.4%** が未検証事項を書いていない |
| X-09 | 記録と学習 | ✅ あり | タスク記録 + 学習蓄積の仕組みあり |
| X-10 | コスト管理 | 🔶 一部 | 方針設定のみ |
| L-19 | マスタ統合 | ❌ **無し** | 方式案は [システム構成](architecture/02-system.md)。標準は未着手 |
| L-20 | イベント連携 | ❌ **無し** | 基盤の選定も未（Q-34: イベント配信基盤に何を使うか） |
| L-21 | 既存アプリ統合 | ❌ **無し** | 既存の中身が未確認（Q-29: 既存アプリの中身 / Q-30: 統合か連携か） |
| X-11 | 共通データ構造 | ❌ **無し** | [インプリメント設計「プロダクトの標準」](implementation/05-product-standards.md) で扱う |
| X-12 | イベント定義 | ❌ **無し** | インプリメント設計「プロダクトの標準」 で扱う |
| X-13 | 知識の正本 | ❌ **無し** | `knowledge/` は未作成。K1〜K6 はいま Markdown の文章（AI 駆動開発の将来像 §3.1）。[インプリメント設計「知識からデータモデル・アプリ構成を作る」](implementation/02-knowledge-generation.md) §2 に構成案のみ |
| X-14 | 過去の知識の取り込み | ❌ **無し** | 過去の受託・SES の知識は棚卸ししておらず、使ってよい範囲（N31）も未決 |

**集計: ✅ 3 / 🔶 12 / ❌ 20（計 35 項目）。** 案件実装の中核（要件定義・設計・受入・リリース）に加え、**プロダクト側の 5 項目（L-19〜L-21 / X-11・X-12）と知識の 2 項目（X-13・X-14）も全て未着手**だ。

---

## 5. サブ設計の構成

<!-- diagram:o-09 -->

<svg viewBox="0 0 1000 586" role="img" aria-label="インプリメント設計の構成。親のシステムインプリメント設計（目指す姿・必要な仕組み 35 項目・現状・作る順・完了判定）の下に、3 つのまとまりでサブ設計 10 本を置く。AI 駆動開発: 01 環境（Claude Code）、02 知識からの生成（知識の正本と、過去の受託・SES の知識の取り込みを含む）、08 エージェントチームとハーネス（要件定義・設計・実装の 3 チーム）、09 BDD のループ（Gherkin の仕様書から E2E とエビデンスまで）、10 ハーネスの知見集（汎用版と試しの案件で分かったこと）。ソリューション: 03 GitHub、04 クラウド（AWS / Vercel）。プロダクトと周辺: 05 プロダクトの標準、06 ドキュメント生成、07 顧客改修受付。各箱に扱う仕組みの ID を添えている。" style="width:100%;height:auto;min-width:min(100%,820px);max-width:1000px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arO090" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arO091" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <filter id="shO09" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="22.7" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent2)">親は「何が要るか・いまどうか・作る順・完了判定」、サブはツールと内容ごとの設計</text>
  <rect x="270" y="38" width="460" height="72" rx="7.2" fill="var(--bg3)" stroke="var(--text)" stroke-width="2" filter="url(#shO09)"/><text x="500" y="62.0" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">システムインプリメント設計（親）</text><text x="500" y="78.3" text-anchor="middle" font-size="11.2" fill="var(--muted)">必要な仕組み 35 項目（L-01〜L-21・X-01〜X-14）</text><text x="500" y="94.6" text-anchor="middle" font-size="11.2" fill="var(--muted)">現状の突き合わせ・作る順・完了判定（L-10・X-08）</text>
  <rect x="20" y="156" width="300" height="386" rx="12" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="34" y="177.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">AI 駆動開発</text>
  <text x="34" y="193.6" text-anchor="start" font-size="10" fill="var(--muted)">Claude Code に何を置き、何を読ませて作らせるか</text>
  <rect x="350" y="156" width="300" height="386" rx="12" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6"/>
  <text x="364" y="177.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--ok)">ソリューション</text>
  <text x="364" y="193.6" text-anchor="start" font-size="10" fill="var(--muted)">置く・つなぐ・守る場所（A-10 の下段）</text>
  <rect x="680" y="156" width="300" height="386" rx="12" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="694" y="177.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">プロダクトと周辺</text>
  <text x="694" y="193.6" text-anchor="start" font-size="10" fill="var(--muted)">製品の決まりと、成果物・顧客との接点</text>
  <rect x="36" y="206" width="268" height="60" rx="6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shO09)"/><g transform="translate(43,226) scale(0.833333,0.833333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z" fill="#d97757"/></g><text x="70" y="225.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">01 環境（Claude Code）</text><text x="70" y="240.0" text-anchor="start" font-size="10.2" fill="var(--muted)">CLAUDE.md・Skill・Subagent・Plugin ほか</text><text x="70" y="254.9" text-anchor="start" font-size="10.2" fill="var(--muted)">L-01 / X-01〜X-07 / X-10</text>
  <rect x="36" y="272" width="268" height="60" rx="6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shO09)"/><text x="170" y="291.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">02 知識からの生成</text><text x="170" y="306.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">台帳・検査 V1〜V8・再現テスト</text><text x="170" y="320.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">L-05 / L-07 / X-13 / X-14</text>
  <rect x="366" y="206" width="268" height="82" rx="8.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shO09)"/><g transform="translate(373,237) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" fill="var(--text)"/></g><text x="400" y="236.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">03 GitHub</text><text x="400" y="251.0" text-anchor="start" font-size="10.2" fill="var(--muted)">Issue・PR・Actions・CODEOWNERS・ルールセット</text><text x="400" y="265.9" text-anchor="start" font-size="10.2" fill="var(--muted)">L-11 / L-12</text>
  <rect x="366" y="298" width="268" height="82" rx="8.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shO09)"/><text x="500" y="328.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">04 クラウド（AWS / Vercel）</text><text x="500" y="343.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">選び方・G3 で AWS を使うところ</text><text x="500" y="357.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">L-13 / L-14</text>
  <rect x="696" y="206" width="268" height="54" rx="5.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shO09)"/><text x="830" y="221.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">05 プロダクトの標準</text><text x="830" y="237.1" text-anchor="middle" font-size="10.7" fill="var(--muted)">共通マスタ・API・イベント・テナント・監査</text><text x="830" y="252.8" text-anchor="middle" font-size="10.7" fill="var(--muted)">X-11 / X-12 / L-19〜L-21</text>
  <rect x="696" y="266" width="268" height="54" rx="5.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shO09)"/><text x="830" y="281.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">06 ドキュメント生成</text><text x="830" y="297.1" text-anchor="middle" font-size="10.7" fill="var(--muted)">MD 原本 → HTML・Word・PowerPoint</text><text x="830" y="312.8" text-anchor="middle" font-size="10.7" fill="var(--muted)">L-16</text>
  <rect x="696" y="326" width="268" height="54" rx="5.4" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shO09)"/><text x="830" y="341.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">07 顧客からの改修受付</text><text x="830" y="357.1" text-anchor="middle" font-size="10.7" fill="var(--muted)">画面 → CI → AI → 記録</text><text x="830" y="372.8" text-anchor="middle" font-size="10.7" fill="var(--muted)">L-18</text>
  <text x="20" y="568.6" text-anchor="start" font-size="10" fill="var(--muted)">紫の矢印 = 02 が使う設定・基盤（承認と検査は 03、G3 の AWS は 04）　サブ設計がまだ無い仕組み: L-15・L-17（親 §5.2）</text>
  <rect x="36" y="338" width="268" height="60" rx="6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shO09)"/><text x="170" y="357.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">08 エージェントチームとハーネス</text><text x="170" y="372.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">要件定義・設計・実装の 3 チーム・hooks</text><text x="170" y="386.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">L-02〜L-04 / L-06 / X-09</text>
  <rect x="36" y="404" width="268" height="60" rx="6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shO09)"/><text x="170" y="423.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">09 BDD のループ</text><text x="170" y="438.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">Gherkin の仕様書 → テスト → E2E → エビデンス</text><text x="170" y="452.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">L-08 / L-09 / L-10</text>
  <rect x="36" y="470" width="268" height="60" rx="6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shO09)"/><text x="170" y="489.0" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">10 ハーネスの知見集</text><text x="170" y="504.0" text-anchor="middle" font-size="10.2" fill="var(--muted)">汎用版と試しの案件で分かったこと</text><text x="170" y="518.9" text-anchor="middle" font-size="10.2" fill="var(--muted)">知見集（仕組みは持たない）</text>
  <path d="M400,110 L400,133 L170,133 L170,164" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arO091)"/>
  <path d="M500,110 L500,164" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arO091)"/>
  <path d="M600,110 L600,133 L830,133 L830,164" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arO091)"/>
  <path d="M304,290 L335,290 L335,247 L366,247" fill="none" stroke="var(--accent2)" stroke-width="1.5" marker-end="url(#arO090)"/>
  <path d="M304,314 L366,314" fill="none" stroke="var(--accent2)" stroke-width="1.5" marker-end="url(#arO090)"/>
</svg>

<!-- /diagram:o-09 -->

**AI 駆動開発の仕組みを、ツールと内容で 9 本に分け、使って分かったことを知見集 1 本にまとめる。** 親（本書）は「何が要るか・いまどうか・どの順で作るか・どう完了を判定するか」だけを持つ。

| # | サブ設計 | 扱う仕組み |
|---|---|---|
| 01 | [AI 駆動開発の環境（Claude Code）](implementation/01-claude-code.md) | L-01 / X-01〜X-07 / X-10 |
| 02 | [知識からデータモデル・アプリ構成を作る](implementation/02-knowledge-generation.md) | L-05 / L-07 / X-13 / X-14（X-11 を適用する側） |
| 03 | [GitHub](implementation/03-github.md) | L-11 / L-12 |
| 04 | [クラウド（AWS / Vercel）](implementation/04-cloud.md) | L-13 / L-14 |
| 05 | [プロダクトの標準](implementation/05-product-standards.md) | X-11 / X-12 / L-19〜L-21 |
| 06 | [ドキュメント生成](implementation/06-docs-generation.md) | L-16 |
| 07 | [顧客からの改修受付](implementation/07-change-intake.md) | L-18 |
| 08 | [エージェントチームとハーネス](implementation/08-agent-teams.md) | L-02 / L-03 / L-04 / L-06 / L-13（IaC のリポジトリ）/ X-09（X-01〜X-03・X-07 の 3 チームの一覧）。マイグレーションは別のチーム（種別がマイグレか混在のときだけ呼ぶ） |
| 09 | [BDD のループ](implementation/09-bdd-loop.md) | L-08 / L-09 / L-10（AI 用の設計書は L-06） |
| 10 | [ハーネスの知見集](implementation/10-harness-lessons.md) | —（仕組みを持たない。エージェントチームとハーネスを汎用版と試しの案件（要件定義チームまで）で使って分かったこと） |

### 5.1 分け方

| まとまり | サブ設計 | 分けた理由 |
|---|---|---|
| **AI 駆動開発** | AI 駆動開発の環境 / 知識からデータモデル・アプリ構成を作る / エージェントチームとハーネス / BDD のループ / ハーネスの知見集（仕組みを持たない知見集。エージェントチームとハーネスを使って分かったことなので、このまとまりに置く） | Claude Code に何を置き、何を読ませて何を作らせるか。要件定義・設計・実装のチームと、仕様書から E2E まで回すループ。[AI 駆動開発の将来像](architecture/06-ai-driven-future.md)の実装に当たる |
| **ソリューション** | GitHub / クラウド | 置く・つなぐ・守る場所。AI 駆動開発のブループリント（図 A-10）の「ソリューション」の行と同じ切り方 |
| **プロダクトと周辺** | プロダクトの標準 / ドキュメント生成 / 顧客からの改修受付 | 製品そのものの決まりと、成果物・顧客との接点 |

採らなかった分け方:

| 案 | 採らなかった理由 |
|---|---|
| 1 本のまま | 900 行を超え、GitHub だけ・AWS だけを読みたい人が探せない。AI 駆動開発の将来像の実装を足すとさらに伸びる |
| 仕組みごとに 1 本 | 工程と横断の仕組み（L-NN / X-NN）ごとだと 35 本になり、多くは中身が無い（§4.2 で ❌ が 20 件）。同じツールの設定が工程ごとに散らばる |

**サブ設計どうしの参照も文書名で書く**（例: 「知識からデータモデル・アプリ構成を作る」の承認の設定は インプリメント設計「GitHub」 §3）。親の §3 の ID（L-NN / X-NN）は全サブで共通だ。

### 5.2 まだサブ設計が無い仕組み

L-15 監視・障害対応・L-17 図の生成には、まだサブ設計がない（L-15 の考え方は [AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §9.11）。
X-08 完了判定の規律は §6 に置き、L-10 受入判定の仕組み（E2E のエビデンスと人の確認）はインプリメント設計「BDD のループ」に置く。**§7 の作る順の第 1 にある L-03 要件定義は、インプリメント設計「エージェントチームとハーネス」 §4 の要件定義チームとして作る。** X-14 はインプリメント設計「知識からデータモデル・アプリ構成を作る」に置くが、使ってよい範囲（N31）が決まるまで中身を書かない。

---

## 6. 検証と完了判定（X-08）

[PJ 運営ガイド](pj-operation-guide.md) §12 の規律を、仕組みとして埋め込む。

| 仕組み | 内容 |
|---|---|
| 受入条件 | 設計時に書く。実装後に書かない |
| 受入判定 | 条件ごとに合否と**証拠**を出す（L-10。**現状 0 件**）。仕組みはインプリメント設計「BDD のループ」 §6 |
| 完了報告 | 未検証事項の記載を必須にする |
| 記録 | 記載が無い完了を検出できるようにする |

---

## 7. 作る順

§4.2 の ❌ 20 件と 🔶 12 件は一度に作れないため、**GrowthNow の 1 月締切に効く順**に作る（載せていない ❌ は L-04・L-06・L-08・L-09・X-07・L-19〜L-21・X-11・X-12）。

| 作る順 | 作るもの | 理由 |
|---|---|---|
| **第 1** | L-03 要件定義 / L-16 Word・PowerPoint 書き出し | **1 月の成果物に直結** |
| **第 2** | X-01 Subagent カタログ / X-02 Skill カタログ整理 | 以降すべての土台 |
| **第 3** | L-05 基本設計 / L-07 設計レビュー / **X-13 知識の正本** | 概要設計に直結。X-13 は AI 駆動開発の将来像の G1（データモデルの表の YAML 化）と同じ作業 |
| **第 3 の後** | **X-14 過去の知識の取り込み** | N31（使ってよい範囲）が決まってから。決まる前に取り込まない |
| **第 4** | L-10 受入判定 / X-08 完了判定 | **緑なのに使えない**を止める。BDD のループの G1（1 機能を E2E まで通す）で作る |
| **第 5** | L-01 リポジトリ立ち上げ / X-05 ハーネスの配布（D-20） | 横展開 |
| **第 6** | L-12 CI/CD / L-13 IaC / L-14 リリース / L-15 監視・障害対応 | 実装フェーズまでに。ただし L-13 の IaC のコードは G1 から書き、環境への反映（L-13）と運用（L-15）は検証環境ができたときから始める（§2.2 の ⑥・⑦、§2.4） |
| **第 7** | L-18 顧客改修受付 | 製品機能。要件が固まってから |

> **第 1 と第 2 を 12 月中に終えないと 1 月が回らない。** 第 3 以降は 1 月以降でも間に合う。

---

## 関連

- [サブ設計（10 本）](implementation/index.html) — AI 駆動開発の環境 / 知識からデータモデル・アプリ構成を作る / GitHub / クラウド / プロダクトの標準 / ドキュメント生成 / 顧客からの改修受付 / エージェントチームとハーネス / BDD のループ / ハーネスの知見集
- [PJ 運営ガイド](pj-operation-guide.md)
- [未決事項台帳](open-questions.md)
- [成果物一覧](requirements-deliverables.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
- [AI 駆動開発の将来像](architecture/06-ai-driven-future.md) — 何を作りたいか（本書 §2 に要約）。実装は[インプリメント設計「知識からデータモデル・アプリ構成を作る」](implementation/02-knowledge-generation.md)
- [アーキテクチャ全体像](architecture/00-overview.md) — GrowthNow 全体イメージ詳細（図 A-20。過去の受託・SES の知識から Claude Code への線）
