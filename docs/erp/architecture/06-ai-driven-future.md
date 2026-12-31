# 06 AI 駆動開発の将来像 — 業務とデータの知識から、データモデルとアプリ構成を作る

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 将来像（素案。**決まったものではない**）。実装は [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) |
| 文書 ID | **AR-06** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3 |
| 対象 | Claude Code に業務・メタデータ・データモデルの知識を渡し、案件に合ったデータモデルとアプリ構成を作らせる仕組み。GitHub での作業とソース管理を含むブループリント。直近（AI 駆動開発のブループリント。図 A-10）と、AI の自動ラインで回す近い将来（GrowthNow のソフトウェアファクトリー。図 A-24）の 2 枚を §2 に並べる。背景は §9 |
| 前提 | [データの置き場所と管理](05-data-future.md)（意味の正本を GitHub に置く）、[データモデル](04-data.md)（63 エンティティの仕分け） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [システムインプリメント設計](../system-implementation-design.md)（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) / [インプリメント設計「GitHub」](../implementation/03-github.md) / [インプリメント設計「クラウド」](../implementation/04-cloud.md)） / [未決事項台帳](../open-questions.md) |

> **データの置き場所と管理との違い**: [データの置き場所と管理](05-data-future.md)は「用語・定義・判定理由を、誰がどこで管理するか」の話だ。本書は、**その同じ知識を AI 駆動開発の入力として使う**話だ。管理の仕組み（データの置き場所と管理）と使う仕組み（本書）は同じ GitHub のリポジトリに載る。

---

### 文書の立ち位置

左から右へ段階が進む。矢印は、枠の中の文書をまとめて次へ渡す流れ。太い枠がこの文書で、ほかの文書は名前を押すと開く。

<!-- diagram:o-01 -->

<svg viewBox="0 -28 1084 690" role="img" aria-label="文書の立ち位置。左から、入力と計画、事前整理で作る設計の文書、要件定義から先の文書。下はどの段階でも使う文書。太い枠がこの文書" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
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
  <text x="228" y="238" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AI 駆動開発</text>
  <text x="321.182" y="238" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">作り方</text>
  <a href="../system-implementation-design.html"><title>システムインプリメント設計を開く</title>
  <rect x="226" y="248" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システムインプリメント設計</text>
  </a>
  <rect x="518" y="248" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="267" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発の将来像</text>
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
  <text x="12" y="163" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">入力と計画</text>
  <rect x="10" y="177" width="150" height="46" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="196" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GrowthNow</text>
  <text x="19" y="214" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ブループリント</text>
  <rect x="10" y="253" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プログラム計画</text>
  <a href="../pre-project-plan.html"><title>事前整理の計画を開く</title>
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
  <text x="12" y="597" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">学習</text>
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

**渡す物**: [知識からデータモデル・アプリ構成を作る](../implementation/02-knowledge-generation.md)。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」。

<!-- /diagram:o-01 -->

## 0. 先に結論

1. **データの置き場所と管理で整理した「意味の正本」は、そのまま Claude Code の入力になる。** 業務用語・エンティティ台帳・判定ルール・決定と未決を Claude Code が読み、案件ごとにデータモデル案とアプリ構成案を作る（§2）
2. **直近は、知識を GitHub に置き、生成物は Pull Request の差分として出す。** 決めるのは人だ。承認された差分だけが main に入り、次の案件の入力になる（還流。§4）
3. **品質は知識の形と機械検査で守る。** [データモデル](04-data.md)の判定基準（2 つ以上のアプリが、業務の処理中に同じ値を使うか）などを検査 V1〜V8 にして、PR ごとに Actions で走らせる。LLM の判断だけには頼らない（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §5）
4. **最初の検証は GrowthNow 自身で行う。** 知識から[データモデル](04-data.md)の仕分けを作り直させ、手で書いた仕分けと突き合わせて、知識に書けていないことを見つける（再現テスト。インプリメント設計「知識からデータモデル・アプリ構成を作る」 §8）
5. **本書の段階は生成の段階 G1〜G3 と呼び、データ管理の段階 1〜3（[データの置き場所と管理](05-data-future.md) §8）と区別する**（§6 に対応表）。G1・G2 の流れは GitHub と Claude Code だけで始められ、知識の置き場所に AWS（Glue Data Catalog）を使うのは G3 からだ（D-12: クラウドは本番 AWS と決定。環境と運用の AWS は下の 8）
6. **決めることは次の候補だ**: 知識の形式・置くリポジトリ・顧客ごとの知識の分け方・再現テストの合格基準・データスチュワード（N10〜N14）、過去の受託・SES の知識の使える範囲（N31）、ラインの置き場所・人へ回す範囲・知識と記録の共有（N32〜N34。[未決事項台帳](../open-questions.md)）。前提として、定義の原本を GitHub に置くか（N7）の決定が要る
7. **近い将来は、この流れを AI の自動ループ（ソフトウェアファクトリー）で回し、人は知識ベースの整理・次のアプリの仕様と事業・打鍵の結果の確認・例外の判断を受け持つ**（§2.2 の図 A-24、背景は §9。素案）。区分の確定・会計・税・電子帳簿保存法・権限などは例外として人に回す案だ（回す範囲は N33）
8. **環境もコード（IaC）で作って環境のデータを Claude Code に読ませ、運用保守も AI と協業する。どちらも直近から入れる案だ**（§9.10・§9.11。AWS 側は検証環境ができたときからで、時期は未決。確認事項一覧の AR-06-45）。IaC を何で書くか（N41）と、運用で AI に任せる範囲（N42）は未決だ

---

## 1. 何をしたいか

### 1.1 いまの作り方と、目指す作り方

| | いま | 目指す形 |
|---|---|---|
| 入力 | 人の頭の中と、既存のアーキテクチャ文書（アーキテクチャ全体像〜データの置き場所と管理） | **knowledge/ の構造化された知識** + 案件の入力（Issue） |
| データモデル | 人と Claude Code が対話で書く（[データモデル](04-data.md)の 63 行） | Claude Code が台帳の差分として**提案**する |
| 判定の根拠 | 文書の本文に書く | 台帳の項目（使うアプリ・処理中か）に書き、**検査が読む** |
| 確かめ方 | L2 の独立レビュー | 機械検査 V1〜V8 + L2 + 人の承認 |
| 次の案件 | 文書を読み直す | **承認済みの知識をそのまま読む** |

全行を判定基準に当てる確認は、人が書くと漏れる（例: 2 つ以上のアプリが関わるのに理由なく個別にした行。[データモデル](04-data.md) §3.2 に理由の表）。目指す形では、これを、区分と根拠を両向きに見る検査（V3）の (b)（個別なのに複数のアプリが処理中に使う行には理由を必須にする）にする。

### 1.2 AI に任せること・任せないこと

**直近（AI 駆動開発のブループリント。図 A-10）の線引きだ。** 近い将来（GrowthNow のソフトウェアファクトリー。図 A-24）は、人へ回す例外以外を人を通さずに流してマージする案だ（§9.5。人へ回す例外の範囲は N33）。

**任せる（提案まで）**

- 業務とエンティティの対応づけの候補
- 区分の判定案と根拠（使うアプリ・処理中か）
- ER 図・DDL の案と、アプリ構成案（どのスキーマに置くか・イベント・API）
- ADR の下書き（採った案・捨てた案）
- 検査結果の要約と、未検証事項の列挙

**任せない（人が決める）**

- 区分（ゴールデン／個別）の**確定**（データスチュワード）
- 未決事項（Q-NN）の決定（台帳の「決める人」）
- main へのマージ、知識の削除
- 顧客の業務データ（値）を読むこと。AI には**読ませない**（§3.3）

---

## 2. ブループリント（全体図）— 直近と近い将来

直近（生成の段階 G1〜G2）が AI 駆動開発のブループリント（図 A-10）、近い将来（G3 以降）が GrowthNow のソフトウェアファクトリー（図 A-24）だ。違いは §2.3、読み方は §2.4・§2.5、近い将来の背景（出典・部品・技術）は §9 だ。

- **直近（図 A-10）**: 人が Issue で依頼し、Claude Code が知識を読んでデータモデルと構成の**案**を PR で出し、人が承認する。1 本の流れを、人が毎回動かして毎回見る。**環境も IaC で書いて同じ流れで反映し、運用は AI が調べて人が判断する（⑦ 運用する）**
- **近い将来（図 A-24）**: AI のループが設計 → 開発 → テスト → リリース → 打鍵 → 運用を回し続ける。工程ごとのレビュー・差し戻し・承認も基本は AI が行う。**IaC はアプリと一緒に設計・リリースの工程を流れ、運用・監視は AWS Ops Agent が調べて次のチケットにする。**人の主な仕事は**知識ベースの整理**・**次のアプリの仕様と事業**・**打鍵の結果の確認**・**ループ中の例外の判断**になる（オーナー方針）

**どちらも作っていない。** 近い将来の図は素案だ。

### 2.1 直近（G1〜G2）— 人が依頼し、AI が案を出し、人が決める（A-10）

直近の流れを 1 枚にした図だ。左から右へ 7 段階（① 依頼する〜⑦ 運用する）、上から人・AI（Claude Code）・ソリューション（GitHub・AWS）の順に読む。破線の箱は、後で使う AWS と、まだ設計していないプログラムだ。

<!-- diagram:a-10 -->

