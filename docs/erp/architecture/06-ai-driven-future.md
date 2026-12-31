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
4. **最初の検証は GrowthNow 自身で行う。** 知識から[データモデル](04-data.md)の仕分けを作り直させ、手で書いた仕分けと突き合わせる（再現テスト。インプリメント設計「知識からデータモデル・アプリ構成を作る」 §8）。差が出たところが、知識に書けていないことだ
5. **本書の段階は生成の段階 G1〜G3 と呼び、データ管理の段階 1〜3（[データの置き場所と管理](05-data-future.md) §8）と区別する**（§6 に対応表）。**G1・G2 のデータモデル・構成の流れは GitHub と Claude Code だけで始められる。** 知識の置き場所として AWS（Glue Data Catalog）を使うのは G3（= データ管理の段階 2 以降）で、データ管理の段階 2 の前提である AWS の検証環境を待つ（D-12: クラウドは本番 AWS と決定）。**環境（IaC）と運用の AWS は G3 を待たず、検証環境ができたときから使う案だ**（8 を参照。検証環境の時期は未決。確認事項一覧の AR-06-45）
6. **決めることは N10〜N14（知識の形式・置くリポジトリ・顧客ごとの知識の分け方・再現テストの合格基準・データスチュワード）と、N31（過去の受託・SES の知識をどこまで読ませてよいか）・N32〜N34（ラインの置き場所・人へ回す範囲・知識と記録の共有）の候補だ**（[未決事項台帳](../open-questions.md)）。前提としてデータの置き場所と管理の N7（定義の原本を GitHub に置くか）が要る
7. **近い将来は、この流れを AI の自動ループ（ソフトウェアファクトリー）で回す**（§2.2・GrowthNow のソフトウェアファクトリー（図 A-24）、背景は §9。素案）。AI が設計 → 開発 → テスト → リリース → 打鍵 → 運用を回し（工程ごとのレビュー・差し戻し・承認も基本は AI）、人は**知識ベースの整理**・**次のアプリの仕様と事業**・**打鍵の結果の確認**・**例外の判断**を受け持つ。区分の確定・会計・税・電子帳簿保存法・権限などは例外として人に回す案だ（範囲は N33）。知識ベースは AWS（S3・Glue Data Catalog・Aurora）に置く案で、版と承認は GitHub、正本をどちらに置くかは未決だ
8. **環境もコード（IaC）で作り、環境のデータを Claude Code に読ませる。運用保守も AI と協業する。どちらも直近から入れる**（§2・§9.10・§9.11。案）。直近は、Claude Code が構成と一緒に IaC を書き、人が承認して Actions が反映する。運用は AWS Ops Agent（旧 DevOps Agent）と Claude Code が読み取りだけで調べて案を出し、人が判断して承認する（AI 駆動開発のブループリント（図 A-10）の ⑦）。AWS 側は検証環境ができたときから（確認事項一覧の AR-06-45）。近い将来は、IaC も運用もループの工程に入り、本番環境の操作は人へ回す例外にする案（GrowthNow のソフトウェアファクトリー（図 A-24））。IaC を何で書くか（N41）と、運用で AI に任せる範囲（N42）は未決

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

全行を判定基準に当てる確認は、人が書くと漏れる（例: 2 つ以上のアプリが関わるのに理由なく個別にした行。[データモデル](04-data.md) §3.2 に理由の表）。目指す形では、これを検査 V3 の (b)（個別なのに複数のアプリが処理中に使う行には理由を必須にする）にする。

### 1.2 AI に任せること・任せないこと

**直近（AI 駆動開発のブループリント。図 A-10）の線引きだ。** 近い将来（GrowthNow のソフトウェアファクトリー。図 A-24）は、人へ回す例外以外を人を通さずに流してマージする案だ（§9.5。範囲は N33: 人へ回す例外の範囲）。

- **任せる（提案まで）**: 業務とエンティティの対応づけの候補、区分の判定案と根拠（使うアプリ・処理中か）、ER 図・DDL の案、アプリ構成案（どのスキーマに置くか・イベント・API）、ADR の下書き（採った案・捨てた案）、検査結果の要約と未検証事項の列挙
- **任せない（人が決める）**: 区分（ゴールデン／個別）の**確定**（データスチュワード）、未決事項（Q-NN）の決定（台帳の「決める人」）、main へのマージ、知識の削除。顧客の業務データ（値）は**読ませない**（§3.3）

---

## 2. ブループリント（全体図）— 直近と近い将来

直近（G1〜G2）が AI 駆動開発のブループリント（図 A-10）、近い将来（G3 以降）が GrowthNow のソフトウェアファクトリー（図 A-24）だ。違いは §2.3、読み方は §2.4・§2.5、近い将来の背景（出典・部品・技術）は §9 だ。

- **直近（図 A-10）**: 人が Issue で依頼し、Claude Code が知識を読んでデータモデルと構成の**案**を PR で出し、人が承認する。1 本の流れを、人が毎回動かして毎回見る。**環境も IaC で書いて同じ流れで反映し、運用は AI が調べて人が判断する（⑦ 運用する）**
- **近い将来（図 A-24）**: AI のループが設計 → 開発 → テスト → リリース → 打鍵 → 運用を回し続ける。工程ごとのレビュー・差し戻し・承認も基本は AI が行う。**IaC はアプリと一緒に設計・リリースの工程を流れ、運用・監視は AWS Ops Agent が調べて次のチケットにする。**人の主な仕事は**知識ベースの整理**・**次のアプリの仕様と事業**・**打鍵の結果の確認**・**ループ中の例外の判断**になる（オーナー方針）

**どちらも作っていない。** 近い将来の図は素案だ。

### 2.1 直近（G1〜G2）— 人が依頼し、AI が案を出し、人が決める（A-10）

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

知識と環境の定義（IaC）は GitHub、AI が作るのは案まで、main に入れるのは人の承認だ。運用（⑦）で AI が見つけたことは、次の依頼（①）になる。読み方は §2.4。

### 2.2 近い将来（G3 以降）— AI のループが回り、人は整理・確認・例外の判断（A-24）

<!-- diagram:a-24 -->

