# インプリメント設計 01 AI 駆動開発の環境（Claude Code）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-01** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-5 |
| 対象 | 案件リポジトリに置く Claude Code 一式（CLAUDE.md・settings.json・Skill・Subagent・ルール・Memory・Plugin） |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) / [インプリメント設計「GitHub」](03-github.md) |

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
  <a href="../architecture/06-ai-driven-future.html"><title>AI 駆動開発の将来像を開く</title>
  <rect x="518" y="248" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の将来像</text>
  </a>
  <text x="228" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">システムインプリメント設計のサブ 10 本</text>
  <rect x="226" y="304" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="323" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発の環境</text>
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

**受ける物**: [システムインプリメント設計](../system-implementation-design.md)。**この文書で受け持つ成果物**: 「E-5 AI 駆動開発標準」。

<!-- /diagram:o-01 -->

**AI（Claude Code）が動く環境を、案件ごとに同じ形で用意するための設計。** ここが揃っていないと、知識からの生成も GitHub での検査も案件ごとにばらつく。

---

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| L-01 | リポジトリ立ち上げ | 🔶 一部 | `/company-spawn` はあるが初期構成の標準が未定義 |
| X-01 | Subagent カタログ | ❌ 不整合 | **共通 0 件**、命名規則なし |
| X-02 | Skill カタログ | 🔶 一部 | 台帳はあるが **3 件が真ソース未同期** |
| X-03 | ルール体系 | ✅ あり | 9 本。ただし変更に人のレビューが無い |
| X-04 | Memory 運用 | 🔶 一部 | 8 件。運用基準が未定義 |
| X-05 | ハーネスの配布（D-20） | 🔶 一部 | 汎用版のリポジトリに版（`.harness/lock.yaml`）と作成・同期のコマンドがある。GitHub を実際に使う作成と同期は試していない |
| X-06 | 秘密情報管理 | 🔶 一部 | 個別対応。標準なし |
| X-07 | 権限設計 | ❌ 無し | AI に許す操作の定義が無い |
| X-10 | コスト管理 | 🔶 一部 | 方針設定のみ |

**X-03・X-06・X-07・X-10 は、本書では「決めること」をまだ書いていない**（[確認事項一覧](../verification-items.md) の AI-01-2）。

---

## 2. 標準化の単位

<!-- diagram:o-05 -->