<svg viewBox="0 -28 1084 636" role="img" aria-label="AI 駆動開発のブループリント（直近）。上に 1 依頼する、2 知識を読む、3 作る、4 確かめる、5 決める、6 反映・還流、7 運用するの 7 段階、横の帯に人、AI（Claude Code）、ソリューション（GitHub・AWS）と扱うもの。PM が Issue に書き、Skill model-gen が Issue を読み、knowledge/ を読む範囲を決め、Subagent が台帳差分・ER・DDL と構成・ADR・IaC を作って PR を出す。手元の検査と Actions の L2 の結果を人が読み、承認か差し戻し。差し戻しは AI が直して push する。main にマージした差分は knowledge/ に還流し、次の案件で読まれる。AWS の環境への反映と運用は後で使う。運用では AWS Ops Agent と Claude Code が読み取りで調べ、人へ結果を返し、Issue と改善の PR を出す。プログラムを作る流れは未設計。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA10" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M96 0 H227 L236 17 L227 34 H96 L105 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M237 0 H368 L377 17 L368 34 H237 L246 17 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M378 0 H509 L518 17 L509 34 H378 L387 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M519 0 H650 L659 17 L650 34 H519 L528 17 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M660 0 H791 L800 17 L791 34 H660 L669 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M801 0 H932 L941 17 L932 34 H801 L810 17 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M942 0 H1073 L1082 17 L1073 34 H942 L951 17 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="96" y="44" width="988" height="86" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="96" y="142" width="988" height="108" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="96" y="274" width="988" height="90" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="96" y="386" width="988" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="96" y="484" width="988" height="74" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="44" width="96" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(39.0,50.5)"><circle cx="9.00" cy="5.10" r="3.75" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.80 17.25 Q2.25 9.90 9.00 9.90 Q15.75 9.90 16.20 17.25" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="142" width="96" height="108" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="274" width="22" height="204" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="274" width="74" height="90" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="386" width="74" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="484" width="96" height="74" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M106 120 L106 282" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M167 282 L167 238" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M220 198 L239 198" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M293 282 L293 238" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M351 398 L351 238" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M359 198 L380 198" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M439 238 L439 282" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M508 318 L521 318" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M581 282 L581 238" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M581 158 L581 120" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M641 87 L662 87" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M722 120 L722 158" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M722 238 L722 268 L492 268 L492 282" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M791 120 L791 282" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M798 318 L813 318" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M933 282 L933 120" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M901 354 L901 398" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M841 354 L841 367 L293 367 L293 354" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M919 434 L944 434" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M1068 434 L1076 434 L1076 198 L1064 198" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <path d="M1004 158 L1004 120" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
  <path d="M1004 238 L1004 282" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA10)"/>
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
  <g><title>Claude</title><rect x="38.0" y="151.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(40.8,153.8) scale(0.6) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="48" y="186" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI</text>
  <text x="48" y="203" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code</text>
  <text x="48" y="220" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む・作る・</text>
  <text x="48" y="237" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確かめる</text>
  <text x="11" y="380.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)" transform="rotate(-90 11 376)">ソリューション</text>
  <text x="59" y="315" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="59" y="332" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">いま使える</text>
  <text x="59" y="402.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS</text>
  <text x="59" y="419.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">G3 から</text>
  <text x="59" y="436.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（環境は</text>
  <text x="59" y="453.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検証環境</text>
  <text x="59" y="470.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">から）</text>
  <text x="48" y="525.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">扱うもの</text>
  <rect x="98" y="54" width="120" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="158" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PM</text>
  <text x="158" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件・要求を</text>
  <text x="158" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue に書く</text>
  <rect x="239" y="54" width="120" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="299" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">業務の担当</text>
  <text x="299" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">用語・業務フローを</text>
  <text x="299" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PR で直す</text>
  <rect x="521" y="54" width="120" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="581" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レビュー</text>
  <text x="581" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分と検査結果と</text>
  <text x="581" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未検証事項を読む</text>
  <rect x="662" y="54" width="136" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="730" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認</text>
  <text x="730" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ: スチュワード</text>
  <text x="730" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構成: アーキ担当</text>
  <rect x="803" y="54" width="136" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="871" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">次の案件</text>
  <text x="871" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">還流した知識から</text>
  <text x="871" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">始める</text>
  <rect x="944" y="54" width="136" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1012" y="74.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">運用の判断</text>
  <text x="1012" y="91.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原因判断・顧客連絡</text>
  <text x="1012" y="108.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">操作は1件ずつ承認</text>
  <rect x="114" y="158" width="106" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="167" y="176.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Skill</text>
  <text x="167" y="194.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">model-gen</text>
  <text x="167" y="211.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue を読み</text>
  <text x="167" y="228.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ブランチを切る</text>
  <g><title>Claude</title><rect x="118.0" y="147.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(120.5,149.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="239" y="158" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="299" y="176.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">読む範囲を</text>
  <text x="299" y="194.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">決める</text>
  <text x="299" y="211.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CLAUDE.md も読む</text>
  <text x="299" y="228.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読んだ一覧を記録</text>
  <g><title>Claude</title><rect x="243.0" y="147.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(245.5,149.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="380" y="158" width="122" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="441" y="176.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Subagent</text>
  <text x="441" y="194.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">が作る</text>
  <text x="441" y="211.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳差分・ER・DDL</text>
  <text x="441" y="228.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構成・ADR・IaC</text>
  <g><title>Claude</title><rect x="384.0" y="147.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(386.5,149.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="521" y="158" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="581" y="185.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Hooks・検査</text>
  <text x="581" y="202.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">V1〜V8 を手元で</text>
  <text x="581" y="219.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 レビュー</text>
  <g><title>Claude</title><rect x="525.0" y="147.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(527.5,149.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="662" y="158" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="722" y="185.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">直す</text>
  <text x="722" y="202.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">指摘を反映</text>
  <text x="722" y="219.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自動は 1 回まで</text>
  <g><title>Claude</title><rect x="666.0" y="147.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(668.5,149.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="803" y="158" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="863" y="185.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">記録を残す</text>
  <text x="863" y="202.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">task-log・Memory</text>
  <text x="863" y="219.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読んだ版と未検証</text>
  <g><title>Claude</title><rect x="807.0" y="147.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(809.5,149.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="944" y="158" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1004" y="176.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">原因と</text>
  <text x="1004" y="194.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">予防策を出す</text>
  <text x="1004" y="211.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Ops Agent</text>
  <text x="1004" y="228.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code</text>
  <g><title>Claude</title><rect x="948.0" y="147.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(950.5,149.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="98" y="282" width="120" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="158" y="296.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Issues</text>
  <text x="158" y="314.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Projects</text>
  <text x="158" y="331.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue テンプレート</text>
  <text x="158" y="348.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件ボード</text>
  <g><title>GitHub</title><rect x="196.0" y="271.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(198.5,273.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="239" y="282" width="102" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="290" y="305.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">knowledge/</text>
  <text x="290" y="322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">main が正本</text>
  <text x="290" y="339.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">タグで版</text>
  <g><title>GitHub</title><rect x="243.0" y="271.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(245.5,273.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="380" y="282" width="128" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="444" y="305.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ブランチ・PR</text>
  <text x="444" y="322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">proposals/{案件}/</text>
  <text x="444" y="339.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">前提・未検証を記す</text>
  <g><title>GitHub</title><rect x="384.0" y="271.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(386.5,273.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="521" y="282" width="120" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="581" y="296.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="581" y="314.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <text x="581" y="331.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検査 V1〜V8・L2</text>
  <text x="581" y="348.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IaC の差分</text>
  <g><title>GitHub Actions</title><rect x="525.0" y="271.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(527.5,273.5) scale(0.54167) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <rect x="662" y="282" width="136" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="730" y="305.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ルールセット</text>
  <text x="730" y="322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS</text>
  <text x="730" y="339.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認と検査が必須</text>
  <g><title>GitHub</title><rect x="666.0" y="271.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(668.5,273.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="813" y="282" width="128" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="877" y="305.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">main・Pages</text>
  <text x="877" y="322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージで知識更新</text>
  <text x="877" y="339.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳と ER を公開</text>
  <g><title>GitHub</title><rect x="817.0" y="271.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(819.5,273.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="944" y="282" width="120" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1004" y="305.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Issue・改善 PR</text>
  <text x="1004" y="322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IaC・コードを直す</text>
  <text x="1004" y="339.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">次の ① の依頼に</text>
  <g><title>GitHub</title><rect x="948.0" y="271.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(950.5,273.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="241" y="398" width="132" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="307" y="412.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Glue Data</text>
  <text x="307" y="430.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Catalog</text>
  <text x="307" y="447.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検索 API で引く</text>
  <text x="307" y="464.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">東京は未確認</text>
  <g><title>AWS Glue</title><rect x="245.0" y="387.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(247.5,389.5) scale(0.20312) translate(-0,-0)"><g id="A10i0Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A10i0Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A10i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A10i0AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="803" y="398" width="116" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="861" y="421.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS の環境</text>
  <text x="861" y="438.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IaC を反映</text>
  <text x="861" y="455.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DDL・カタログ同期</text>
  <g><title>AWS</title><rect x="807.0" y="387.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(809.5,389.5) scale(0.325) translate(-0,-0)"><g id="A10i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A10i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A10i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="944" y="398" width="124" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="1006" y="421.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">運用の AWS</text>
  <text x="1006" y="438.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CloudWatch など</text>
  <text x="1006" y="455.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Ops Agent</text>
  <g><title>Amazon CloudWatch</title><rect x="948.0" y="387.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(950.5,389.5) scale(0.20312) translate(-0,-0)"><g id="A10i2Icon-Architecture/48/Arch_Amazon-CloudWatch_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A10i2Icon-Architecture-BG/48/Management-Governance" fill="#E7157B"> <rect id="A10i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M42.184,39.3811216 C42.184,37.1282698 40.347,35.2954581 38.089,35.2954581 C35.831,35.2954581 33.995,37.1282698 33.995,39.3811216 C33.995,41.6339735 35.831,43.4667852 38.089,43.4667852 C40.347,43.4667852 42.184,41.6339735 42.184,39.3811216 L42.184,39.3811216 Z M44.184,39.3811216 C44.184,42.7344587 41.45,45.4622252 38.089,45.4622252 C34.729,45.4622252 31.995,42.7344587 31.995,39.3811216 C31.995,36.0277846 34.729,33.3000181 38.089,33.3000181 C41.45,33.3000181 44.184,36.0277846 44.184,39.3811216 L44.184,39.3811216 Z M50.743,49.6157337 L45.846,45.2157884 C45.524,45.6398194 45.17,46.0379097 44.785,46.4050706 L49.671,50.8030205 C49.997,51.0953525 50.505,51.0714072 50.802,50.744155 C51.096,50.4179006 51.07,49.9110588 50.743,49.6157337 L50.743,49.6157337 Z M38.089,47.091502 C42.351,47.091502 45.818,43.6324067 45.818,39.3811216 C45.818,35.1298366 42.351,31.6707413 38.089,31.6707413 C33.829,31.6707413 30.362,35.1298366 30.362,39.3811216 C30.362,43.6324067 33.829,47.091502 38.089,47.091502 L38.089,47.091502 Z M52.081,48.1341194 C53.227,49.1667597 53.319,50.9357173 52.288,52.0801021 C51.735,52.6897091 50.971,53 50.205,53 C49.538,53 48.868,52.7655358 48.333,52.2866302 L43.172,47.6412457 C41.691,48.5521641 39.954,49.0869421 38.089,49.0869421 C32.725,49.0869421 28.362,44.7328919 28.362,39.3811216 C28.362,34.0293514 32.725,29.6753012 38.089,29.6753012 C43.454,29.6753012 47.818,34.0293514 47.818,39.3811216 C47.818,40.8447769 47.482,42.2286146 46.897,43.4757646 L52.081,48.1341194 Z M17.697,23.5383254 C17.697,23.9394088 17.72,24.3384968 17.767,24.722619 C17.802,25.0059715 17.713,25.2913194 17.524,25.5048315 C17.375,25.6714508 17.177,25.7831954 16.961,25.8241019 C15.084,26.3079961 12,27.7716514 12,32.1566309 C12,35.4800363 13.836,37.3138458 15.377,38.2676661 C16.049,38.6897017 16.64,38.9052092 17.138,38.9101978 L26.127,38.9101978 L26.127,40.9056378 L17.127,40.9056378 C16.243,40.8966584 15.3,40.577388 14.317,39.9588015 C12.708,38.9640747 10,36.6214281 10,32.1566309 C10,26.8876715 13.526,24.8642953 15.71,24.117003 C15.702,23.924443 15.697,23.7308853 15.697,23.5383254 C15.697,19.1603299 18.673,14.6217015 22.621,12.9784566 C27.232,11.0508615 32.119,12.0066773 35.687,15.5336176 C36.734,16.5672555 37.604,17.8084192 38.285,19.2361566 C39.203,18.5507229 40.304,18.1745825 41.459,18.1745825 C43.874,18.1745825 46.587,19.9684831 47.122,23.8895228 C50.58,24.7216213 54,27.27778 54,32.2174919 C54,35.1078868 52.864,37.4565197 50.713,39.0089721 L49.541,37.3926656 C51.173,36.2143583 52,34.4733368 52,32.2174919 C52,27.2388689 47.811,25.9997007 46.01,25.6983892 C45.743,25.6534918 45.505,25.5018384 45.351,25.2793468 C45.208,25.071821 45.15,24.8184001 45.186,24.5709656 C44.931,21.5319104 43.141,20.1700225 41.459,20.1700225 C40.402,20.1700225 39.409,20.6858438 38.734,21.5857873 C38.514,21.8791169 38.156,22.0297727 37.786,21.9748981 C37.422,21.9210212 37.118,21.6715912 36.993,21.3263801 C36.359,19.5743837 35.446,18.1027466 34.281,16.9513777 C32.851,15.5396039 28.933,12.506535 23.391,14.81925 C20.198,16.1492108 17.697,19.9784603 17.697,23.5383254 L17.697,23.5383254 Z" id="A10i2Amazon-CloudWatch_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="110" y="262" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">起票</text>
  <text x="172" y="262" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="297" y="262" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="355" y="381" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">G3 で検索</text>
  <text x="434" y="262" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">PR を出す</text>
  <text x="587" y="262" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">L2</text>
  <text x="587" y="140" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">結果</text>
  <text x="728" y="140" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">差し戻し</text>
  <text x="535" y="262" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">直して push</text>
  <text x="787" y="262" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認</text>
  <text x="929" y="140" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">次へ</text>
  <text x="905" y="381" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">反映</text>
  <text x="640" y="381" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">還流: 承認された差分が knowledge/ に入り、次の案件の ② で読まれる</text>
  <text x="931.5" y="428" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">使う</text>
  <text x="1072" y="262" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読み取り</text>
  <text x="1010" y="140" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">結果</text>
  <text x="999" y="262" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">Issue・PR</text>
  <rect x="98" y="491" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="166" y="509.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Issue</text>
  <rect x="239" y="491" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="307" y="509.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">知識の YAML</text>
  <rect x="380" y="491" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="448" y="509.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">差分・DDL・IaC</text>
  <rect x="521" y="491" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="589" y="509.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検査と講評</text>
  <rect x="662" y="491" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="730" y="509.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認の記録</text>
  <rect x="803" y="491" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="871" y="509.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">知識・SQL・環境</text>
  <rect x="944" y="491" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1012" y="509.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">環境のデータ</text>
  <rect x="380" y="525" width="136" height="28" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="448" y="543.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">プログラムは未設計</text>
  <text x="10" y="588" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="576" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="82" y="588" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">後で使う（AWS）・未設計</text>
  <path d="M240.88 584 L274.88 584" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA10)"/>
  <text x="280.88" y="588" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
  <path d="M322.88 584 L356.88 584" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA10)"/>
  <text x="362.88" y="588" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">差し戻しと、後で使う流れ</text>
</svg>

<!-- /diagram:a-10 -->

知識と環境の定義（IaC）は GitHub、AI が作るのは案まで、main に入れるのは人の承認だ。運用（⑦）で AI が見つけたことは、次の依頼（①）になる。各段階の中身は §2.4 の表で読む。

### 2.2 近い将来（G3 以降）— AI のループが回り、人は整理・確認・例外の判断（A-24）

近い将来の AI の自動ループを 1 枚にした図だ。中央の輪は投入口から下の辺を右へ進み、上の辺を左へ戻る。輪の外に、人の仕事（上）・知識ベース（左）・ラインを直すループ（下）を置いた。

<!-- diagram:a-24 -->