<svg viewBox="0 0 1960 912" role="img" aria-label="GrowthNow のソフトウェアファクトリー（近い将来・素案）。上段は人の仕事（PM・開発担当者・業務の担当）で、知識ベースを整理する（過去案件を知識にし、AI の改善案をチェックして取り込む）、次のアプリの仕様と事業を考える、ループ中の例外を確認・判断する、打鍵の結果を確認する、の 4 つ。中段は AI の自動ループで、両端を楕円の弧でつないだトラック型に、投入口（仕様のチケット）→ 設計（データモデル・構成・IaC）→ AI が承認 → 開発 → AI が承認 → テスト → AI が承認 → リリース（Actions が IaC とアプリを本番 AWS へ）→ 段階反映（AI が判定）→ 打鍵（AI が Playwright で操作し録画・画面・ログを残す。人は後から結果を確認）→ 運用・監視（CloudWatch と AWS Ops Agent が障害を調べ、原因・予防策をチケットにする）→ 投入口へ戻る。ループの内側に、各工程の中も AI が回す小さなループ（作る＝Claude Code → レビュー＝別の AI → 承認＝AI、だめなら AI が差し戻す）と、例外だけ人へ呼ぶ枠（判定基準を満たせない・AI の差し戻しで直らない、区分の確定・会計・税・電子帳簿保存法・権限・テナント・公開 API の契約、検査を弱める変更、本番環境の操作（N42）、予算を超える）。左は知識ベース（AWS）で、Amazon S3・AWS Glue Data Catalog・Amazon Aurora のアイコンと、製品の知識 K1〜K8・過去案件 K9・開発の仕方 K10（案）・環境の知識 K11（案）。左の知識ベースから投入口へ、ループが知識を読む線がある。下段はラインを直すループで、設計・開発・テスト・リリースから実行の記録（PR・Issue・Actions の結果。打鍵・運用を含む全工程）へ矢印が向き、GitHub Actions × Claude Code が定期に集計し、Claude Code が改善案の PR を出し、人がチェックして取り込み、知識ベースに戻る。最下段は土台（ハーネス・GitHub・GitHub Actions・Claude Code・モデル Claude・Playwright・Ubuntu のランナー・Docker）。土台に AWS Ops Agent（障害の調査・リスク判定）と IaC（書き方は N41）を含む。" style="width:100%;height:auto;min-width:min(100%,1607px);max-width:1960px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA240" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA241" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arA241s" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--warn)"/></marker>
  <filter id="shA24" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">A-24 GrowthNow のソフトウェアファクトリー（近い将来・素案）— AI のループが設計からリリース・運用までを回し（環境も IaC で）、レビュー・差し戻し・承認も AI が行う。人は知識の整理・仕様・結果の確認・例外の判断</text>
  <rect x="20" y="34" width="1920" height="104" rx="3.12" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6"/>
  <text x="36" y="53.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--warn)">人の仕事（PM・開発担当者・業務の担当）— ループの外で、整理する・考える・確かめる・例外だけ判断する</text>
  <rect x="40" y="64" width="360" height="64" rx="6.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(47,86) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="74" y="86.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">知識ベースを整理する</text><text x="74" y="99.6" text-anchor="start" font-size="9.2" fill="var(--muted)">過去案件を知識にする（K9・N31）</text><text x="74" y="113.2" text-anchor="start" font-size="9.2" fill="var(--muted)">AI の改善案をチェックして取り込む</text>
  <rect x="416" y="64" width="400" height="64" rx="6.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(423,86) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="450" y="86.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">次のアプリの仕様と事業を考える</text><text x="450" y="99.6" text-anchor="start" font-size="9.2" fill="var(--muted)">何を作るか・順番・価格</text><text x="450" y="113.2" text-anchor="start" font-size="9.2" fill="var(--muted)">意図と受け入れの条件を書く（AI が問い返す）</text>
  <rect x="830" y="64" width="410" height="64" rx="6.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(837,86) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="864" y="86.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ループ中の例外を確認・判断する</text><text x="864" y="99.6" text-anchor="start" font-size="9.2" fill="var(--muted)">ループが止めて呼んだときだけ見る</text><text x="864" y="113.2" text-anchor="start" font-size="9.2" fill="var(--muted)">決めたことは知識に戻す</text>
  <rect x="1254" y="64" width="666" height="64" rx="6.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(1261,86) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="1288" y="86.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">打鍵の結果を確認する</text><text x="1288" y="99.6" text-anchor="start" font-size="9.2" fill="var(--muted)">AI が Playwright で残した録画・画面・ログを見る</text><text x="1288" y="113.2" text-anchor="start" font-size="9.2" fill="var(--muted)">ループを止めずに後から見て、おかしければ戻す</text>
  <rect x="416" y="148" width="1504" height="388" rx="11.64" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <rect x="620" y="430" width="168" height="88" rx="8.8" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA24)"/><g transform="translate(627,464) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M2 3h8v6H2z"/><path d="M14 3h8v6h-8z"/><path d="M14 15h8v6h-8z"/><path d="M5.2 9h1.6v6.2H14v1.6H5.2z"/><path d="M10 5.2h4v1.6h-4z"/></g><text x="654" y="458.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">設計</text><text x="654" y="471.0" text-anchor="start" font-size="8.7" fill="var(--muted)">Claude Code</text><text x="654" y="483.9" text-anchor="start" font-size="8.7" fill="var(--muted)">データモデル・構成・IaC</text><text x="654" y="496.8" text-anchor="start" font-size="8.7" fill="var(--muted)">ADR・画面の仕様</text>
  <rect x="839.2" y="439" width="100" height="70" rx="7" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA24)"/><text x="889.2" y="465.0" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">AI が承認</text><text x="889.2" y="477.2" text-anchor="middle" font-size="8.2" fill="var(--muted)">設計の検査</text><text x="889.2" y="489.5" text-anchor="middle" font-size="8.2" fill="var(--muted)">V1〜V8・講評</text>
  <rect x="990.4" y="430" width="168" height="88" rx="8.8" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA24)"/><g transform="translate(997.4,464) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="1024.4" y="458.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">開発</text><text x="1024.4" y="471.0" text-anchor="start" font-size="8.7" fill="var(--muted)">Claude Code</text><text x="1024.4" y="483.9" text-anchor="start" font-size="8.7" fill="var(--muted)">API・画面・移行</text><text x="1024.4" y="496.8" text-anchor="start" font-size="8.7" fill="var(--muted)">テストも書く</text>
  <rect x="1209.6" y="439" width="100" height="70" rx="7" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA24)"/><text x="1259.6" y="465.0" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">AI が承認</text><text x="1259.6" y="477.2" text-anchor="middle" font-size="8.2" fill="var(--muted)">CI・コードの</text><text x="1259.6" y="489.5" text-anchor="middle" font-size="8.2" fill="var(--muted)">AI レビュー</text>
  <rect x="1360.8" y="430" width="168" height="88" rx="8.8" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA24)"/><g transform="translate(1367.8,464) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="1394.8" y="458.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">テスト</text><text x="1394.8" y="471.0" text-anchor="start" font-size="8.7" fill="var(--muted)">Claude Code</text><text x="1394.8" y="483.9" text-anchor="start" font-size="8.7" fill="var(--muted)">結合・E2E を動かす</text><text x="1394.8" y="496.8" text-anchor="start" font-size="8.7" fill="var(--muted)">受け入れ条件で判定</text>
  <rect x="1580" y="439" width="100" height="70" rx="7" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA24)"/><text x="1630" y="465.0" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">AI が承認</text><text x="1630" y="477.2" text-anchor="middle" font-size="8.2" fill="var(--muted)">受け入れ</text><text x="1630" y="489.5" text-anchor="middle" font-size="8.2" fill="var(--muted)">（証拠で判定）</text>
  <rect x="1570" y="175" width="110" height="70" rx="7" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA24)"/><text x="1625" y="201.0" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">段階反映</text><text x="1625" y="213.2" text-anchor="middle" font-size="8.2" fill="var(--muted)">AI が判定</text><text x="1625" y="225.5" text-anchor="middle" font-size="8.2" fill="var(--muted)">悪ければ戻す</text>
  <rect x="440" y="298" width="124" height="88" rx="8.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8" filter="url(#shA24)"/><g transform="translate(447,332) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20z M12 4a8 8 0 1 1 0 16a8 8 0 1 1 0-16z"/><path d="M12 9.5a2.5 2.5 0 1 0 0 5a2.5 2.5 0 1 0 0-5z"/></g><text x="474" y="326.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">投入口</text><text x="474" y="339.0" text-anchor="start" font-size="8.7" fill="var(--muted)">仕様のチケット</text><text x="474" y="351.9" text-anchor="start" font-size="8.7" fill="var(--muted)">（Issue）</text><text x="474" y="364.8" text-anchor="start" font-size="8.7" fill="var(--muted)">監視・定期も</text>
  <rect x="1736" y="298" width="160" height="88" rx="8.8" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA24)"/><g transform="translate(1743,330) scale(0.375,0.375) translate(-0,-0)" fill="var(--text)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#ed7100"/><path d="m50 36.382-6-3V25a1 1 0 0 0-.515-.874L35 19.412V12.75l15 8.822zm1.507-16.244-17-10a1.001 1.001 0 0 0-1.507.863v9c0 .362.197.697.515.873L42 25.588V34c0 .38.214.725.553.895l8 4a1 1 0 0 0 .972-.044c.295-.183.475-.504.475-.85V21c0-.355-.188-.683-.493-.863M32 51.828 15 41.439V21.554l14-8.75v6.642l-7.53 4.706A1 1 0 0 0 21 25v13a1 1 0 0 0 .485.857l10 6a1 1 0 0 0 .994.021l10.509-5.732 5.047 2.883zm18.496-10.696-7-4a1 1 0 0 0-.975-.01l-10.498 5.726L23 37.434v-11.88l7.53-4.706A1 1 0 0 0 31 20v-9a1 1 0 0 0-1.53-.847l-16 10A1 1 0 0 0 13 21v21c0 .348.182.671.479.854l18 11a1 1 0 0 0 1.042 0l18-11a1 1 0 0 0-.025-1.722" fill="#fff"/></g><text x="1774" y="326.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">リリース</text><text x="1774" y="339.0" text-anchor="start" font-size="8.7" fill="var(--muted)">Actions が IaC とアプリを</text><text x="1774" y="351.9" text-anchor="start" font-size="8.7" fill="var(--muted)">本番 AWS へ（ECS・Aurora）</text><text x="1774" y="364.8" text-anchor="start" font-size="8.7" fill="var(--muted)">PoC は Vercel</text>
  <rect x="1250" y="166" width="220" height="88" rx="8.8" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA24)"/><g transform="translate(1257,198) scale(0.06,0.06) translate(-0,-0)" fill="var(--text)"><path d="M136.444 221.556C123.558 225.213 115.104 231.625 109.535 238.032C114.869 233.364 122.014 229.08 131.652 226.348C141.51 223.554 149.92 223.574 156.869 224.915V219.481C150.941 218.939 144.145 219.371 136.444 221.556ZM108.946 175.876L61.0895 188.484C61.0895 188.484 61.9617 189.716 63.5767 191.36L104.153 180.668C104.153 180.668 103.578 188.077 98.5847 194.705C108.03 187.559 108.946 175.876 108.946 175.876ZM149.005 288.347C81.6582 306.486 46.0272 228.438 35.2396 187.928C30.2556 169.229 28.0799 155.067 27.5 145.928C27.4377 144.979 27.4665 144.179 27.5336 143.446C24.04 143.657 22.3674 145.473 22.7077 150.721C23.2876 159.855 25.4633 174.016 30.4473 192.721C41.2301 233.225 76.8659 311.273 144.213 293.134C158.872 289.185 169.885 281.992 178.152 272.81C170.532 279.692 160.995 285.112 149.005 288.347ZM161.661 128.11V132.903H188.077C187.535 131.206 186.989 129.677 186.447 128.11H161.661Z" fill="#2D4552"/><path d="M193.981 167.584C205.861 170.958 212.144 179.287 215.465 186.658L228.711 190.42C228.711 190.42 226.904 164.623 203.57 157.995C181.741 151.793 168.308 170.124 166.674 172.496C173.024 167.972 182.297 164.268 193.981 167.584ZM299.422 186.777C277.573 180.547 264.145 198.916 262.535 201.255C268.89 196.736 278.158 193.031 289.837 196.362C301.698 199.741 307.976 208.06 311.307 215.436L324.572 219.212C324.572 219.212 322.736 193.41 299.422 186.777ZM286.262 254.795L176.072 223.99C176.072 223.99 177.265 230.038 181.842 237.869L274.617 263.805C282.255 259.386 286.262 254.795 286.262 254.795ZM209.867 321.102C122.618 297.71 133.166 186.543 147.284 133.865C153.097 112.156 159.073 96.0203 164.029 85.204C161.072 84.5953 158.623 86.1529 156.203 91.0746C150.941 101.747 144.212 119.124 137.7 143.45C123.586 196.127 113.038 307.29 200.283 330.682C241.406 341.699 273.442 324.955 297.323 298.659C274.655 319.19 245.714 330.701 209.867 321.102Z" fill="#2D4552"/><path d="M161.661 262.296V239.863L99.3324 257.537C99.3324 257.537 103.938 230.777 136.444 221.556C146.302 218.762 154.713 218.781 161.661 220.123V128.11H192.869C189.471 117.61 186.184 109.526 183.423 103.909C178.856 94.612 174.174 100.775 163.545 109.665C156.059 115.919 137.139 129.261 108.668 136.933C80.1966 144.61 57.179 142.574 47.5752 140.911C33.9601 138.562 26.8387 135.572 27.5049 145.928C28.0847 155.062 30.2605 169.224 35.2445 187.928C46.0272 228.433 81.663 306.481 149.01 288.342C166.602 283.602 179.019 274.233 187.626 262.291H161.661V262.296ZM61.0848 188.484L108.946 175.876C108.946 175.876 107.551 194.288 89.6087 199.018C71.6614 203.743 61.0848 188.484 61.0848 188.484Z" fill="#E2574C"/><path d="M341.786 129.174C329.345 131.355 299.498 134.072 262.612 124.185C225.716 114.304 201.236 97.0224 191.537 88.8994C177.788 77.3834 171.74 69.3802 165.788 81.4857C160.526 92.163 153.797 109.54 147.284 133.866C133.171 186.543 122.623 297.706 209.867 321.098C297.093 344.47 343.53 242.92 357.644 190.238C364.157 165.917 367.013 147.5 367.799 135.625C368.695 122.173 359.455 126.078 341.786 129.174ZM166.497 172.756C166.497 172.756 180.246 151.372 203.565 158C226.899 164.628 228.706 190.425 228.706 190.425L166.497 172.756ZM223.42 268.713C182.403 256.698 176.077 223.99 176.077 223.99L286.262 254.796C286.262 254.791 264.021 280.578 223.42 268.713ZM262.377 201.495C262.377 201.495 276.107 180.126 299.422 186.773C322.736 193.411 324.572 219.208 324.572 219.208L262.377 201.495Z" fill="#2EAD33"/><path d="M139.88 246.04L99.3324 257.532C99.3324 257.532 103.737 232.44 133.607 222.496L110.647 136.33L108.663 136.933C80.1918 144.611 57.1742 142.574 47.5704 140.911C33.9554 138.563 26.834 135.572 27.5001 145.929C28.08 155.063 30.2557 169.224 35.2397 187.929C46.0225 228.433 81.6583 306.481 149.005 288.342L150.989 287.719L139.88 246.04ZM61.0848 188.485L108.946 175.876C108.946 175.876 107.551 194.288 89.6087 199.018C71.6615 203.743 61.0848 188.485 61.0848 188.485Z" fill="#D65348"/><path d="M225.27 269.163L223.415 268.712C182.398 256.698 176.072 223.99 176.072 223.99L232.89 239.872L262.971 124.281L262.607 124.185C225.711 114.304 201.232 97.0224 191.532 88.8994C177.783 77.3834 171.735 69.3802 165.783 81.4857C160.526 92.163 153.797 109.54 147.284 133.866C133.171 186.543 122.623 297.706 209.867 321.097L211.655 321.5L225.27 269.163ZM166.497 172.756C166.497 172.756 180.246 151.372 203.565 158C226.899 164.628 228.706 190.425 228.706 190.425L166.497 172.756Z" fill="#1D8D22"/><path d="M141.946 245.451L131.072 248.537C133.641 263.019 138.169 276.917 145.276 289.195C146.513 288.922 147.74 288.687 149 288.342C152.302 287.451 155.364 286.348 158.312 285.145C150.371 273.361 145.118 259.789 141.946 245.451ZM137.7 143.451C132.112 164.307 127.113 194.326 128.489 224.436C130.952 223.367 133.554 222.371 136.444 221.551L138.457 221.101C136.003 188.939 141.308 156.165 147.284 133.866C148.799 128.225 150.318 122.978 151.832 118.085C149.393 119.637 146.767 121.228 143.776 122.867C141.759 129.093 139.722 135.898 137.7 143.451Z" fill="#C04B41"/></g><text x="1288" y="194.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">打鍵</text><text x="1288" y="207.0" text-anchor="start" font-size="8.7" fill="var(--muted)">AI が Playwright で画面を操作</text><text x="1288" y="219.9" text-anchor="start" font-size="8.7" fill="var(--muted)">録画・画面・ログを残す</text><text x="1288" y="232.8" text-anchor="start" font-size="8.7" fill="var(--muted)">人は後から結果を確認</text>
  <rect x="620" y="166" width="220" height="88" rx="8.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.8" filter="url(#shA24)"/><g transform="translate(627,198) scale(0.375,0.375) translate(-0,-0)" fill="var(--text)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#e7157b"/><path d="M42.184 39.381a4.095 4.095 0 0 0-8.189 0 4.095 4.095 0 0 0 8.189 0m2 0c0 3.353-2.734 6.081-6.095 6.081s-6.094-2.728-6.094-6.08c0-3.354 2.734-6.082 6.094-6.082s6.095 2.728 6.095 6.081m6.559 10.235-4.897-4.4a10 10 0 0 1-1.061 1.19l4.886 4.397a.806.806 0 0 0 1.131-.059.8.8 0 0 0-.059-1.128m-12.654-2.524c4.262 0 7.729-3.46 7.729-7.71 0-4.252-3.467-7.711-7.729-7.711-4.26 0-7.727 3.459-7.727 7.71s3.467 7.71 7.727 7.71m13.992 1.042a2.796 2.796 0 0 1 .207 3.946c-.553.61-1.317.92-2.083.92a2.8 2.8 0 0 1-1.872-.713l-5.161-4.646a9.67 9.67 0 0 1-5.083 1.446c-5.364 0-9.727-4.354-9.727-9.706s4.363-9.706 9.727-9.706c5.365 0 9.729 4.354 9.729 9.706a9.6 9.6 0 0 1-.921 4.095zM17.697 23.538c0 .401.023.8.07 1.185a.997.997 0 0 1-.806 1.101C15.084 26.308 12 27.772 12 32.157c0 3.323 1.836 5.157 3.377 6.11.672.423 1.263.638 1.761.643h8.989v1.996h-9c-.884-.01-1.827-.329-2.81-.947C12.708 38.964 10 36.62 10 32.157c0-5.27 3.526-7.293 5.71-8.04a14 14 0 0 1-.013-.579c0-4.378 2.976-8.916 6.924-10.56 4.611-1.927 9.498-.971 13.066 2.556 1.047 1.033 1.917 2.274 2.598 3.702a5.3 5.3 0 0 1 3.174-1.061c2.415 0 5.128 1.793 5.663 5.715C50.58 24.722 54 27.278 54 32.217c0 2.89-1.136 5.24-3.287 6.792l-1.172-1.616C51.173 36.214 52 34.473 52 32.217c0-4.978-4.189-6.217-5.99-6.519a.996.996 0 0 1-.824-1.127c-.255-3.04-2.045-4.401-3.727-4.401-1.057 0-2.05.516-2.725 1.416a.999.999 0 0 1-1.741-.26c-.634-1.752-1.547-3.223-2.712-4.375-1.43-1.411-5.348-4.444-10.89-2.132-3.193 1.33-5.694 5.16-5.694 8.72" fill="#fff"/></g><text x="658" y="194.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">運用・監視</text><text x="658" y="207.0" text-anchor="start" font-size="8.7" fill="var(--muted)">CloudWatch・AWS Ops Agent</text><text x="658" y="219.9" text-anchor="start" font-size="8.7" fill="var(--muted)">障害を調べ、原因・予防策を</text><text x="658" y="232.8" text-anchor="start" font-size="8.7" fill="var(--muted)">チケットにして投入口へ</text>
  <text x="640" y="277.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">各工程の中も AI が回す</text>
  <rect x="636" y="288" width="110" height="44" rx="4.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><text x="691" y="307.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">作る</text><text x="691" y="319.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">Claude Code</text>
  <rect x="771" y="288" width="110" height="44" rx="4.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><text x="826" y="307.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">レビュー</text><text x="826" y="319.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">別の AI（観点表）</text>
  <rect x="906" y="288" width="110" height="44" rx="4.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><text x="961" y="307.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">承認</text><text x="961" y="319.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">AI（基準を満たせば）</text>
  <text x="699" y="357.2" text-anchor="start" font-size="9" fill="var(--accent2)">差し戻し（AI）</text>
  <text x="1080" y="284.0" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent2)">AI の自動ループ</text>
  <text x="1080" y="305.6" text-anchor="start" font-size="10" fill="var(--muted)">設計 → 開発 → テスト → リリース → 打鍵 → 運用 を、</text>
  <text x="1080" y="323.6" text-anchor="start" font-size="10" fill="var(--muted)">レビュー・差し戻し・承認まで AI が回す。人の確認を待たずに回り続ける</text>
  <text x="1080" y="347.4" text-anchor="start" font-size="9.5" fill="var(--muted)">運用・監視で見つけた異常と改善の候補（AWS Ops Agent が調べる）は、</text>
  <text x="1080" y="363.4" text-anchor="start" font-size="9.5" fill="var(--muted)">次のチケットとして投入口へ戻る</text>
  <rect x="860" y="374" width="800" height="44" rx="4.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="5 4" filter="url(#shA24)"/><g transform="translate(867,387) scale(0.75,0.75) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="892" y="393.1" text-anchor="start" font-size="9" font-weight="700" fill="var(--text)">例外だけ人へ — ループを止めて呼ぶ</text><text x="892" y="405.4" text-anchor="start" font-size="8.2" fill="var(--muted)">判定基準を満たせない・AI の差し戻しで直らない ／ 区分の確定・会計・税・電帳法・権限・テナント・公開 API の契約（N33） ／ 検査を弱める変更 ／ 本番環境の操作（N42） ／ 予算を超える</text>
  <rect x="416" y="546" width="1504" height="172" rx="5.16" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="428" y="558" width="1480" height="42" rx="4.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(435,569) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" fill="var(--text)"/></g><text x="462" y="576.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">実行の記録 — ループの結果が GitHub に残る（打鍵・運用を含む全工程）</text><text x="462" y="588.9" text-anchor="start" font-size="8.7" fill="var(--muted)">PR・Issue・Actions の結果（AI のレビュー・承認・差し戻し、やり直しの回数、止まった工程、費用、人の介入）</text>
  <rect x="428" y="630" width="460" height="56" rx="5.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(435,648) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="462" y="648.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">人がチェックして取り込む</text><text x="462" y="661.4" text-anchor="start" font-size="8.7" fill="var(--muted)">PM・開発担当者が PR をレビューしてマージ</text><text x="462" y="674.3" text-anchor="start" font-size="8.7" fill="var(--muted)">ループを直すと決めるのは人</text>
  <rect x="938" y="630" width="460" height="56" rx="5.6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(945,648) scale(0.833333,0.833333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z" fill="#d97757"/></g><text x="972" y="648.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">改善案の PR（Claude Code）</text><text x="972" y="661.4" text-anchor="start" font-size="8.7" fill="var(--muted)">Skill・検査・ルール・知識を直す</text><text x="972" y="674.3" text-anchor="start" font-size="8.7" fill="var(--muted)">PR を GitHub に出す</text>
  <rect x="1448" y="630" width="460" height="56" rx="5.6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(1455,648) scale(0.833333,0.833333) translate(-0,-0)" fill="#2088ff"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z" fill="#2088ff"/></g><text x="1482" y="648.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">定期の集計（GitHub Actions × Claude Code）</text><text x="1482" y="661.4" text-anchor="start" font-size="8.7" fill="var(--muted)">Actions が週次・PR n 件ごと（案）に起動し、</text><text x="1482" y="674.3" text-anchor="start" font-size="8.7" fill="var(--muted)">Claude Code が繰り返す失敗・遅い工程を拾う</text>
  <text x="428" y="705.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--accent2)">ラインを直すループ — 記録を Actions × Claude Code が定期に集計し、改善案を PR で出す。取り込むかは人が決める</text>
  <rect x="40" y="148" width="360" height="570" rx="10.8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="50" y="167.1" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--accent2)">知識ベース（AWS）</text>
  <text x="50" y="183.2" text-anchor="start" font-size="9" fill="var(--muted)">ループの全工程が、ハーネス（Skill・ルール）を通して要るものだけ引く</text>
  <rect x="52" y="198" width="336" height="70" rx="7" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(59,215) scale(0.5625,0.5625) translate(-0,-0)" fill="#7aa116" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g><text x="102" y="229.6" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Amazon S3</text><text x="102" y="243.9" text-anchor="start" font-size="9.7" fill="var(--muted)">過去案件の資料・知識のファイル</text>
  <rect x="52" y="282" width="336" height="70" rx="7" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(59,299) scale(0.5625,0.5625) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M26.99 18.043h1v-1.006h-1zm-1.997 1.005v-3.016c0-.555.447-1.005.999-1.005h2.997c.552 0 .998.45.998 1.005v3.016c0 .555-.446 1.005-.998 1.005h-2.997c-.552 0-.999-.45-.999-1.005m7.99-6.032h1v-1.005h-1zm-1.997 1.005v-3.016c0-.555.447-1.005 1-1.005h2.996c.552 0 .999.45.999 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.552 0-.999-.45-.999-1.006m3.996 7.038h.999v-1.006h-1zm-1-3.016h2.997c.553 0 1 .45 1 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.553 0-1-.45-1-1.006v-3.016c0-.555.447-1.005 1-1.005m-10.361 8.436c-.339-.055-.644-.111-.94-.168l8.137 12.286c.11.165.168.36.168.558v2.283c1.047.286 2.024.29 2.997.015v-2.298c0-.199.059-.394.169-.559l8.163-12.286c-.3.057-.61.114-.95.169-2.446.388-5.681.61-8.88.61-3.198 0-6.43-.222-8.864-.61m-4.112-1.33c-.341-.305-.509-.653-.509-1.067 0-1.285 2.112-2.838 12.172-2.948l.021 2.01c-4.632.051-7.763.514-9.3.929 1.763.477 5.517 1.005 10.592 1.005 4.813 0 8.443-.473 10.317-.929-.827-.192-2.056-.413-3.798-.627l.243-1.996c6.245.768 6.753 1.612 6.753 2.556 0 .413-.169.76-.51 1.065L35.98 39.46v2.71c0 .41-.247.78-.626.933a7.4 7.4 0 0 1-2.813.563c-.943 0-1.905-.184-2.9-.553a1.01 1.01 0 0 1-.652-.943V39.46zm18.387 22.656c.158.369.083.796-.19 1.089l-4.494 4.791a1 1 0 0 1-1.455 0l-4.494-4.791a1.01 1.01 0 0 1-.19-1.089 1 1 0 0 1 .917-.607h1.997v-2.01h1.998v3.015c0 .555-.446 1.006-.999 1.006h-.68l2.179 2.322 2.178-2.322h-.68c-.553 0-1-.45-1-1.006v-3.016h1.999v2.01h1.997c.399 0 .76.24.917.608" fill="#fff"/></g><text x="102" y="313.6" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">AWS Glue Data Catalog</text><text x="102" y="327.9" text-anchor="start" font-size="9.7" fill="var(--muted)">メタデータ（用語・台帳・業務文脈）</text>
  <rect x="52" y="366" width="336" height="70" rx="7" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(59,383) scale(0.5625,0.5625) translate(-0,-0)" fill="#c925d1" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#c925d1"/><path d="M36.213 16.011h-2.016v-2.005h2.016V12h2.017v2.006h2.016v2.005H38.23v2.006h-2.017zm9.074 8.023h-2.016v-2.006h2.016v-2.005h2.016v2.005h2.017v2.006h-2.017v2.006h-2.016v-2.006m-3.434 22.64c-1.495-3.292-4.482-6.263-7.792-7.75 3.31-1.487 6.297-4.459 7.792-7.75 1.494 3.291 4.482 6.263 7.791 7.75-3.31 1.487-6.297 4.458-7.79 7.75m12.139-8.753c-5.202 0-11.13-5.898-11.13-11.071 0-.555-.452-1.003-1.009-1.003s-1.008.448-1.008 1.003c0 5.173-5.93 11.071-11.13 11.071-.558 0-1.009.448-1.009 1.003s.45 1.003 1.008 1.003c5.202 0 11.13 5.898 11.13 11.07 0 .554.452 1.003 1.01 1.003.556 0 1.007-.45 1.007-1.003 0-5.172 5.93-11.07 11.13-11.07.558 0 1.009-.45 1.009-1.003 0-.555-.45-1.003-1.008-1.003m-31.39-19.904c6.85 0 10.587 1.988 10.587 3.008s-3.737 3.009-10.586 3.009-10.587-1.988-10.587-3.009 3.737-3.008 10.587-3.008m-.35 15.15c-5.012 0-8.62-1.063-10.236-2.19v-7.113c2.367 1.433 6.487 2.176 10.587 2.176s8.22-.743 10.586-2.176v6.484c-1.016 1.406-5.247 2.819-10.936 2.819M33.19 45.975c0 1.435-4.126 3.52-10.59 3.52-6.46 0-10.583-2.085-10.583-3.52v-4.407c2.258 1.354 6.014 2.192 10.276 2.192 2.942 0 5.786-.413 8.01-1.166l-.651-1.898c-2.019.682-4.633 1.058-7.359 1.058-5.39 0-9.252-1.402-10.276-2.76v-5.707c2.411 1.176 6.113 1.885 10.237 1.885 3.92 0 8.34-.725 10.936-2.269v2.162h2.016v-14.04c0-3.292-6.34-5.014-12.602-5.014S10 17.733 10 21.025v24.95c0 3.59 6.49 5.526 12.598 5.526 6.112 0 12.607-1.937 12.607-5.526v-2.887h-2.016z" fill="#fff"/></g><text x="102" y="397.6" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">Amazon Aurora</text><text x="102" y="411.9" text-anchor="start" font-size="9.7" fill="var(--muted)">実物のスキーマ・リファレンス値</text>
  <rect x="52" y="452" width="106.667" height="40" rx="4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><text x="105.333" y="475.1" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--text)">製品の知識 K1〜K8</text>
  <rect x="166.667" y="452" width="106.667" height="40" rx="4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><text x="220" y="475.1" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--text)">過去案件 K9</text>
  <rect x="281.333" y="452" width="106.667" height="40" rx="4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><text x="334.667" y="475.1" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--text)">開発の仕方 K10（案）</text>
  <text x="52" y="557.2" text-anchor="start" font-size="9" fill="var(--muted)">版と承認は GitHub。Actions で AWS へ同期（データの置き場所と管理の形）</text>
  <text x="52" y="575.2" text-anchor="start" font-size="9" fill="var(--muted)">正本の置き場所は未決（N7 を広げる案）</text>
  <rect x="52" y="642" width="336" height="32" rx="3.2" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4"/><text x="220" y="661.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">人が取り込んだ改善が戻る</text>
  <rect x="416" y="728" width="1504" height="132" rx="3.96" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <rect x="428" y="740" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(435,755) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="462" y="762.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">ハーネス</text><text x="462" y="774.9" text-anchor="start" font-size="8.7" fill="var(--muted)">ルール・Skill・検査・権限</text>
  <rect x="726" y="740" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(733,755) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" fill="var(--text)"/></g><text x="760" y="762.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">GitHub</text><text x="760" y="774.9" text-anchor="start" font-size="8.7" fill="var(--muted)">リポジトリ・PR・Issue</text>
  <rect x="1024" y="740" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(1031,755) scale(0.833333,0.833333) translate(-0,-0)" fill="#2088ff"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z" fill="#2088ff"/></g><text x="1058" y="762.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">GitHub Actions</text><text x="1058" y="774.9" text-anchor="start" font-size="8.7" fill="var(--muted)">ループの起動・状態・ログ</text>
  <rect x="1322" y="740" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(1329,755) scale(0.833333,0.833333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z" fill="#d97757"/></g><text x="1356" y="762.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Claude Code</text><text x="1356" y="774.9" text-anchor="start" font-size="8.7" fill="var(--muted)">Skill・Subagent・Agent SDK</text>
  <rect x="1620" y="740" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(1627,755) scale(0.833333,0.833333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z" fill="#d97757"/></g><text x="1654" y="762.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">モデル: Claude（案）</text><text x="1654" y="774.9" text-anchor="start" font-size="8.7" fill="var(--muted)">Bedrock 東京か API（未決）</text>
  <rect x="1024" y="798" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(1031,811) scale(0.06,0.06) translate(-0,-0)" fill="var(--text)"><path d="M136.444 221.556C123.558 225.213 115.104 231.625 109.535 238.032C114.869 233.364 122.014 229.08 131.652 226.348C141.51 223.554 149.92 223.574 156.869 224.915V219.481C150.941 218.939 144.145 219.371 136.444 221.556ZM108.946 175.876L61.0895 188.484C61.0895 188.484 61.9617 189.716 63.5767 191.36L104.153 180.668C104.153 180.668 103.578 188.077 98.5847 194.705C108.03 187.559 108.946 175.876 108.946 175.876ZM149.005 288.347C81.6582 306.486 46.0272 228.438 35.2396 187.928C30.2556 169.229 28.0799 155.067 27.5 145.928C27.4377 144.979 27.4665 144.179 27.5336 143.446C24.04 143.657 22.3674 145.473 22.7077 150.721C23.2876 159.855 25.4633 174.016 30.4473 192.721C41.2301 233.225 76.8659 311.273 144.213 293.134C158.872 289.185 169.885 281.992 178.152 272.81C170.532 279.692 160.995 285.112 149.005 288.347ZM161.661 128.11V132.903H188.077C187.535 131.206 186.989 129.677 186.447 128.11H161.661Z" fill="#2D4552"/><path d="M193.981 167.584C205.861 170.958 212.144 179.287 215.465 186.658L228.711 190.42C228.711 190.42 226.904 164.623 203.57 157.995C181.741 151.793 168.308 170.124 166.674 172.496C173.024 167.972 182.297 164.268 193.981 167.584ZM299.422 186.777C277.573 180.547 264.145 198.916 262.535 201.255C268.89 196.736 278.158 193.031 289.837 196.362C301.698 199.741 307.976 208.06 311.307 215.436L324.572 219.212C324.572 219.212 322.736 193.41 299.422 186.777ZM286.262 254.795L176.072 223.99C176.072 223.99 177.265 230.038 181.842 237.869L274.617 263.805C282.255 259.386 286.262 254.795 286.262 254.795ZM209.867 321.102C122.618 297.71 133.166 186.543 147.284 133.865C153.097 112.156 159.073 96.0203 164.029 85.204C161.072 84.5953 158.623 86.1529 156.203 91.0746C150.941 101.747 144.212 119.124 137.7 143.45C123.586 196.127 113.038 307.29 200.283 330.682C241.406 341.699 273.442 324.955 297.323 298.659C274.655 319.19 245.714 330.701 209.867 321.102Z" fill="#2D4552"/><path d="M161.661 262.296V239.863L99.3324 257.537C99.3324 257.537 103.938 230.777 136.444 221.556C146.302 218.762 154.713 218.781 161.661 220.123V128.11H192.869C189.471 117.61 186.184 109.526 183.423 103.909C178.856 94.612 174.174 100.775 163.545 109.665C156.059 115.919 137.139 129.261 108.668 136.933C80.1966 144.61 57.179 142.574 47.5752 140.911C33.9601 138.562 26.8387 135.572 27.5049 145.928C28.0847 155.062 30.2605 169.224 35.2445 187.928C46.0272 228.433 81.663 306.481 149.01 288.342C166.602 283.602 179.019 274.233 187.626 262.291H161.661V262.296ZM61.0848 188.484L108.946 175.876C108.946 175.876 107.551 194.288 89.6087 199.018C71.6614 203.743 61.0848 188.484 61.0848 188.484Z" fill="#E2574C"/><path d="M341.786 129.174C329.345 131.355 299.498 134.072 262.612 124.185C225.716 114.304 201.236 97.0224 191.537 88.8994C177.788 77.3834 171.74 69.3802 165.788 81.4857C160.526 92.163 153.797 109.54 147.284 133.866C133.171 186.543 122.623 297.706 209.867 321.098C297.093 344.47 343.53 242.92 357.644 190.238C364.157 165.917 367.013 147.5 367.799 135.625C368.695 122.173 359.455 126.078 341.786 129.174ZM166.497 172.756C166.497 172.756 180.246 151.372 203.565 158C226.899 164.628 228.706 190.425 228.706 190.425L166.497 172.756ZM223.42 268.713C182.403 256.698 176.077 223.99 176.077 223.99L286.262 254.796C286.262 254.791 264.021 280.578 223.42 268.713ZM262.377 201.495C262.377 201.495 276.107 180.126 299.422 186.773C322.736 193.411 324.572 219.208 324.572 219.208L262.377 201.495Z" fill="#2EAD33"/><path d="M139.88 246.04L99.3324 257.532C99.3324 257.532 103.737 232.44 133.607 222.496L110.647 136.33L108.663 136.933C80.1918 144.611 57.1742 142.574 47.5704 140.911C33.9554 138.563 26.834 135.572 27.5001 145.929C28.08 155.063 30.2557 169.224 35.2397 187.929C46.0225 228.433 81.6583 306.481 149.005 288.342L150.989 287.719L139.88 246.04ZM61.0848 188.485L108.946 175.876C108.946 175.876 107.551 194.288 89.6087 199.018C71.6615 203.743 61.0848 188.485 61.0848 188.485Z" fill="#D65348"/><path d="M225.27 269.163L223.415 268.712C182.398 256.698 176.072 223.99 176.072 223.99L232.89 239.872L262.971 124.281L262.607 124.185C225.711 114.304 201.232 97.0224 191.532 88.8994C177.783 77.3834 171.735 69.3802 165.783 81.4857C160.526 92.163 153.797 109.54 147.284 133.866C133.171 186.543 122.623 297.706 209.867 321.097L211.655 321.5L225.27 269.163ZM166.497 172.756C166.497 172.756 180.246 151.372 203.565 158C226.899 164.628 228.706 190.425 228.706 190.425L166.497 172.756Z" fill="#1D8D22"/><path d="M141.946 245.451L131.072 248.537C133.641 263.019 138.169 276.917 145.276 289.195C146.513 288.922 147.74 288.687 149 288.342C152.302 287.451 155.364 286.348 158.312 285.145C150.371 273.361 145.118 259.789 141.946 245.451ZM137.7 143.451C132.112 164.307 127.113 194.326 128.489 224.436C130.952 223.367 133.554 222.371 136.444 221.551L138.457 221.101C136.003 188.939 141.308 156.165 147.284 133.866C148.799 128.225 150.318 122.978 151.832 118.085C149.393 119.637 146.767 121.228 143.776 122.867C141.759 129.093 139.722 135.898 137.7 143.451Z" fill="#C04B41"/></g><text x="1062" y="820.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Playwright</text><text x="1062" y="832.9" text-anchor="start" font-size="8.7" fill="var(--muted)">打鍵・E2E の操作と録画</text>
  <rect x="1322" y="798" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(1329,813) scale(0.833333,0.833333) translate(-0,-0)" fill="#e95420"><path d="M17.61.455a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zM12.92.8C8.923.777 5.137 2.941 3.148 6.451a4.5 4.5 0 0 1 .26-.007 4.92 4.92 0 0 1 2.585.737A8.316 8.316 0 0 1 12.688 3.6 4.944 4.944 0 0 1 13.723.834 11.008 11.008 0 0 0 12.92.8zm9.226 4.994a4.915 4.915 0 0 1-1.918 2.246 8.36 8.36 0 0 1-.273 8.303 4.89 4.89 0 0 1 1.632 2.54 11.156 11.156 0 0 0 .559-13.089zM3.41 7.932A3.41 3.41 0 0 0 0 11.342a3.41 3.41 0 0 0 3.41 3.409 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zm2.027 7.866a4.908 4.908 0 0 1-2.915.358 11.1 11.1 0 0 0 7.991 6.698 11.234 11.234 0 0 0 2.422.249 4.879 4.879 0 0 1-.999-2.85 8.484 8.484 0 0 1-.836-.136 8.304 8.304 0 0 1-5.663-4.32zm11.405.928a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41z" fill="#e95420"/></g><text x="1356" y="820.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">ランナー: Ubuntu</text><text x="1356" y="832.9" text-anchor="start" font-size="8.7" fill="var(--muted)">使い捨て（実行ごとに消える）</text>
  <rect x="1620" y="798" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(1627,813) scale(0.833333,0.833333) translate(-0,-0)" fill="#6172ff"><path d="M20.5 5A2.5 2.5 0 0 0 18 7.5 2.5 2.5 0 0 0 15.5 5H12v2a3 3 0 0 0 3 3h1.5v1.5H15A4.5 4.5 0 0 1 10.5 7V5H4a4 4 0 0 0-4 4v6a4 4 0 0 0 4 4h11a4 4 0 0 0 4-4v-5h2a3 3 0 0 0 3-3V5Z" fill="#6172ff"/></g><text x="1654" y="820.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Docker</text><text x="1654" y="832.9" text-anchor="start" font-size="8.7" fill="var(--muted)">手元と CI で同じ土台</text>
  <text x="20" y="888.6" text-anchor="start" font-size="10" fill="var(--muted)">紫 = AI（ループ・知識・改善案）　緑 = 入口と AI の承認　橙 = 人の仕事（整理・確認・例外の判断）　青 = 実行の土台・運用　｜　AWS のアイコンは AWS Architecture Icons、Playwright のロゴは playwright.dev。工程・ループ・例外の考え方は AI 駆動開発の将来像 §9 の出典による</text>
  <rect x="52" y="500" width="336" height="36" rx="3.6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3"/><text x="220" y="521.1" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--text)">環境の知識 K11（案） — IaC・環境の状態・運用の記録</text>
  <rect x="428" y="798" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(435,813) scale(0.833333,0.833333) translate(-0,-0)" fill="#e95420"><path d="M17.61.455a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zM12.92.8C8.923.777 5.137 2.941 3.148 6.451a4.5 4.5 0 0 1 .26-.007 4.92 4.92 0 0 1 2.585.737A8.316 8.316 0 0 1 12.688 3.6 4.944 4.944 0 0 1 13.723.834 11.008 11.008 0 0 0 12.92.8zm9.226 4.994a4.915 4.915 0 0 1-1.918 2.246 8.36 8.36 0 0 1-.273 8.303 4.89 4.89 0 0 1 1.632 2.54 11.156 11.156 0 0 0 .559-13.089zM3.41 7.932A3.41 3.41 0 0 0 0 11.342a3.41 3.41 0 0 0 3.41 3.409 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zm2.027 7.866a4.908 4.908 0 0 1-2.915.358 11.1 11.1 0 0 0 7.991 6.698 11.234 11.234 0 0 0 2.422.249 4.879 4.879 0 0 1-.999-2.85 8.484 8.484 0 0 1-.836-.136 8.304 8.304 0 0 1-5.663-4.32zm11.405.928a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41z" fill="#e95420"/></g><text x="462" y="820.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">AWS Ops Agent</text><text x="462" y="832.9" text-anchor="start" font-size="8.7" fill="var(--muted)">障害の調査・リスク判定</text>
  <rect x="726" y="798" width="288" height="50" rx="5" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA24)"/><g transform="translate(733,813) scale(0.833333,0.833333) translate(-0,-0)" fill="#e95420"><path d="M17.61.455a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zM12.92.8C8.923.777 5.137 2.941 3.148 6.451a4.5 4.5 0 0 1 .26-.007 4.92 4.92 0 0 1 2.585.737A8.316 8.316 0 0 1 12.688 3.6 4.944 4.944 0 0 1 13.723.834 11.008 11.008 0 0 0 12.92.8zm9.226 4.994a4.915 4.915 0 0 1-1.918 2.246 8.36 8.36 0 0 1-.273 8.303 4.89 4.89 0 0 1 1.632 2.54 11.156 11.156 0 0 0 .559-13.089zM3.41 7.932A3.41 3.41 0 0 0 0 11.342a3.41 3.41 0 0 0 3.41 3.409 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zm2.027 7.866a4.908 4.908 0 0 1-2.915.358 11.1 11.1 0 0 0 7.991 6.698 11.234 11.234 0 0 0 2.422.249 4.879 4.879 0 0 1-.999-2.85 8.484 8.484 0 0 1-.836-.136 8.304 8.304 0 0 1-5.663-4.32zm11.405.928a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41z" fill="#e95420"/></g><text x="760" y="820.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">IaC</text><text x="760" y="832.9" text-anchor="start" font-size="8.7" fill="var(--muted)">環境の定義（書き方は N41）</text>
  <path d="M508.7,386 L514.4,400.9 L521.7,415 L530.4,428 L540.6,439.6 L551.9,449.8 L564.2,458.3 L577.4,465.1 L591.2,470 L605.5,473 L620,474" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M788,474 L839.2,474" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M939.2,474 L990.4,474" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M1158.4,474 L1209.6,474" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M1309.6,474 L1360.8,474" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M1528.8,474 L1580,474" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M1680,474 L1680,474 L1696.7,473 L1713.1,470 L1729.1,465.1 L1744.3,458.3 L1758.5,449.8 L1771.6,439.6 L1783.2,428 L1793.3,415 L1801.7,400.9 L1808.2,386" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M1808.2,298 L1801.7,283.1 L1793.3,269 L1783.2,256 L1771.6,244.4 L1758.5,234.2 L1744.3,225.7 L1729.1,218.9 L1713.1,214 L1696.7,211 L1680,210" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M1570,210 L1470,210" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M1250,210 L840,210" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M620,210 L605.5,211 L591.2,214 L577.4,218.9 L564.2,225.7 L551.9,234.2 L540.6,244.4 L530.4,256 L521.7,269 L514.4,283.1 L508.7,298" fill="none" stroke="var(--accent2)" stroke-width="3.4" marker-end="url(#arA240)"/>
  <path d="M746,310 L771,310" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA240)"/>
  <path d="M881,310 L906,310" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA240)"/>
  <path d="M826,332 L826,346 L691,346 L691,332" fill="none" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA240)"/>
  <path d="M889.2,439 L889.2,418" fill="none" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA241)"/>
  <path d="M1259.6,439 L1259.6,418" fill="none" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA241)"/>
  <path d="M1630,439 L1630,418" fill="none" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA241)"/>
  <path d="M1625,245 L1625,374" fill="none" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#arA241)"/>
  <path d="M470,128 L470,298" fill="none" stroke="var(--warn)" stroke-width="2.2" marker-end="url(#arA241)"/>
  <path d="M1045,374 L1045,128" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arA241)"/>
  <path d="M1360,166 L1360,128" fill="none" stroke="var(--warn)" stroke-width="2.2" marker-end="url(#arA241)" marker-start="url(#arA241s)"/>
  <path d="M704,518 L704,558" fill="none" stroke="var(--accent2)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arA240)"/>
  <path d="M1074.4,518 L1074.4,558" fill="none" stroke="var(--accent2)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arA240)"/>
  <path d="M1444.8,518 L1444.8,558" fill="none" stroke="var(--accent2)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arA240)"/>
  <path d="M1867.2,386 L1867.2,558" fill="none" stroke="var(--accent2)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arA240)"/>
  <path d="M1678,600 L1678,630" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arA240)"/>
  <path d="M1448,658 L1398,658" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arA240)"/>
  <path d="M938,658 L888,658" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arA240)"/>
  <path d="M428,658 L388,658" fill="none" stroke="var(--accent2)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arA240)"/>
  <path d="M220,128 L220,154" fill="none" stroke="var(--warn)" stroke-width="2.2" marker-end="url(#arA241)"/>
  <path d="M388,312 L440,312" fill="none" stroke="var(--accent2)" stroke-width="2.4" marker-end="url(#arA240)"/>
