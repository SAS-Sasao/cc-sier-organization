# インプリメント設計 05 プロダクトの標準

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-15 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-05** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | D-2・D-3・E-3・G-4 |
| 対象 | 製品のデータ構造・API・イベント・テナント分離・監査証跡など、後から直せない標準 |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [データモデル](../architecture/04-data.md) / [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) |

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
  <rect x="226" y="432" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="451" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">プロダクトの標準</text>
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

**受ける物**: [システムインプリメント設計](../system-implementation-design.md)。**渡す物**: 要件定義書へ「D-2 マルチテナント要件」「D-3 セキュリティ・監査要件」、概要設計書へ「G-4 テナント分離方式」。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」。

<!-- /diagram:o-01 -->

## 1. 扱う仕組み

| # | 仕組み | 状況（2026-12-07 実測） | 根拠（実測） |
|---|---|---|---|
| X-11 | 共通データ構造 | ❌ **無し** | 本書 §2 で扱う |
| X-12 | イベント定義 | ❌ **無し** | 本書 §2 で扱う |
| L-19 | マスタ統合 | ❌ **無し** | 方式案は [システム構成](../architecture/02-system.md)。標準は未着手 |
| L-20 | イベント連携 | ❌ **無し** | 基盤の選定も未（Q-34: イベント配信基盤） |
| L-21 | 既存アプリ統合 | ❌ **無し** | 既存の中身が未確認（Q-29: 既存アプリの中身 / Q-30: 統合か連携か） |

---

## 2. 標準化の単位

[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) が扱う**開発環境**（`.claude/` 配下）の標準化とは別に、本書は**プロダクトそのものの標準化**を扱う。

<!-- diagram:o-08 -->