<svg viewBox="0 -28 1084 672" role="img" aria-label="GrowthNow のソフトウェアファクトリー（近い将来・素案）。中央は AI の自動ループで、両端を弧でつないだトラックの上に、投入口、設計、AI が承認、開発、AI が承認、テスト、AI が承認、リリース、段階反映、打鍵、運用・監視が並び、投入口へ戻る。各工程の中も AI が作る、別の AI がレビュー、承認か差し戻しを回す。例外だけループを止めて人を呼ぶ。ループの外に、人の仕事（知識ベースを整理する、次のアプリの仕様と事業を考える、例外を判断する、打鍵の結果を確認する）、知識ベース（AWS の S3・Glue Data Catalog・Aurora）、ラインを直すループ（実行の記録、定期の集計、改善案の PR、人が確かめて取り込む）がある。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA24" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA24" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M325 168 A84 114.0 0 0 0 245.1 247" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M245.1 317 A84 114.0 0 0 0 316 395.4" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M948 396 H950 A84 114.0 0 0 0 1029.9 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M1029.9 247 A84 114.0 0 0 0 950 168 H948" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <rect x="0" y="150" width="168" height="264" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="5" y="186" width="160" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="5" y="236" width="160" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="5" y="286" width="160" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="0" y="446" width="1084" height="156" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M416 396 L440 396" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M512 396 L536 396" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M636 396 L660 396" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M732 396 L756 396" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M854 396 L876 396" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M850 168 L656 168" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M524 168 L446 168" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M424 259 L446 259" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M546 259 L568 259" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M496 278 L496 294 L388 294 L388 278" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M476 361 L476 344" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M696 361 L696 344" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M912 361 L912 344" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M926 203 L926 314" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M220 72 L220 247" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M610 133 L610 72" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)" marker-start="url(#bA24)"/>
  <path d="M720 314 L720 72" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M168 282 L196 282" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M85 72 L85 150" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M366 431 L366 460" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M586 431 L586 460" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M805 431 L805 460" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M1032 317 L1032 460" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <path d="M924 500 L924 522" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M804 549 L704 549" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M464 549 L264 549" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA24)"/>
  <path d="M84 522 L84 414" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <text x="0" y="4" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人の仕事（PM・開発担当者・業務の担当）</text>
  <rect x="1" y="16" width="205" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(8.0,34.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="117.5" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">知識ベースを整理</text>
  <text x="117.5" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">過去案件を知識に（N31）</text>
  <text x="117.5" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">改善案も確かめる</text>
  <rect x="216" y="16" width="250" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(223.0,34.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="355" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">次のアプリの仕様と事業</text>
  <text x="355" y="57" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">意図と受け入れの条件を書く</text>
  <rect x="696" y="16" width="160" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(703.0,34.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="790" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">例外を判断</text>
  <text x="790" y="57" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">呼ばれたときだけ</text>
  <rect x="476" y="16" width="210" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(483.0,34.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="595" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">打鍵の結果を確認</text>
  <text x="595" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">後から録画・ログを見る</text>
  <text x="595" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">おかしければ戻す</text>
  <rect x="196" y="247" width="96" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="244" y="269.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">投入口</text>
  <text x="244" y="286.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様の</text>
  <text x="244" y="303.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">チケット</text>
  <g><title>GitHub</title><rect x="200.0" y="236.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(202.5,238.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="316" y="361" width="100" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="366" y="383.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">設計</text>
  <text x="366" y="400.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構成と IaC</text>
  <text x="366" y="417.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">も作る</text>
  <g><title>Claude</title><rect x="320.0" y="350.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(322.5,352.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="440" y="361" width="72" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="476" y="383" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI が</text>
  <text x="476" y="401" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認</text>
  <text x="476" y="418" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">設計検査</text>
  <rect x="536" y="361" width="100" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="586" y="383.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">開発</text>
  <text x="586" y="400.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">テストも</text>
  <text x="586" y="417.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">書く</text>
  <g><title>Claude</title><rect x="540.0" y="350.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(542.5,352.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="660" y="361" width="72" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="696" y="383" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI が</text>
  <text x="696" y="401" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認</text>
  <text x="696" y="418" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CI・講評</text>
  <rect x="756" y="361" width="98" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="805" y="383.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">テスト</text>
  <text x="805" y="400.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受け入れの</text>
  <text x="805" y="417.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">条件で判定</text>
  <g><title>Claude</title><rect x="760.0" y="350.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(762.5,352.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="876" y="361" width="72" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="383" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI が</text>
  <text x="912" y="401" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認</text>
  <text x="912" y="418" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受け入れ</text>
  <rect x="977" y="247" width="104" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1029" y="269.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">リリース</text>
  <text x="1029" y="286.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">本番 AWS へ</text>
  <text x="1029" y="303.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC は Vercel</text>
  <g><title>GitHub Actions</title><rect x="981.0" y="236.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(983.5,238.5) scale(0.54167) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <rect x="850" y="133" width="98" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="899" y="155.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">段階反映</text>
  <text x="899" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI が判定し</text>
  <text x="899" y="189.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">悪ければ戻す</text>
  <rect x="524" y="133" width="132" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="590" y="155.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">打鍵</text>
  <text x="590" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI が Playwright</text>
  <text x="590" y="189.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">で画面を操作</text>
  <rect x="312" y="133" width="134" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="379" y="155.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">運用・監視</text>
  <text x="379" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CloudWatch と</text>
  <text x="379" y="189.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Ops Agent</text>
  <g><title>Amazon CloudWatch</title><rect x="316.0" y="122.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(318.5,124.5) scale(0.20312) translate(-0,-0)"><g id="A24i0Icon-Architecture/48/Arch_Amazon-CloudWatch_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A24i0Icon-Architecture-BG/48/Management-Governance" fill="#E7157B"> <rect id="A24i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M42.184,39.3811216 C42.184,37.1282698 40.347,35.2954581 38.089,35.2954581 C35.831,35.2954581 33.995,37.1282698 33.995,39.3811216 C33.995,41.6339735 35.831,43.4667852 38.089,43.4667852 C40.347,43.4667852 42.184,41.6339735 42.184,39.3811216 L42.184,39.3811216 Z M44.184,39.3811216 C44.184,42.7344587 41.45,45.4622252 38.089,45.4622252 C34.729,45.4622252 31.995,42.7344587 31.995,39.3811216 C31.995,36.0277846 34.729,33.3000181 38.089,33.3000181 C41.45,33.3000181 44.184,36.0277846 44.184,39.3811216 L44.184,39.3811216 Z M50.743,49.6157337 L45.846,45.2157884 C45.524,45.6398194 45.17,46.0379097 44.785,46.4050706 L49.671,50.8030205 C49.997,51.0953525 50.505,51.0714072 50.802,50.744155 C51.096,50.4179006 51.07,49.9110588 50.743,49.6157337 L50.743,49.6157337 Z M38.089,47.091502 C42.351,47.091502 45.818,43.6324067 45.818,39.3811216 C45.818,35.1298366 42.351,31.6707413 38.089,31.6707413 C33.829,31.6707413 30.362,35.1298366 30.362,39.3811216 C30.362,43.6324067 33.829,47.091502 38.089,47.091502 L38.089,47.091502 Z M52.081,48.1341194 C53.227,49.1667597 53.319,50.9357173 52.288,52.0801021 C51.735,52.6897091 50.971,53 50.205,53 C49.538,53 48.868,52.7655358 48.333,52.2866302 L43.172,47.6412457 C41.691,48.5521641 39.954,49.0869421 38.089,49.0869421 C32.725,49.0869421 28.362,44.7328919 28.362,39.3811216 C28.362,34.0293514 32.725,29.6753012 38.089,29.6753012 C43.454,29.6753012 47.818,34.0293514 47.818,39.3811216 C47.818,40.8447769 47.482,42.2286146 46.897,43.4757646 L52.081,48.1341194 Z M17.697,23.5383254 C17.697,23.9394088 17.72,24.3384968 17.767,24.722619 C17.802,25.0059715 17.713,25.2913194 17.524,25.5048315 C17.375,25.6714508 17.177,25.7831954 16.961,25.8241019 C15.084,26.3079961 12,27.7716514 12,32.1566309 C12,35.4800363 13.836,37.3138458 15.377,38.2676661 C16.049,38.6897017 16.64,38.9052092 17.138,38.9101978 L26.127,38.9101978 L26.127,40.9056378 L17.127,40.9056378 C16.243,40.8966584 15.3,40.577388 14.317,39.9588015 C12.708,38.9640747 10,36.6214281 10,32.1566309 C10,26.8876715 13.526,24.8642953 15.71,24.117003 C15.702,23.924443 15.697,23.7308853 15.697,23.5383254 C15.697,19.1603299 18.673,14.6217015 22.621,12.9784566 C27.232,11.0508615 32.119,12.0066773 35.687,15.5336176 C36.734,16.5672555 37.604,17.8084192 38.285,19.2361566 C39.203,18.5507229 40.304,18.1745825 41.459,18.1745825 C43.874,18.1745825 46.587,19.9684831 47.122,23.8895228 C50.58,24.7216213 54,27.27778 54,32.2174919 C54,35.1078868 52.864,37.4565197 50.713,39.0089721 L49.541,37.3926656 C51.173,36.2143583 52,34.4733368 52,32.2174919 C52,27.2388689 47.811,25.9997007 46.01,25.6983892 C45.743,25.6534918 45.505,25.5018384 45.351,25.2793468 C45.208,25.071821 45.15,24.8184001 45.186,24.5709656 C44.931,21.5319104 43.141,20.1700225 41.459,20.1700225 C40.402,20.1700225 39.409,20.6858438 38.734,21.5857873 C38.514,21.8791169 38.156,22.0297727 37.786,21.9748981 C37.422,21.9210212 37.118,21.6715912 36.993,21.3263801 C36.359,19.5743837 35.446,18.1027466 34.281,16.9513777 C32.851,15.5396039 28.933,12.506535 23.391,14.81925 C20.198,16.1492108 17.697,19.9784603 17.697,23.5383254 L17.697,23.5383254 Z" id="A24i0Amazon-CloudWatch_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="352" y="232" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">各工程の中も AI が回す</text>
  <rect x="352" y="240" width="72" height="38" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="388" y="263.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">作る</text>
  <rect x="446" y="240" width="100" height="38" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="496" y="263.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レビュー</text>
  <rect x="568" y="240" width="72" height="38" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="604" y="263.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">承認</text>
  <text x="442" y="290" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">差し戻し</text>
  <text x="748" y="236" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AI の自動ループ</text>
  <text x="748" y="254" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">近い将来・素案</text>
  <text x="748" y="272" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">承認まで AI が回す</text>
  <rect x="422" y="314" width="512" height="30" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="678" y="333.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">例外だけ人へ（ループを止めて呼ぶ。案・範囲は N33）</text>
  <text x="84" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">知識ベース（AWS）</text>
  <g><title>Amazon S3</title><rect x="10.0" y="197.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(12.8,199.8) scale(0.225) translate(-0,-0)"><g id="A24i1Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A24i1Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A24i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A24i1Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A24i1Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="35" y="212" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">Amazon S3</text>
  <g><title>AWS Glue</title><rect x="10.0" y="247.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(12.8,249.8) scale(0.225) translate(-0,-0)"><g id="A24i2Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A24i2Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A24i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A24i2AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="35" y="262" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">Glue Data Catalog</text>
  <g><title>Amazon Aurora</title><rect x="10.0" y="297.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(12.8,299.8) scale(0.225) translate(-0,-0)"><g id="A24i3Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A24i3Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A24i3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A24i3Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="35" y="312" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">Amazon Aurora</text>
  <text x="84" y="346" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">製品・過去の案件・開発の</text>
  <text x="84" y="362" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">仕方・環境の知識を置く</text>
  <text x="84" y="386" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案。版と承認は GitHub</text>
  <text x="84" y="402" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本の置き場所は未決（N7）</text>
  <text x="1074" y="594" text-anchor="end" font-size="14" font-weight="700" fill="var(--text)">ラインを直すループ（取り込むかは人が決める）</text>
  <rect x="190" y="460" width="884" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="632" y="484.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">実行の記録が GitHub に残る（PR・Issue・Actions の結果。全工程）</text>
  <rect x="804" y="522" width="240" height="54" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="924" y="545" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">定期の集計</text>
  <text x="924" y="562" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Actions × Claude Code</text>
  <rect x="464" y="522" width="240" height="54" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="584" y="545" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">改善案の PR</text>
  <text x="584" y="562" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code が出す</text>
  <rect x="20" y="522" width="244" height="54" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(27.0,539.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="156" y="545" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人が確かめて取り込む</text>
  <text x="156" y="562" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM・開発担当者</text>
  <text x="90" y="436" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">改善が戻る</text>
  <text x="10" y="630" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="618" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="630" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ループを止める条件</text>
  <path d="M208.0 626 L242.0 626" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA24)"/>
  <text x="248" y="630" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
  <path d="M290.0 626 L324.0 626" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA24)"/>
  <text x="330" y="630" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">差し戻し・例外・記録（条件つき・戻り）</text>
</svg>

<!-- /diagram:a-24 -->

工程ごとの中身、土台、例外は §2.5 の表と一覧に、背景は §9 にある。

### 2.3 直近と近い将来の違い

| | 直近（図 A-10・G1〜G2） | 近い将来（図 A-24・G3 以降） |
|---|---|---|
| 人の主な仕事 | 依頼を書く・案を読む・承認する（毎回） | 知識ベースの整理（過去案件・AI の改善案のチェック）、次のアプリの仕様と事業、打鍵の結果の確認、例外の判断 |
| AI がやる範囲 | データモデルと構成の**案**まで（プログラムを作る流れは素案だけ。インプリメント設計「BDD のループ」） | 設計 → 開発 → テスト → リリース → 打鍵 → 運用（各工程の中もループ） |
| 動き出すきっかけ | 人が Issue を書く | 仕様のチケットに加えて、定期・監視・顧客の依頼・前の工程の合格（トリガー） |
| 人が見るところ | すべての PR（CODEOWNERS の承認） | ループが止めて呼んだ例外（§2.5）、打鍵の結果（後から）、仕様（人が書く）、ラインを直す改善案の PR、移行の突き合わせの結果 |
| 確かめ方 | 機械検査 V1〜V8 + 独立レビュー L2 + 人の承認 | 工程の間で AI がレビューし、差し戻すか承認する（設計の検査・CI・受け入れ・段階反映）。打鍵も AI（Playwright） |
| 知識の置き場所 | GitHub の `knowledge/`（G3 から Glue Data Catalog へ同期） | **AWS の知識ベース**（S3・Glue Data Catalog・Aurora）。版と承認は GitHub。正本をどちらに置くかは未決（定義の原本を GitHub に置くか（N7）の範囲を広げるかも未決） |
| 環境（インフラ） | IaC で書き、人が承認して反映する | 設計とリリースの工程で IaC も扱う。本番環境に触れる変更は例外として人へ（案。N42: 運用で AI に任せる範囲）。流れの違いは §9.10 の表 |
| 運用保守 | AI が読み取りで調べて案を出し、人が判断・承認する | 調べた結果を次のチケットにする。本番環境の操作は人の承認のまま（案。N42）。場面ごとの分担は §9.11 の表 |
| ラインを直すのは | 人（Skill・検査を手で直す） | AI が PR・Issue・Actions の結果を定期に集計して改善案を出し、**人がチェックして取り込む** |
| 前提・未決 | N7（定義の原本）・N10（知識の形式）・N11（知識のリポジトリ）・N13（再現テストの合格基準）・N14（データスチュワード）・N41（IaC の書き方）・N42（運用で AI に任せる範囲） | 左に加えて N31（過去案件）・N32（ラインの置き場所）・N33（人へ回す範囲）・N34（知識と記録の共有） |

**近い将来へは一度に移らない。** 信頼が先、並列は後だ（§9.6）。G3 の入り口では近い将来のラインでも全部の変更を人が見るところから始め、自動の検査で足りると分かった種類から人の確認を外していく。

### 2.4 直近（A-10）の読み方

図の 7 段階ごとに、誰が何をし、どのソリューションを使うかを表にした。

| 段階 | 人（決める・承認する） | AI＝Claude Code（読む・作る・確かめる） | ソリューション（置く・つなぐ・守る） |
|---|---|---|---|
| ① 依頼する | PM が案件・要求を Issue に書く | Skill `model-gen` が Issue を読み、`gh` でブランチを切る | **GitHub Issues・Projects**（Issue テンプレート・案件ボード） |
| ② 知識を読む | 業務の担当が用語・業務フローを PR で直す（ふだんの保守） | Skill が読む範囲を決め、**読んだファイルの一覧を記録する**。CLAUDE.md とルールも読む | **リポジトリの `knowledge/`**（main が正本、タグで版）。生成の段階 G3 で **AWS Glue Data Catalog** の検索 API |
| ③ 作る | — | Subagent `data-architect` が台帳差分・ER・DDL を作り、PR を出す。データモデルの承認後に `system-architect` が構成・ADR と **IaC**（環境の定義。§9.10）を別の PR で作る（§7.2） | **ブランチと Pull Request**（`proposals/{案件}/`、本文に前提・未検証事項） |
| ④ 確かめる | 差分・検査結果・未検証事項を読む | Hooks で機械検査を手元で走らせる（V1〜V3 は G1、V4〜V8 は G2 以降）。`claude-code-action` で L2 レビュー | **GitHub Actions**（`validate` = V1〜V8、`review` = L2、IaC の差分） |
| ⑤ 決める | 承認（データはスチュワード、構成はアーキ担当）か差し戻し | 差し戻しを直して同じ PR に push（自動の直しは 1 回まで） | **ルールセット・CODEOWNERS**（承認と検査合格が無いと main に入らない） |
| ⑥ 反映・還流 | 次の案件は還流した知識から始める | task-log・Memory に、読んだ知識の版と未検証事項を残す | **main・GitHub Pages**（知識の更新・台帳と ER の公開）。**AWS の環境**は IaC を Actions が反映する（最初は検証環境から）。G3 で **Amazon Aurora**（DDL 適用）と **Glue Data Catalog**（同期） |
| ⑦ 運用する | 障害の原因を判断し、顧客へ連絡する。環境の操作を 1 件ずつ承認する | **AWS Ops Agent** と Claude Code（AWS の MCP サーバー）が読み取りで環境のデータを読み、障害の原因・対処・予防策を出す。結果を Issue に、直しを IaC・コードの PR にする（次の ①） | **CloudWatch・CloudTrail・AWS Ops Agent**（AWS）、**Issues**（GitHub） |

**図の最下段「扱うもの」は、各段階で読み書きする物を 1 語にまとめたものだ。** ファイル名まで書くと次の表になる。

| 段階 | 扱うもの |
|---|---|
| ① 依頼する | Issue（ラベル `ai:model-gen`）、Issue テンプレート `case-intake` |
| ② 知識を読む | `knowledge/` の `business/*.yaml`（業務の知識 K1）・`model/entities/*.yaml`（エンティティ台帳 K3）・`rules/` `arch/` `decisions/`（判定ルール・アーキ標準・決定と未決の K4〜K6）、`CLAUDE.md`・`.claude/`。読んだファイルの一覧を PR 本文に載せる |
| ③ 作る | `proposals/{案件}/` の `entities-diff.yaml`（台帳の差分と判定の根拠）・ER 図・**DDL 案**（表・列・制約・RLS。[インプリメント設計「エージェントチームとハーネス」](../implementation/08-agent-teams.md) §5.6 の案を採る場合は、台帳の YAML から生成器が作る）、`arch.md`・`adr.md`（別の PR）、**IaC のコード**（インフラのリポジトリ。書き方は N41） |
| ④ 確かめる | 検査のプログラム `tools/validate/`（V1〜V8）、`schemas/`（JSON Schema）、チェック結果、L2 の講評、IaC の差分（反映の前に何が変わるか） |
| ⑤ 決める | `CODEOWNERS`、PR のレビュー（承認の記録） |
| ⑥ 反映・還流 | `knowledge/` とタグ、**`db/migrations/`**（版番号つきの SQL）・`db/reference/`（リファレンス値。どちらも [インフラ構成](03-infrastructure.md) §8）、台帳と ER の HTML、task-log・Memory、環境（IaC で反映した状態） |
| ⑦ 運用する | 環境のデータ（状態・ログ・CloudTrail・費用）、調査の記録（原因・対処・予防策）、Issue（障害・改善） |

**図の「プログラムは未設計」は、製品のプログラム（API・画面・テスト）を指す。** 本書の流れ（§4）が作るのはデータモデルと構成の案までで、プログラムを生成する流れは本書では設計していない（素案は [インプリメント設計「BDD のループ」](../implementation/09-bdd-loop.md)）。③ の DDL 案を ⑥ の `db/migrations/` へ移す手順も未定だ（確認事項一覧の AR-06-17）。

**表と図は、すべての部品が揃ったとき（生成の段階 G2 以降）の姿だ。** いまはどれも作っていない（確認事項一覧の AR-06-1）。それぞれの設定は、AI 側が [インプリメント設計「AI 駆動開発の環境」](../implementation/01-claude-code.md)・[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md)、GitHub が [インプリメント設計「GitHub」](../implementation/03-github.md)、AWS が [インプリメント設計「クラウド」](../implementation/04-cloud.md) だ。

図は `tools/visual/erp_figs_arch_d.py` で描き、`tools/visual/gen-erp-diagrams.py` で差し込む。

**図のソリューションの AWS の段（破線の箱）は、生成の段階 G3 で使う**（§6。データ管理の段階 2〜3 に当たる）。**環境（⑥）と運用（⑦）の AWS は、AWS の検証環境（まだ無い。D-12）ができたときから IaC で作り、AI と運用する案だ。**最初の環境から IaC にしておけば、後から手で作った環境をコードに起こし直す手間が出ない。

Claude Code から Glue を引くのは、Skill から検索 API を呼ぶ形を想定している（[データの置き場所と管理](05-data-future.md) §0 の 7）。MCP でつなぐ AWS Context は東京に提供されていない。Glue Data Catalog の業務文脈の機能が東京で使えるかは未確認で、Aurora のテーブルの中身の取り込みはプレビューだ（データの置き場所と管理 §9.1）。

### 2.5 近い将来（A-24）の読み方

**AI の自動ループ（中央の輪）**: 投入口から設計 → 開発 → テスト → リリース → 打鍵 → 運用・監視と回り、運用・監視で見つかった異常と改善の候補が次のチケットとして投入口へ戻る。工程の間の関門は 4 つで、**レビュー・差し戻し・承認も基本は AI が行う**（ループの中の「作る → レビュー → 承認／差し戻し」）。作るのは Claude Code、レビューするのは作り手と別の AI（観点表で講評する。Anthropic の記事の「作る役と評価する役を分ける」）、基準を満たせば AI が承認して次へ流す。直らないときと、例外に当たるときだけループを止めて人を呼ぶ。

| 工程 | AI がやること | 次へ流す条件（AI のレビューと承認） | 人に回るとき |
|---|---|---|---|
| 投入口 | 仕様のチケット（Issue）を受け、足りない点を問い返す（監視や定期の起動も受ける） | — | 仕様が曖昧で決められない |
| 設計 | データモデル（台帳の差分）・構成・ADR・画面の仕様と IaC を作る（§4 の `model-gen`・`arch-gen`、§9.10） | 設計の検査（機械検査 V1〜V8・別の AI の講評） | 区分（ゴールデン／個別）の確定、会計・権限に関わる設計 |
| 開発 | API・画面・移行を作り、テストも書く | CI（型・lint・単体テスト）と、コードの AI レビュー | AI の差し戻しで直らない |
| テスト | 結合・E2E を動かし、受け入れの条件で判定する | 受け入れ（証拠で判定。ログ・画面） | 受け入れの条件そのものが合わない |
| リリース | Actions が IaC とアプリを本番 AWS（ECS・Aurora）へ反映する。PoC は Vercel（D-12） | 段階反映（少しずつ出し、AI が判定し、悪ければ戻す） | 戻しても直らない。本番環境に触れる IaC の変更（人へ回す範囲は N42。確認事項一覧の AR-06-46） |
| 打鍵 | **Playwright で画面を操作し、録画・画面・ログを残す**。段階反映で一部に出したあと、全体に広げる前に行う案 | — | **人が後から結果を確認する** |
| 運用・監視 | CloudWatch で見張り、AWS Ops Agent が障害を調べて原因・予防策を出し、異常・改善の候補をチケットにする（§9.11） | — | 障害の原因の判断、本番環境の操作の承認（案。N42） |

- 打鍵を本番で行うか、検証環境で行うかは未決だ（確認事項一覧の AR-06-37）
- 打鍵の結果の確認は、全体への反映を止めない案だ。おかしければ人が差し戻して反映を戻す（確認事項一覧の AR-06-39）

**開発（実装）を回す流れは、[インプリメント設計「BDD のループ」](../implementation/09-bdd-loop.md) に素案を置いた**（Gherkin の仕様書を読み、テストを先に書き、E2E まで通してから人がエビデンスで受け入れる）。この人の受入はマージの前に置く直近（G1〜G2）の形で、上の表の打鍵（反映のあと・止めない）とは別の関門だ。近い将来に受入を AI の承認へ移すかは未決（例外として人へ回す範囲の候補 N33、確認事項一覧の AR-06-39）。チームの構成は [インプリメント設計「エージェントチームとハーネス」](../implementation/08-agent-teams.md)。工程の切り方と検査の置き方は案だ。

**人の仕事（上段）**: 担うのは PM・開発担当者・業務の担当だ（誰が何を受け持つかは決めていない）。

| 人の仕事 | 中身 | 図の線 |
|---|---|---|
| 知識ベースを整理する | 過去の受託・SES・自社の案件を、顧客を特定しない形で知識にする（過去の受託・SES の業務知識 K9。使ってよい範囲は N31）。AI が出した改善案をチェックして取り込む | 知識ベースへ |
| 次のアプリの仕様と事業を考える | 何を作るか・順番・価格。意図と受け入れの条件を書く（AI が問い返す。グリル） | 投入口へ |
| ループ中の例外を確認・判断する | ラインが止めて呼んだときだけ見る。決めたことは知識に戻す | 例外の呼び出しから |
| 打鍵の結果を確認する | AI が残した録画・画面・ログを見る。おかしければ差し戻す | 打鍵の工程と行き来 |

**例外（ラインを止めて人を呼ぶ）**は、次のどれかだ（案。人へ回す範囲は N33。理由は §9.5）。

- 判定基準を満たせない、または AI の差し戻しで直らない
- 区分の確定・会計・税・電子帳簿保存法・権限・テナント・公開 API の契約に触れる
- 検査を弱める
- 本番環境を操作する（任せる範囲は N42）
- 予算を超える

**知識ベース（左）**: AWS に置く案だ（オーナー方針）。ループの各工程は、ハーネス（Skill・ルール）を通して要るものだけを読む（図の知識ベースから投入口への線は、ループが知識を読むことを表す）。置くのは、製品の知識（K1〜K8）・過去の案件の知識（K9）・開発の仕方の知識（K10・案）・環境の知識（K11・案）だ（中身は §3.1）。

| AWS のサービス | 置くもの（案） | 根拠・未確認 |
|---|---|---|
| Amazon S3 | 過去案件の資料・知識のファイル（YAML・文書） | 置き方は設計していない |
| AWS Glue | Data Catalog にメタデータ（用語・台帳・業務文脈） | データ管理の段階 2〜3。業務文脈の機能が東京で使えるかは未確認（[データの置き場所と管理](05-data-future.md) §9.1） |
| Amazon Aurora | 実物のスキーマ・リファレンス値 | [インフラ構成](03-infrastructure.md) §8 |

版と承認は GitHub で持ち、Actions で AWS へ同期する形はデータの置き場所と管理と同じだ。**知識の正本を AWS 側に移すかは決めていない**（定義の原本を GitHub に置くか（N7）の範囲を知識ベース全体に広げるかも未決。確認事項一覧の AR-06-36）。

**ラインを直すループ（下段）**: ループの全工程の結果は、実行の記録として GitHub に残る（PR・Issue・Actions の結果。AI のレビュー・承認・差し戻し、やり直しの回数、止まった工程、費用、人の介入）。一定の期間ごと（週次・PR n 件ごとなどの案）に **GitHub Actions が起動し、Claude Code が記録を集計**して、Skill・検査・ルール・知識を直す改善案を PR で出す。**取り込むかを決めるのは人（PM・開発担当者）**で、検査や権限を緩める変更は人だけができる（§9.3）。

**土台**は次のとおりだ。

| 土台 | 使い方 |
|---|---|
| ハーネス | ルール・Skill・検査・権限 |
| GitHub | リポジトリ・PR・Issue |
| GitHub Actions | ループの起動・状態・ログ |
| Claude Code | Skill・Subagent・Agent SDK |
| モデル（Claude） | 製品の中の AI エージェントを Claude Code に寄せる決定（D-11）を開発側にも当てはめる案。経路（Bedrock 東京か API か）は未決 |
| AWS Ops Agent | 障害の調査・リスク判定（§9.11） |
| IaC | 環境の定義。何で書くかは未決（N41。§9.10） |
| Playwright | 打鍵・E2E の操作と録画 |
| ランナー（Ubuntu） | 使い捨て（実行ごとに消える） |
| Docker | 手元と CI で同じ土台（§9.7） |

図の AWS のアイコンは AWS Architecture Icons（公式の配布物の 2026 年 7 月 31 日の版）、ほかの製品のアイコンは Simple Icons 16.41.0 だ。出典と使用条件は `tools/visual/harness/templates/icons/NOTICE.md` にある。

---

## 3. Claude Code に渡す知識

### 3.1 知識の一覧

| # | 知識 | 中身 | いまある場所 | 目標の形（案） | 持ち主 |
|---|---|---|---|---|---|
| K1 | 業務 | 業務プロセス・業務用語 | [ビジネスアーキテクチャ](01-business.md)、[ERP 入門](../basics/00-curriculum.md)の用語集 | `knowledge/business/*.yaml` | 業務の担当 |
| K2 | データの型 | 5 層 × 4 主題、ゴールデンの共通の型 | [データモデル](04-data.md) §1・§2.2 | `knowledge/model/metamodel.yaml` | アーキ担当 |
| K3 | エンティティ台帳 | 63 行（区分・決める人・正本・履歴・範囲） | データモデル §3.3 | `knowledge/model/entities/*.yaml`（1 件 1 ファイル） | データスチュワード |
| K4 | 判定ルール | ゴールデンの条件、命名、テナント | データモデル §3.2・§1.3 | `knowledge/rules/*.yaml` + 検査（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §5） | アーキ担当 |
| K5 | アーキ標準 | アプリ・スキーマ・イベント・API の決まり | [システム構成](02-system.md)、[インフラ構成](03-infrastructure.md) | `knowledge/arch/` | アーキ担当 |
| K6 | 決定と未決 | D-NN・Q-NN・ADR | [未決事項台帳](../open-questions.md) | `knowledge/decisions/` | PM |
| K7 | 案件の入力 | 対象業務・規模・既存システム・期限 | （無し） | Issue テンプレート | PM |
| K8 | 実物の形 | 動いている DB のスキーマ | （まだ無い） | マイグレーションのファイル。G3 で Glue Data Catalog | 開発 |
| **K9** | **過去の受託・SES の業務知識** | 過去の受託開発・SES で得た業務の流れ・用語・判定の決まり・つまずいた点 | 人の記憶と、各案件の手元の資料（棚卸ししていない） | `knowledge/past/*.yaml`（案）。顧客を特定できない形で | 未決（起票していない） |
| **K10（案）** | **開発の仕方の知識**（§9.3） | 工程の Skill・観点表・品質ゲート・繰り返す失敗の型 | cc-sier の Skill・rules・quality-gates・Case Bank（本リポジトリ） | Skill は汎用版のリポジトリから案件へ写して同期し（D-20）、観点表とゲートは `knowledge/method/`（案） | 未決（起票していない）。案件をまたいだ共有は N34 の候補 |
| **K11（案）** | **環境の知識**（§9.10） | IaC のコード・反映の記録・実際の状態・運用の記録 | （まだ無い） | IaC のリポジトリ + AWS から読み取りで引く | 開発（インフラ） |

**K9** は過去の受託開発や SES の業務知識を Claude Code で使うものだ（オーナー方針）。取り込むもの・取り込まないもの（案）は [システムインプリメント設計](../system-implementation-design.md) §2.3 にある。**どこまで使ってよいかは契約ごとに違うはずで、確かめていない（N31 の候補）。** AI 駆動開発のブループリント（図 A-10）には描いていない。

**業務から決定と未決まで（K1〜K6）は、いまは Markdown の文章だ。** Claude Code は文章も読めるが、機械検査（V1〜V8）が読めるのは項目に分かれた形だけだ。そのため、エンティティ台帳（K3）と判定ルール（K4）から YAML にする（生成の段階 G1）。

### 3.2 知識のつながり（メタモデル）

知識どうしのつながり（メタモデル）を ER 図にした。線の端の記号は多重度（何件と何件が対応するか）を、線の上の言葉は関係を表す。「利用」が区分の判定を、「関連」と「ビジネスルール」がデータモデルの骨格を決める（下の表）。項目は例で、形式は N10（知識の形式）で決める（案は [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §3）。

<!-- diagram:a-11 -->

<svg viewBox="0 -28 1084 512" role="img" aria-label="Claude Code に渡す知識のメタモデルの ER 図。知識は 13 個で、業務（案件・要求・業務プロセス・業務用語）、データ（分類・利用・エンティティ・属性・ビジネスルール・関連）、アーキ（アプリ）、判断（決定・未決、ADR）。1 対 多は、案件と要求、分類とエンティティ、業務用語と属性、アプリと利用、エンティティと利用・属性・関連（元と先）、決定と ADR。多対多は、要求と業務プロセス、業務プロセスと業務用語、案件とアプリ、アプリと決定・未決、エンティティと決定・未決・ビジネスルール、決定・未決とビジネスルール。利用はゴールデンマスタかどうかの判定に使う。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA11" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M175 52 L227 52" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M402 52 L454 52" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M629 52 L681 52" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M175 206 L227 206" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M402 206 L454 206" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M629 206 L681 206" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M175 372 L227 372" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M87.5 91 L87.5 154" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M541.5 154 L541.5 126 L995.5 126 L995.5 91" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M768.5 154 L768.5 91" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M87.5 245 L87.5 320" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M150 320 L150 276 L484 276 L484 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M541.5 320 L541.5 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M726 320 L726 298 L574 298 L574 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M766 320 L766 276 L604 276 L604 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M87.5 411 L87.5 437 L541.5 437 L541.5 411" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="0" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1.5" y="1.5" width="172" height="24" rx="3" fill="var(--bg4)"/><line x1="0" y1="26" x2="175" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="9" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">案件</text>
  <text x="167" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">業務</text>
  <text x="9" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案件 ID・顧客（テナント）</text>
  <text x="9" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">規模・既存システム</text>
  <text x="9" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">対象の業務</text>
  <rect x="227" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="228.5" y="1.5" width="172" height="24" rx="3" fill="var(--bg4)"/><line x1="227" y1="26" x2="402" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="236" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">要求</text>
  <text x="394" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">業務</text>
  <text x="236" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要求 ID・内容</text>
  <text x="236" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">優先度</text>
  <text x="236" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案件 ID</text>
  <rect x="454" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="455.5" y="1.5" width="172" height="24" rx="3" fill="var(--bg4)"/><line x1="454" y1="26" x2="629" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="463" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務プロセス</text>
  <text x="621" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">業務</text>
  <text x="463" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">プロセス ID・名前</text>
  <text x="463" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">部門・頻度</text>
  <text x="463" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">入力と出力</text>
  <rect x="681" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="682.5" y="1.5" width="172" height="24" rx="3" fill="var(--bg4)"/><line x1="681" y1="26" x2="856" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="690" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務用語</text>
  <text x="848" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">業務</text>
  <text x="690" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">用語・定義</text>
  <text x="690" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">同義語・使う部門</text>
  <text x="690" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">出典</text>
  <rect x="908" y="0" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="909.5" y="1.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="908" y1="26" x2="1083" y2="26" stroke="var(--muted)" stroke-width="1"/>
  <text x="917" y="18" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分類</text>
  <text x="1075" y="18" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="917" y="44" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">層（5）・主題（4）</text>
  <text x="917" y="63" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">区分（ゴールデン等）</text>
  <text x="917" y="82" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">データモデル §1・§3.1</text>
  <rect x="0" y="154" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1.5" y="155.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))"/><line x1="0" y1="180" x2="175" y2="180" stroke="var(--muted)" stroke-width="1"/>
  <text x="9" y="172" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">アプリ</text>
  <text x="167" y="172" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">アーキ</text>
  <text x="9" y="198" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ ID・スキーマ</text>
  <text x="9" y="217" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">持ち主の部門</text>
  <text x="9" y="236" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">販売・生産・HCM…</text>
  <rect x="227" y="154" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/><rect x="228.5" y="155.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="227" y1="180" x2="402" y2="180" stroke="var(--muted)" stroke-width="1"/>
  <text x="236" y="172" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">利用</text>
  <text x="394" y="172" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="236" y="198" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ × エンティティ</text>
  <text x="236" y="217" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">読む・書く・正本</text>
  <text x="236" y="236" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">処理中か・同じ値か</text>
  <rect x="454" y="154" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="455.5" y="155.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="454" y1="180" x2="629" y2="180" stroke="var(--muted)" stroke-width="1"/>
  <text x="463" y="172" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">エンティティ</text>
  <text x="621" y="172" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="463" y="198" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">エンティティ ID・名前</text>
  <text x="463" y="217" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">分類・決める人</text>
  <text x="463" y="236" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">正本・履歴・範囲</text>
  <rect x="681" y="154" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="682.5" y="155.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="681" y1="180" x2="856" y2="180" stroke="var(--muted)" stroke-width="1"/>
  <text x="690" y="172" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">属性</text>
  <text x="848" y="172" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="690" y="198" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">属性名・型・必須</text>
  <text x="690" y="217" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">用語</text>
  <text x="690" y="236" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">個人情報か</text>
  <rect x="0" y="320" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="1.5" y="321.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))"/><line x1="0" y1="346" x2="175" y2="346" stroke="var(--muted)" stroke-width="1"/>
  <text x="9" y="338" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">決定・未決</text>
  <text x="167" y="338" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">判断</text>
  <text x="9" y="364" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">D-NN・Q-NN・N-NN</text>
  <text x="9" y="383" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">決める人・期限</text>
  <text x="9" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">状態</text>
  <rect x="227" y="320" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="228.5" y="321.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))"/><line x1="227" y1="346" x2="402" y2="346" stroke="var(--muted)" stroke-width="1"/>
  <text x="236" y="338" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ADR</text>
  <text x="394" y="338" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">判断</text>
  <text x="236" y="364" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">採った案</text>
  <text x="236" y="383" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">捨てた案と理由</text>
  <text x="236" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">決定 ID</text>
  <rect x="454" y="320" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="455.5" y="321.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="454" y1="346" x2="629" y2="346" stroke="var(--muted)" stroke-width="1"/>
  <text x="463" y="338" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ビジネスルール</text>
  <text x="621" y="338" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="463" y="364" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ルール ID・条件・値</text>
  <text x="463" y="383" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">有効期間</text>
  <text x="463" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">対象のエンティティ</text>
  <rect x="681" y="320" width="175" height="91" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="682.5" y="321.5" width="172" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))"/><line x1="681" y1="346" x2="856" y2="346" stroke="var(--muted)" stroke-width="1"/>
  <text x="690" y="338" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">関連</text>
  <text x="848" y="338" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">データ</text>
  <text x="690" y="364" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">元・先のエンティティ</text>
  <text x="690" y="383" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">多重度</text>
  <text x="690" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">有効期間の有無</text>
  <text x="201" y="43" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">指す</text>
  <path d="M182 58 L182 46" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M227 46 L217 52 L227 58" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="428" y="43" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">対象</text>
  <path d="M402 58 L412 52 L402 46" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M454 46 L444 52 L454 58" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="655" y="43" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">使う</text>
  <path d="M629 58 L639 52 L629 46" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M681 46 L671 52 L681 58" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="201" y="197" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">結ぶ</text>
  <path d="M182 212 L182 200" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M227 200 L217 206 L227 212" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="428" y="197" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">結ぶ</text>
  <path d="M402 212 L412 206 L402 200" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M447 200 L447 212" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="655" y="197" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">指す</text>
  <path d="M636 212 L636 200" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M681 200 L671 206 L681 212" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="201" y="363" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">記録</text>
  <path d="M182 378 L182 366" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M227 366 L217 372 L227 378" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="95.5" y="128" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">導入する</text>
  <path d="M81.5 91 L87.5 101 L93.5 91" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M93.5 154 L87.5 144 L81.5 154" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="920.5" y="120" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">分類される</text>
  <path d="M547.5 154 L541.5 144 L535.5 154" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M989.5 98 L1001.5 98" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="776.5" y="108" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">表す</text>
  <path d="M774.5 154 L768.5 144 L762.5 154" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M762.5 98 L774.5 98" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="95.5" y="292" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">決める</text>
  <path d="M81.5 245 L87.5 255 L93.5 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M93.5 320 L87.5 310 L81.5 320" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="340" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">依存する</text>
  <path d="M156 320 L150 310 L144 320" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M478 245 L484 255 L490 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="533.5" y="300" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">制約する</text>
  <path d="M547.5 320 L541.5 310 L535.5 320" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M535.5 245 L541.5 255 L547.5 245" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="660" y="292" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">元</text>
  <path d="M732 320 L726 310 L720 320" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M568 252 L580 252" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="660" y="270" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">先</text>
  <path d="M772 320 L766 310 L760 320" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M598 252 L610 252" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="315" y="431" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">決める</text>
  <path d="M81.5 411 L87.5 421 L93.5 411" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M535.5 411 L541.5 421 L547.5 411" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="0" y="468" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M40 464 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M64 458 L54 464 L64 470" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="70" y="468" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">多</text>
  <path d="M98 464 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M115 458 L115 470" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="128" y="468" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">1</text>
  <rect x="150.96" y="456" width="26" height="16" rx="3" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="182.96" y="468" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">業務</text>
  <rect x="222.96" y="456" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="254.96" y="468" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">データ</text>
  <rect x="306.96" y="456" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="338.96" y="468" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アーキ</text>
  <rect x="390.96" y="456" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="422.96" y="468" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">判断</text>
  <rect x="462.96" y="456" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="494.96" y="468" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">区分の判定に一番効く</text>
  <text x="1084" y="468" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">項目は例。形式は N10 で決める</text>