</svg>

<!-- /diagram:a-24 -->

上段が人の仕事、中段が AI の自動ループ、左が知識ベース（AWS）、下段がラインを直すループと土台だ。読み方は §2.5、背景は §9。原本は [a-24-software-factory.drawio](drawio/a-24-software-factory.drawio) だ。

### 2.3 直近と近い将来の違い

| | 直近（図 A-10・G1〜G2） | 近い将来（図 A-24・G3 以降） |
|---|---|---|
| 人の主な仕事 | 依頼を書く・案を読む・承認する（毎回） | 知識ベースの整理（過去案件・AI の改善案のチェック）、次のアプリの仕様と事業、打鍵の結果の確認、例外の判断 |
| AI がやる範囲 | データモデルと構成の**案**まで（プログラムを作る流れは素案だけ。インプリメント設計「BDD のループ」） | 設計 → 開発 → テスト → リリース → 打鍵 → 運用（各工程の中もループ） |
| 動き出すきっかけ | 人が Issue を書く | 仕様のチケットに加えて、定期・監視・顧客の依頼・前の工程の合格（トリガー） |
| 人が見るところ | すべての PR（CODEOWNERS の承認） | ループが止めて呼んだ例外（§2.5）、打鍵の結果（後から）、仕様（人が書く）、ラインを直す改善案の PR、移行の突き合わせの結果 |
| 確かめ方 | 検査 V1〜V8 + L2 + 人の承認 | 工程の間で AI がレビューし、差し戻すか承認する（設計の検査・CI・受け入れ・段階反映）。打鍵も AI（Playwright） |
| 知識の置き場所 | GitHub の `knowledge/`（G3 から Glue Data Catalog へ同期） | **AWS の知識ベース**（S3・Glue Data Catalog・Aurora）。版と承認は GitHub。正本をどちらに置くかは未決（定義の原本を GitHub に置くか（N7）の範囲を広げるかも未決） |
| 環境（インフラ） | system-architect が構成と一緒に IaC を書き、人が承認して Actions が反映する（§9.10） | 設計の工程で IaC も作り、リリースの工程でアプリと一緒に反映する。本番環境に触れる変更は例外として人へ（案。N42） |
| 運用保守 | AWS Ops Agent・Claude Code が読み取りで調べ、Issue と改善の PR を出す。人が原因を判断し、環境の操作を 1 件ずつ承認する（§9.11） | 運用・監視の工程で AWS Ops Agent が調べ、結果を次のチケットとして投入口へ入れる。本番環境の操作は人の承認のまま（案。N42） |
| ラインを直すのは | 人（Skill・検査を手で直す） | AI が PR・Issue・Actions の結果を定期に集計して改善案を出し、**人がチェックして取り込む** |
| 前提・未決 | N7（定義の原本）・N10（知識の形式）・N11（知識のリポジトリ）・N13（再現テストの合格基準）・N14（データスチュワード）・N41（IaC の書き方）・N42（運用で AI に任せる範囲） | 左に加えて N31（過去案件）・N32（ラインの置き場所）・N33（人へ回す範囲）・N34（知識と記録の共有） |