<svg viewBox="0 0 1000 486" role="img" aria-label="標準化の 2 軸。左が開発環境の標準化（いつでも直せる）、右がプロダクトの標準化（後から直せない）。右の 8 単位はすべて未着手で、概要設計までに決める必要がある。" style="width:100%;height:auto;min-width:min(100%,820px);max-width:1000px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNO8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shO8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlO8" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAO8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="14" font-weight="700" fill="var(--text)">標準化の 2 軸 — 直せるものと、直せないもの</text>
  <rect x="20" y="44" width="418" height="300" rx="14" fill="color-mix(in srgb,var(--accent) 6%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="20" y="44" width="418" height="36" rx="14" fill="var(--accent)"/>
  <rect x="20" y="66" width="418" height="14" fill="var(--accent)"/>
  <text x="36" y="68" font-size="13.5" font-weight="700" fill="#fff">開発環境の標準化</text>
  <text x="422" y="67" text-anchor="end" font-size="10.5" fill="#fff" opacity=".9">いつでも直せる</text>
  <text x="36" y="100" font-size="10.5" fill="var(--muted)">Claude Code / GitHub / クラウド の使い方</text>
  <rect x="36" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">CLAUDE.md</text>
  <rect x="166" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">settings.json</text>
  <rect x="296" y="74" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="94" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">.mcp.json</text>
  <rect x="36" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">rules/</text>
  <rect x="166" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">skills/</text>
  <rect x="296" y="116" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">agents/</text>
  <rect x="36" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">hooks/</text>
  <rect x="166" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">plugins/</text>
  <rect x="296" y="158" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="178" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">memory</text>
  <rect x="36" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="96" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">agent-teams</text>
  <rect x="166" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="226" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">keybindings</text>
  <rect x="296" y="200" width="120" height="32" rx="8" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="356" y="220" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">statusline 他</text>
  <text x="36" y="262" font-size="10" fill="var(--muted)">変えると開発のやり方が変わる。走りながら直してよい</text>
  <rect x="36" y="276" width="386" height="52" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-dasharray="5 4"/>
  <text x="50" y="296" font-size="10.5" font-weight="700" fill="var(--text)">現状: 標準あり 5 / 一部 4 / 無し 3</text>
  <text x="50" y="314" font-size="9.5" fill="var(--muted)">詳細はインプリメント設計「AI 駆動開発の環境」と図 O-05（標準化の単位）</text>
  <rect x="462" y="44" width="518" height="368" rx="14" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.8"/>
  <rect x="462" y="44" width="518" height="36" rx="14" fill="var(--accent2)"/>
  <rect x="462" y="66" width="518" height="14" fill="var(--accent2)"/>
  <text x="478" y="68" font-size="13.5" font-weight="700" fill="#fff">プロダクトの標準化</text>
  <text x="964" y="67" text-anchor="end" font-size="10.5" fill="#fff" opacity=".9">後から直せない</text>
  <text x="478" y="100" font-size="10.5" fill="var(--muted)">製品のデータ構造・API・イベント</text>
  <rect x="478" y="74" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="100" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56"><ellipse cx="504" cy="95.66" rx="5.7288" ry="2.2568"/><path d="M498.2712,95.66 v8.68 a5.7288,2.2568 0 0 0 11.4576,0 v-8.68"/><path d="M498.2712,100 a5.7288,2.2568 0 0 0 11.4576,0"/></g>
  <text x="528" y="96" font-size="11.5" font-weight="700" fill="var(--text)">共通マスタ DB</text>
  <text x="528" y="113" font-size="9" fill="var(--muted)">スキーマ・命名・全社 ID の採番</text>
  <rect x="724" y="74" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="100" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M745.4864,93.056 h5.9024 l3.1247999999999996,3.1247999999999996 v10.7632 h-9.0272 Z"/><path d="M747.5696,100.3472 h4.8608"/><path d="M747.5696,103.1248 h4.8608"/></g>
  <text x="774" y="96" font-size="11.5" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="774" y="113" font-size="9" fill="var(--muted)">伝票明細どうしの関連</text>
  <rect x="478" y="136" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="162" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.65" stroke-linecap="round"><circle cx="499.66" cy="157.226" r="1.9964"/><circle cx="499.66" cy="167.3816" r="1.9964"/><circle cx="509.0344" cy="157.226" r="1.9964"/><path d="M499.66,159.2224 V165.3852"/><path d="M509.0344,159.2224 v2.7776 a3.906,3.906 0 0 1 -3.906,3.906 h-1.5623999999999998"/></g>
  <text x="528" y="158" font-size="11.5" font-weight="700" fill="var(--text)">イベント定義</text>
  <text x="528" y="175" font-size="9" fill="var(--muted)">名前・項目・版・互換性</text>
  <rect x="724" y="136" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="162" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linecap="round"><path d="M745.66,155.924 v4.34 a4.34,4.34 0 0 0 8.68,0 v-4.34"/><path d="M748.0904,154.7088 v2.6039999999999996"/><path d="M751.9096,154.7088 v2.6039999999999996"/><path d="M750,164.604 v4.34"/></g>
  <text x="774" y="158" font-size="11.5" font-weight="700" fill="var(--text)">API 規約</text>
  <text x="774" y="175" font-size="9" fill="var(--muted)">OpenAPI・エラー・認可</text>
  <rect x="478" y="198" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="224" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M504,217.056 l5.3816,2.2568 v4.34 a7.812,7.812 0 0 1 -5.3816,7.2912 a7.812,7.812 0 0 1 -5.3816,-7.2912 v-4.34 Z"/></g>
  <text x="528" y="220" font-size="11.5" font-weight="700" fill="var(--text)">テナント分離の実装</text>
  <text x="528" y="237" font-size="9" fill="var(--muted)">判定の置き場所・漏れない保証</text>
  <rect x="724" y="198" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="224" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M750,217.056 l5.3816,2.2568 v4.34 a7.812,7.812 0 0 1 -5.3816,7.2912 a7.812,7.812 0 0 1 -5.3816,-7.2912 v-4.34 Z"/></g>
  <text x="774" y="220" font-size="11.5" font-weight="700" fill="var(--text)">監査証跡の形式</text>
  <text x="774" y="237" font-size="9" fill="var(--muted)">誰が・いつ・何を</text>
  <rect x="478" y="260" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="504" cy="286" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56" stroke-linejoin="round"><path d="M499.4864,279.056 h5.9024 l3.1247999999999996,3.1247999999999996 v10.7632 h-9.0272 Z"/><path d="M501.5696,286.3472 h4.8608"/><path d="M501.5696,289.1248 h4.8608"/></g>
  <text x="528" y="282" font-size="11.5" font-weight="700" fill="var(--text)">法令要件の実装</text>
  <text x="528" y="299" font-size="9" fill="var(--muted)">電帳法・インボイス</text>
  <rect x="724" y="260" width="236" height="52" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shO8)"/>
  <circle cx="750" cy="286" r="14" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="1.56"><ellipse cx="750" cy="281.66" rx="5.7288" ry="2.2568"/><path d="M744.2712,281.66 v8.68 a5.7288,2.2568 0 0 0 11.4576,0 v-8.68"/><path d="M744.2712,286 a5.7288,2.2568 0 0 0 11.4576,0"/></g>
  <text x="774" y="282" font-size="11.5" font-weight="700" fill="var(--text)">マスタの履歴</text>
  <text x="774" y="299" font-size="9" fill="var(--muted)">有効期間 / バイテンポラル</text>
  <rect x="478" y="332" width="486" height="62" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="492" y="352" font-size="10.5" font-weight="700" fill="var(--text)">現状: 8 単位すべて未着手</text>
  <text x="492" y="370" font-size="9.5" fill="var(--muted)">変えると顧客のデータが影響を受ける。移行が必要になる</text>
  <text x="492" y="386" font-size="9.5" fill="var(--warn)">だから概要設計までに決める（1 月の対象）</text>
  <rect x="20" y="424" width="960" height="46" rx="11" fill="var(--bg3)" stroke="var(--accent2)" stroke-dasharray="6 5"/>
  <text x="38" y="444" font-size="11.5" font-weight="700" fill="var(--text)">先に決めるのは右側。取り返しがつかないのは右側だから</text>
  <text x="38" y="462" font-size="10" fill="var(--muted)">左は後から直しても開発者が困るだけだが、右を後から直すと顧客のデータ移行が発生する</text>