</svg>

<!-- /diagram:a-11 -->

| 知識 | 中身 | 生成で何を決めるか |
|---|---|---|
| **利用** | アプリ × エンティティ。読む・書く・正本・処理中か・同じ値か | ゴールデンマスタか個別アプリか（[データモデル](04-data.md) §3.2 の判定基準） |
| **関連** | 元・先・多重度・有効期間 | 外部キーと、関係テーブルの形 |
| **ビジネスルール** | — | アプリに残す処理と、表の形（データモデル §6.3 で汎用の表にしないと推奨） |
| **決定・未決** | — | 仮置きにする箇所。未決に依存する列や表に印を付ける |
| **業務用語** | — | テーブル名・列名。用語集に無い名前は使わない（検査 V7） |
| **分類** | 層・主題・区分 | 履歴の型、置くスキーマ（履歴は [データの置き場所と管理](05-data-future.md) §2.3、スキーマは同 §2.1） |

**「利用」が一番効く。** データモデルの判定は「2 つ以上のアプリが、業務の処理中に**同じ値を**使うか」が中心で、「書くか」「同じものだと識別する必要があるか」も問う（データモデル §3.2）。この項目が無いと、生成は名前の印象で区分を決める。

### 3.3 渡さないもの

| 渡さない | 理由 |
|---|---|
| 業務データの値 | 顧客の取引・個人情報。生成に要るのは形（メタデータ）だけ。マルチテナントの製品で、顧客のデータを他の顧客の設計に使わないため（[データモデル](04-data.md) §1.3） |
| 秘密情報 | 接続文字列・鍵（[システムインプリメント設計](../system-implementation-design.md) X-06） |
| 未決を決定と書いた文書 | 生成が確定扱いで広げる。未決は K6 で印を付けて渡す |