**近い将来へは一度に移らない。** 信頼が先、並列は後だ（§9.6）。G3 の入り口では近い将来のラインでも全部の変更を人が見るところから始め、自動の検査で足りると分かった種類から人の確認を外していく。

### 2.4 直近（A-10）の読み方

**縦が観点（人・AI・ソリューション）、横がブループリントの段階（①〜⑦）だ。** 1 つの段階で、誰が何をし、どのソリューションの上で起きるかを同じ列に並べた。

| 段階 | 人（決める・承認する） | AI＝Claude Code（読む・作る・確かめる） | ソリューション（置く・つなぐ・守る） |
|---|---|---|---|
| ① 依頼する | PM が案件・要求を Issue に書く | Skill `model-gen` が Issue を読み、`gh` でブランチを切る | **GitHub Issues・Projects**（Issue テンプレート・案件ボード） |
| ② 知識を読む | 業務の担当が用語・業務フローを PR で直す（ふだんの保守） | Skill が読む範囲を決め、**読んだファイルの一覧を記録する**。CLAUDE.md とルールも読む | **リポジトリの `knowledge/`**（main が正本、タグで版）。G3 で **AWS Glue Data Catalog** の検索 API |
| ③ 作る | — | Subagent `data-architect` が台帳差分・ER・DDL を作り、PR を出す。データモデルの承認後に `system-architect` が構成・ADR と **IaC**（環境の定義。§9.10）を別の PR で作る（§7.2） | **ブランチと Pull Request**（`proposals/{案件}/`、本文に前提・未検証事項） |
| ④ 確かめる | 差分・検査結果・未検証事項を読む | Hooks で検査を手元で走らせる（V1〜V3 は G1、V4〜V8 は G2 以降）。`claude-code-action` で L2 レビュー | **GitHub Actions**（`validate` = V1〜V8、`review` = L2、IaC の差分） |
| ⑤ 決める | 承認（データはスチュワード、構成はアーキ担当）か差し戻し | 差し戻しを直して同じ PR に push（自動の直しは 1 回まで） | **ルールセット・CODEOWNERS**（承認と検査合格が無いと main に入らない） |
| ⑥ 反映・還流 | 次の案件は還流した知識から始める | task-log・Memory に、読んだ知識の版と未検証事項を残す | **main・GitHub Pages**（知識の更新・台帳と ER の公開）。**AWS の環境**は IaC を Actions が反映する（最初は検証環境から）。G3 で **Amazon Aurora**（DDL 適用）と **Glue Data Catalog**（同期） |
| ⑦ 運用する | 障害の原因を判断し、顧客へ連絡する。環境の操作を 1 件ずつ承認する | **AWS Ops Agent** と Claude Code（AWS の MCP サーバー）が読み取りで環境のデータを読み、障害の原因・対処・予防策を出す。結果を Issue に、直しを IaC・コードの PR にする（次の ①） | **CloudWatch・CloudTrail・AWS Ops Agent**（AWS）、**Issues**（GitHub） |

**図の最下段「もの」は、各段階で読み書きするオブジェクトだ。** アイコンで種類を分けた（知識・定義の YAML、DDL などの DB の定義、プログラム・検査、図・公開物、文書・設定、記録・結果、Issue）。

| 段階 | 扱うもの |
|---|---|
| ① 依頼する | Issue（ラベル `ai:model-gen`）、Issue テンプレート `case-intake` |
| ② 知識を読む | `knowledge/` の `business/*.yaml`（K1）・`model/entities/*.yaml`（K3）・`rules/` `arch/` `decisions/`（K4〜K6）、`CLAUDE.md`・`.claude/`。読んだファイルの一覧を PR 本文に載せる |
| ③ 作る | `proposals/{案件}/` の `entities-diff.yaml`（台帳の差分と判定の根拠）・ER 図・**DDL 案**（表・列・制約・RLS。[インプリメント設計「エージェントチームとハーネス」](../implementation/08-agent-teams.md) §5.6 の案を採る場合は、台帳の YAML から生成器が作る）、`arch.md`・`adr.md`（別の PR）、**IaC のコード**（インフラのリポジトリ。書き方は N41） |
| ④ 確かめる | 検査のプログラム `tools/validate/`（V1〜V8）、`schemas/`（JSON Schema）、チェック結果、L2 の講評、IaC の差分（反映の前に何が変わるか） |
| ⑤ 決める | `CODEOWNERS`、PR のレビュー（承認の記録） |
| ⑥ 反映・還流 | `knowledge/` とタグ、**`db/migrations/`**（版番号つきの SQL）・`db/reference/`（リファレンス値。どちらも [インフラ構成](03-infrastructure.md) §8）、台帳と ER の HTML、task-log・Memory、環境（IaC で反映した状態） |
| ⑦ 運用する | 環境のデータ（状態・ログ・CloudTrail・費用）、調査の記録（原因・対処・予防策）、Issue（障害・改善） |

**製品のプログラム（API・画面・テスト）は点線だ。** 本書の流れ（§4）が作るのはデータモデルと構成の案までで、プログラムを生成する流れは本書では設計していない（素案は [インプリメント設計「BDD のループ」](../implementation/09-bdd-loop.md)）。③ の DDL 案を ⑥ の `db/migrations/` へ移す手順も未定だ（確認事項一覧の AR-06-17）。

**表と図は、すべての部品が揃ったとき（G2 以降）の姿だ。** いまはどれも作っていない（確認事項一覧の AR-06-1）。それぞれの設定は、AI 側が [インプリメント設計「AI 駆動開発の環境」](../implementation/01-claude-code.md)・[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md)、GitHub が [インプリメント設計「GitHub」](../implementation/03-github.md)、AWS が [インプリメント設計「クラウド」](../implementation/04-cloud.md) だ。

図の原本は [a-10-blueprint.drawio](drawio/a-10-blueprint.drawio) だ（`tools/visual/gen-erp-diagrams.py` で SVG にして差し込む）。