<svg viewBox="0 0 900 514" role="img" aria-label="Claude Code で標準化すべきファイルの一覧。.claude 配下の 12 分類について、標準あり・一部・無しを色で示している。" style="width:100%;height:auto;min-width:738px;max-width:900px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <text x="24" y="26" font-size="13" font-weight="700" fill="var(--text)">.claude/ で標準化する単位</text>
  <rect x="24" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="42" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="68" font-size="13.5" font-weight="700" fill="var(--text)">CLAUDE.md</text>
  <text x="42" y="89" font-size="11" fill="var(--muted)">プロジェクト指示書</text>
  <rect x="40" y="98" width="60" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="70" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">201 行</text>
  <rect x="316" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="316" y="42" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="334" y="68" font-size="13.5" font-weight="700" fill="var(--text)">settings.json</text>
  <text x="334" y="89" font-size="11" fill="var(--muted)">許す操作 / 許さない操作</text>
  <rect x="332" y="98" width="68" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="366" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">方針未定</text>
  <rect x="608" y="42" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="608" y="42" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="626" y="68" font-size="13.5" font-weight="700" fill="var(--text)">.mcp.json</text>
  <text x="626" y="89" font-size="11" fill="var(--muted)">外部接続（版を固定）</text>
  <rect x="624" y="98" width="45" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="646" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">あり</text>
  <rect x="24" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="144" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="170" font-size="13.5" font-weight="700" fill="var(--text)">rules/ ※非公式</text>
  <text x="42" y="191" font-size="11" fill="var(--muted)">CLAUDE.md の分割</text>
  <rect x="40" y="200" width="46" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="63" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">9 本</text>
  <rect x="316" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="316" y="144" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="334" y="170" font-size="13.5" font-weight="700" fill="var(--text)">skills/</text>
  <text x="334" y="191" font-size="11" fill="var(--muted)">工程の手順＋スラッシュ</text>
  <rect x="332" y="200" width="53" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="358" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">19 種</text>
  <rect x="608" y="144" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="608" y="144" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="626" y="170" font-size="13.5" font-weight="700" fill="var(--text)">agents/</text>
  <text x="626" y="191" font-size="11" fill="var(--muted)">役割（Subagent）</text>
  <rect x="624" y="200" width="80" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="664" y="214" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">命名未統一</text>
  <rect x="24" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8"/>
  <rect x="24" y="246" width="5" height="86" rx="2.5" fill="var(--ok)"/>
  <text x="42" y="272" font-size="13.5" font-weight="700" fill="var(--text)">hooks/</text>
  <text x="42" y="293" font-size="11" fill="var(--muted)">自動実行</text>
  <rect x="40" y="302" width="53" height="20" rx="10" fill="none" stroke="var(--ok)" stroke-width="1.2"/>
  <text x="66" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ok)">26 本</text>
  <rect x="316" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="316" y="246" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="334" y="272" font-size="13.5" font-weight="700" fill="var(--text)">plugins/</text>
  <text x="334" y="293" font-size="11" fill="var(--muted)">配布の単位</text>
  <rect x="332" y="302" width="80" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="372" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">版管理なし</text>
  <rect x="608" y="246" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8"/>
  <rect x="608" y="246" width="5" height="86" rx="2.5" fill="var(--warn)"/>
  <text x="626" y="272" font-size="13.5" font-weight="700" fill="var(--text)">memory</text>
  <text x="626" y="293" font-size="11" fill="var(--muted)">持ち越す事実</text>
  <rect x="624" y="302" width="68" height="20" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="658" y="316" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">基準未定</text>
  <rect x="24" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="24" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="42" y="374" font-size="13.5" font-weight="700" fill="var(--text)">agent-teams</text>
  <text x="42" y="395" font-size="11" fill="var(--muted)">並列編成の定義</text>
  <rect x="40" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="62" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="316" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="316" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="334" y="374" font-size="13.5" font-weight="700" fill="var(--text)">keybindings</text>
  <text x="334" y="395" font-size="11" fill="var(--muted)">操作の割り当て</text>
  <rect x="332" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="354" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="608" y="348" width="272" height="86" rx="11" fill="var(--bg3)" stroke="var(--ng)" stroke-width="1.8"/>
  <rect x="608" y="348" width="5" height="86" rx="2.5" fill="var(--ng)"/>
  <text x="626" y="374" font-size="13.5" font-weight="700" fill="var(--text)">statusline 他</text>
  <text x="626" y="395" font-size="11" fill="var(--muted)">表示・出力スタイル</text>
  <rect x="624" y="404" width="45" height="20" rx="10" fill="none" stroke="var(--ng)" stroke-width="1.2"/>
  <text x="646" y="418" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">無し</text>
  <rect x="24" y="456" width="14" height="14" rx="4" fill="var(--ok)"/>
  <text x="46" y="468" font-size="11.5" fill="var(--muted)">標準あり</text>
  <rect x="224" y="456" width="14" height="14" rx="4" fill="var(--warn)"/>
  <text x="246" y="468" font-size="11.5" fill="var(--muted)">一部・基準未定</text>
  <rect x="424" y="456" width="14" height="14" rx="4" fill="var(--ng)"/>
  <text x="446" y="468" font-size="11.5" fill="var(--muted)">無し（作る）</text>
  <text x="24" y="496" font-size="11" fill="var(--muted)">※ commands/（カスタムスラッシュコマンド）は入れない — Skills に統合済み。公式ドキュメントの /slash-commands は /skills へリダイレクトする</text>
</svg>

<!-- /diagram:o-05 -->

### 2.1 リポジトリ初期構成（L-01）