例が要るときは、作ったサンプルデータを使う（想定。**作り方は決めていない**）。

---

## 4. 生成の流れ

案件 1 件を、Issue の起票から main へのマージと生成の段階 G3 の反映まで通す 9 手順を、担い手ごとの帯に並べた。丸の番号は下の表の番号だ。AI が書くのは手順 2〜5、決めるのは手順 7 の人だ。

<!-- diagram:a-12 -->

<svg viewBox="0 -28 1084 512" role="img" aria-label="AI でデータモデルとアプリ構成を作る 9 手順の業務フロー。横の帯は人、GitHub、Claude Code、Actions。1 人が Issue を起票、2 Claude Code が読む知識を選ぶ、3 データモデル案、4 アプリ構成案、5 PR を作る、6 Actions が検査 V1〜V8 と L2、7 人がレビュー・承認、8 main へマージ、9 Actions が反映（G3）。6 の不合格や 7 の差し戻しは 3 に戻る（自動の直しは 1 回まで）。8 でマージした知識は次の案件の 2 で読まれる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA12" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="110" y="0" width="974" height="88" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="110" y="92" width="974" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="110" y="184" width="974" height="88" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="110" y="276" width="974" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="0" width="110" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(46.0,16.0)"><circle cx="9.00" cy="5.10" r="3.75" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.80 17.25 Q2.25 9.90 9.00 9.90 Q15.75 9.90 16.20 17.25" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="92" width="110" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="184" width="110" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="276" width="110" height="88" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M132 44 L144 44" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M208 77 L208 195" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M272 228 L290 228" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M418 228 L436 228" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M564 228 L646 228 L646 169" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M680 169 L680 287" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M710 320 L784 320 L784 77" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M844 44 L859 44" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M921 44 L986 44 L986 103" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M986 169 L986 287" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA12)"/>
  <path d="M1042 136 L1057 136" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA12)"/>
  <path d="M646 353 L646 382 L354 382 L354 261" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA12)"/>
  <path d="M890 69 L890 382 L646 382" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M930 136 L910 136 L910 422 L208 422 L208 261" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA12)"/>
  <text x="55" y="51" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <text x="55" y="68" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM・スチュワード</text>
  <g><title>GitHub</title><rect x="45.0" y="116.5" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(47.8,119.3) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="55" y="151.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <g><title>Claude</title><rect x="45.0" y="208.5" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(47.8,211.3) scale(0.6) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="55" y="243.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code</text>
  <g><title>GitHub Actions</title><rect x="45.0" y="292.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(47.8,294.8) scale(0.6) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="55" y="327" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <text x="55" y="344" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検査・反映</text>
  <rect x="144" y="11" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="208" y="40" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Issue を起票</text>
  <text x="208" y="57" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件・要求</text>
  <circle cx="150" cy="7" r="9" fill="var(--text)"/>
  <text x="150" y="11.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="144" y="195" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="208" y="215.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">知識を選ぶ</text>
  <text x="208" y="232.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill が読む範囲</text>
  <text x="208" y="249.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">を決める</text>
  <circle cx="150" cy="191" r="9" fill="var(--text)"/>
  <text x="150" y="195.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="290" y="195" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="354" y="215.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データモデル案</text>
  <text x="354" y="232.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">data-architect</text>
  <text x="354" y="249.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳差分・ER・DDL</text>
  <circle cx="296" cy="191" r="9" fill="var(--text)"/>
  <text x="296" y="195.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="436" y="195" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="500" y="215.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">アプリ構成案</text>
  <text x="500" y="232.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">system-architect</text>
  <text x="500" y="249.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スキーマ・イベント</text>
  <circle cx="442" cy="191" r="9" fill="var(--text)"/>
  <text x="442" y="195.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="582" y="103" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="123.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PR を作る</text>
  <text x="646" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分・検証結果と</text>
  <text x="646" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">理由を添える</text>
  <circle cx="588" cy="99" r="9" fill="var(--text)"/>
  <text x="588" y="103.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="582" y="287" width="128" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検査</text>
  <text x="646" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L0（V1〜V8）</text>
  <text x="646" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">L2 独立レビュー</text>
  <circle cx="588" cy="283" r="9" fill="var(--text)"/>
  <text x="588" y="287.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="724" y="11" width="120" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="784" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レビュー・承認</text>
  <text x="784" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS の</text>
  <text x="784" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">担当が判断</text>
  <circle cx="730" cy="7" r="9" fill="var(--text)"/>
  <text x="730" y="11.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <rect x="930" y="103" width="112" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="986" y="123.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">main へマージ</text>
  <text x="986" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">knowledge/ と</text>
  <text x="986" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製品のコード</text>
  <circle cx="936" cy="99" r="9" fill="var(--text)"/>
  <text x="936" y="103.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">8</text>
  <rect x="930" y="287" width="112" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="986" y="316" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">反映（G3）</text>
  <text x="986" y="333" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DDL・カタログ</text>
  <circle cx="936" cy="283" r="9" fill="var(--text)"/>
  <text x="936" y="287.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">9</text>
  <path d="M890 19 L921 44 L890 69 L859 44 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="890" y="48.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">承認</text>
  <circle cx="124" cy="44" r="8" fill="var(--text)"/>
  <text x="943" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <circle cx="1066" cy="136" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1066" cy="136" r="5" fill="var(--text)"/>
  <text x="882" y="162" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">差し戻し</text>
  <text x="540" y="398" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">不合格・差し戻しは 3 に戻る（自動の直しは 1 回まで）</text>
  <text x="216" y="416" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">還流: 次の案件の 2 は、承認済みの知識から読む</text>
  <text x="10" y="464" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="460" r="9.5" fill="var(--text)"/><text x="59" y="464.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">下の表の番号</text>
  <circle cx="173.0" cy="460" r="8" fill="var(--text)"/>
  <text x="188" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="251.0" cy="460" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="251.0" cy="460" r="5" fill="var(--text)"/>
  <text x="266" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <path d="M334.0 451 L348.0 460 L334.0 469 L320.0 460 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="354" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">分かれ道</text>
  <rect x="420.0" y="452" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="452" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">G3 で足す</text>
  <path d="M526.88 460 L560.88 460" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA12)"/>
  <text x="566.88" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
  <path d="M608.88 460 L642.88 460" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA12)"/>
  <text x="648.88" y="464" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">戻りと、後で（G3）</text>
</svg>

<!-- /diagram:a-12 -->

| # | 誰が | 何をする | 出るもの |
|---|---|---|---|
| 1 | PM | Issue を起票する（対象業務・規模・既存システム・期限） | Issue（ラベル `ai:model-gen`） |
| 2 | Claude Code（Skill） | 案件の業務から 業務の知識（K1）→ エンティティ台帳（K3）→ 判定ルール（K4）・決定と未決（K6）の順に辿り、関係する知識だけ読む | 読んだファイルの一覧 |
| 3 | Claude Code（data-architect） | 台帳の差分（追加・変更・区分の判定と根拠）、ER、DDL 案 | `proposals/{案件}/entities-diff.yaml` ほか |
| 4 | Claude Code（system-architect） | どのアプリ・スキーマに置くか、イベント、API | `arch.md`・`adr.md` |
| 5 | Claude Code | 手元で検査を走らせ、ブランチに置いて PR を出す | PR（読んだ知識・前提・未検証事項つき） |
| 6 | Actions | 機械検査 V1〜V8 と L2 の独立レビュー | PR のチェック結果とコメント |
| 7 | 人 | レビューして承認、または差し戻す | 承認（CODEOWNERS） |
| 8 | GitHub | main へマージする | knowledge/ の更新 |
| 9 | Actions（生成の段階 G3） | DDL の適用、カタログへの同期 | — |

**手順 3（データモデル案）と手順 4（アプリ構成案）を分け、それぞれ別の PR にする案を推す**（§7.2）。データモデルが決まらないうちにアプリ構成を作ると、差し戻しのたびに両方を作り直すことになるためだ。図は 2 つを 1 回の流れに縮めて描いている。

---

## 5. インプリメント設計

どう作るかは [システムインプリメント設計](../system-implementation-design.md) のサブ設計に書く。本書は「何を作りたいか」を持つ。