**ソリューションの下段（点線）の AWS は G3 だ**（§6。データ管理の段階 2〜3 に当たる）。**環境（⑥）と運用（⑦）の AWS は、AWS の検証環境（まだ無い。D-12）ができたときから IaC で作り、AI と運用する案だ。**最初の環境から IaC にしておけば、後から手で作った環境をコードに起こし直す手間が出ない。Claude Code から Glue を引くのは、Skill から検索 API を呼ぶ形を想定している（[データの置き場所と管理](05-data-future.md) §0 の 7）。MCP でつなぐ AWS Context は東京に提供されていない。Glue Data Catalog の業務文脈の機能が東京で使えるかは未確認で、Aurora のテーブルの中身の取り込みはプレビューだ（データの置き場所と管理 §9.1）。

### 2.5 近い将来（A-24）の読み方

**AI の自動ループ（中段）**: 投入口から設計 → 開発 → テスト → リリース → 打鍵 → 運用・監視と回り、運用・監視で見つかった異常と改善の候補が次のチケットとして投入口へ戻る。工程の間の関門は 4 つで、**レビュー・差し戻し・承認も基本は AI が行う**（ループの中の「作る → レビュー → 承認／差し戻し」）。作るのは Claude Code、レビューするのは作り手と別の AI（観点表で講評する。Anthropic の記事の「作る役と評価する役を分ける」）、基準を満たせば AI が承認して次へ流す。直らないときと、例外に当たるときだけループを止めて人を呼ぶ。

| 工程 | AI がやること | 次へ流す条件（AI のレビューと承認） | 人に回るとき |
|---|---|---|---|
| 投入口 | 仕様のチケット（Issue）を受け、足りない点を問い返す | — | 仕様が曖昧で決められない |
| 設計 | データモデル（台帳の差分）・構成・ADR・画面の仕様と IaC を作る（§4 の `model-gen`・`arch-gen`、§9.10） | 設計の検査（V1〜V8・別の AI の講評） | 区分（ゴールデン／個別）の確定、会計・権限に関わる設計 |
| 開発 | API・画面・移行を作り、テストも書く | CI（型・lint・単体テスト）と、コードの AI レビュー | AI の差し戻しで直らない |
| テスト | 結合・E2E を動かし、受け入れの条件で判定する | 受け入れ（証拠で判定。ログ・画面） | 受け入れの条件そのものが合わない |
| リリース | Actions が IaC とアプリを本番 AWS（ECS・Aurora）へ反映する。PoC は Vercel（D-12） | 段階反映（少しずつ出し、AI が判定し、悪ければ戻す） | 戻しても直らない。本番環境に触れる IaC の変更（範囲は N42。確認事項一覧の AR-06-46） |
| 打鍵 | **Playwright で画面を操作し、録画・画面・ログを残す**。段階反映で一部に出したあと、全体に広げる前に行う案（本番か検証環境かは未決。確認事項一覧の AR-06-37） | — | **人が後から結果を確認する**。人の確認は全体への反映を止めない案（おかしければ人が差し戻して反映を戻す。確認事項一覧の AR-06-39） |
| 運用・監視 | CloudWatch で見張り、AWS Ops Agent が障害を調べて原因・予防策を出し、異常・改善の候補をチケットにする（§9.11） | — | 障害の原因の判断、本番環境の操作の承認（案。N42） |

**開発（実装）を回す流れは、[インプリメント設計「BDD のループ」](../implementation/09-bdd-loop.md) に素案を置いた**（Gherkin の仕様書を読み、テストを先に書き、E2E まで通してから人がエビデンスで受け入れる）。この人の受入はマージの前に置く直近（G1〜G2）の形で、上の表の打鍵（反映のあと・止めない）とは別の関門だ。近い将来に受入を AI の承認へ移すかは未決（台帳の候補 N33 例外として人へ回す範囲、確認事項一覧の AR-06-39）。チームの構成は [インプリメント設計「エージェントチームとハーネス」](../implementation/08-agent-teams.md)。工程の切り方と検査の置き方は案だ。

**人の仕事（上段）**: 担うのは PM・開発担当者・業務の担当だ（誰が何を受け持つかは決めていない）。

| 人の仕事 | 中身 | 図の線 |
|---|---|---|
| 知識ベースを整理する | 過去の受託・SES・自社の案件を、顧客を特定しない形で知識にする（K9。N31）。AI が出した改善案をチェックして取り込む | 知識ベースへ |
| 次のアプリの仕様と事業を考える | 何を作るか・順番・価格。意図と受け入れの条件を書く（AI が問い返す。グリル） | 投入口へ |
| ループ中の例外を確認・判断する | ラインが止めて呼んだときだけ見る。決めたことは知識に戻す | 例外の呼び出しから |
| 打鍵の結果を確認する | AI が残した録画・画面・ログを見る。おかしければ差し戻す | 打鍵の工程と行き来 |

**例外（ラインを止めて人を呼ぶ）**: 判定基準を満たせない・AI の差し戻しで直らない、区分の確定・会計・税・電子帳簿保存法・権限・テナント・公開 API の契約に触れる、検査を弱める、本番環境を操作する（N42）、予算を超える、のどれか（案。範囲は N33。§9.5）。

**知識ベース（左）**: AWS に置く案だ（オーナー方針）。ループの各工程は、ハーネス（Skill・ルール）を通して要るものだけを読む（図の知識ベースから投入口への線は、ループが知識を読むことを表す）。

| AWS のサービス | 置くもの（案） | 根拠・未確認 |
|---|---|---|
| Amazon S3 | 過去案件の資料・知識のファイル（YAML・文書） | 置き方は設計していない |
| AWS Glue | Data Catalog にメタデータ（用語・台帳・業務文脈） | データ管理の段階 2〜3。業務文脈の機能が東京で使えるかは未確認（[データの置き場所と管理](05-data-future.md) §9.1） |
| Amazon Aurora | 実物のスキーマ・リファレンス値 | [インフラ構成](03-infrastructure.md) §8 |

版と承認は GitHub で持ち、Actions で AWS へ同期する形はデータの置き場所と管理と同じだ。**知識の正本を AWS 側に移すかは決めていない**（定義の原本を GitHub に置くか（N7）の範囲を知識ベース全体に広げるかも未決。確認事項一覧の AR-06-36）。

**ラインを直すループ（下段）**: ループの全工程の結果は、実行の記録として GitHub に残る（PR・Issue・Actions の結果。AI のレビュー・承認・差し戻し、やり直しの回数、止まった工程、費用、人の介入）。一定の期間ごと（週次・PR n 件ごとなどの案）に **GitHub Actions が起動し、Claude Code が記録を集計**して、Skill・検査・ルール・知識を直す改善案を PR で出す。**取り込むかを決めるのは人（PM・開発担当者）**で、検査や権限を緩める変更は人だけができる（§9.3）。

**土台**: ハーネス（ルール・Skill・検査・権限）、GitHub、GitHub Actions、Claude Code、モデル（Claude。製品の中の AI エージェントを Claude Code に寄せる決定（D-11）を開発側にも当てはめる案で、経路は未決）、Playwright、使い捨ての Ubuntu のランナー、Docker（§9.7）、AWS Ops Agent（§9.11）、IaC（書き方は N41。§9.10）。知識ベースには環境の知識（K11）も置く案だ。

AWS のアイコンは AWS Architecture Icons（npm の `aws-icons` 3.3.0、MIT に収録の SVG）を使っている。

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

**K1〜K6 は、いまは Markdown の文章だ。** Claude Code は文章も読めるが、検査（V1〜V8）が読めるのは項目に分かれた形だけだ。そのため K3・K4 から YAML にする（G1）。

### 3.2 知識のつながり（メタモデル）

<!-- diagram:a-11 -->