案件リポジトリに最初から入れるもの。**AI 駆動開発の案件（要件定義・設計・実装のエージェントチームで回す形）のリポジトリの構成は、[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §9.2 が正本**（アプリとインフラの 2 つ。設計書は YAML が原本。共通の Skill・Subagent は汎用版のリポジトリから写す。D-20）。下の構成はその前に置いた素案だ。

```
{repo}/
├── CLAUDE.md              規約（AI が常時読む）
├── .claude/
│   ├── agents/            役割定義
│   ├── skills/            工程手順
│   ├── rules/             詳細ルール
│   └── settings.json      許可・禁止操作
├── .mcp.json              外部接続（**版を固定する**）
├── .github/workflows/     CI/CD
└── docs/
    ├── design/            設計書（MD 原本）
    └── decisions/         決定記録
```

| 決めること | 論点 |
|---|---|
| CLAUDE.md の構成 | 何を書き、何を `rules/` に外出しするか |
| `settings.json` | **AI に許さない操作**をどう表現するか（X-07） |
| `.mcp.json` | 版を固定する（固定していなかったため再現不能になった実例あり） |

### 2.2 Subagent カタログ（X-01）

| 決めること | 案 |
|---|---|
| 命名 | 役割名で統一（`-engineer` / `-developer` のどちらかに寄せる） |
| 粒度 | 工程 × 観点。多すぎると選べない |
| 権限 | 役割ごとに使える操作を制限する |
| レビュー系 | **観点ごとに分ける**（decision-cockpit の 3 観点レビュアーが参考） |

> **レビューは観点を分けたほうが効く。** 同じ指示の複数実行は同じ見落としをするが、観点が違えば別の穴を見つける。

要件定義・設計・実装の 3 チームで要る Subagent と Skill の一覧（約 30 と約 20。マイグレのチームの分を含む）は [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8 に置く。本節は作り方の決まりだけを持つ。

### 2.3 Skill カタログ（X-02）

工程（L-01〜L-21）に対応させる。足りないものは[システムインプリメント設計](../system-implementation-design.md) §7（作る順）で作る。

| 決めること | 論点 |
|---|---|
| 真ソースとランタイムの同期 | **手動コピーは守られていない**（3 件ずれ）。自動化するか、二重配置をやめる |
| 長さ | 長い手順書は読まれない。詳細は参照ファイルへ |
| 対話と自動の境界 | 人が決める部分を手前に寄せ、以降は自動 |

### 2.4 Memory 運用（X-04）

| 決めること | 案 |
|---|---|
| 何を置くか | **検証済みの事実**と**人からの指示**。推測は置かない |
| 何を置かないか | コード構造・履歴（リポジトリを見れば分かる） |
| 鮮度 | 古くなったら消す。**書いた時点の観測**であることを明示 |
| 案件を越えるか | 案件固有 / 人固有 / 組織共通を分ける |

### 2.5 ハーネスの配布（X-05。D-20）

**GrowthNow の案件のハーネス（Skill・Subagent・hooks・ルール・検査）は Plugin では配らず、汎用版のリポジトリ（`SAS-Sasao/growthnow-harness`）から案件のリポジトリを作るときに写し、直しは同期のコマンドの PR で届ける（D-20。[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §8.1・§8.9）。** 下の表の論点は、汎用版では次が受け持つ。版は `.harness/lock.yaml`、配布は `/new-project`、汎用版から案件への更新は `/sync-projects`、案件から汎用版へ戻す道筋は、案件の `docs/00-project/harness-feedback.yaml` を汎用版の `bin/collect_feedback.py` で集めることだ。Plugin で入れるのは、Anthropic の公式の Plugin（`frontend-design` など）のようにハーネスの外のものだけだ。

| 決めること | 論点 |
|---|---|
| 版 | 版を付ける。どの案件がどの版か追える |
| 配布 | 他メンバーが入れられる手順 |
| 更新 | 案件側で改変されたものを本体へ戻す道筋 |

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) — この環境の上で動く生成の仕組み
- [インプリメント設計「GitHub」](03-github.md) — PR・Actions・承認の設定