| 中身 | 置き場所（インプリメント設計） |
|---|---|
| リポジトリの構成 | [「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §2 |
| エンティティ台帳の項目 | 「知識からデータモデル・アプリ構成を作る」 §3 |
| Skill・Subagent | 「知識からデータモデル・アプリ構成を作る」 §4 |
| 機械検査 V1〜V8 | 「知識からデータモデル・アプリ構成を作る」 §5 |
| GitHub の設定 | [「GitHub」](../implementation/03-github.md) §3 |
| 人の役割 | 「知識からデータモデル・アプリ構成を作る」 §7 |
| 再現テスト | 「知識からデータモデル・アプリ構成を作る」 §8 |
| AWS を使うところ（生成の段階 G3） | [「クラウド」](../implementation/04-cloud.md) §3 |

---

## 6. 段階（G1〜G3）

データ管理の段階 1〜3（[データの置き場所と管理](05-data-future.md) §8）と区別するため、本書の段階は生成の段階 G1〜G3 と呼ぶ。

| 生成の段階 | データ管理の段階との対応 |
|---|---|
| G1 | データ管理の段階 1 と同じ作業（台帳の YAML 化・CODEOWNERS・Actions の検査） |
| G2 | 時期はデータ管理の段階 1 の後。知識の置き場所に AWS を使わない点は段階 1 と同じ（環境（IaC）と運用の AWS は検証環境ができたときから。§9.10・§9.11） |
| G3 | データ管理の段階 2〜3（Glue Data Catalog。AWS Context は東京に無く、使うかは N9（メタデータや照会を東京の外で扱ってよいか）次第） |

| 生成の段階 | 時期（案） | やること | 前提 |
|---|---|---|---|
| **G1** | 事前整理中（〜1 月）。1 月は任意の試行（事前整理の計画 3-3） | データモデルの表を YAML 台帳にする（`knowledge-import`）。機械検査 V1〜V3 を Actions で動かす。CODEOWNERS とルールセットを仮の承認者で試す（正式な承認者は N14） | **N7**（定義の原本を GitHub に置くか）、N10（知識の形式）、N11（知識のリポジトリ） |
| **G2** | 要件定義の後半〜概要設計 | `model-gen` を作り、再現テスト（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §8）。L2 を Actions で。検査 V4〜V8 | G1、N13（再現テストの合格基準）、N14（データスチュワード） |
| **G3** | 概要設計以降 | 他の案件・顧客の導入へ（ハーネスは汎用版のリポジトリから案件のリポジトリを作って配る。D-20）。DDL の適用、Glue Data Catalog への同期（データ管理の段階 2〜3） | AWS の検証環境（D-12 で本番 AWS と決定。データ管理の段階 2 の前提）、Glue の業務文脈・検索が東京で使えること（未確認）、N12（顧客ごとの知識の置き方） |

**G1 はデータ管理の段階 1 と同じ作業だ。** 台帳の YAML は、管理（データの置き場所と管理）にも生成（本書）にも使う。

---

## 7. 選択肢と、採らなかった案

**判断の列は案だ。**

### 7.1 知識をどう渡すか

| 案 | 中身 | 判断（案） |
|---|---|---|
| **A** | **ファイル + Skill で選ぶ**。Skill が案件から辿って、読むファイルを決める | **推す**。読んだものを PR に記録でき、レビューと再現ができる |
| B | ベクトル検索（RAG）。知識を細切れにして、似た文を検索する | 採らない。台帳の行や判定ルールは、似た文でなく**決まった項目**で引くほうが確実。何を読んだかも追いにくい |
| C | Glue Data Catalog の業務文脈を検索する | 生成の段階 G3。東京で使えるかは未確認（[データの置き場所と管理](05-data-future.md) §9.1） |

### 7.2 1 度に作るか、分けるか

| 案 | 中身 | 判断（案） |
|---|---|---|
| A | データモデルとアプリ構成を 1 度に作る | 採らない。差し戻しのたびに両方を作り直す |
| **B** | **データモデル → 承認 → アプリ構成** | **推す**。人の判断を間に挟む |

### 7.3 何を正本にするか

| 案 | 中身 | 判断（案） |
|---|---|---|
| **A** | **YAML 台帳を正本にし、DDL は台帳から作る** | **推す**。判定の根拠（利用・例外の理由）は DDL に書けない |
| B | DDL を正本にし、台帳を後から作る | 採らない。区分や決める人が DDL から読み取れない |

### 7.4 知識をどのリポジトリに置くか（N11）

| 案 | 置き場所 | 良い点 | 弱い点 |
|---|---|---|---|
| A | 製品リポジトリの `knowledge/` | コードと知識が同じ PR で変わる | 業務の担当が触るには、製品のコードが多すぎる |
| B | 知識専用のリポジトリ | 業務の担当・スチュワードが触りやすい。他案件でも使い回せる | 製品のコードとの整合を、リポジトリをまたいで確かめる必要がある |

**こちらからは推さない。** 業務の担当がどれだけ GitHub を触るか（データの置き場所と管理 §8.1 の弱点）で変わるため、オーナーに決めてもらう。

---

## 8. 注意点

| 注意 | 対策（案） |
|---|---|
| もっともらしい誤り | 機械検査と人の承認。PR 本文に未検証事項を必ず書かせる |
| 版で出力が揺れる | 同じ入力でもモデルや知識の版で出力が変わるため、読んだ知識の版（タグ）とモデル名を PR に記録する |
| 未決を決定として広げる | 未決と決定を突き合わせる検査（V8）。未決に依存する箇所に印を付ける |
| 知識が古くなる | 知識を変える経路を、マージだけにする（§4 の手順 8） |
| 顧客間の混入 | 顧客 A の用語や決まりが顧客 B の生成に混ざらないよう、製品の標準と顧客の追加を分けて置く（N12） |
| AI の実行費用 | **試算していない** |

---

## 9. ソフトウェアファクトリーとしての将来像（素案）

近い将来のブループリント（§2.2・GrowthNow のソフトウェアファクトリー（図 A-24））の背景だ。§2〜§8 の「知識からデータモデルとアプリ構成を作る」流れを、**AI のループを並べて回すライン（ソフトウェアファクトリー）**に広げる。過去の案件と開発の仕方をメタデータにして Skill で回す仕組み（§9.3）は、ラインが読む知識と、ラインを直すループの部品になる。

**どれも作っていない。記事の読み取りと、筆者の当てはめだ**（確認事項一覧の AR-06-20〜40）。

### 9.1 ソフトウェアファクトリーとは

出典は次の 14 本だ（2026-12-16 に curl で取得）。このうちベンダー・論者の 11 本は、原文の全文ではなく引用つきの要点で読んでいる（確認事項一覧の AR-06-30）。

| 出典 | 記事 | 言っていること（要点） | 本書で使うところ |
|---|---|---|---|
| Matt Pocock | 「[Software factory](https://www.aihero.dev/ai-coding-dictionary/software-factory)」（AI Coding Dictionary） | セッションを始めるのが**人ではなくトリガー**。人を外すのは「始める」ところだけで、他は外さなくてよい。「cron 1 本で 1 種類のセッションを回し、レビューできる PR を 1 本出す」だけでも工場。人をどこに置くかが主な設計の問い | トリガーの考え方。小さく始める。部品の呼び名（タスク・ランナー・チケットトラッカー・Git ホスト・オーケストレーター）は、Matt Pocock の用語集（skills）を紹介する Qiita・Zenn（qqpann）の記事から取った（原典は未確認） |
| Addy Osmani | 「[Software Factories, Light and Dark](https://addyosmani.com/blog/software-factories/)」（2026-07-20） | ループ → ハーネス → ファクトリーの 3 層。工場は「作業の列が入り、レビューゲートで出ていく、ハーネスを付けたループの集まり」。高くつくのは**レビューゲート**だけ。人のいないダークは**理解負債**をためる（テストは通り続ける）。任せるのは安く確実に確かめられる分まで（**バックプレッシャー**）。認証・課金・公開 API の契約は人が見る側に残す | ライト／ダーク（§9.5）、外側のループ、理解負債 |
| OpenAI | 「[Harness engineering](https://openai.com/index/harness-engineering/)」（2026-02-11） | 約 5 か月、手書きのコード 0 行で社内製品を作った（PR 約 1,500 本、当初 3 人。各社の自己申告）。「人が舵を取り、エージェントが実行する」。失敗したら「何の能力が欠けているか、それをエージェントが読めて守れる形にするには」を問う。AGENTS.md は約 100 行の**目次**にし、docs/ を正本にする。アーキの決まりは lint と構造テストで守らせ、レビューの指摘は docs や lint に**昇格**させる | 知識を目次 + 正本で渡す（§7.1 案 A と同じ向き）。ルールを強い層に閉じ込める |
| Anthropic（1） | 「[Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)」（2025-11-26） | 新しいセッションは前の記憶を持たない。進捗ファイル・git の履歴・機能一覧（JSON。合否の欄だけ書き換えさせる）で引き継ぐ。1 回に 1 機能。明示しないと E2E で確かめずに「完了」にする | 状態をコンテキストの外に置く。1 タスクを小さく |
| Anthropic（2） | 「[Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)」（2026-03-24） | 自分の作業を甘く評価するので、**作る役と評価する役を分ける**。評価役は Playwright で実際に操作し、基準ごとに合格線を持つ。「ハーネスの部品はどれも、モデルにできないことへの仮説」で、モデルが進めば剥がす | 検証タスク・別の AI のレビュー。部品を定期的に見直す |
| Anthropic（3） | 「[Scaling Managed Agents](https://www.anthropic.com/engineering/managed-agents)」（2026-04-08） | セッションの記録（追記だけのログ）・ハーネス・サンドボックスを切り離す。認証情報はサンドボックスから届かない所に置く | ランナーに鍵を持たせない（§9.7） |
| Cursor | 「[The third era](https://cursor.com/blog/third-era)」（2026-02-26）・「[Cloud Agents](https://cursor.com/blog/cloud-agents)」・「[What we've learned building cloud agents](https://cursor.com/blog/cloud-agent-lessons)」（2026-06-02） | 「ソフトウェアを作る工場を作る手伝い」へ移る。社内の PR の 35%（後の記事では 40% 超）をクラウドのエージェントが作る（自己申告）。品質を一番左右するのは**完全な開発環境**。長く回し続けるワークフローをやめ、1 タスクで終わる短いものに分けた | Docker で同じ土台を作る。1 実行 = 1 タスク |
| GitHub Docs | 「[About GitHub Copilot agents](https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-github-copilot-agents)」・「[Copilot on GitHub](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github)」 | 自律の 3 段階（一緒に作業 / 任せて待つ / イベントや定期で起動）。どの段階でも「目標と制約を決め、権限を与え、レビューするのは利用者」。1 タスク = 1 ブランチ = 1 PR。agent skills・custom instructions・Memory で知識を持ち越す | 1 タスク = 1 PR。知識を持ち越す仕組み |
| Qiita | KDDI アジャイル開発センター「[AI駆動開発の次の段階: ソフトウェアファクトリー](https://qiita.com/Syoitu/items/9364a0a175893bb15219)」 | Issue のラベル → Actions の workflow（設計・実装・CI・プレビュー）→ claude-code-action を使い捨ての Ubuntu で実行（Bedrock 東京）。GitHub OIDC で AWS（長期の鍵を置かない）。状態は GitHub だけ（DB を持たない）。人のゲートは 2 か所。ファクトリーを受け持つ人の仕事は「タスクを足す・Skill（手順書）を直す・部品を足す」 | **GrowthNow に一番近い構成**。技術の組み合わせ（§9.7） |
| Zenn（qqpann） | 「[ソフトウェアファクトリーとは何か — AI時代の開発ループを設計する](https://zenn.dev/qqpann/articles/software-factory-explained)」 | 要件から完了判定までを再現できる開発の過程。入力・計画・生成・検証・フィードバック・束ね・届け・**メタ改善**の 8 要素。内側のループ（成果物）と外側のループ（工場の改善。承認の境界が要る）。工場の出来を測る指標 | 外側のループ（§9.3）、指標（§9.8） |
| Zenn（sae_eng） | 「[ソフトウェアファクトリーの作り方について、いま考えていること](https://zenn.dev/sae_eng/articles/1ac3696d2a77e4)」 | エンジニアは「書く」から「決める・確かめる・引き受ける」へ。0〜7 の段（意図と判定基準 → 人が全部見る → AI が自分で確かめる → 強い層に閉じ込める → 観点を狭める → 条件付き自動マージ → 並列 → トリガー）。**信頼が先、並列は後**。どれだけ自動になっても**打検**（レビューゲートとマージ後の動作確認）は残る | 段階（§9.6）、人の役目 |

**共通して言われていること**（ベンダーの記事の整理）:

1. 詰まるのは生成ではなく**確かめるところ**（人の注意）だ（OpenAI・Osmani・Cursor・Anthropic）
2. 合否は**機械の検査**で決めさせる。lint・構造テスト・実際に操作する E2E・合格線だ（OpenAI・Anthropic・Osmani）
3. **状態はコンテキストの外**に残す。進捗ファイル・git・追記だけのログだ（Anthropic・Cursor・OpenAI）
4. ハーネスは「モデルにできないこと」の仮説なので、**モデルが進めば剥がす**（Anthropic・Cursor）
5. **小さく短いループから始める**（Pocock・Osmani・Anthropic・Cursor）

**食い違うところ**: OpenAI は人のレビューを必須にせず、エージェント同士でレビューさせている（マージを止める関門は最小）。Osmani は判断の要る所は人が見る側に残すべきとし、GitHub はレビューを利用者の責任と書いている。**GrowthNow は、会計・監査など判断の要る所を人に残す点で Osmani の側に立つ案だ。ただし近い将来は既定を自動で流すため、どの段階でも利用者がレビューするという GitHub の書き方とは異なる**（§9.5。人へ回す範囲は N33 で未決）。

**本書での呼び方**: ソフトウェアファクトリー（工場）＝ **人やトリガーが出したチケットを、ハーネスの中の AI のループが判定基準まで回し、検査とゲートを通った差分だけを取り込む仕組み。工場そのものも、実行の記録から直す。**

### 9.2 GrowthNow のラインの部品

§4 の生成の流れ（`model-gen`・`arch-gen`）は、**ラインの中の工程の 1 つ**になる。ラインはそれを入口・ゲート・外側のループで囲み、タスクの種類を増やす。

| 部品 | 中身 | GrowthNow で使うもの（案） | 生成の段階 |
|---|---|---|---|
| チケットソース（入口） | 仕事が生まれる所 | 顧客の改修依頼（[インプリメント設計「顧客からの改修受付」](../implementation/07-change-intake.md)）、PM の Issue（案件の入力 K7）、人が始める（グリル）、監視のアラート、定期、PR が出たこと | G1〜G3 |
| チケットトラッカー | 仕事の置き場 | GitHub Issues・Projects。**ラベルでタスクの種類を選ぶ** | G1 |
| Git ホスト | 正本と差分 | GitHub（[インプリメント設計「GitHub」](../implementation/03-github.md)） | G1 |
| オーケストレーター | 起動・状態・ログ | GitHub Actions。長く・たくさん回す段では置き場を見直す（N32 の候補） | G1〜G2 |
| ランナー | 1 回ごとの実行環境 | 使い捨ての Ubuntu（Actions の実行環境）。手元は Docker で同じ土台 | G1 |
| エージェント・モデル | ループを回す AI | Claude Code（claude-code-action・Agent SDK）。モデルは Claude（D-11 は製品の中の AI エージェントの決定。開発の工場にも当てはめるのは筆者の案）。経路（Bedrock 東京か API か）は未決 | G1 |
| ハーネス | ループを囲む決まりと仕掛け | ルール（X-03）・Skill（X-02）・機械検査 V1〜V8・ツールと権限（X-07）・共通の型（[インプリメント設計「プロダクトの標準」](../implementation/05-product-standards.md)）・隔離（X-06） | G1〜G2 |
| 検査と例外 | 工程の間のブレーキ | 工程ごとの検査（設計の検査・CI・受け入れ・段階反映）と AI のレビュー・承認・差し戻し。例外だけ人へ（§9.5）。打鍵は AI が Playwright で行い、人が結果を確認する | G1〜G2 は検査と人の承認。AI の承認は G3（§9.4 の #6） |
| 記憶・状態 | ランナーの外に残すもの | Issue・PR・Git・Actions のログ・task-log。**ランナーは記憶を持たない** | G1 |
| 知識ベース | ループが読むもの | 製品・過去の案件・開発の仕方の知識（K1〜K10。§3.1、§9.3）。直近は GitHub の `knowledge/`、近い将来は AWS（S3・Glue Data Catalog・Aurora。§2.5）。正本をどちらに置くかは未決（定義の原本を GitHub に置くか（N7）の範囲を広げるかも未決） | G1〜G3 |
| 外側のループ | ラインそのものを直す | AI が PR・Issue・Actions の結果を定期に集計 → 改善案の PR → 人がチェックして取り込む（§9.3） | G2 |

### 9.3 過去の案件と開発手法をメタデータにして、Skill で回す

**ラインの差は、ループが読む知識と、ラインを直す仕組みで付く。** モデルとツールは他社も同じものを買える。GrowthNow が持てるのは、ERP の知識（K1〜K8）・過去の受託と SES の知識（K9）・**開発の仕方の知識（K10。新しく足す案）**だ。

| メタデータにするもの | 中身 | 置き場所（案） | どう回すか |
|---|---|---|---|
| 製品の知識（K1〜K8） | 業務・データの型・台帳・判定・アーキ・決定 | `knowledge/` | §3〜§4 のとおり |
| 過去の案件の知識（K9） | 業務の流れ・用語・判定の決まり・つまずいた点 | `knowledge/past/`（顧客を特定しない形。N31） | Skill が案件の業種・業務で引き、要るものだけ読む |
| 過去の案件の型 | K9 に含める案。業種・規模・対象業務・使った Skill・やり直しの回数・つまずき | `knowledge/past/cases/*.yaml`（案） | 見積もり（L-04）と計画で、似た案件を項目で引く（似た文の検索はしない。§7.1） |
| **開発の仕方の知識（K10・案）** | 工程の Skill・観点表・品質ゲート・繰り返す失敗の型 | Skill は汎用版のリポジトリから写して同期し（ハーネスの配布 X-05。D-20）、観点表とゲートは `knowledge/method/`（案） | タスクが起動時に読む。振り返りで直す |
| 実行の記録 | どのタスクが・何を読み・何回やり直し・いくら掛かり・人が何を直したか | task-log・PR・Actions のログ（G1）。集計は Case Bank 型（X-09） | 振り返りタスクの入力 |

**外側のループ**（ラインを直す流れ。GrowthNow のソフトウェアファクトリー（図 A-24）の下段）:

1. タスクが終わるたびに、記録が残る（ランナーではなく GitHub に）
2. AI の振り返りタスク（GitHub Actions が定期に起動し、Claude Code が実行する案）が、一定の期間ごと（PR n 件ごと・週次などの案）に **PR・Issue・Actions の結果を集計**し、繰り返す失敗・止まりやすい工程・費用のかかる工程を拾う（自己改善のループ）
3. AI が改善案を **PR で**出す。Skill を直す・検査を足す・ルールを lint に昇格させる（OpenAI の「ルールをコードに昇格させる」、Sae 氏の「強い層に閉じ込める」）
4. **PM・開発担当者がチェックして取り込む。ラインを直すと決めるのは人だ。検査や権限を弱める変更は人だけができる**（qqpann の「外側のループには承認の境界が要る」）
5. 承認された差分が知識と Skill に戻り、次の実行で読まれる

**cc-sier に前例がある**（実測 2026-12-16）。本リポジトリの数は次のとおりだ。

- Skill 16 本（ランタイム 19 本）・Subagent 19 種
- Actions の workflow 8 本（うち claude-code-action を使うもの 5 本）
- task-log 397 件（2026-12-16 時点の Git 管理分）
- Case Bank（domain-tech-collection）397 件・失敗の型 4 件

図は 3 層、ダイジェストは 2 層のレビューの後に自動マージし、日次の処理は cron で起動している。**一方で、評価が作業の途中で走ると低い点が固定される不具合を経験している**（task-log の記録規則）。記録をそのまま工場の評価に使えるかは、確かめていない。

### 9.4 タスクの一覧（GrowthNow 用・案）

| # | タスク | 入口 | 出すもの | 人が見るところ（近い将来・案） | 生成の段階 | 関係 |
|---|---|---|---|---|---|---|
| 1 | グリル・要件 | 人が始める | 要件の Issue と受け入れの条件 | 人が書く（仕様） | G1 | 要求ヒアリング L-02・要件定義 L-03 |
| 2 | データモデル（`model-gen`） | Issue のラベル | 台帳の差分・ER・DDL 案 | 例外（区分の確定） | G2 | 基本設計 L-05、§4 |
| 3 | アプリ構成（`arch-gen`） | データモデルの合格 | arch.md・ADR | 例外だけ | G2 | 基本設計 L-05、§4 |
| 4 | 実装 | 設計の合格 | API・画面・テスト | 例外だけ（打鍵の結果は人が見る） | G3 | 実装 L-08・テスト L-09 |
| 5 | テスト・打鍵 | 実装の合格・リリース | 動かした証拠（録画・画面・ログ）。打鍵は Playwright | **結果を人が確認** | テストは G2〜、打鍵は G3〜 | 受入判定 L-10・完了判定 X-08 |
| 6 | レビュー・承認 | 工程の成果が出た・PR が出た | 観点表での講評、差し戻しか承認か | 自動（基本は AI が承認。例外だけ人） | G2（講評）・G3（承認） | 設計レビュー L-07・コードレビュー L-11 |
| 7 | ラチェット・定期点検 | 定期（cron） | 小さな改善の PR（いまのルールでの lint の違反を 1 件直すなど。ルールは変えない） | 自動（ルールを足す・変えるのは #11 で人がチェック） | G3 | ルール体系 X-03 |
| 8 | 障害の調査 | 監視のアラート | 原因の報告の Issue（AWS Ops Agent の調査の結果。§9.11） | 例外（原因の判断・復旧の操作の承認） | 直近（検証環境ができてから。読み取りだけ）〜 | 監視・障害対応 L-15 |
| 9 | 顧客改修 | 顧客の依頼 | 変更の PR | 例外だけ（契約に触れるものは人） | G3 以降 | 顧客改修受付 L-18（[インプリメント設計「顧客からの改修受付」](../implementation/07-change-intake.md)） |
| 10 | 移行 | 請負・受託の案件 | 変換と突き合わせ | 突き合わせの結果を人が確認 | G3 以降 | — |
| 11 | 振り返り（自己改善） | 一定の期間ごと | PR・Issue・Actions の集計と改善案の PR | **改善案を人がチェック** | G2 | 記録と学習 X-09 |
| 12 | 文書・図 | 変更に合わせて | HTML・図 | 自動 | G1 | 文書の生成 L-16・図の生成 L-17 |

**タスク 4（実装）の具体はインプリメント設計「BDD のループ」に置いた（素案）。** タスクの切り方は、記事の例（レビュー・調査・実装・ラチェット・修正・夜間のアーキ点検・振り返り）を GrowthNow に当てはめた案だ。

### 9.5 ブレーキ — 人へ回す例外と、自動で流すもの

近い将来の既定は**自動で流す**（作り手と別の AI がレビューし、差し戻すか承認して、人を通さずに次の工程へ進め、自動でマージする）こと。人へ回すのは例外だけだ（GrowthNow のソフトウェアファクトリー（図 A-24）の「例外だけ人へ」）。Osmani の呼び方では、既定がダーク、例外がライトに当たる。

| | 人へ回す（例外・案） | 自動で流す（既定・案） |
|---|---|---|
| 変更 | 区分の確定・会計・税・電子帳簿保存法・権限・テナント分離・公開 API の契約・**検査とルールを弱める変更**・**本番環境の操作**（復旧の操作、本番に触れる IaC の反映。範囲は N42）。判定基準を満たせない・AI の差し戻しで直らない・予算を超える | 上のどれにも当たらない変更（文言・画面・公開 API の契約を変えない API の追加・テスト・文書と図・lint の修正など） |
| 理由 | 誤りが監査や顧客のデータに及ぶ。Osmani も認証・課金・公開 API の契約は人が見る側に残すとしている | 検査が安い・回数が多い・ごまかしにくいものから任せる（Osmani の 3 条件） |

- **打鍵は AI が行い、人は結果を見る。** Playwright で画面を操作し、録画・画面・ログを残させる（Anthropic の記事でも、評価役が Playwright で実際のアプリを操作している）。人はその結果を確認し、おかしければ差し戻す
- **任せる量は、確かめられる量までにする**（バックプレッシャー）。例外の呼び出しがたまったら、入口（トリガー）を絞る
- **理解負債をためない**: 人はコードの差分ではなく、仕様・計画・打鍵の結果・例外を読む（Osmani の「2,000 行の差分より 200 行の計画」）
- **一度に既定を自動にはしない。** 生成の段階 G3 の入り口は全部を人が見るところから始め、自動の検査で足りると分かった種類から外す（§9.6）
- **いまの ERP 文書は 1 段目だ**（すべてオーナーがマージ）。cc-sier の図・ダイジェストは 5 段目（条件付き自動マージ）まで来ている

### 9.6 自動化の段（0〜7）と生成の段階 G1〜G3

段 0〜7 は Sae 氏の記事の分け方だ。**生成の段階 G との対応は筆者の当てはめだ。**

| 段 | 中身 | GrowthNow でやること（案） | G |
|---|---|---|---|
| 0 | 意図と判定基準を先に決める | Issue テンプレート（K7）に判定基準の欄 | G1 |
| 1 | 人が全部読む | いまの ERP 文書 | G1 |
| 2 | AI が自分で確かめる | 証拠を出す検証の Skill（X-08） | G1 |
| 3 | ミスを強い層に閉じ込める | 設計 > 型 > lint・CI > テスト > 文書の順に。機械検査 V1〜V8 | G2（V1〜V3 は G1 から） |
| 4 | レビューの観点を狭める | 観点表 + 別の AI のレビュー（L2） | G2 |
| 5 | 条件付きの自動マージ | 自動で流す既定の変更だけ（§9.5） | G3 |
| 6 | 並列で回す | 複数のランナー・worktree | G3 |
| 7 | トリガーで回る | Issue のラベル・cron・監視 | G3（監視のアラートから AWS Ops Agent が調べるところは、検証環境ができたときから読み取りだけで始める案。§9.11） |

**信頼が先で、並列は後だ。** 段 5〜7 を先に入れると、レビュー待ちと理解負債が人のところにたまる。

### 9.7 使う技術（案）

| 部品 | 生成の段階 G1〜G2（いまある物で） | G3 以降の候補 | 未決・未確認 |
|---|---|---|---|
| チケット | GitHub Issues・Projects・Issue テンプレート | 顧客改修の画面から起票（インプリメント設計「顧客からの改修受付」） | — |
| オーケストレーター | GitHub Actions（ラベル・PR・cron で起動） | AWS 上のワークフロー、ベンダーのクラウド実行 | 置き場所（N32 の候補） |
| ランナー | GitHub が用意する Ubuntu（使い捨て） | AWS 上の自前ランナー（ECS など）。Docker のイメージを共通に | 実行時間の上限・費用は確かめていない |
| エージェント | Claude Code（claude-code-action、Agent SDK でヘッドレス） | Managed Agents（Anthropic のホスト型） | 東京で使えるか・データの置き場所は未確認 |
| モデル | Claude（製品の中の AI エージェントを Claude Code に寄せる決定（D-11）を開発側にも当てはめる案） | 同じ | 経路（Bedrock 東京か API か）は未決 |
| AWS への認証 | GitHub OIDC（長期の鍵を置かない。Aurora・Glue への入口と経路（図 A-13）と同じ） | 同じ | — |
| 秘密情報 | ランナーに本番の鍵を渡さない（X-06） | 鍵を外に置き、代理で呼ぶ（Managed Agents の考え方） | — |
| 検査 | 機械検査 V1〜V8・型・lint・単体テスト・Playwright の E2E | 本番に近いデータでの突き合わせ（移行） | — |
| 打鍵 | — | AI が Playwright で画面を操作し、録画・画面・ログを残す。人は結果を確認 | 本リポジトリでの Playwright は文書の図の撮影（capture-visual）だけで、製品の打鍵には使っていない |
| 知識ベース | GitHub の `knowledge/` | AWS（S3・Glue Data Catalog・Aurora）。版と承認は GitHub | 正本をどちらに置くかは未決（定義の原本を GitHub に置くか（N7）の範囲を広げるかも未決）。Glue の業務文脈が東京で使えるかは未確認 |
| レビュー | L2（新しい AI に採点させる）・CODEOWNERS・ルールセット | 観点ごとの複数の AI | — |
| 記録・観測 | task-log・PR・Actions のログ。CloudWatch・CloudTrail（検証環境ができてから） | CloudWatch（インフラ構成） | 集計の仕方は決めていない |
| IaC | 環境の定義をインフラのリポジトリ（[インプリメント設計「エージェントチームとハーネス」](../implementation/08-agent-teams.md) §9.1）に書き、Actions が反映する（検証環境から。§9.10） | 同じ（リリースの工程でアプリと一緒に） | 何で書くかは未決（N41） |
| 運用の AI | AWS Ops Agent（読み取りだけ）と Claude Code（AWS の MCP サーバー）。§9.11 | 同じ（結果を投入口へ） | 使うか・任せる範囲は未決（N42）。触っていない（確認事項一覧の AR-06-41） |
| 開発環境 | Docker（Ubuntu の土台） | 同じイメージをランナーにも | — |

### 9.8 ラインの出来を測る

| 指標 | 中身 | いまの記録 |
|---|---|---|
| 1 回目の合格率 | 最初の実行で検査とレビューを通った割合 | task-log の l0・l1・l2 のやり直し回数から出せる |
| 最終の合格率・やり直しの回数 | 何回で通ったか | 同上 |
| 所要時間・費用 | 実行の時間とトークン | 記録していない（コスト管理 X-10） |
| 人の介入 | 人が直した・差し戻した回数 | PR のレビューから数えられる（集計していない） |
| 誤合格・漏れた欠陥 | マージ後に見つかった不具合 | 記録していない |
| レビュー待ち | 人の承認を待つ PR の数と時間 | 数えられる（集計していない） |

### 9.9 採らない案

| 案 | 判断（案） |
|---|---|
| 全部ダーク | 採らない。人をまったく通さないライン（例外も含む）では、会計・監査に関わる誤りを、人が誰も読まずに出すことになる |
| 1 つのエージェント | 採らない（全部を 1 つの大きなエージェントに任せる案）。タスクを小さく分け、流れ（グラフ）をライン側が持つ（Osmani）。1 実行を 1 タスクで終わる短いものにする（Cursor） |
| 過去の案件を似た文で検索する | 採らない。項目で引く（§7.1 と同じ） |

### 9.10 環境もコードで作り、環境のデータを Claude Code に読ませる（IaC・案）

**環境（AWS のネットワーク・ECS・Aurora・権限・監視）も、アプリと同じくコードで書き、PR で変え、Actions で反映する。** 手で作った環境は、何があり、いつ誰が変えたかを AI も人も追えない。コードで作れば、**環境そのものが Claude Code の読めるデータになる**。

**直近から入れる案だ**（AWS 側は検証環境ができてから。確認事項一覧の AR-06-45）。書き方と流れは直近と近い将来で同じにし、主に変わるのは誰が承認するかだ。

| | 直近（AI 駆動開発のブループリント（図 A-10）） | 近い将来（GrowthNow のソフトウェアファクトリー（図 A-24）） |
|---|---|---|
| 書く | `system-architect` が構成・ADR と一緒に IaC を書き、PR を出す（③） | 設計の工程で Claude Code がデータモデル・構成と一緒に IaC も作る |
| 確かめる・決める | Actions が IaC の差分を出し、人が読んで承認する（④⑤） | AI がレビューして承認する。本番環境に触れる変更は例外として人へ回す（N42） |
| 反映する | 承認されたものを Actions が反映する（⑥）。最初の環境は AWS の検証環境（まだ無い。D-12） | リリースの工程で、アプリと一緒に反映する |
| 環境のデータを読む | Claude Code が読み取りで読み、設計の前提と運用（⑦）に使う | ループの全工程が、知識ベースの環境の知識（K11）として読む |

**図 A-25** 環境のデータが回る流れ — IaC と、運用保守の AI 協業（直近の形。案）

左から右へ、IaC のコードを PR で変えて反映し、環境のデータを AI が読み取りで調べ、人が判断するまでを示す。下の破線は直しを IaC の PR に戻す流れ、上の破線は人が承認した復旧の操作だ。図は直近の形で、人の承認は近い将来には §9.5 の範囲で自動になる案だ。

<!-- diagram:a-25 -->

<svg viewBox="0 -28 1084 318" role="img" aria-label="環境のデータが回る流れ（直近の形。案）。左から右へ、IaC のコード、PR と検査（人が承認）、Actions による反映、AWS の環境（検証環境ができてから）、環境のデータ、AI が読み取りだけで読んで案を出す、人が判断する。直すのは IaC の PR で、左端の IaC のコードへ戻る。復旧の操作は、人が承認したものだけが AI から AWS の環境へ届く。IaC の書き方（N41）と、AI に任せる範囲・承認する人・費用の上限（N42）は未決。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA25" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M0 0 H609 L618 15 L609 30 H0 L9 15 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M624 0 H1075 L1084 15 L1075 30 H624 L633 15 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M135 140 L158 140" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA25)"/>
  <path d="M293 140 L316 140" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA25)"/>
  <path d="M451 140 L474 140" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA25)"/>
  <path d="M609 140 L632 140" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA25)"/>
  <path d="M767 140 L790 140" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA25)"/>
  <path d="M925 140 L948 140" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA25)"/>
  <path d="M857.5 96 L857.5 62 L541.5 62 L541.5 96" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA25)"/>
  <path d="M1015.5 184 L1015.5 214 L67.5 214 L67.5 184" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA25)"/>
  <text x="311" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">作る（コードで書き、PR で変え、反映する）</text>
  <text x="856" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">読む（AI は読み取りだけ）</text>
  <rect x="0" y="96" width="135" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="67.5" y="127.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">IaC のコード</text>
  <text x="67.5" y="144.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GitHub に置く定義</text>
  <text x="67.5" y="161.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">書き方は未決 N41</text>
  <g><title>GitHub</title><rect x="4.0" y="85.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(6.5,87.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="158" y="96" width="135" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="225.5" y="127.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PR と検査</text>
  <text x="225.5" y="144.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分と AI レビュー</text>
  <text x="225.5" y="161.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人が承認する</text>
  <g><title>GitHub</title><rect x="162.0" y="85.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(164.5,87.5) scale(0.54167) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <rect x="316" y="96" width="135" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="383.5" y="127.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">反映</text>
  <text x="383.5" y="144.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Actions が OIDC で</text>
  <text x="383.5" y="161.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI に書込の鍵なし</text>
  <g><title>GitHub Actions</title><rect x="320.0" y="85.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(322.5,87.5) scale(0.54167) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <rect x="474" y="96" width="135" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="541.5" y="127.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS の環境</text>
  <text x="541.5" y="144.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検証環境から</text>
  <text x="541.5" y="161.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（いまは無い。D-12）</text>
  <g><title>AWS</title><rect x="478.0" y="85.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(480.5,87.5) scale(0.325) translate(-0,-0)"><g id="A25i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A25i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A25i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="632" y="96" width="135" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="699.5" y="127.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">環境のデータ</text>
  <text x="699.5" y="144.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">状態・ログ・費用</text>
  <text x="699.5" y="161.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">意図・変更の記録</text>
  <rect x="790" y="96" width="135" height="88" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="857.5" y="118.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI が調べて</text>
  <text x="857.5" y="136.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">案を出す</text>
  <text x="857.5" y="153.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code と</text>
  <text x="857.5" y="170.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Ops Agent</text>
  <g><title>Claude</title><rect x="794.0" y="85.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(796.5,87.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="948" y="96" width="135" height="88" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1015.5" y="127.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人が判断する</text>
  <text x="1015.5" y="144.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原因判断・顧客連絡</text>
  <text x="1015.5" y="161.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">操作は1件ずつ承認</text>
  <g><title>Amazon CloudWatch</title><rect x="636.0" y="85.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(638.5,87.5) scale(0.20312) translate(-0,-0)"><g id="A25i1Icon-Architecture/48/Arch_Amazon-CloudWatch_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A25i1Icon-Architecture-BG/48/Management-Governance" fill="#E7157B"> <rect id="A25i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M42.184,39.3811216 C42.184,37.1282698 40.347,35.2954581 38.089,35.2954581 C35.831,35.2954581 33.995,37.1282698 33.995,39.3811216 C33.995,41.6339735 35.831,43.4667852 38.089,43.4667852 C40.347,43.4667852 42.184,41.6339735 42.184,39.3811216 L42.184,39.3811216 Z M44.184,39.3811216 C44.184,42.7344587 41.45,45.4622252 38.089,45.4622252 C34.729,45.4622252 31.995,42.7344587 31.995,39.3811216 C31.995,36.0277846 34.729,33.3000181 38.089,33.3000181 C41.45,33.3000181 44.184,36.0277846 44.184,39.3811216 L44.184,39.3811216 Z M50.743,49.6157337 L45.846,45.2157884 C45.524,45.6398194 45.17,46.0379097 44.785,46.4050706 L49.671,50.8030205 C49.997,51.0953525 50.505,51.0714072 50.802,50.744155 C51.096,50.4179006 51.07,49.9110588 50.743,49.6157337 L50.743,49.6157337 Z M38.089,47.091502 C42.351,47.091502 45.818,43.6324067 45.818,39.3811216 C45.818,35.1298366 42.351,31.6707413 38.089,31.6707413 C33.829,31.6707413 30.362,35.1298366 30.362,39.3811216 C30.362,43.6324067 33.829,47.091502 38.089,47.091502 L38.089,47.091502 Z M52.081,48.1341194 C53.227,49.1667597 53.319,50.9357173 52.288,52.0801021 C51.735,52.6897091 50.971,53 50.205,53 C49.538,53 48.868,52.7655358 48.333,52.2866302 L43.172,47.6412457 C41.691,48.5521641 39.954,49.0869421 38.089,49.0869421 C32.725,49.0869421 28.362,44.7328919 28.362,39.3811216 C28.362,34.0293514 32.725,29.6753012 38.089,29.6753012 C43.454,29.6753012 47.818,34.0293514 47.818,39.3811216 C47.818,40.8447769 47.482,42.2286146 46.897,43.4757646 L52.081,48.1341194 Z M17.697,23.5383254 C17.697,23.9394088 17.72,24.3384968 17.767,24.722619 C17.802,25.0059715 17.713,25.2913194 17.524,25.5048315 C17.375,25.6714508 17.177,25.7831954 16.961,25.8241019 C15.084,26.3079961 12,27.7716514 12,32.1566309 C12,35.4800363 13.836,37.3138458 15.377,38.2676661 C16.049,38.6897017 16.64,38.9052092 17.138,38.9101978 L26.127,38.9101978 L26.127,40.9056378 L17.127,40.9056378 C16.243,40.8966584 15.3,40.577388 14.317,39.9588015 C12.708,38.9640747 10,36.6214281 10,32.1566309 C10,26.8876715 13.526,24.8642953 15.71,24.117003 C15.702,23.924443 15.697,23.7308853 15.697,23.5383254 C15.697,19.1603299 18.673,14.6217015 22.621,12.9784566 C27.232,11.0508615 32.119,12.0066773 35.687,15.5336176 C36.734,16.5672555 37.604,17.8084192 38.285,19.2361566 C39.203,18.5507229 40.304,18.1745825 41.459,18.1745825 C43.874,18.1745825 46.587,19.9684831 47.122,23.8895228 C50.58,24.7216213 54,27.27778 54,32.2174919 C54,35.1078868 52.864,37.4565197 50.713,39.0089721 L49.541,37.3926656 C51.173,36.2143583 52,34.4733368 52,32.2174919 C52,27.2388689 47.811,25.9997007 46.01,25.6983892 C45.743,25.6534918 45.505,25.5018384 45.351,25.2793468 C45.208,25.071821 45.15,24.8184001 45.186,24.5709656 C44.931,21.5319104 43.141,20.1700225 41.459,20.1700225 C40.402,20.1700225 39.409,20.6858438 38.734,21.5857873 C38.514,21.8791169 38.156,22.0297727 37.786,21.9748981 C37.422,21.9210212 37.118,21.6715912 36.993,21.3263801 C36.359,19.5743837 35.446,18.1027466 34.281,16.9513777 C32.851,15.5396039 28.933,12.506535 23.391,14.81925 C20.198,16.1492108 17.697,19.9784603 17.697,23.5383254 L17.697,23.5383254 Z" id="A25i1Amazon-CloudWatch_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="951" y="83" width="20" height="21" rx="4" fill="var(--bg2)" stroke="var(--muted)"/>
  <g transform="translate(952.0,84.0)"><circle cx="9.00" cy="5.10" r="3.75" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.80 17.25 Q2.25 9.90 9.00 9.90 Q15.75 9.90 16.20 17.25" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="699.5" y="55" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">復旧の操作は、人が承認したものだけ（既定は無効）</text>
  <text x="542" y="232" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">直すのは IaC の PR で（改善の PR は人が確かめて取り込む。検査とルールを弱める変更は人だけ）</text>
  <text x="0" y="254" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">全体が案。AI に任せる範囲・承認する人・費用の上限は未決（N42）。</text>
  <text x="10" y="278" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="266" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="278" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">AI が受け持つ所</text>
  <rect x="192.88" y="266" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="224.88" y="278" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">まだ無い</text>
  <path d="M290.88 274 L324.88 274" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA25)"/>
  <text x="330.88" y="278" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
  <path d="M372.88 274 L406.88 274" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA25)"/>
  <text x="412.88" y="278" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">戻りと、承認が要る操作</text>