<svg viewBox="0 0 1110 560" role="img" aria-label="Claude Code に渡す知識のメタモデルを ER 風に描いた図。業務の知識（案件、要求、業務プロセス、業務用語）、データの知識（分類、利用、エンティティ、属性、ビジネスルール、関連）、アーキの知識（アプリ）、判断の知識（決定・未決、ADR）の 13 個。要求は案件を指し、要求と業務プロセス、業務用語と業務プロセスは多対多。案件とアプリは多対多（導入する）。エンティティは分類を指し、属性はエンティティと業務用語を指す。利用はアプリとエンティティを結び、ゴールデンマスタかどうかの判定に使う。関連はエンティティどうしを結び、ビジネスルールはエンティティを制約する。決定・未決はアプリとルールを決め、エンティティは未決に依存することがある。ADR は決定を記録する。" style="width:100%;height:auto;min-width:min(100%,910px);max-width:1110px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA11" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA11" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--accent2)">Claude Code に渡す知識のつながり。「利用」がゴールデンマスタの判定を、「関連」と「ルール」がデータモデルの骨格を決める</text>
  <path d="M250,98 L202,98" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="241.0" y1="98.0" x2="250.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="98.0" x2="250.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="98.0" x2="250.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M420,98 L470,98" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="429.0" y1="98.0" x2="420.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="429.0" y1="98.0" x2="420.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="429.0" y1="98.0" x2="420.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="461.0" y1="98.0" x2="470.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="461.0" y1="98.0" x2="470.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="461.0" y1="98.0" x2="470.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/><text x="445" y="90" text-anchor="middle" font-size="9.5" fill="var(--muted)">対象</text>
  <path d="M690,98 L640,98" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="681.0" y1="98.0" x2="690.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="681.0" y1="98.0" x2="690.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="681.0" y1="98.0" x2="690.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="649.0" y1="98.0" x2="640.0" y2="103.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="649.0" y1="98.0" x2="640.0" y2="98.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="649.0" y1="98.0" x2="640.0" y2="93.0" stroke="var(--muted)" stroke-width="1.3"/><text x="665" y="90" text-anchor="middle" font-size="9.5" fill="var(--muted)">使う</text>
  <path d="M600,216 L600,186 L995,186 L995,148" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="600.0" y1="207.0" x2="605.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="600.0" y1="207.0" x2="600.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="600.0" y1="207.0" x2="595.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="880" y="180" text-anchor="middle" font-size="9.5" fill="var(--muted)">分類される</text>
  <path d="M775,216 L775,148" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="775.0" y1="207.0" x2="780.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="775.0" y1="207.0" x2="775.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="775.0" y1="207.0" x2="770.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="800" y="208" text-anchor="middle" font-size="9.5" fill="var(--muted)">表す</text>
  <path d="M690,264 L642,264" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="681.0" y1="264.0" x2="690.0" y2="259.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="681.0" y1="264.0" x2="690.0" y2="264.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="681.0" y1="264.0" x2="690.0" y2="269.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M420,264 L468,264" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="429.0" y1="264.0" x2="420.0" y2="269.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="429.0" y1="264.0" x2="420.0" y2="264.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="429.0" y1="264.0" x2="420.0" y2="259.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M250,264 L202,264" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="241.0" y1="264.0" x2="250.0" y2="259.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="264.0" x2="250.0" y2="264.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="264.0" x2="250.0" y2="269.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M706,382 L706,346 L612,346 L612,314" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="706.0" y1="373.0" x2="711.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="706.0" y1="373.0" x2="706.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="706.0" y1="373.0" x2="701.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M726,382 L726,356 L628,356 L628,314" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="726.0" y1="373.0" x2="731.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="726.0" y1="373.0" x2="726.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="726.0" y1="373.0" x2="721.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="668" y="340" text-anchor="middle" font-size="9.5" fill="var(--muted)">元・先</text>
  <path d="M540,382 L540,312" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="540.0" y1="373.0" x2="545.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="373.0" x2="540.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="373.0" x2="535.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="321.0" x2="535.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="321.0" x2="540.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="540.0" y1="321.0" x2="545.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><text x="576" y="350" text-anchor="middle" font-size="9.5" fill="var(--muted)">制約する</text>
  <path d="M115,146 L115,216" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="115.0" y1="155.0" x2="110.0" y2="146.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="155.0" x2="115.0" y2="146.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="155.0" x2="120.0" y2="146.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="207.0" x2="120.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="207.0" x2="115.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="207.0" x2="110.0" y2="216.0" stroke="var(--muted)" stroke-width="1.3"/><text x="150" y="186" text-anchor="middle" font-size="9.5" fill="var(--muted)">導入する</text>
  <path d="M115,382 L115,312" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="115.0" y1="373.0" x2="120.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="373.0" x2="115.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="373.0" x2="110.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="321.0" x2="110.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="321.0" x2="115.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="321.0" x2="120.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><text x="146" y="350" text-anchor="middle" font-size="9.5" fill="var(--muted)">決める</text>
  <path d="M115,478 L115,500 L555,500 L555,478" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="115.0" y1="487.0" x2="110.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="487.0" x2="115.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="115.0" y1="487.0" x2="120.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="555.0" y1="487.0" x2="550.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="555.0" y1="487.0" x2="555.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="555.0" y1="487.0" x2="560.0" y2="478.0" stroke="var(--muted)" stroke-width="1.3"/><text x="335" y="516" text-anchor="middle" font-size="9.5" fill="var(--muted)">決める</text>
  <path d="M250,430 L202,430" fill="none" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="241.0" y1="430.0" x2="250.0" y2="425.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="430.0" x2="250.0" y2="430.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="241.0" y1="430.0" x2="250.0" y2="435.0" stroke="var(--muted)" stroke-width="1.3"/>
  <path d="M185,382 L185,358 L490,358 L490,312" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="185.0" y1="373.0" x2="190.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="185.0" y1="373.0" x2="185.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="185.0" y1="373.0" x2="180.0" y2="382.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="490.0" y1="321.0" x2="485.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="490.0" y1="321.0" x2="490.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="490.0" y1="321.0" x2="495.0" y2="312.0" stroke="var(--muted)" stroke-width="1.3"/><text x="330" y="352" text-anchor="middle" font-size="9.5" fill="var(--muted)">依存する</text>
  <rect x="30" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/><path d="M30,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="var(--bg3)"/><line x1="30" y1="76" x2="200" y2="76" stroke="var(--border2)"/><text x="40" y="68" font-size="11.5" font-weight="700" fill="var(--text)">案件</text><text x="192" y="68" text-anchor="end" font-size="9" fill="var(--muted)">業務</text><text x="40" y="94" font-size="9.8" fill="var(--text)">案件 ID・顧客（テナント）</text><text x="40" y="111" font-size="9.8" fill="var(--text)">規模・既存システム</text><text x="40" y="128" font-size="9.8" fill="var(--text)">対象の業務</text>
  <rect x="250" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/><path d="M250,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="var(--bg3)"/><line x1="250" y1="76" x2="420" y2="76" stroke="var(--border2)"/><text x="260" y="68" font-size="11.5" font-weight="700" fill="var(--text)">要求</text><text x="412" y="68" text-anchor="end" font-size="9" fill="var(--muted)">業務</text><text x="260" y="94" font-size="9.8" fill="var(--text)">要求 ID・内容</text><text x="260" y="111" font-size="9.8" fill="var(--text)">優先度</text><text x="260" y="128" font-size="9.8" fill="var(--text)">案件 ID</text>
  <rect x="470" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/><path d="M470,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="var(--bg3)"/><line x1="470" y1="76" x2="640" y2="76" stroke="var(--border2)"/><text x="480" y="68" font-size="11.5" font-weight="700" fill="var(--text)">業務プロセス</text><text x="632" y="68" text-anchor="end" font-size="9" fill="var(--muted)">業務</text><text x="480" y="94" font-size="9.8" fill="var(--text)">プロセス ID・名前</text><text x="480" y="111" font-size="9.8" fill="var(--text)">部門・頻度</text><text x="480" y="128" font-size="9.8" fill="var(--text)">入力と出力</text>
  <rect x="690" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/><path d="M690,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="var(--bg3)"/><line x1="690" y1="76" x2="860" y2="76" stroke="var(--border2)"/><text x="700" y="68" font-size="11.5" font-weight="700" fill="var(--text)">業務用語</text><text x="852" y="68" text-anchor="end" font-size="9" fill="var(--muted)">業務</text><text x="700" y="94" font-size="9.8" fill="var(--text)">用語・定義</text><text x="700" y="111" font-size="9.8" fill="var(--text)">同義語・使う部門</text><text x="700" y="128" font-size="9.8" fill="var(--text)">出典</text>
  <rect x="910" y="50" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M910,58 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="910" y1="76" x2="1080" y2="76" stroke="var(--accent)"/><text x="920" y="68" font-size="11.5" font-weight="700" fill="var(--text)">分類</text><text x="1072" y="68" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="920" y="94" font-size="9.8" fill="var(--text)">層（5）・主題（4）</text><text x="920" y="111" font-size="9.8" fill="var(--text)">区分（ゴールデン等）</text><text x="920" y="128" font-size="9.8" fill="var(--text)">データモデル §1・§3.1</text>
  <rect x="30" y="216" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/><path d="M30,224 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/><line x1="30" y1="242" x2="200" y2="242" stroke="var(--accent2)"/><text x="40" y="234" font-size="11.5" font-weight="700" fill="var(--text)">アプリ</text><text x="192" y="234" text-anchor="end" font-size="9" fill="var(--muted)">アーキ</text><text x="40" y="260" font-size="9.8" fill="var(--text)">アプリ ID・スキーマ</text><text x="40" y="277" font-size="9.8" fill="var(--text)">持ち主の部門</text><text x="40" y="294" font-size="9.8" fill="var(--text)">販売・生産・HCM…</text>
  <rect x="250" y="216" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M250,224 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="250" y1="242" x2="420" y2="242" stroke="var(--accent)"/><text x="260" y="234" font-size="11.5" font-weight="700" fill="var(--text)">利用</text><text x="412" y="234" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="260" y="260" font-size="9.8" fill="var(--text)">アプリ × エンティティ</text><text x="260" y="277" font-size="9.8" fill="var(--text)">読む・書く・正本</text><text x="260" y="294" font-size="9.8" fill="var(--text)">処理中か・同じ値か</text>
  <rect x="470" y="216" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M470,224 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="470" y1="242" x2="640" y2="242" stroke="var(--accent)"/><text x="480" y="234" font-size="11.5" font-weight="700" fill="var(--text)">エンティティ</text><text x="632" y="234" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="480" y="260" font-size="9.8" fill="var(--text)">エンティティ ID・名前</text><text x="480" y="277" font-size="9.8" fill="var(--text)">分類・決める人</text><text x="480" y="294" font-size="9.8" fill="var(--text)">正本・履歴・範囲</text>
  <rect x="690" y="216" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M690,224 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="690" y1="242" x2="860" y2="242" stroke="var(--accent)"/><text x="700" y="234" font-size="11.5" font-weight="700" fill="var(--text)">属性</text><text x="852" y="234" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="700" y="260" font-size="9.8" fill="var(--text)">属性名・型・必須</text><text x="700" y="277" font-size="9.8" fill="var(--text)">用語</text><text x="700" y="294" font-size="9.8" fill="var(--text)">個人情報か</text>
  <rect x="30" y="382" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6"/><path d="M30,390 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))"/><line x1="30" y1="408" x2="200" y2="408" stroke="var(--warn)"/><text x="40" y="400" font-size="11.5" font-weight="700" fill="var(--text)">決定・未決</text><text x="192" y="400" text-anchor="end" font-size="9" fill="var(--muted)">判断</text><text x="40" y="426" font-size="9.8" fill="var(--text)">D-NN・Q-NN・N-NN</text><text x="40" y="443" font-size="9.8" fill="var(--text)">決める人・期限</text><text x="40" y="460" font-size="9.8" fill="var(--text)">状態</text>
  <rect x="250" y="382" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6"/><path d="M250,390 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))"/><line x1="250" y1="408" x2="420" y2="408" stroke="var(--warn)"/><text x="260" y="400" font-size="11.5" font-weight="700" fill="var(--text)">ADR</text><text x="412" y="400" text-anchor="end" font-size="9" fill="var(--muted)">判断</text><text x="260" y="426" font-size="9.8" fill="var(--text)">採った案</text><text x="260" y="443" font-size="9.8" fill="var(--text)">捨てた案と理由</text><text x="260" y="460" font-size="9.8" fill="var(--text)">決定 ID</text>
  <rect x="470" y="382" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M470,390 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="470" y1="408" x2="640" y2="408" stroke="var(--accent)"/><text x="480" y="400" font-size="11.5" font-weight="700" fill="var(--text)">ビジネスルール</text><text x="632" y="400" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="480" y="426" font-size="9.8" fill="var(--text)">ルール ID・条件・値</text><text x="480" y="443" font-size="9.8" fill="var(--text)">有効期間</text><text x="480" y="460" font-size="9.8" fill="var(--text)">対象のエンティティ</text>
  <rect x="690" y="382" width="170" height="96" rx="8" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.6"/><path d="M690,390 a8,8 0 0 1 8,-8 h154 a8,8 0 0 1 8,8 v18 h-170 z" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))"/><line x1="690" y1="408" x2="860" y2="408" stroke="var(--accent)"/><text x="700" y="400" font-size="11.5" font-weight="700" fill="var(--text)">関連</text><text x="852" y="400" text-anchor="end" font-size="9" fill="var(--muted)">データ</text><text x="700" y="426" font-size="9.8" fill="var(--text)">元・先のエンティティ</text><text x="700" y="443" font-size="9.8" fill="var(--text)">多重度</text><text x="700" y="460" font-size="9.8" fill="var(--text)">有効期間の有無</text>
  <rect x="900" y="216" width="190" height="262" rx="10" fill="none" stroke="var(--border2)" stroke-dasharray="5 4"/>
  <text x="912" y="240" font-size="10.5" font-weight="700" fill="var(--text)">どの知識が何を決めるか</text>
  <text x="912" y="258" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="276" font-size="9.8" font-weight="400" fill="var(--text)">利用 → ゴールデンか個別か</text>
  <text x="912" y="294" font-size="9.8" font-weight="400" fill="var(--muted)">（処理中に同じ値を使うか）</text>
  <text x="912" y="312" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="330" font-size="9.8" font-weight="400" fill="var(--text)">関連 → 外部キーと多重度</text>
  <text x="912" y="348" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="366" font-size="9.8" font-weight="400" fill="var(--text)">ルール → アプリに残す処理</text>
  <text x="912" y="384" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="402" font-size="9.8" font-weight="400" fill="var(--text)">決定・未決 → 仮置きの印</text>
  <text x="912" y="420" font-size="9.8" font-weight="400" fill="var(--muted)"></text>
  <text x="912" y="438" font-size="9.8" font-weight="400" fill="var(--text)">業務用語 → テーブル・列の名前</text>
  <rect x="20" y="524" width="18" height="13" rx="3" fill="var(--bg3)" stroke="var(--border2)"/><text x="44" y="534" font-size="10.5" fill="var(--text)">業務</text>
  <rect x="110" y="524" width="18" height="13" rx="3" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)"/><text x="134" y="534" font-size="10.5" fill="var(--text)">データ</text>
  <rect x="200" y="524" width="18" height="13" rx="3" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))" stroke="var(--accent2)"/><text x="224" y="534" font-size="10.5" fill="var(--text)">アーキ</text>
  <rect x="290" y="524" width="18" height="13" rx="3" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))" stroke="var(--warn)"/><text x="314" y="534" font-size="10.5" fill="var(--text)">判断</text>
  <line x1="380" y1="530" x2="420" y2="530" stroke="var(--muted)" stroke-width="1.4" marker-end="url(#arA11)"/><line x1="389.0" y1="530.0" x2="380.0" y2="535.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="389.0" y1="530.0" x2="380.0" y2="530.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="389.0" y1="530.0" x2="380.0" y2="525.0" stroke="var(--muted)" stroke-width="1.3"/><text x="428" y="534" font-size="10.5" fill="var(--text)">多対 1（矢印の先が 1）</text>
  <path d="M580,530 L620,530" fill="none" stroke="var(--muted)" stroke-width="1.4"/><line x1="589.0" y1="530.0" x2="580.0" y2="535.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="589.0" y1="530.0" x2="580.0" y2="530.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="589.0" y1="530.0" x2="580.0" y2="525.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="530.0" x2="620.0" y2="525.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="530.0" x2="620.0" y2="530.0" stroke="var(--muted)" stroke-width="1.3"/><line x1="611.0" y1="530.0" x2="620.0" y2="535.0" stroke="var(--muted)" stroke-width="1.3"/><text x="628" y="534" font-size="10.5" fill="var(--text)">多対多</text>
  <text x="690" y="534" font-size="10" fill="var(--muted)">項目は例。形式はインプリメント設計「知識からデータモデル・アプリ構成を作る」§3（N10 で決める）</text>
</svg>

<!-- /diagram:a-11 -->

| 知識 | 中身 | 生成で何を決めるか |
|---|---|---|
| **利用** | アプリ × エンティティ。読む・書く・正本・処理中か・同じ値か | ゴールデンマスタか個別アプリか（[データモデル](04-data.md) §3.2 の判定基準） |
| **関連** | 元・先・多重度・有効期間 | 外部キーと、関係テーブルの形 |
| **ビジネスルール** | — | アプリに残す処理と、表の形（データモデル §6.3 で汎用の表にしないと推奨） |
| **決定・未決** | — | 仮置きにする箇所。未決に依存する列や表に印を付ける |
| **業務用語** | — | テーブル名・列名。用語集に無い名前は使わない（V7） |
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

<!-- diagram:a-12 -->

<svg viewBox="0 0 1190 452" role="img" aria-label="AI でデータモデルとアプリ構成を作る 9 手順を、人・GitHub・Claude Code・Actions の 4 レーンに置いた図。1 人が Issue を起票、2 Claude Code が読む知識を選ぶ、3 データモデル案、4 アプリ構成案、5 PR を作る、6 Actions が検証（L0 と L2）、7 人がレビュー・承認、8 main へマージ、9 Actions が反映（G3）。6 の不合格や 7 の差し戻しは 3 に戻る。8 でマージした知識は次の案件の 2 で読まれる。" style="width:100%;height:auto;min-width:min(100%,975px);max-width:1190px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA12" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA12" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA12" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="12.5" font-weight="700" fill="var(--accent2)">1 件の案件を、Issue から main まで 9 手順で通す。AI が書くのは 2〜5、決めるのは 7 の人</text>
  <rect x="14" y="44" width="1164" height="72" rx="8" fill="var(--bg2)" stroke="var(--border)"/><rect x="14" y="44" width="104" height="72" rx="8" fill="var(--bg3)" stroke="var(--border)"/><text x="66" y="78" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">人</text>
  <text x="66" y="96" text-anchor="middle" font-size="9.2" fill="var(--muted)">PM・スチュワード</text>
  <rect x="14" y="124" width="1164" height="72" rx="8" fill="var(--bg2)" stroke="var(--border)"/><rect x="14" y="124" width="104" height="72" rx="8" fill="var(--bg3)" stroke="var(--border)"/><text x="66" y="164" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">GitHub</text>
  <rect x="14" y="204" width="1164" height="72" rx="8" fill="var(--bg2)" stroke="var(--border)"/><rect x="14" y="204" width="104" height="72" rx="8" fill="var(--bg3)" stroke="var(--border)"/><text x="66" y="244" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent2)">Claude Code</text>
  <rect x="14" y="284" width="1164" height="72" rx="8" fill="var(--bg2)" stroke="var(--border)"/><rect x="14" y="284" width="104" height="72" rx="8" fill="var(--bg3)" stroke="var(--border)"/><text x="66" y="318" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">Actions</text>
  <text x="66" y="336" text-anchor="middle" font-size="9.2" fill="var(--muted)">検証・反映</text>
  <rect x="130" y="52" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.6" filter="url(#shA12)"/><text x="182" y="71" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Issue を起票</text><text x="182" y="86" text-anchor="middle" font-size="8.8" fill="var(--muted)">案件・要求</text><text x="182" y="99" text-anchor="middle" font-size="8.8" fill="var(--muted)"></text>
  <circle cx="134" cy="54" r="9" fill="var(--warn)"/><text x="134" y="57.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">1</text>
  <rect x="246" y="212" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA12)"/><text x="298" y="231" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">知識を選ぶ</text><text x="298" y="246" text-anchor="middle" font-size="8.8" fill="var(--muted)">Skill が読む範囲</text><text x="298" y="259" text-anchor="middle" font-size="8.8" fill="var(--muted)">を決める</text>
  <circle cx="250" cy="214" r="9" fill="var(--accent2)"/><text x="250" y="217.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="362" y="212" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA12)"/><text x="414" y="231" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">データモデル案</text><text x="414" y="246" text-anchor="middle" font-size="8.8" fill="var(--muted)">data-architect</text><text x="414" y="259" text-anchor="middle" font-size="8.8" fill="var(--muted)">台帳差分・ER・DDL</text>
  <circle cx="366" cy="214" r="9" fill="var(--accent2)"/><text x="366" y="217.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">3</text>
  <rect x="478" y="212" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA12)"/><text x="530" y="231" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">アプリ構成案</text><text x="530" y="246" text-anchor="middle" font-size="8.8" fill="var(--muted)">system-architect</text><text x="530" y="259" text-anchor="middle" font-size="8.8" fill="var(--muted)">スキーマ・イベント</text>
  <circle cx="482" cy="214" r="9" fill="var(--accent2)"/><text x="482" y="217.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">4</text>
  <rect x="594" y="132" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--text)" stroke-width="1.6" filter="url(#shA12)"/><text x="646" y="151" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">PR を作る</text><text x="646" y="166" text-anchor="middle" font-size="8.8" fill="var(--muted)">差分・検証結果</text><text x="646" y="179" text-anchor="middle" font-size="8.8" fill="var(--muted)">・理由を添える</text>
  <circle cx="598" cy="134" r="9" fill="var(--text)"/><text x="598" y="137.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">5</text>
  <rect x="710" y="292" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA12)"/><text x="762" y="311" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">検証</text><text x="762" y="326" text-anchor="middle" font-size="8.8" fill="var(--muted)">L0（V1〜V8）</text><text x="762" y="339" text-anchor="middle" font-size="8.8" fill="var(--muted)">L2 独立レビュー</text>
  <circle cx="714" cy="294" r="9" fill="var(--accent)"/><text x="714" y="297.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">6</text>
  <rect x="826" y="52" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.6" filter="url(#shA12)"/><text x="878" y="71" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">レビュー・承認</text><text x="878" y="86" text-anchor="middle" font-size="8.8" fill="var(--muted)">CODEOWNERS</text><text x="878" y="99" text-anchor="middle" font-size="8.8" fill="var(--muted)">の担当が判断</text>
  <circle cx="830" cy="54" r="9" fill="var(--warn)"/><text x="830" y="57.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">7</text>
  <rect x="942" y="132" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--text)" stroke-width="1.6" filter="url(#shA12)"/><text x="994" y="151" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">main へマージ</text><text x="994" y="166" text-anchor="middle" font-size="8.8" fill="var(--muted)">knowledge/ と</text><text x="994" y="179" text-anchor="middle" font-size="8.8" fill="var(--muted)">製品のコード</text>
  <circle cx="946" cy="134" r="9" fill="var(--text)"/><text x="946" y="137.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">8</text>
  <rect x="1058" y="292" width="104" height="56" rx="8" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.6" filter="url(#shA12)"/><text x="1110" y="311" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">反映</text><text x="1110" y="326" text-anchor="middle" font-size="8.8" fill="var(--muted)">DDL・カタログ</text><text x="1110" y="339" text-anchor="middle" font-size="8.8" fill="var(--muted)">（G3）</text>
  <circle cx="1062" cy="294" r="9" fill="var(--accent)"/><text x="1062" y="297.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">9</text>
  <path d="M234,80 L298,80 L298,210" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M350,240 L360,240" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M466,240 L476,240" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M582,240 L646,240 L646,190" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M698,160 L762,160 L762,290" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M814,320 L878,320 L878,110" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M930,80 L994,80 L994,130" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M1046,160 L1110,160 L1110,290" fill="none" stroke="var(--muted)" stroke-width="1.5" marker-end="url(#arA12)"/>
  <path d="M762,348 L762,368 L402,368 L402,270" fill="none" stroke="var(--warn)" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arWA12)"/>
  <text x="576.0" y="384" text-anchor="middle" font-size="9.8" fill="var(--warn)">不合格・差し戻しは 3 に戻る（自動の直しは 1 回まで）</text>
  <path d="M982,188 L982,424 L298,424 L298,270" fill="none" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arAA12)"/>
  <text x="316" y="418" font-size="9.8" fill="var(--accent2)">還流: 次の案件の 2 は、承認済みの知識から読む</text>
</svg>

<!-- /diagram:a-12 -->

| # | 誰が | 何をする | 出るもの |
|---|---|---|---|
| 1 | PM | Issue を起票する（対象業務・規模・既存システム・期限） | Issue（ラベル `ai:model-gen`） |
| 2 | Claude Code（Skill） | 案件の業務から K1 → K3 → K4・K6 を辿り、関係する知識だけ読む | 読んだファイルの一覧 |
| 3 | Claude Code（data-architect） | 台帳の差分（追加・変更・区分の判定と根拠）、ER、DDL 案 | `proposals/{案件}/entities-diff.yaml` ほか |
| 4 | Claude Code（system-architect） | どのアプリ・スキーマに置くか、イベント、API | `arch.md`・`adr.md` |
| 5 | Claude Code | 手元で検査を走らせ、ブランチに置いて PR を出す | PR（読んだ知識・前提・未検証事項つき） |
| 6 | Actions | 検査 V1〜V8 と L2 の独立レビュー | PR のチェック結果とコメント |
| 7 | 人 | レビューして承認、または差し戻す | 承認（CODEOWNERS） |
| 8 | GitHub | main へマージする | knowledge/ の更新 |
| 9 | Actions（G3） | DDL の適用、カタログへの同期 | — |

**3 と 4 を分けて、それぞれ別の PR にする案を推す**（§7.2）。データモデルが決まらないうちにアプリ構成を作ると、差し戻しのたびに両方を作り直すことになるためだ。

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
| AWS を使うところ（G3） | [「クラウド」](../implementation/04-cloud.md) §3 |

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
| **G1** | 事前整理中（〜1 月）。1 月は任意の試行（事前整理の計画 3-3） | データモデルの表を YAML 台帳にする（`knowledge-import`）。V1〜V3 を Actions で動かす。CODEOWNERS とルールセットを仮の承認者で試す（正式な承認者は N14） | **N7**（定義の原本を GitHub に置くか）、N10（知識の形式）、N11（知識のリポジトリ） |
| **G2** | 要件定義の後半〜概要設計 | `model-gen` を作り、再現テスト（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](../implementation/02-knowledge-generation.md) §8）。L2 を Actions で。V4〜V8 | G1、N13（再現テストの合格基準）、N14（データスチュワード） |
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
| C | Glue Data Catalog の業務文脈を検索する | G3。東京で使えるかは未確認（[データの置き場所と管理](05-data-future.md) §9.1） |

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
| 未決を決定として広げる | V8。未決に依存する箇所に印 |
| 知識が古くなる | 知識を変える経路を、マージだけにする（§4 の 8） |
| 顧客間の混入 | 顧客 A の用語や決まりが顧客 B の生成に混ざらないよう、製品の標準と顧客の追加を分けて置く（N12） |
| AI の実行費用 | **試算していない** |