</svg>

<!-- /diagram:o-08 -->

| 単位 | 標準化すること | 決めないと起きること |
|---|---|---|
| **共通マスタ DB** | スキーマ名・テーブル命名・全社 ID の採番・コード対応表の形 | モジュールごとに別のマスタができ、統合が成立しない |
| **共通トランザクション** | 伝票明細の関連（元明細 → 先明細 → 関係種別） | 分納・合算計上を表現できず、追跡が切れる |
| **イベント定義** | 名前・項目・版の付け方・互換性の壊し方 | 片方を直すともう片方が壊れる |
| **API 規約** | OpenAPI・エラーの返し方・認可の単位 | アダプタごとに作法が違い、保守できない |
| **テナント分離の実装** | テナント判定の置き場所・漏れない保証 | 1 箇所の書き忘れで他社データが見える |
| **監査証跡の形式** | 誰が・いつ・何を・どう変えたか | 監査で答えられない。後付けは困難 |
| **法令要件の実装** | 電帳法・インボイスの保存と記載事項 | データモデルからやり直しになる |
| **マスタの履歴** | 有効期間かバイテンポラルか、全マスタで統一するか | 時点指定で引くと層ごとに答えが違う |

<details>
<summary>詳細: なぜ「共通マスタ DB」が標準化の単位なのか</summary>

GrowthNow は**複数のモジュールが 1 つの製品として売られる**。
販売管理が持つ得意先と、会計が持つ取引先が別物なら「全データを保有」は名乗れない。

共通マスタをハブに置く方式を採るなら、**次を製品の標準として固定**する必要がある。

| 決めること | 例 |
|---|---|
| スキーマの分け方 | `hub`（ゴールデンマスタ・伝票の連結・在庫の移動と残高）/ `integration`（送信待ちイベント・ジョブ・取込の履歴）と、各アプリのスキーマ（[インフラ構成](../architecture/03-infrastructure.md) §4.1） |
| 全社 ID の形 | 取引先 `BP-00042` のような、モジュール非依存の識別子 |
| コード対応表 | 販売の `C-015` と会計の `V-098` を同じ全社 ID に結ぶ表 |
| 請求先・納入先・支払先 | **同一法人でも別に識別する**（1 つにまとめると請求と配送が破綻する） |
| 配信方式 | 同期 API / イベント / CDC のどれで配るか（Q-33: マスタの配信方式） |

**ここを個別モジュールの都合で決めさせると、後から統一できない。**

</details>

<details>
<summary>詳細: 開発環境の標準化との違い</summary>

| | 開発環境の標準化（[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)） | プロダクトの標準化（本書） |
|---|---|---|
| 対象 | `.claude/` 配下・GitHub・クラウド | 製品のデータ構造・API・イベント |
| 変えたときの影響 | 開発のやり方が変わる | **顧客のデータが影響を受ける** |
| 変更の自由度 | 高い。いつでも直せる | **低い。移行が必要になる** |
| 決める時期 | 走りながらでよい | **概要設計までに決める** |

**右側のほうが取り返しがつかない。** だから 1 月の対象に入れている。

</details>

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [データモデル](../architecture/04-data.md) — 共通マスタの仕分け
- [インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) — 直せる側の標準