</svg>

<!-- /diagram:a-25 -->

| 環境のデータ | 中身 | どこにある | Claude Code の読み方（案） | 使い道 |
|---|---|---|---|---|
| 意図 | IaC のコード（スタックの定義） | GitHub | リポジトリを読む | 設計の前提、変更の影響範囲 |
| 変更の記録 | PR・Actions の反映の結果、CloudFormation の変更セット | GitHub・AWS | `gh`・Actions のログ、AWS IaC MCP サーバー | 障害と変更を結びつける |
| 実際の状態 | スタックとリソース、設定、コードとのずれ（ドリフト） | AWS（CloudFormation・Resource Explorer） | AWS MCP Server・AWS IaC MCP サーバー（読み取り。確認事項一覧の AR-06-43） | ずれを見つけて Issue にする |
| 運用の記録 | メトリクス・ログ・CloudTrail・費用 | CloudWatch・CloudTrail・請求 | awslabs の CloudWatch・CloudTrail・Billing and Cost Management の各 MCP サーバー | 障害の調査、費用の見直し |

- AWS MCP Server はマネージド型で、東京（ap-northeast-1）を含む 8 リージョンで提供している。SigV4 で接続すると、書き込みのツールを隠す read-only mode を選べる（[設定手順](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.html)）

- §3.1 の知識に、**環境の知識（K11・案）** を足す。K5（アーキ標準）が「どう作るべきか」、K11 は「いま実際にどうなっているか」で、K8（実物の DB のスキーマ）を環境全体に広げたもの
- **決まり（案）**
  - 環境の変更は IaC の PR だけで行う。緊急の手作業は、あとで IaC に戻す。戻し忘れはドリフトとして AI が見つけて Issue にする
  - Claude Code に渡す AWS の権限は読み取りだけにする。反映は Actions が GitHub OIDC で行う（§9.7 の「AWS への認証」「秘密情報」と同じ）
  - 検証環境を IaC で使い捨てに作れるようにし、打鍵（§9.5）と移行の突き合わせに使う