---

## 9. ソフトウェアファクトリーとしての将来像（素案）

近い将来のブループリント（§2.2・GrowthNow のソフトウェアファクトリー（図 A-24））の背景だ。§2〜§8 の「知識からデータモデルとアプリ構成を作る」流れを、**AI のループを並べて回すライン（ソフトウェアファクトリー）**に広げる。過去の案件と開発の仕方をメタデータにして Skill で回す仕組み（§9.3）は、ラインが読む知識と、ラインを直すループの部品になる。

**どれも作っていない。記事の読み取りと、筆者の当てはめだ**（確認事項一覧の AR-06-20〜40）。

### 9.1 ソフトウェアファクトリーとは

出典は次の 14 本だ（2026-12-16 に curl で取得）。ベンダー・論者の 11 本は、調査の Subagent が返した引用つきの要点で読んでいる（確認事項一覧の AR-06-30）。

| 出典 | 記事 | 言っていること（要点） | 本書で使うところ |
|---|---|---|---|
| Matt Pocock | 「[Software factory](https://www.aihero.dev/ai-coding-dictionary/software-factory)」（AI Coding Dictionary） | セッションを始めるのが**人ではなくトリガー**。人を外すのは「始める」ところだけで、他は外さなくてよい。「cron 1 本で 1 種類のセッションを回し、レビューできる PR を 1 本出す」だけでも工場。人をどこに置くかが主な設計の問い | トリガーの考え方。小さく始める。部品の呼び名（タスク・ランナー・チケットトラッカー・Git ホスト・オーケストレーター）は、Qiita・Zenn（qqpann）の記事が紹介する Matt Pocock の用語集（skills）から取った（原典は読んでいない） |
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

**共通して言われていること**（ベンダーの記事を読んだ調査の整理）:

1. 詰まるのは生成ではなく**確かめるところ**（人の注意）だ（OpenAI・Osmani・Cursor・Anthropic）
2. 合否は**機械の検査**で決めさせる。lint・構造テスト・実際に操作する E2E・合格線だ（OpenAI・Anthropic・Osmani）
3. **状態はコンテキストの外**に残す。進捗ファイル・git・追記だけのログだ（Anthropic・Cursor・OpenAI）
4. ハーネスは「モデルにできないこと」の仮説なので、**モデルが進めば剥がす**（Anthropic・Cursor）
5. **小さく短いループから始める**（Pocock・Osmani・Anthropic・Cursor）

**食い違うところ**: OpenAI は人のレビューを必須にせず、エージェント同士でレビューさせている（マージを止める関門は最小）。Osmani は判断の要る所は人が見る側に残すべきとし、GitHub はレビューを利用者の責任と書いている。**GrowthNow は、会計・監査など判断の要る所を人に残す点で Osmani の側に立つ案だ。ただし近い将来は既定を自動で流すため、どの段階でも利用者がレビューするという GitHub の書き方とは異なる**（§9.5。人へ回す範囲は N33 で未決）。

**本書での呼び方**: ソフトウェアファクトリー（工場）＝ **人やトリガーが出したチケットを、ハーネスの中の AI のループが判定基準まで回し、検査とゲートを通った差分だけを取り込む仕組み。工場そのものも、実行の記録から直す。**

### 9.2 GrowthNow のラインの部品

§4 の生成の流れ（`model-gen`・`arch-gen`）は、**ラインの中の工程の 1 つ**になる。ラインはそれを入口・ゲート・外側のループで囲み、タスクの種類を増やす。

| 部品 | 中身 | GrowthNow で使うもの（案） | 段階 |
|---|---|---|---|
| チケットソース（入口） | 仕事が生まれる所 | 顧客の改修依頼（[インプリメント設計「顧客からの改修受付」](../implementation/07-change-intake.md)）、PM の Issue（K7）、人が始める（グリル）、監視のアラート、定期、PR が出たこと | G1〜G3 |
| チケットトラッカー | 仕事の置き場 | GitHub Issues・Projects。**ラベルでタスクの種類を選ぶ** | G1 |
| Git ホスト | 正本と差分 | GitHub（[インプリメント設計「GitHub」](../implementation/03-github.md)） | G1 |
| オーケストレーター | 起動・状態・ログ | GitHub Actions。長く・たくさん回す段では置き場を見直す（N32 の候補） | G1〜G2 |
| ランナー | 1 回ごとの実行環境 | 使い捨ての Ubuntu（Actions の実行環境）。手元は Docker で同じ土台 | G1 |
| エージェント・モデル | ループを回す AI | Claude Code（claude-code-action・Agent SDK）。モデルは Claude（D-11 は製品の中の AI エージェントの決定。開発の工場にも当てはめるのは筆者の案）。経路（Bedrock 東京か API か）は未決 | G1 |
| ハーネス | ループを囲む決まりと仕掛け | ルール（X-03）・Skill（X-02）・検査 V1〜V8・ツールと権限（X-07）・共通の型（[インプリメント設計「プロダクトの標準」](../implementation/05-product-standards.md)）・隔離（X-06） | G1〜G2 |
| 検査と例外 | 工程の間のブレーキ | 工程ごとの検査（設計の検査・CI・受け入れ・段階反映）と AI のレビュー・承認・差し戻し。例外だけ人へ（§9.5）。打鍵は AI が Playwright で行い、人が結果を確認する | G1〜G2 は検査と人の承認。AI の承認は G3（§9.4 の #6） |
| 記憶・状態 | ランナーの外に残すもの | Issue・PR・Git・Actions のログ・task-log。**ランナーは記憶を持たない** | G1 |
| 知識ベース | ループが読むもの | K1〜K10（§3.1、§9.3）。直近は GitHub の `knowledge/`、近い将来は AWS（S3・Glue Data Catalog・Aurora。§2.5）。正本をどちらに置くかは未決（定義の原本を GitHub に置くか（N7）の範囲を広げるかも未決） | G1〜G3 |
| 外側のループ | ラインそのものを直す | AI が PR・Issue・Actions の結果を定期に集計 → 改善案の PR → 人がチェックして取り込む（§9.3） | G2 |

### 9.3 過去の案件と開発手法をメタデータにして、Skill で回す

**ラインの差は、ループが読む知識と、ラインを直す仕組みで付く。** モデルとツールは他社も同じものを買える。GrowthNow が持てるのは、ERP の知識（K1〜K8）・過去の受託と SES の知識（K9）・**開発の仕方の知識（K10。新しく足す案）**だ。

| メタデータにするもの | 中身 | 置き場所（案） | どう回すか |
|---|---|---|---|
| 製品の知識（K1〜K8） | 業務・データの型・台帳・判定・アーキ・決定 | `knowledge/` | §3〜§4 のとおり |
| 過去の案件の知識（K9） | 業務の流れ・用語・判定の決まり・つまずいた点 | `knowledge/past/`（顧客を特定しない形。N31） | Skill が案件の業種・業務で引き、要るものだけ読む |
| 過去の案件の型 | K9 に含める案。業種・規模・対象業務・使った Skill・やり直しの回数・つまずき | `knowledge/past/cases/*.yaml`（案） | 見積もり（L-04）と計画で、似た案件を項目で引く（似た文の検索はしない。§7.1） |
| **開発の仕方の知識（K10・案）** | 工程の Skill・観点表・品質ゲート・繰り返す失敗の型 | Skill は汎用版のリポジトリから写して同期し（X-05 ハーネスの配布。D-20）、観点表とゲートは `knowledge/method/`（案） | タスクが起動時に読む。振り返りで直す |
| 実行の記録 | どのタスクが・何を読み・何回やり直し・いくら掛かり・人が何を直したか | task-log・PR・Actions のログ（G1）。集計は Case Bank 型（X-09） | 振り返りタスクの入力 |

**外側のループ**（ラインを直す流れ。GrowthNow のソフトウェアファクトリー（図 A-24）の下段）:

1. タスクが終わるたびに、記録が残る（ランナーではなく GitHub に）
2. AI の振り返りタスク（GitHub Actions が定期に起動し、Claude Code が実行する案）が、一定の期間ごと（PR n 件ごと・週次などの案）に **PR・Issue・Actions の結果を集計**し、繰り返す失敗・止まりやすい工程・費用のかかる工程を拾う（自己改善のループ）
3. AI が改善案を **PR で**出す。Skill を直す・検査を足す・ルールを lint に昇格させる（OpenAI の「ルールをコードに昇格させる」、Sae 氏の「強い層に閉じ込める」）
4. **PM・開発担当者がチェックして取り込む。ラインを直すと決めるのは人だ。検査や権限を弱める変更は人だけができる**（qqpann の「外側のループには承認の境界が要る」）
5. 承認された差分が知識と Skill に戻り、次の実行で読まれる

**cc-sier に前例がある**（実測 2026-12-16）。本リポジトリには Skill 16 本（ランタイム 19 本）・Subagent 19 種・Actions の workflow 8 本（うち claude-code-action を使うもの 5 本）・task-log 397 件（2026-12-16 時点の Git 管理分）があり、Case Bank（domain-tech-collection）は 397 件・失敗の型 4 件を持っている。図は 3 層、ダイジェストは 2 層のレビューの後に自動マージし、日次の処理は cron で起動している。**一方で、評価が作業の途中で走ると低い点が固定される不具合を経験している**（task-log の記録規則）。記録をそのまま工場の評価に使えるかは、確かめていない。

### 9.4 タスクの一覧（GrowthNow 用・案）

| # | タスク | 入口 | 出すもの | 人が見るところ（近い将来・案） | 段階 | 関係 |
|---|---|---|---|---|---|---|
| 1 | グリル・要件 | 人が始める | 要件の Issue と受け入れの条件 | 人が書く（仕様） | G1 | L-02・L-03 |
| 2 | データモデル（`model-gen`） | Issue のラベル | 台帳の差分・ER・DDL 案 | 例外（区分の確定） | G2 | L-05、§4 |
| 3 | アプリ構成（`arch-gen`） | データモデルの合格 | arch.md・ADR | 例外だけ | G2 | L-05、§4 |
| 4 | 実装 | 設計の合格 | API・画面・テスト | 例外だけ（打鍵の結果は人が見る） | G3 | L-08・L-09 |
| 5 | テスト・打鍵 | 実装の合格・リリース | 動かした証拠（録画・画面・ログ）。打鍵は Playwright | **結果を人が確認** | テストは G2〜、打鍵は G3〜 | L-10・X-08 |
| 6 | レビュー・承認 | 工程の成果が出た・PR が出た | 観点表での講評、差し戻しか承認か | 自動（基本は AI が承認。例外だけ人） | G2（講評）・G3（承認） | L-07・L-11 |
| 7 | ラチェット・定期点検 | 定期（cron） | 小さな改善の PR（いまのルールでの lint の違反を 1 件直すなど。ルールは変えない） | 自動（ルールを足す・変えるのは #11 で人がチェック） | G3 | X-03 |
| 8 | 障害の調査 | 監視のアラート | 原因の報告の Issue（AWS Ops Agent の調査の結果。§9.11） | 例外（原因の判断・復旧の操作の承認） | 直近（検証環境ができてから。読み取りだけ）〜 | L-15 |
| 9 | 顧客改修 | 顧客の依頼 | 変更の PR | 例外だけ（契約に触れるものは人） | G3 以降 | L-18（[インプリメント設計「顧客からの改修受付」](../implementation/07-change-intake.md)） |
| 10 | 移行 | 請負・受託の案件 | 変換と突き合わせ | 突き合わせの結果を人が確認 | G3 以降 | — |
| 11 | 振り返り（自己改善） | 一定の期間ごと | PR・Issue・Actions の集計と改善案の PR | **改善案を人がチェック** | G2 | X-09 |
| 12 | 文書・図 | 変更に合わせて | HTML・図 | 自動 | G1 | L-16・L-17 |

**実装（4）の具体はインプリメント設計「BDD のループ」に置いた（素案）。** タスクの切り方は、記事の例（レビュー・調査・実装・ラチェット・修正・夜間のアーキ点検・振り返り）を GrowthNow に当てはめた案だ。

### 9.5 ブレーキ — 人へ回す例外と、自動で流すもの

近い将来の既定は**自動で流す**（作り手と別の AI がレビューし、差し戻すか承認して、人を通さずに次の工程へ進め、自動でマージする）こと。人へ回すのは例外だけだ（GrowthNow のソフトウェアファクトリー（図 A-24）の「例外だけ人へ」）。Osmani の呼び方では、既定がダーク、例外がライトに当たる。

| | 人へ回す（例外・案） | 自動で流す（既定・案） |
|---|---|---|
| 変更 | 区分の確定・会計・税・電子帳簿保存法・権限・テナント分離・公開 API の契約・**検査とルールを弱める変更**・**本番環境の操作**（復旧の操作、本番に触れる IaC の反映。範囲は N42）。判定基準を満たせない・AI の差し戻しで直らない・予算を超える | 上のどれにも当たらない変更（文言・画面・公開 API の契約を変えない API の追加・テスト・文書と図・lint の修正など） |
| 理由 | 誤りが監査や顧客のデータに及ぶ。Osmani も認証・課金・公開 API の契約は人が見る側に残すとしている | 検査が安い・回数が多い・ごまかしにくいものから任せる（Osmani の 3 条件） |

- **打鍵は AI が行い、人は結果を見る。** Playwright で画面を操作し、録画・画面・ログを残させる（Anthropic の記事でも、評価役が Playwright で実際のアプリを操作している）。人はその結果を確認し、おかしければ差し戻す
- **任せる量は、確かめられる量までにする**（バックプレッシャー）。例外の呼び出しがたまったら、入口（トリガー）を絞る
- **理解負債をためない**: 人はコードの差分ではなく、仕様・計画・打鍵の結果・例外を読む（Osmani の「2,000 行の差分より 200 行の計画」）
- **一度に既定を自動にはしない。** G3 の入り口は全部を人が見るところから始め、自動の検査で足りると分かった種類から外す（§9.6）
- **いまの ERP 文書は 1 段目だ**（すべてオーナーがマージ）。cc-sier の図・ダイジェストは 5 段目（条件付き自動マージ）まで来ている

### 9.6 自動化の段（0〜7）と生成の段階 G1〜G3

段 0〜7 は Sae 氏の記事の分け方だ。**生成の段階 G との対応は筆者の当てはめだ。**

| 段 | 中身 | GrowthNow でやること（案） | G |
|---|---|---|---|
| 0 | 意図と判定基準を先に決める | Issue テンプレート（K7）に判定基準の欄 | G1 |
| 1 | 人が全部読む | いまの ERP 文書 | G1 |
| 2 | AI が自分で確かめる | 証拠を出す検証の Skill（X-08） | G1 |
| 3 | ミスを強い層に閉じ込める | 設計 > 型 > lint・CI > テスト > 文書の順に。V1〜V8 | G2（V1〜V3 は G1 から） |
| 4 | レビューの観点を狭める | 観点表 + 別の AI のレビュー（L2） | G2 |
| 5 | 条件付きの自動マージ | 自動で流す既定の変更だけ（§9.5） | G3 |
| 6 | 並列で回す | 複数のランナー・worktree | G3 |
| 7 | トリガーで回る | Issue のラベル・cron・監視 | G3（監視のアラートから AWS Ops Agent が調べるところは、検証環境ができたときから読み取りだけで始める案。§9.11） |

**信頼が先で、並列は後だ。** 段 5〜7 を先に入れると、レビュー待ちと理解負債が人のところにたまる。

### 9.7 使う技術（案）

| 部品 | G1〜G2（いまある物で） | G3 以降の候補 | 未決・未確認 |
|---|---|---|---|
| チケット | GitHub Issues・Projects・Issue テンプレート | 顧客改修の画面から起票（インプリメント設計「顧客からの改修受付」） | — |
| オーケストレーター | GitHub Actions（ラベル・PR・cron で起動） | AWS 上のワークフロー、ベンダーのクラウド実行 | N32 の候補 |
| ランナー | GitHub が用意する Ubuntu（使い捨て） | AWS 上の自前ランナー（ECS など）。Docker のイメージを共通に | 実行時間の上限・費用は確かめていない |
| エージェント | Claude Code（claude-code-action、Agent SDK でヘッドレス） | Managed Agents（Anthropic のホスト型） | 東京で使えるか・データの置き場所は未確認 |
| モデル | Claude（製品の中の AI エージェントを Claude Code に寄せる決定（D-11）を開発側にも当てはめる案） | 同じ | 経路（Bedrock 東京か API か）は未決 |
| AWS への認証 | GitHub OIDC（長期の鍵を置かない。Aurora・Glue への入口と経路（図 A-13）と同じ） | 同じ | — |
| 秘密情報 | ランナーに本番の鍵を渡さない（X-06） | 鍵を外に置き、代理で呼ぶ（Managed Agents の考え方） | — |
| 検査 | V1〜V8・型・lint・単体テスト・Playwright の E2E | 本番に近いデータでの突き合わせ（移行） | — |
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
| 所要時間・費用 | 実行の時間とトークン | 記録していない（X-10） |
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

<!-- diagram:a-25 -->

<svg viewBox="0 0 1180 410" role="img" aria-label="環境のデータが回る流れ（案）。上段は作る流れで、IaC のコード（何で書くかは未決）から PR と検査（人が承認）、GitHub Actions による反映（OIDC、AI に書き込みの鍵は渡さない）を経て AWS の環境（ネットワーク・ECS・Aurora・権限・監視。検証環境ができてから、いまは無い）ができる。環境を使うと環境のデータが出る: 意図（IaC のコード）、変更の記録、実際の状態（スタック・リソース・ドリフト）、運用の記録（メトリクス・ログ・CloudTrail・費用）。下段は読む流れで、Claude Code（AWS の MCP サーバー）と AWS Ops Agent（旧 DevOps Agent）が読み取りだけで環境のデータを読み、障害の調査・原因・対処手順・予防策・PR のリスク判定を出す。人が原因を判断し、復旧の操作を 1 件ごとに承認し、改善の PR を取り込む。直すのは IaC の PR で、復旧の操作は人が承認したものだけが環境に届く。" style="width:100%;height:auto;min-width:900px;max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a25m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a25g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a25w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker></defs>
  <text x="20" y="26" font-size="13.5" font-weight="700" fill="var(--accent2)">作る — 環境もコードで書き、PR で変え、Actions で反映する</text>
  <rect x="20" y="44" width="250" height="92" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="65" font-size="13" font-weight="700" fill="var(--text)">IaC のコード</text>
  <text x="32" y="84" font-size="10.5" fill="var(--muted)">スタックの定義（GitHub）</text>
  <text x="32" y="100" font-size="10.5" fill="var(--muted)">何で書くかは未決（N41）</text>
  <text x="32" y="116" font-size="10.5" fill="var(--muted)">CDK / CloudFormation / Terraform</text>
  <rect x="320" y="44" width="250" height="92" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="332" y="65" font-size="13" font-weight="700" fill="var(--text)">PR と検査</text>
  <text x="332" y="84" font-size="10.5" fill="var(--muted)">差分・検査・AI のレビュー</text>
  <text x="332" y="100" font-size="10.5" fill="var(--muted)">人が承認する</text>
  <text x="332" y="116" font-size="10.5" fill="var(--muted)">（近い将来は §9.5 の範囲で自動）</text>
  <text x="558" y="65" text-anchor="end" font-size="10" font-weight="700" fill="var(--warn)">人が承認</text>
  <rect x="620" y="44" width="250" height="92" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="632" y="65" font-size="13" font-weight="700" fill="var(--text)">反映</text>
  <text x="632" y="84" font-size="10.5" fill="var(--muted)">GitHub Actions が OIDC で反映</text>
  <text x="632" y="100" font-size="10.5" fill="var(--muted)">長期の鍵を置かない</text>
  <text x="632" y="116" font-size="10.5" fill="var(--muted)">AI に書き込みの鍵は渡さない</text>
  <rect x="920" y="44" width="220" height="92" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="932" y="65" font-size="13" font-weight="700" fill="var(--text)">AWS の環境</text>
  <text x="932" y="84" font-size="10.5" fill="var(--muted)">ネットワーク・ECS・Aurora など</text>
  <text x="932" y="100" font-size="10.5" fill="var(--muted)">検証環境ができてから</text>
  <text x="932" y="116" font-size="10.5" fill="var(--muted)">（いまは無い。D-12）</text>
  <line x1="270" y1="90" x2="316" y2="90" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a25m)"/>
  <line x1="570" y1="90" x2="616" y2="90" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a25m)"/>
  <line x1="870" y1="90" x2="916" y2="90" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a25m)"/>
  <line x1="1030" y1="136" x2="1030" y2="196" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a25m)"/>
  <text x="1092" y="170" text-anchor="middle" font-size="10" fill="var(--muted)">状態・ログ・費用</text>
  <text x="410" y="186" font-size="13.5" font-weight="700" fill="var(--accent2)">読む — 環境のデータを AI が読む（読み取りだけ）</text>
  <rect x="780" y="200" width="360" height="120" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="792" y="221" font-size="13" font-weight="700" fill="var(--text)">環境のデータ</text>
  <text x="792" y="240" font-size="10.5" fill="var(--muted)">意図: IaC のコード</text>
  <text x="792" y="256" font-size="10.5" fill="var(--muted)">変更の記録: PR・反映の結果・変更セット</text>
  <text x="792" y="272" font-size="10.5" fill="var(--muted)">実際の状態: スタック・リソース・ドリフト</text>
  <text x="792" y="288" font-size="10.5" fill="var(--muted)">運用の記録: メトリクス・ログ・CloudTrail・費用</text>
  <rect x="410" y="200" width="320" height="120" rx="9" fill="color-mix(in srgb,var(--ok) 7%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="422" y="221" font-size="13" font-weight="700" fill="var(--text)">AI が読んで、調べて、案を出す</text>
  <text x="422" y="240" font-size="10.5" fill="var(--muted)">Claude Code（AWS の MCP サーバー）</text>
  <text x="422" y="256" font-size="10.5" fill="var(--muted)">AWS Ops Agent（旧 DevOps Agent）:</text>
  <text x="422" y="272" font-size="10.5" fill="var(--muted)">  障害の調査・原因・対処手順・予防策</text>
  <text x="422" y="288" font-size="10.5" fill="var(--muted)">  PR のリスク判定（SAFE / CAUTION / BLOCK）</text>
  <line x1="776" y1="260" x2="734" y2="260" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#a25g)"/>
  <rect x="20" y="200" width="300" height="120" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="32" y="221" font-size="13" font-weight="700" fill="var(--text)">人が判断する</text>
  <text x="32" y="240" font-size="10.5" fill="var(--muted)">原因の判断・顧客への連絡</text>
  <text x="32" y="256" font-size="10.5" fill="var(--muted)">復旧の操作を 1 件ごとに承認</text>
  <text x="32" y="272" font-size="10.5" fill="var(--muted)">改善の PR をチェックして取り込む</text>
  <text x="32" y="288" font-size="10.5" fill="var(--muted)">検査とルールを弱める変更は人だけ</text>
  <line x1="406" y1="260" x2="324" y2="260" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#a25g)"/>
  <text x="365" y="248" text-anchor="middle" font-size="10" fill="var(--muted)">調査の結果</text>
  <text x="365" y="278" text-anchor="middle" font-size="10" fill="var(--muted)">改善の PR</text>
  <path d="M140,200 V140" fill="none" stroke="var(--ok)" stroke-width="2" marker-end="url(#a25g)"/>
  <text x="150" y="176" font-size="10" fill="var(--ok)" font-weight="700">直すのは IaC の PR で</text>
  <path d="M570,320 V350 H1170 V90 H1144" fill="none" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#a25w)"/>
  <text x="860" y="366" text-anchor="middle" font-size="10" fill="var(--warn)">復旧の操作は、人が承認したものだけ（Ops Agent の承認付きの操作。既定は無効）</text>
  <text x="580" y="396" text-anchor="middle" font-size="10.5" fill="var(--muted)">全体が案。IaC を何で書くか（N41）と、運用で AI に任せる範囲・承認する人・費用の上限（N42）は未決。Ops Agent の機能は 2026-12-18 に公式情報で確認</text>
</svg>

<!-- /diagram:a-25 -->

| 環境のデータ | 中身 | どこにある | Claude Code の読み方（案） | 使い道 |
|---|---|---|---|---|
| 意図 | IaC のコード（スタックの定義） | GitHub | リポジトリを読む | 設計の前提、変更の影響範囲 |
| 変更の記録 | PR・Actions の反映の結果、CloudFormation の変更セット | GitHub・AWS | `gh`・Actions のログ、AWS IaC MCP サーバー | 障害と変更を結びつける |
| 実際の状態 | スタックとリソース、設定、コードとのずれ（ドリフト） | AWS（CloudFormation・Resource Explorer） | AWS MCP Server（マネージド。東京（ap-northeast-1）を含む 8 リージョンで提供。SigV4 で接続すると書き込みのツールを隠す read-only mode を選べる。[設定手順](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.html)）・AWS IaC MCP サーバー（読み取り。確認事項一覧の AR-06-43） | ずれを見つけて Issue にする |
| 運用の記録 | メトリクス・ログ・CloudTrail・費用 | CloudWatch・CloudTrail・請求 | awslabs の CloudWatch・CloudTrail・Billing and Cost Management の各 MCP サーバー | 障害の調査、費用の見直し |

- §3.1 の知識に、**環境の知識（K11・案）** を足す。K5（アーキ標準）が「どう作るべきか」、K11 は「いま実際にどうなっているか」で、K8（実物の DB のスキーマ）を環境全体に広げたもの
- **決まり（案）**
  - 環境の変更は IaC の PR だけで行う。緊急の手作業は、あとで IaC に戻す。戻し忘れはドリフトとして AI が見つけて Issue にする
  - Claude Code に渡す AWS の権限は読み取りだけにする。反映は Actions が GitHub OIDC で行う（§9.7 の「AWS への認証」「秘密情報」と同じ）
  - 検証環境を IaC で使い捨てに作れるようにし、打鍵（§9.5）と移行の突き合わせに使う
- **何で書くか（CDK / CloudFormation / Terraform）は未決**（N41: IaC の書き方と、環境のデータを AI に読ませる範囲。[インプリメント設計「クラウド」](../implementation/04-cloud.md) §2.2 の論点 3）。判断の材料として、AWS Ops Agent（§9.11）は CloudFormation（CDK を含む）のスタックを読んで環境の構成をつかむ。Terraform の状態を直接読むという記述は見つけていない（確認事項一覧の AR-06-42）。Terraform で作ったリソースは、タグと Resource Explorer で見つける経路になる。Ops Agent の Well-Architected の見直しは、CloudFormation・Terraform・CDK のファイルを受け取って推奨を出す（[Ops Agent の発表](https://aws.amazon.com/blogs/mt/aws-ops-agent-evolution-of-aws-devops-agent/)）
- いまある物: 本リポジトリの MCP 設定に AWS IaC MCP サーバーが入っている。IaC の標準手順は無い（システムインプリメント設計 L-13 は 🔶 一部）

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
| 定期の点検 | ドリフト・費用・構成の見直しの案を出す（§9.10、Ops Agent の Well-Architected・FinOps の機能。FinOps はプレビューで us-east-1 だけ、東京の外で扱ってよいかは N9）。採るかは人 | 案を次のチケットにする。採るかは人（ラインを直すループと同じ） |

**何で調べるか（案）**

| 候補 | できること | 東京 | 権限 | 扱い（案） |
|---|---|---|---|---|
| AWS Ops Agent | アラートからの調査・原因・対処手順・予防策、PR のリスク判定、承認付きの操作。Claude Code から MCP で呼べる | 使える（FinOps の機能は us-east-1 だけ） | 既定は読み取りだけ | **中心に置く案**。調べる仕組みを自前で作らずに済む |
| Claude Code と awslabs の MCP サーバーだけ | Claude Code が CloudWatch・CloudTrail・費用を自分で読み、調べ方は Skill に書く | MCP サーバーは手元で動く（東京の API を読めるかは試していない。確認事項一覧の AR-06-47） | 渡す IAM の権限しだい | **併用する案**。Ops Agent の結果を読み、IaC・コードの PR にする側 |
| CloudWatch investigations | CloudWatch の中で調査する | 確かめていない | — | **採らない案**。公式の説明が Ops Agent へ案内している（[CloudWatch investigations のページ](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations.html)） |

- §9.4 のタスク 8（障害の調査）を、この分担で埋める案。システムインプリメント設計の L-15（監視・障害対応）は ❌ 無し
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
- GrowthNow のソフトウェアファクトリー（図 A-24）の原本: [a-24-software-factory.drawio](drawio/a-24-software-factory.drawio)