- **何で書くか（CDK / CloudFormation / Terraform）は未決**（N41: IaC の書き方と、環境のデータを AI に読ませる範囲。[インプリメント設計「クラウド」](../implementation/04-cloud.md) §2.2 の論点 3）。判断の材料は下の表にある
- いまある物: 本リポジトリの MCP 設定に AWS IaC MCP サーバーが入っている。IaC の標準手順は無い（システムインプリメント設計の IaC の項目 L-13 は「一部あり」）

| 判断の材料 | 中身 |
|---|---|
| AWS Ops Agent（§9.11） | CloudFormation（CDK を含む）のスタックを読んで、環境の構成をつかむ |
| Terraform の状態 | Ops Agent が直接読むという記述は見つけていない（確認事項一覧の AR-06-42） |
| Terraform で作ったリソース | タグと Resource Explorer で見つける経路になる |
| Well-Architected の見直し | CloudFormation・Terraform・CDK のファイルを受け取って推奨を出す（[Ops Agent の発表](https://aws.amazon.com/blogs/mt/aws-ops-agent-evolution-of-aws-devops-agent/)） |

### 9.11 運用保守まで AI と協業する（案）

運用・監視はラインの最後の工程で、見つかった異常と改善の候補が次のチケットになる（§2.5）。**ここを人が手で回すと、ラインは運用で止まる。** 運用保守も、AI が調べて案を出し、人が判断して承認する形にする。

**AWS の運用エージェント**（公式情報で確認。2026-12-18）

| 項目 | 中身 | 出典 |
|---|---|---|
| 名前と提供状況 | **AWS Ops Agent**（旧 AWS DevOps Agent。2026-12-02 に改称）。2025-12 にプレビュー、2026-03-31 に一般提供。東京リージョンで使える（FinOps の機能はプレビューで us-east-1 だけ） | [Ops Agent の発表](https://aws.amazon.com/blogs/mt/aws-ops-agent-evolution-of-aws-devops-agent/)・[プレビューの告知](https://aws.amazon.com/blogs/aws/aws-devops-agent-helps-you-accelerate-incident-response-and-improve-system-reliability-preview/)・[一般提供の告知](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/)・[提供リージョン](https://docs.aws.amazon.com/devopsagent/latest/userguide/about-aws-devops-agent-supported-regions.html) |
| すること | アラートを受けてインシデントを自動で調べ、原因と対処手順を出す。過去のインシデントから予防策を出す（コーディングエージェントに渡せる仕様の形）。PR ごとに変更のリスクを判定する（Code Change Risk Analysis。判定の例として SAFE / CAUTION / BLOCK が発表の顧客事例にある） | [製品ページ](https://aws.amazon.com/devops-agent/)・[FAQ](https://aws.amazon.com/devops-agent/faqs/)・Ops Agent の発表 |
| 環境の読み方 | CloudFormation（CDK を含む）のスタックとリソースを読んで構成をつかむ。それ以外のリソースはタグと Resource Explorer で見つける。CI/CD とつなぐと、リソースを反映の工程とコードの変更に結びつける | [トポロジーの説明](https://docs.aws.amazon.com/devopsagent/latest/userguide/about-aws-devops-agent-what-is-a-devops-agent-topology.html) |
| 権限 | **既定は読み取りだけ。** 変更の操作は既定で無効で、使うときも 1 件ごとに人が承認し、承認した人が CloudTrail に残る。削除はしない | [権限の制限](https://docs.aws.amazon.com/devopsagent/latest/userguide/aws-devops-agent-security-limiting-agent-access-in-an-aws-account.html)・[承認付きの操作](https://docs.aws.amazon.com/devopsagent/latest/userguide/working-with-devops-agent-working-with-directed-actions.html) |
| つながる先 | CloudWatch ほかの監視、GitHub・GitLab、Slack・Teams・ServiceNow・PagerDuty、独自の MCP サーバー。**Claude Code のプラグインと MCP の口がある** | [MCP での接続](https://docs.aws.amazon.com/devopsagent/latest/userguide/connecting-to-devops-agent-remote-servers-connecting-to-the-devops-agent-mcp-server.html) |
| 料金 | 動いた秒数で課金（調査・評価は 1 秒 0.0083 ドル。1 時間動けば約 30 ドルの計算）。変更のリスク判定は 2027-02-02 まで無料 | [料金](https://aws.amazon.com/devops-agent/pricing/) |

**人と AI の分担 — 直近と近い将来（案）**

| 場面 | 直近（AI 駆動開発のブループリント（図 A-10）の ⑦ 運用する） | 近い将来（GrowthNow のソフトウェアファクトリー（図 A-24）の運用・監視） |
|---|---|---|
| 障害の検知と調査 | AWS Ops Agent がアラートを受けて調べ、原因の仮説と対処手順を出す。結果を Issue にする。原因の判断と顧客への連絡は人 | 同じく AWS Ops Agent が調べ、結果を次のチケットとして投入口へ入れる。原因の判断は人 |
| 復旧の操作 | 承認された操作だけを行う。人が 1 件ずつ承認する | 本番環境の操作は人の承認のまま（人へ回す例外。N42・N33） |
| 再発防止 | 予防策を仕様にし、Claude Code が IaC やコードの PR にする。人がチェックして取り込む | ループの中で直し、AI が承認する（§9.5 の範囲。検査とルールを弱める変更は人だけ） |
| 変更の前 | PR ごとに AWS Ops Agent がリスクを判定し、人が見る | 判定を AI の承認の材料にする（使うかは N42） |
| 定期の点検 | ドリフト・費用・構成の見直しの案を出す（§9.10、Ops Agent の Well-Architected・FinOps の機能。FinOps はプレビューで us-east-1 だけ。東京の外で扱ってよいかは N9）。採るかは人 | 案を次のチケットにする。採るかは人（ラインを直すループと同じ） |

**何で調べるか（案）**

| 候補 | できること | 東京 | 権限 | 扱い（案） |
|---|---|---|---|---|
| AWS Ops Agent | アラートからの調査・原因・対処手順・予防策、PR のリスク判定、承認付きの操作。Claude Code から MCP で呼べる | 使える（FinOps の機能は us-east-1 だけ） | 既定は読み取りだけ | **中心に置く案**。調べる仕組みを自前で作らずに済む |
| Claude Code と awslabs の MCP サーバーだけ | Claude Code が CloudWatch・CloudTrail・費用を自分で読み、調べ方は Skill に書く | MCP サーバーは手元で動く（東京の API を読めるかは試していない。確認事項一覧の AR-06-47） | 渡す IAM の権限しだい | **併用する案**。Ops Agent の結果を読み、IaC・コードの PR にする側 |
| CloudWatch investigations | CloudWatch の中で調査する | 確かめていない | — | **採らない案**。公式の説明が Ops Agent へ案内している（[CloudWatch investigations のページ](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations.html)） |

- §9.4 のタスク 8（障害の調査）を、この分担で埋める案。システムインプリメント設計の L-15（監視・障害対応）は「無し」
- **運用の AI は既定で読み取りだけ。** 環境を変えるのは IaC の PR か、人が承認した操作だけにする（§9.10 の決まりと同じ）
- **使うかどうか、誰が承認するか、費用の上限、顧客のデータが調査に入る範囲は未決**（N42: 運用保守で AI に任せる範囲）。調査の記録は Agent Space を作ったリージョンに保存される。同じ AWS には、CloudWatch の中で調査だけを行う CloudWatch investigations もある

---

## 10. 用語

| 用語 | 意味 |
|---|---|
| **RLS** | Row Level Security（行レベルセキュリティ）。PostgreSQL の機能。表ごとに「この利用者が読める・書ける行」の条件（ポリシー）を DB に置き、SQL に条件（WHERE）を書き忘れても、条件に合わない行は返さず、書き込ませない。本製品では全テーブルに `tenant_id` を持たせ、ほかのテナント（顧客企業）の行を見せない使い方を想定している（方式は Q-03: マルチテナントの分離水準）。表の所有者は既定で RLS を素通りするので、`FORCE ROW LEVEL SECURITY` を付ける（[インフラ構成](03-infrastructure.md) §8.2・§10） |
| ブループリント | 本書では、人・AI（Claude Code）・ソリューション（GitHub・AWS）の役割を段階ごとに並べた全体の型（AI 駆動開発のブループリント。図 A-10） |
| 知識（knowledge/） | Claude Code に渡す、業務・データ・アーキ・判断の構造化された情報。本書の §3 |
| メタモデル | 知識どうしのつながり（何が何を指すか）の型。知識のメタモデル（図 A-11） |
| 提案 | Claude Code が作り、PR で出す差分。承認されるまでは正本ではない |
| 還流 | 承認された差分が知識に戻り、次の案件の入力になること |
| 再現テスト | 仕分け結果を伏せて知識から作り直させ、手で書いたものと比べる確かめ方 |
| ソフトウェアファクトリー | 工場とも。人やトリガーが出したチケットを、ハーネスの中の AI のループが判定基準まで回し、検査とゲートを通った差分だけを取り込む仕組み（§9.1） |
| ループ | AI が「調べる → 変える → 確かめる」を判定基準まで繰り返すこと。1 回の実行は人を待たずに終わる |
| AI の自動ループ | GrowthNow のソフトウェアファクトリー（図 A-24）の中段。投入口 → 設計 → 開発 → テスト → リリース → 打鍵 → 運用と工程を回り、運用の結果が次のチケットとして投入口へ戻る周回。工程の中の「作る → レビュー → 承認／差し戻し」（上の「ループ」）とも、ラインを直すループ（外側のループ）とも別 |
| ハーネス | ループを囲む決まりと仕掛け（ルール・Skill・検査・ツールと権限・隔離） |
| トリガー | 人の代わりに実行を始めるきっかけ（Issue のラベル・cron・アラート・PR） |
| ランナー | 1 回の実行に使う使い捨ての環境。記憶を持たない |
| ライト／ダーク | ライトは人がレビューしてからマージ、ダークは条件を満たせば人を通さず自動でマージ（Addy Osmani の呼び方） |
| バックプレッシャー | 任せる量を、安く確実に確かめられる量までに抑えること |
| 理解負債 | コードの量と、人が理解している量の差。テストが通っていてもたまる |
| 打鍵 | 画面を実際に操作して動きを確かめること。近い将来は AI が Playwright で行い、人は結果を確認する（Sae 氏の記事の「打検」＝缶を叩いて中の異常を聞き分ける検査、に近い） |
| グリル | 作り始める前に AI に質問させ、議論してから意図と判定基準を決める進め方（Matt Pocock の grill-me） |
| ラチェット | 定期的に小さな改善（lint 1 件など）を入れ、品質を後戻りさせない仕組み |
| 外側のループ | ラインを直すループ。AI が実行の記録（PR・Issue・Actions の結果）を定期に集計して改善案を出し、人がチェックして Skill・検査・ルール・知識を直す流れ |
| CODEOWNERS | GitHub で、パスごとにレビューする人を決めるファイル |
| ルールセット | GitHub で、main への変更の条件（PR 必須・検査必須など）を決める設定 |

---

## 関連

- [インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) — 本書の実装（台帳・検査・再現テスト）
- [インプリメント設計「GitHub」](../implementation/03-github.md) / [インプリメント設計「クラウド」](../implementation/04-cloud.md) — ブループリントのソリューション
- [データの置き場所と管理](05-data-future.md) — 意味の正本を誰がどこで管理するか
- [データモデル](04-data.md) — 台帳の中身（63 エンティティ）と判定基準
- [システム構成](02-system.md) — アプリとスキーマ
- [システムインプリメント設計](../system-implementation-design.md) — AI 駆動開発の標準化（L-05・L-07・X-03・X-11）
- [未決事項台帳](../open-questions.md)
