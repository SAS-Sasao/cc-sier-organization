# インプリメント設計 08 エージェントチームとハーネス（要件定義・設計・実装）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-18 |
| 更新日 | 2026-12-22 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-08** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | D-5・E-3・E-5・G-5 |
| 対象 | 要件定義・設計・実装の 3 つの Claude Code のエージェントチームと、マイグレのときに呼ぶチーム、それを囲むハーネス（CLAUDE.md・ルール・Skill・Subagent・hooks・設定）、GitHub のリポジトリと AWS の扱い |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「BDD のループ」](09-bdd-loop.md) / [インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) / [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) / [インプリメント設計「GitHub」](03-github.md) / [インプリメント設計「クラウド」](04-cloud.md) / [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) |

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
  <rect x="518" y="368" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="387" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">エージェントチームとハーネス</text>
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

**受ける物**: [システムインプリメント設計](../system-implementation-design.md)。**渡す物**: 要件定義書へ「D-5 移行要件」、概要設計書へ「G-5 移行方式」。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」「E-5 AI 駆動開発標準」。

<!-- /diagram:o-01 -->

---

## 0. 先に結論

要件定義・設計・実装の 3 つのエージェントチームと、それを囲むハーネスの案だ。**全体が案で、決まっていない点は §11 に挙げる。**

1. **チームは要件定義・設計・実装の 3 つと、インフラのリポジトリのチーム。3 つのチームの間に人の関門を 3 つ置く。** 要件定義チームが要件定義書一式を出し、人（PM・顧客）が承認する。設計チームが基本設計書と **AI 用の設計書（Gherkin のシナリオと詳細の YAML）** を出し、人が承認して凍結する。実装チームが仕様書を読んで開発・テストのループを回し、E2E まで通したところで人がエビデンスを確かめる（[インプリメント設計「BDD のループ」](09-bdd-loop.md)）。インフラのチームは、設計で確定した技術スタックから、インフラのリポジトリで環境を IaC で作る（§6・§8.9）
2. **チームの構成は、要件定義は PMBOK 第 8 版の 7 つのパフォーマンス領域、設計は特許庁の設計書関連図と C4 モデル・arc42 から引いた**（§4・§5。出典は §13）
3. **要件定義と設計は手元の対話のセッションで、実装は GitHub Actions で回す（実装も G1 は手元で試し、G2 から Actions）。** Claude Code の Agent Teams（複数のセッションが話し合うチーム）は実験的な機能で、対話のセッションでしか作れない（ヘッドレスの `-p` と Agent SDK では作らず、Subagent として動く）。人と話しながら決める要件定義・設計には向き、無人で回す実装には向かない（§3）
4. **hooks と権限は案件のリポジトリの設定（`settings.json`）に置き、Subagent の定義には置かない。** 公式ドキュメントでは、プロジェクトの Subagent の定義に書いた hooks は `-p` のセッションでは動かず、Plugin の Subagent では hooks・MCP・権限のモードの項目がそもそも無視される（§8.5・§8.6）。ハーネスは汎用版のリポジトリから写して配るため（D-20）、hooks はそのまま案件の `settings.json` に入る
5. **案件ごとのリポジトリは、アプリとインフラ（IaC）の 2 つ。** 案件のメンバーが毎日触るのはアプリのリポジトリだけにする。知識は案件をまたぐ共通のもので、案件のメンバーは読むだけ。**ハーネスは汎用版のリポジトリ（`SAS-Sasao/growthnow-harness`）から `/new-project` で案件のリポジトリを作るときに写し、直しは `/sync-projects` の PR で届ける（D-20。§8.1・§8.9）**。**仕様書（Gherkin と詳細の YAML）はアプリのリポジトリに置き、コードと同じ PR で変える**。AWS のカタログ（S3・Glue Data Catalog・AWS Context）へは、近い将来に GitHub から同期する案（正本を移すかは N44 で未決。§9・§10）
6. **マイグレーションは別のチーム（`/mig-team`）にする。必ず呼ぶチームではない（決定 2026-12-22）。** PJ 管理チームが案件の種別（スクラッチ・マイグレ・混在・未定）を確定し、マイグレか混在のときだけ呼ぶ。受け持ちは現行のシステムを引き継ぐ部分だけ（担当は `legacy-analyst`・`migration-mapper`）。データ移行は種別とは別の印 `data_migration` で決め、移行手順書は全種別で作る（§7）
7. **AI が読む本体は Gherkin（振る舞い）で、細部は詳細の YAML で補う。** Gherkin は受け入れの条件なので、顧客・PM・業務の担当も直接読んで承認する。**人が読む文書は YAML から HTML と M365（Word・Excel・PowerPoint）を生成する**（§5.3。YAML は人と AI の間の中間点）。DB は YAML から DDL とスキーマのマイグレーションをプログラムで作り、スキーマのマイグレーションは Actions が PR に足す（§5.6）
8. **単体テストのパターン（網羅の仕様と期待値）は、設計チームが詳細設計と同時に書き、仕様書と一緒に凍結する。** 実装チームはそれをテストコードに起こす（TDD）だけにし、書く AI によってテストがぶれないようにする。網羅の判定はプログラムで行う（§5.7）
9. **要件定義の入力（顧客の RFP・チャット・議事録・チケット）は MCP（公式の Plugin・Skill があればそれ）で読み、API での取り込みは置かない（D-19）。整理まで要件定義チームが行う。** RFP（PDF・Word・PowerPoint・Excel）と Microsoft 365 の議事録・チャットは、Anthropic が提供する claude.ai の **Microsoft 365 のコネクタ**で読む案だ（Anthropic の公式の Plugin の一覧に Microsoft 365 の Plugin は無い）。書き込みの道具は止め、議事録・チャット・チケットは hooks で伏せ字にしてから AI に渡す。RFP は、出す時点で AI を使うことの合意を顧客と取るため伏せない（D-19。§4.5）
10. **要件が明確でないもの・設計できない粒度の記載は、問合せ一覧（`INQ-NNN`）にして顧客に聞く。** 欠けや曖昧な言葉はプログラムで候補を出し、問いの形にするのは AI、送るのは PM だ。設計できない粒度の問合せが残ったままでは要件を承認しない（§4.6）
11. **用語の意味は人が用語集（ユビキタス言語。`TM-NNN`）で決め、AI は確定した用語だけで書く。** AI は顧客の言い方とのずれを候補に上げ、プログラム（`spec-check`）が使わない言い方とエンティティ名のずれを拾う（§4.7）
12. **要件定義の出すものは、業務要件とシステム要件に分ける。** 業務要件（`BR-NNN`）で誰の業務を、どう変えたいかを決め、システム要件（機能要件 `FN`・非機能要件 `NF`）は 1 行ずつ根拠の業務要件を持つ（§4.8）
13. **人が読む形は、HTML ならこの ERP PJ の図と同じ粒度で描き、Word・Excel・PowerPoint なら決まった様式に流し込む。** 様式は顧客の指定 → 社内の標準 → 仮に公的な様式（デジタル庁・IPA）の順で使う（§8.8）
14. **技術スタックは、要件定義チームが全体図と案を出し、設計チームが確定し、実装チームが開発の前に環境を用意する。** 既定は開発が Ubuntu と Docker、RDB は PostgreSQL で、変えるときは理由を決定の記録に書く（D-21）。案件の作業の入口は `/pj` の 1 つで、入口（初回・改訂・PoC・続き・壁打ち）・範囲・環境・上限（既定 180 分）を人が Q&A で選ぶ。汎用版のリポジトリと、試しで分かったことは §8.9

---

## 1. 扱う仕組み

[システムインプリメント設計（親）](../system-implementation-design.md) §3 の仕組みのうち、本書が受け持つもの。実装の工程（L-08 実装・L-09 テスト・L-10 受入判定）は [インプリメント設計「BDD のループ」](09-bdd-loop.md) に置く。

| # | 仕組み | 本書で書くこと | ほかのサブ設計との分担 |
|---|---|---|---|
| L-02 | 要求ヒアリング | 顧客の RFP と議事録・チケット・チャットから要望を抜き出し、明確でないものを問合せ一覧にする（§4） | — |
| L-03 | 要件定義 | 要件定義チームの構成と出すもの（§4） | — |
| L-04 | 見積もり | 工数・金額の見積もりの案（§4。金額を決めるのは人） | — |
| L-06 | 詳細設計 | 設計チームの構成と出すもの・設計書のつながり（§5） | AI 用の設計書の形はインプリメント設計「BDD のループ」 §3 |
| L-05・L-07 | 基本設計・設計レビュー | 設計チームの中での位置（§5） | 生成と検査の中身は「知識からデータモデル・アプリ構成を作る」 |
| X-01〜X-03・X-07 | Subagent・Skill・ルール・権限 | 3 チームで要る一覧と設定（§8） | 作り方の決まり（命名・粒度・同期）は「AI 駆動開発の環境」 |
| X-09 | 記録と学習 | 実行の記録を残す hooks（§8.6 の H11） | — |
| L-13 | IaC | IaC をインフラのリポジトリに分けて置く（§9.1） | IaC の書き方（N41）は [インプリメント設計「クラウド」](04-cloud.md) |
| （親に項目なし） | マイグレーション | 種別がマイグレか混在の案件だけ呼ぶ別のチーム。データ移行は種別とは別の印で決める（§7） | 移行要件・移行方式は[成果物一覧](../requirements-deliverables.md)の D-5・G-5 |

[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)は Subagent・Skill の**作り方の決まり**（命名・粒度・同期）を持ち、本書は**何を作るかの一覧**を持つ。

---

## 2. 全体像 — 3 つのチームと、人の関門

<!-- diagram:a-26 -->

<svg viewBox="0 0 1180 662" role="img" aria-label="3 つのエージェントチームと人の関門（案）。顧客との接点（議事録・チケット・チャット・既存資料・過去案件の知識）を要件定義チームが読み、要件の承認（タグ req/vN）を経て設計チームが読み、設計の承認（仕様書の凍結、タグ spec/vN）を経て実装チームが読む。要件定義と設計は手元の対話のセッションで Agent Teams として、実装は GitHub Actions で Subagent として動く。実装の最後に人がエビデンスを確かめて PR を承認する受入がある。環境は、設計で確定した技術スタックから、インフラのリポジトリのチーム（Skill infra-team）が IaC で作る。全体をハーネス（CLAUDE.md・ルール・Skill・Subagent・hooks・設定）が囲む。GitHub が正本で、案件ごとにアプリのリポジトリ（docs/01-requirements、docs/02-design と specs、src・tests）とインフラのリポジトリ（IaC）の 2 つを置く。種別がマイグレか混在の案件は、要件定義の前にマイグレのチーム（/mig-team）も呼ぶ（図 A-33。この図には描かない）。AWS は検証環境での E2E とエビデンスの置き場所、近い将来は仕様のカタログ（GitHub から同期）に使う。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a26m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a26a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a26w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a26g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a26c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">3 つのチームと人の関門（環境はインフラのリポジトリのチーム） — チーム間はファイルとタグで渡す</text>
  <rect x="20" y="44" width="190" height="196" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="65" font-size="13" font-weight="700" fill="var(--text)">顧客との接点</text>
  <text x="32" y="84" font-size="10.5" fill="var(--muted)">RFP・議事録・チャット</text>
  <text x="32" y="100" font-size="10.5" fill="var(--muted)">チケット（Backlog・Jira・</text>
  <text x="32" y="116" font-size="10.5" fill="var(--muted)">GitHub Issues）</text>
  <text x="32" y="132" font-size="10.5" fill="var(--muted)">→ MCP で読む（読むだけ）</text>
  <text x="32" y="148" font-size="10.5" fill="var(--muted)">既存資料</text>
  <text x="32" y="164" font-size="10.5" fill="var(--muted)">過去案件の知識（K9）</text>
  <rect x="250" y="44" width="240" height="196" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="262" y="65" font-size="13" font-weight="700" fill="var(--text)">要件定義チーム</text>
  <text x="262" y="84" font-size="10.5" fill="var(--muted)">リード: PM（Skill req-team）</text>
  <text x="262" y="100" font-size="10.5" fill="var(--muted)">要望の抽出・スコープ・WBS</text>
  <text x="262" y="116" font-size="10.5" fill="var(--muted)">機能・非機能・構成と利用技術</text>
  <text x="262" y="132" font-size="10.5" fill="var(--muted)">PJ 計画・課題とリスク・見積もり</text>
  <text x="262" y="148" font-size="10.5" fill="var(--muted)">問合せ一覧・レビュー 4 観点</text>
  <text x="262" y="164" font-size="10.5" fill="var(--muted)">出す: docs/01-requirements/</text>
  <text x="478" y="65" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent2)">手元・Agent Teams</text>
  <rect x="580" y="44" width="240" height="196" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="592" y="65" font-size="13" font-weight="700" fill="var(--text)">設計チーム</text>
  <text x="592" y="84" font-size="10.5" fill="var(--muted)">リード: 設計の担当（design-team）</text>
  <text x="592" y="100" font-size="10.5" fill="var(--muted)">機能・画面・IF・API・データ</text>
  <text x="592" y="116" font-size="10.5" fill="var(--muted)">アーキテクチャ・諸元・モジュール</text>
  <text x="592" y="132" font-size="10.5" fill="var(--muted)">AI 用の設計書・単体テスト仕様</text>
  <text x="592" y="148" font-size="10.5" fill="var(--muted)">攻めるレビュー・3 観点</text>
  <text x="592" y="164" font-size="10.5" fill="var(--muted)">出す: docs/02-design/・specs/</text>
  <text x="808" y="65" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent2)">手元・Agent Teams</text>
  <rect x="910" y="44" width="250" height="196" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="922" y="65" font-size="13" font-weight="700" fill="var(--text)">実装チーム</text>
  <text x="922" y="84" font-size="10.5" fill="var(--muted)">オーケストレーター（build-loop）</text>
  <text x="922" y="100" font-size="10.5" fill="var(--muted)">テストを先に書く（仕様から起こす）</text>
  <text x="922" y="116" font-size="10.5" fill="var(--muted)">実装（仕様書と期待値は直せない）</text>
  <text x="922" y="132" font-size="10.5" fill="var(--muted)">観点別のレビュー・リリース</text>
  <text x="922" y="148" font-size="10.5" fill="var(--muted)">エビデンス・運用の調査</text>
  <text x="922" y="164" font-size="10.5" fill="var(--muted)">出す: src/・tests/（IaC は別）</text>
  <text x="1148" y="65" text-anchor="end" font-size="10" font-weight="700" fill="var(--ok)">Actions・Subagent</text>
  <path d="M210,142 L246,142" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a26m)"/>
  <path d="M490,142 L576,142" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a26w)"/>
  <path d="M820,142 L906,142" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a26w)"/>
  <rect x="500" y="104" width="70" height="76" rx="35.0" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="535.0" y="131.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">要件の</text>
  <text x="535.0" y="146.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">承認</text>
  <text x="535.0" y="161.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">req/vN</text>
  <rect x="830" y="104" width="70" height="76" rx="35.0" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="865.0" y="131.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">設計の</text>
  <text x="865.0" y="146.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">承認</text>
  <text x="865.0" y="161.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">spec/vN</text>
  <path d="M1035,240 L1035,260" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a26w)"/>
  <rect x="930" y="264" width="210" height="46" rx="10" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="1035.0" y="283.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">受入: 人がエビデンスを確かめる</text>
  <text x="1035.0" y="298.5" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">PR を承認（CODEOWNERS）→ リリース</text>
  <rect x="20" y="330" width="1140" height="62" rx="9" fill="color-mix(in srgb,var(--accent2) 7%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="32" y="352" text-anchor="start" font-size="13" font-weight="700" fill="var(--text)">ハーネス — 汎用版から案件へ写し、直しは同期の PR で届けて 3 チームを囲む</text>
  <text x="32" y="374" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">CLAUDE.md（200 行未満）・ルール（対象パスつき）・Skill・Subagent・hooks H1〜H13（案件の設定に置く）・settings.json（権限）・.mcp.json（版を固定）</text>
  <rect x="20" y="410" width="190" height="96" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="431" font-size="13" font-weight="700" fill="var(--text)">GitHub（正本）</text>
  <text x="32" y="450" font-size="10.5" fill="var(--muted)">案件ごとに 2 つ: アプリ</text>
  <text x="32" y="466" font-size="10.5" fill="var(--muted)">とインフラ。版はタグ</text>
  <text x="32" y="482" font-size="10.5" fill="var(--muted)">承認は CODEOWNERS</text>
  <rect x="250" y="410" width="240" height="96" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="262" y="431" font-size="13" font-weight="700" fill="var(--text)">docs/01-requirements/</text>
  <text x="262" y="450" font-size="10.5" fill="var(--muted)">要件定義書一式（YAML が原本）</text>
  <text x="262" y="466" font-size="10.5" fill="var(--muted)">タグ req/vN（要件の承認）</text>
  <rect x="580" y="410" width="240" height="96" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="592" y="431" font-size="13" font-weight="700" fill="var(--text)">docs/02-design/・specs/</text>
  <text x="592" y="450" font-size="10.5" fill="var(--muted)">設計書・Gherkin・詳細の YAML</text>
  <text x="592" y="466" font-size="10.5" fill="var(--muted)">タグ spec/vN（仕様書の凍結）</text>
  <rect x="910" y="410" width="250" height="96" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="922" y="431" font-size="13" font-weight="700" fill="var(--text)">src/・tests/ と IaC</text>
  <text x="922" y="450" font-size="10.5" fill="var(--muted)">IaC はインフラのリポジトリ</text>
  <text x="922" y="466" font-size="10.5" fill="var(--muted)">タグ vX.Y.Z（リリース）</text>
  <path d="M490,458 L576,458" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a26m)"/>
  <text x="533" y="450" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">読む</text>
  <path d="M820,458 L906,458" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a26m)"/>
  <text x="863" y="450" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">読む</text>
  <rect x="20" y="524" width="190" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="32" y="545" font-size="13" font-weight="700" fill="var(--text)">AWS</text>
  <text x="32" y="564" font-size="10.5" fill="var(--muted)">直近と近い将来</text>
  <text x="370" y="566" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">（要件定義では使わない）</text>
  <rect x="580" y="524" width="240" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="592" y="545" font-size="13" font-weight="700" fill="var(--text)">仕様のカタログ（近い将来）</text>
  <text x="592" y="564" font-size="10.5" fill="var(--muted)">S3・Glue の業務文脈・AWS Context</text>
  <text x="592" y="580" font-size="10.5" fill="var(--muted)">GitHub から同期（N44）</text>
  <rect x="910" y="524" width="250" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="922" y="545" font-size="13" font-weight="700" fill="var(--text)">検証環境とエビデンス</text>
  <text x="922" y="564" font-size="10.5" fill="var(--muted)">IaC で作った環境で E2E（OIDC）</text>
  <text x="922" y="580" font-size="10.5" fill="var(--muted)">エビデンスは S3（いまは artifact）</text>
  <path d="M700,506 L700,520" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a26c)"/>
  <path d="M1035,506 L1035,520" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#a26c)"/>
  <text x="590" y="628" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。Agent Teams は実験的な機能で、対話のセッションでしか作れない（2026-12-18 に公式ドキュメントで確認）。そのため実装は Actions で Subagent として回す</text>
  <text x="590" y="646" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">種別がマイグレか混在の案件は、要件定義の前にマイグレのチームも呼ぶ（§7。この図には描いていない）</text>
</svg>

<!-- /diagram:a-26 -->

| | 要件定義チーム | 設計チーム | 実装チーム |
|---|---|---|---|
| 入力 | 顧客の RFP・議事録・チケット（Backlog・GitHub Issues）・チャット・既存資料、過去案件の知識（K9） | 承認済みの要件定義書、知識（K1〜K9）、過去案件の設計 | 凍結した仕様書（Gherkin・AI 用の設計書）、基本設計書、知識 |
| 出すもの | 要件定義書一式（§4.3） | 基本設計書一式と AI 用の設計書（§5.3） | コード・テスト・IaC・エビデンス（「BDD のループ」） |
| 動かす場所 | 手元の対話のセッション（Agent Teams） | 手元の対話のセッション（Agent Teams） | GitHub Actions（ヘッドレス。Subagent） |
| 人の関門 | **要件の承認**（PM が顧客と合意。金額は人が決める） | **設計の承認**（仕様書を凍結する。タグを打つ） | **受入**（E2E のエビデンスを人が確かめる） |
| AI が止めて人を呼ぶとき | 顧客の言葉が割れている・決める人がいない | 要件と矛盾する・区分（ゴールデン／個別）の確定 | やり直しの上限・仕様の誤りの疑い・検査を弱めたい（インプリメント設計「BDD のループ」 §4.3） |

**チーム間の受け渡しはファイルとタグで行い、会話では渡さない。** 前のチームの出したものを承認した版（Git のタグ）を、次のチームが読む。チャットの中に仕様を残さないことが、BDD を採る理由でもある（[インプリメント設計「BDD のループ」](09-bdd-loop.md) §2）。

---

## 3. チームの動かし方 — Agent Teams と Subagent の使い分け

2026-12-18 に Claude Code の公式ドキュメント（Agent Teams・Subagent・hooks・ヘッドレス）を curl で取得して確かめたこと:

| 事実 | 設計への効き方 |
|---|---|
| Agent Teams は**実験的**で既定では無効。`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` で有効にする | リポジトリの共有の設定には入れず、要件定義・設計を行う人の手元の設定で有効にする（案） |
| チームメイトを作れるのは**対話のセッションだけ**。`-p` と Agent SDK では作らず、名前を付けた Subagent は普通の Subagent として動く | 無人で回す実装のループ（Actions）は Subagent で組む |
| 1 セッションに 1 チーム。**チームの入れ子は不可**。リードは固定 | 3 チームを 1 セッションにまとめない。チームごとにセッションを分ける |
| チームメイトは共有のタスク一覧で仕事を取り、直接メッセージを送り合う。トークンは Subagent より多く使う | 観点の違う意見をぶつける場面（要件の抜け、設計の矛盾）に使う。順番に進む作業は Subagent で足りる |
| Subagent の定義をチームメイトに使える。ただしチームメイトに効くのは定義の一部で、`skills` は効かない。`disallowedTools` は in-process 表示（全員が 1 つの端末の中で動く既定の表示）のチームメイトだけに効き、`mcpServers` は in-process では無視される | **同じ Subagent の定義を、手元ではチームメイト、Actions では Subagent として使い回す。** 要件定義・設計のチームは **in-process 表示で動かす**。Skill と MCP は定義ではなく案件のリポジトリの設定から読ませる（§8.5） |
| チームメイトの数に上限は無いが、トークンは人数に比例し、調整の手間も増える。**まず 3〜5 人から始める**よう勧めている | §4・§5 のメンバーは役割の定義（Subagent）で、**一度に立てるのは段階ごとに 3〜5 人**にする（§4.4・§5.5） |
| `TeammateIdle`・`TaskCreated`・`TaskCompleted` の hooks で、終了コード 2 を返すと完了を止めて差し戻せる | 「成果物が無いのに完了」を止める品質ゲートにする（§8.6） |

| チーム | 動かし方（案） | 理由 |
|---|---|---|
| 要件定義 | 手元。PM が話すセッションをリードにし、§4.2 のメンバーをチームメイトにする | 顧客の言葉の解釈に人の判断が要る。観点の違う担当が互いの抜けを指摘し合う場面が多い |
| 設計 | 手元。設計の担当が話すセッションをリードにし、§5.2 のメンバーをチームメイトにする | IF・データ・画面が互いに食い違いやすく、担当どうしの突き合わせが要る |
| 実装 | G1 は手元のセッションで試し、G2 から GitHub Actions（claude-code-action・ヘッドレス）。オーケストレーターの Skill が Subagent を順に呼ぶ（インプリメント設計「BDD のループ」 §8） | 無人で何周も回す。ヘッドレスでは Agent Teams が作れない。並列は G3 で複数のランナーに分ける |

Agent Teams を使わなくても、**同じ Subagent の定義を Subagent として呼べば同じ形で動く**（Agent Teams は実験的なので、使えないときの逃げ道として残す）。

---

## 4. 要件定義チーム

<!-- diagram:a-30 -->

<svg viewBox="0 0 1180 530" role="img" aria-label="要件定義チームの構成（案）。入力は顧客の RFP（PDF・Word・PowerPoint・Excel）・議事録・チャット・チケット（MCP で読むだけにし、議事録・チャット・チケットは hooks H13 で伏せ字にしてから渡す。RFP は伏せない）・既存資料・過去案件の型。リードは PM のセッションと Skill req-team。メンバーは PMBOK 第 8 版の領域から引いた 6 つ: req-elicitor（要望を出典つきで抜き出す、スコープ）、stakeholder-analyst（ステークホルダー）、scope-analyst（スコープと WBS・未決）、pm-planner（PJ 計画書・日程、ガバナンス・スケジュール・資源）、risk-manager（課題とリスク）、estimator（工数・金額の見積もりの案、ファイナンス）。SIer の要件定義に固有の 4 つ: biz-analyst（業務要件。誰の業務をどう変えるか）、fr-analyst（システム要件の機能要件）、nfr-analyst（システム要件の非機能要件、非機能要求グレード）、system-architect（構成と利用技術）。req-reviewer が 4 観点（網羅・整合・顧客の言葉との対応・設計できる粒度か）で採点する。リードが問合せ一覧（INQ）をまとめ、PM が顧客に送る。出すものは要件定義書一式 12 種（業務要件とシステム要件に分ける）と RFP 項目一覧・入力の整理表・問合せ一覧・用語集（確定は PM と業務の担当。顧客の承認は N51）で、要件定義書一式を人（PM と顧客）が承認してタグ req/vN を打ち、設計チームへ渡す。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a30m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a30a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a30w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a30g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a30c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">要件定義チーム — PMBOK 第 8 版の 7 つのパフォーマンス領域と、SIer の要件定義に固有の担当</text>
  <rect x="20" y="112" width="180" height="198" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="133" font-size="13" font-weight="700" fill="var(--text)">入力（MCP で読む）</text>
  <text x="32" y="152" font-size="10.5" fill="var(--muted)">RFP（PDF・Word・PPT・Excel）</text>
  <text x="32" y="168" font-size="10.5" fill="var(--muted)">議事録・チャット（M365）</text>
  <text x="32" y="184" font-size="10.5" fill="var(--muted)">チケット（Backlog・Jira）</text>
  <text x="32" y="200" font-size="10.5" fill="var(--muted)">議事録などは H13 で</text>
  <text x="32" y="216" font-size="10.5" fill="var(--muted)">伏せ字にして渡す</text>
  <text x="32" y="232" font-size="10.5" fill="var(--muted)">過去案件の型（K9）</text>
  <rect x="240" y="44" width="600" height="54" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="252" y="65" font-size="13" font-weight="700" fill="var(--text)">リード: PM のセッション + Skill req-team</text>
  <text x="252" y="84" font-size="10.5" fill="var(--muted)">計画・割り振り・突き合わせ。問合せ一覧（INQ）をまとめ、PM が顧客に送る</text>
  <rect x="240" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="240" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="252" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">req-elicitor</text>
  <text x="252" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">RFP・入力の取り込み</text>
  <text x="252" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">RFP 項目（RFP）・要望一覧（RQ）</text>
  <text x="252" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: スコープ（引き出し）</text>
  <rect x="445" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="445" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="457" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">stakeholder-analyst</text>
  <text x="457" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">ステークホルダー</text>
  <text x="457" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">決める人・関心・会議体</text>
  <text x="457" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: ステークホルダー</text>
  <rect x="650" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="650" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="662" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">scope-analyst</text>
  <text x="662" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">スコープと WBS</text>
  <text x="662" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">対象・対象外・未決（Q）</text>
  <text x="662" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: スコープ（定義・構造）</text>
  <rect x="240" y="206" width="142" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="240" y="214" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="252" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">biz-analyst</text>
  <text x="252" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">業務要件</text>
  <text x="252" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">誰の業務をどう変えるか</text>
  <text x="252" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">SIer 固有（BR）</text>
  <rect x="392" y="206" width="142" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="392" y="214" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="404" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">fr-analyst</text>
  <text x="404" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">システム要件: 機能</text>
  <text x="404" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能・画面・帳票・IF</text>
  <text x="404" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">SIer 固有（FN）</text>
  <rect x="544" y="206" width="142" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="544" y="214" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="556" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">nfr-analyst</text>
  <text x="556" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">システム要件: 非機能</text>
  <text x="556" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">非機能要求グレード</text>
  <text x="556" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">SIer 固有（NF）</text>
  <rect x="696" y="206" width="142" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="696" y="214" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="708" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">system-architect</text>
  <text x="708" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">構成と利用技術</text>
  <text x="708" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">ハード・OS・ミドル</text>
  <text x="708" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">SIer 固有</text>
  <path d="M382,248 L391,248" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <rect x="240" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="240" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="252" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">pm-planner</text>
  <text x="252" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">PJ 計画書・日程</text>
  <text x="252" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">体制・会議体・変更管理</text>
  <text x="252" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: ガバナンス・日程・資源</text>
  <rect x="445" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="445" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="457" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">risk-manager</text>
  <text x="457" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">課題とリスク</text>
  <text x="457" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">影響・対応・期限・持ち主</text>
  <text x="457" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: リスク</text>
  <rect x="650" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="650" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="662" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">estimator</text>
  <text x="662" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">見積もり（案）</text>
  <text x="662" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">工数・金額。過去案件が根拠</text>
  <text x="662" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">PMBOK: ファイナンス</text>
  <path d="M200,196 L236,196" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <path d="M540,98 L540,108" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <rect x="240" y="410" width="600" height="54" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="252" y="431" font-size="13" font-weight="700" fill="var(--text)">req-reviewer ×4（新しい文脈で採点）</text>
  <text x="252" y="450" font-size="10.5" fill="var(--muted)">網羅・整合・顧客の言葉との対応・設計できる粒度か。0.85 未満なら 1 回だけ直す</text>
  <path d="M540,394 L540,406" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <rect x="880" y="44" width="280" height="250" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="892" y="65" font-size="13" font-weight="700" fill="var(--text)">出すもの（docs/01-requirements/）</text>
  <text x="892" y="84" font-size="10.5" fill="var(--muted)">RFP 項目一覧・入力の整理表</text>
  <text x="892" y="100" font-size="10.5" fill="var(--muted)">要望一覧（RQ）・スコープ定義</text>
  <text x="892" y="116" font-size="10.5" fill="var(--muted)">未決の一覧（Q）・問合せ一覧（INQ）</text>
  <text x="892" y="132" font-size="10.5" fill="var(--muted)">ステークホルダー一覧・会議体</text>
  <text x="892" y="148" font-size="10.5" fill="var(--muted)">WBS・スケジュール</text>
  <text x="892" y="164" font-size="10.5" fill="var(--muted)">課題・リスク管理表（IS・RK）</text>
  <text x="892" y="180" font-size="10.5" fill="var(--muted)">PJ 計画書</text>
  <text x="892" y="196" font-size="10.5" fill="var(--muted)">業務要件（BR・BP。誰の業務か）</text>
  <text x="892" y="212" font-size="10.5" fill="var(--muted)">システム要件: 機能（FN）・非機能（NF）</text>
  <text x="892" y="228" font-size="10.5" fill="var(--muted)">構成の全体イメージ・利用技術</text>
  <text x="892" y="244" font-size="10.5" fill="var(--muted)">見積もり（工数・金額）</text>
  <text x="892" y="260" font-size="10.5" fill="var(--muted)">用語集（TM。確定は人）</text>
  <path d="M840,250 L876,250" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a30m)"/>
  <path d="M1020,294 L1020,308" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a30w)"/>
  <rect x="880" y="312" width="280" height="70" rx="10" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="1020.0" y="336.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">要件の承認（人）</text>
  <text x="1020.0" y="351.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">顧客と読み合わせ・設計を止める問合せは回答済み</text>
  <text x="1020.0" y="366.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">金額は人が決める → タグ req/vN</text>
  <path d="M1020,382 L1020,420" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a30w)"/>
  <text x="1020" y="438" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">設計チームへ（req/vN を読む）</text>
  <text x="20" y="494" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">青 = PMBOK ガイド第 8 版（2025）の 7 つのパフォーマンス領域（ガバナンス・スコープ・スケジュール・ファイナンス・ステークホルダー・資源・リスク）から引いた担当。緑 = PMBOK に無く、SIer の要件定義に固有の担当</text>
  <text x="20" y="514" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">メンバーどうしは直接メッセージで食い違いを指摘し合う（Agent Teams）。領域とプロセスの名前は二次情報で確認し、PMI の原文では確かめていない。全体が案</text>
</svg>

<!-- /diagram:a-30 -->

### 4.1 PMBOK 第 8 版から引いた構成

PMBOK ガイド第 8 版（2025）は、**6 つの原則と 7 つのパフォーマンス領域**（ガバナンス・スコープ・スケジュール・ファイナンス・ステークホルダー・資源・リスク）を持ち、**40 のプロセス**を領域の中に置いた（第 7 版で外した具体のプロセスを戻した）。**領域の名前と 40 のプロセスは二次情報**（PMI の公式ページは自動取得を拒んだ。§13）で、PMI の原文では確かめていない（確認事項一覧の AI-08-1）。

| パフォーマンス領域（第 8 版） | 要件定義で効くプロセス（二次情報の名前） | 受け持つメンバー（§4.2） |
|---|---|---|
| ガバナンス | 立ち上げ（Initiate Project or Phase）・計画の統合（Integrate and Align Project Plans）・調達の方針（Plan Sourcing Strategy） | `pm-planner` |
| スコープ | 要求の引き出しと分析（Elicit and Analyze Requirements）・スコープの定義・スコープの構造（WBS の後継） | `req-elicitor`・`scope-analyst` |
| スケジュール | スケジュールの作成（作業の定義・順序・期間の見積もりを 1 つに統合） | `pm-planner` |
| ファイナンス | コストの見積もり・予算の作成 | `estimator` |
| ステークホルダー | ステークホルダーの特定・関与の計画・コミュニケーションの管理 | `stakeholder-analyst` |
| 資源 | 体制・要員（チームと物的資源） | `pm-planner` |
| リスク | リスクの特定・分析（定性と定量を 1 つに）・対応の計画 | `risk-manager` |

**PMBOK に無い、SIer の要件定義に固有のもの**（業務要件・機能要件・非機能要件・システム構成の全体像・利用技術）は、`biz-analyst`・`fr-analyst`・`nfr-analyst`・`system-architect` が受け持つ（業務要件とシステム要件の分け方は §4.8）。非機能要件は IPA の非機能要求グレードの大項目（可用性・性能拡張性・運用保守性・移行性・セキュリティ・システム環境とエコロジー）で漏れを見る案だ（確認事項一覧の AI-08-2）。

### 4.2 メンバー

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| リード（PM のセッション + Skill `req-team`） | 計画を立て、チームメイトに割り振り、出したものを突き合わせる。**問合せ一覧を持ち、メンバーと設計チームから上がった候補をまとめて問いの形にする**（§4.6） | `/company` の秘書が近い |
| `req-elicitor` | **顧客の RFP（PDF・Word・PowerPoint・Excel）を読み、1 項目ずつ出典（ファイル・ページ・スライド・シート とセル）を付けた RFP 項目一覧にする。** 議事録・チケット・チャットも MCP で取り込み（§4.5）、整理して要望を抜き出し、**出典**を付けて要望一覧にする。言い方の割れと、決まっていないことを分ける。問合せの回答を要件に反映する。**顧客の言葉を用語集に当て、無い言葉・割れる言葉を出典つきで用語集の候補に足す**（§4.7） | 無し |
| `stakeholder-analyst` | ステークホルダー一覧（誰が何を決め、何に関心があるか）・会議体・コミュニケーション計画 | 無し |
| `scope-analyst` | 要望を対象・対象外・**プレースホルダ（決まっていないこと）**に分ける。WBS（スコープの構造） | `project-manager` の一部 |
| `biz-analyst` | **業務要件**: 誰の業務を、どう変えたいか。改善の対象（役割・部署）・As-Is と To-Be の業務フロー・業務の量と場面・管理する指標・業務ルール・システム化の範囲・業務の継続など（項目は §4.8 の表） | 無し |
| `fr-analyst` | **システム要件の機能要件**: 業務要件から機能・画面・帳票・情報（データ）・外部 IF を取り出す。1 行ずつ根拠の業務要件 ID を持つ（§4.8） | 無し |
| `nfr-analyst` | **システム要件の非機能要件**: 可用性・性能・運用・移行・セキュリティ・環境の要求と目標値。業務の量と場面を根拠にする（§4.8） | 無し |
| `system-architect` | システム構成の全体イメージ・利用技術（ハード・OS・ミドルウェア・ソフトウェア）と選んだ理由 | あり（`.claude/agents/`） |
| `pm-planner` | PJ 計画書（目的・体制・日程・会議体・成果物・変更管理）・スケジュール | `project-manager` を直して使う |
| `risk-manager` | 課題・リスク管理表（影響・確からしさ・対応・期限・持ち主） | 無し |
| `estimator` | 工数・金額の見積もり。**過去案件の型（K9）を項目で引いて根拠にする**（使ってよい範囲は N31 で未決。似た文の検索はしない。[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.3）。金額は案で、決めるのは人 | 無し |
| `req-reviewer`（観点ごとに 4 つ） | 新しい文脈で採点する。観点は「網羅（RFP の項目と要望が要件のどこに入ったか）」「整合（文書どうしの食い違い）」「顧客の言葉との対応（言い換えで意味が変わっていないか）」「**設計できる粒度か**（設計チームが聞き返さずに設計できるか。足りなければ問合せの候補にする）」 | `/company-erp` の L2 と同じ形 |

### 4.3 出すもの（要件定義書一式）

置き場所はアプリのリポジトリの `docs/01-requirements/`（§9.2）。**1 件ずつ ID を付け、次のチームが ID で引けるようにする。**

| 出すもの | 中身 | ID の付け方（案） | 書くメンバー |
|---|---|---|---|
| RFP 項目一覧 | RFP を 1 項目ずつに分けたもの: 本文・出典（ファイル・ページなど）・種類（要求・制約・前提・提出物・評価の基準）・行き先（要望 `RQ` / 対象外と理由 / 問合せ `INQ`）（§4.5） | `RFP-NNN` | `req-elicitor` |
| 入力の整理表 | 取り込んだ発言・チケットを要望・課題・決定・質問・前提に分けた一覧と出典（§4.5） | — | `req-elicitor` |
| 要望一覧 | 要望・出典・要望を出した人（記号か役割。N50）・扱い（要件にした／対象外／未決） | `RQ-001` | `req-elicitor` |
| スコープ定義 | 対象・対象外・前提・制約 | — | `scope-analyst` |
| 未決の一覧（プレースホルダ） | 決まっていないこと・決める人・期限・止まるもの | `Q-NN`（本案件の未決事項台帳と同じ形） | `scope-analyst` |
| 問合せ一覧 | 顧客に聞くこと: 出典・種類・問い・推す案・止まるもの・回答期限・状態・回答と反映先（§4.6）。人が読む形は YAML から Excel を生成する | `INQ-NNN` | リード（候補はメンバー・設計チーム） |
| 用語集（ユビキタス言語） | 用語・定義・文脈・顧客の言い方・使わない言い方・対応するエンティティ（§4.7） | `TM-NNN` | 人が確定する（候補は `req-elicitor`） |
| ステークホルダー一覧・会議体 | 決める人・関心・連絡の頻度 | — | `stakeholder-analyst` |
| WBS・スケジュール | 作業の分解と日程 | WBS 番号（本リポジトリの WBS の拡張スキーマと同じ形） | `scope-analyst`・`pm-planner` |
| 課題・リスク管理表 | 課題とリスク・影響・対応・期限 | `IS-NN`・`RK-NN` | `risk-manager` |
| PJ 計画書 | 目的・体制・日程・会議体・成果物・変更管理 | — | `pm-planner` |
| 業務要件 | 誰の業務を、どう変えたいか: 目的・改善の対象（役割・部署）・As-Is と To-Be の業務フロー（BPMN）・業務の量と場面・管理する指標・業務ルール・システム化の範囲・業務の継続など（項目は §4.8 の表） | 業務要件 `BR-NNN`・業務 `BP-NN` | `biz-analyst` |
| 機能要件（システム要件） | 業務要件を実現する機能・画面・帳票・情報（データ）・外部 IF。1 行ずつ根拠の業務要件 ID（1 つ以上。多対多）を持つ | 機能 `FN-NNN` | `fr-analyst` |
| 非機能要件（システム要件） | 大項目ごとの要求と目標値。根拠の業務要件 ID を持つ | `NF-NN` | `nfr-analyst` |
| システム構成の全体イメージ・利用技術 | 構成図・ハード・OS・ミドル・ソフトと理由 | — | `system-architect` |
| 見積もり | 工数（WBS ごと）・金額・前提・根拠にした過去案件 | — | `estimator` |

**業務要件 ID・業務 ID・機能 ID は設計チームがそのまま使う**（§5.4 の設計書のつながりの根）。業務要件とシステム要件の分け方は §4.8。

### 4.4 流れ

1. PM が Issue（案件の入力。K7）を立て、Skill `req-team` を起動する
2. `req-elicitor` が RFP と入力を MCP で読み、RFP 項目一覧と整理表を作り、要望一覧にする（§4.5）。**議事録・チャット・チケットの顧客名・個人の名前は hooks H13 で伏せてから読む**（読ませる範囲は未決事項台帳の D-17、RFP を伏せないのは D-19）
3. リードが段階ごとにチームメイトを 3〜5 人立てる（案）: 段 1 は `req-elicitor`・`stakeholder-analyst`・`scope-analyst`（何を作るか）、段 2 は `biz-analyst`・`stakeholder-analyst`・`scope-analyst`（業務要件: 誰の業務を、どう変えるか。顧客の業務の担当と読み合わせる。別の関門にするかは N52）、段 3 は `fr-analyst`・`nfr-analyst`・`system-architect`（システム要件と構成）、段 4 は `pm-planner`・`risk-manager`・`estimator`（計画・リスク・見積もり）。メンバーは互いの出したものを読み、食い違いをメッセージで指摘する
4. `req-reviewer` が 4 観点で採点する。0.85 未満なら 1 回だけ直す（本リポジトリの L2 と同じ決まり）。**要件の段ごとに、リードが問合せ一覧をまとめ、PM が顧客に送る**（§4.6）
5. PM が顧客と読み合わせ、承認したら要件のタグ（`req/v1` など）を打つ。**設計できない粒度の問合せ（止まるものが設計）が未回答のままなら打たない**（PM が仮置きにした分を除く。§4.6）。**承認していない版を設計チームは読まない**

### 4.5 入力の取り込み — RFP・議事録・チャット・チケット

**顧客の RFP・チャット・議事録・チケットは、人が貼り付けるのではなく MCP（または API）で取ってくる。** 取ってきた中身を整理するところまで要件定義チームが受け持つ（`req-elicitor` と Skill `req-extract`）。

| 入力 | 取り方の候補 | 2026-12-19 に公式で確かめたこと |
|---|---|---|
| チケット（Backlog） | Backlog MCP Server（ヌーラボ） | Backlog の API を使う MCP サーバー。API キーで動く。課題の作成・更新・削除の道具も持つ（README） |
| チケット（Jira・Confluence） | Atlassian MCP Server | Atlassian の公式。v2 が出ており、2027-03-01 に v1 の利用は v2 の道具に切り替わる |
| チャット（Slack） | Slack MCP Server | Slack の公式。メッセージの検索・取得ができ、送信の道具も持つ。MCP のクライアントはワークスペースの管理者が承認する |
| RFP・資料（SharePoint・OneDrive にある PDF・Word・PowerPoint・Excel） | claude.ai の Microsoft 365 のコネクタ（Anthropic が提供） | Word・Excel・PowerPoint（古い `.doc`・`.xls`・`.ppt` を含む）と PDF を読める。OneNote は読めない。仕事用のアカウントでは、組織の管理者が接続を用意し、Microsoft Entra の全体管理者が承認する。書き込み（ファイルの作成・削除、メールの送信）は管理者が許したときだけ（Claude の公式ドキュメント） |
| RFP（メールの添付などで手元にあるファイル） | Claude Code の Read（PDF）と、Anthropic の公式の Plugin `document-skills`（docx・pdf・pptx・xlsx の Skill） | Read は PDF を読み、10 ページを超えると 1 回 20 ページまでに分けて読む（ページを画像にする poppler が要る）。`document-skills` は Anthropic の skills のリポジトリから Plugin として入れる（README）。Word・PowerPoint・Excel を Markdown に変える道具には Microsoft の MarkItDown もある（README）。RFP は、出す時点で AI を使うことの合意を顧客と取るため伏せない（D-19）。そのため、この経路が hooks H13（MCP の道具だけが対象）を通らなくても構わない |
| 議事録・チャット（Microsoft 365・Teams） | claude.ai の Microsoft 365 のコネクタ。代わりに Microsoft の Work IQ MCP | コネクタは Teams のチャット・チャンネルと**会議の文字起こし**を読める。ただし Microsoft は既定で文字起こしをアプリに読ませないため、Teams の管理者の設定が要る（Claude の公式ドキュメント）。Work IQ MCP は 2026-06-16 に一般提供で、使った分の課金（Microsoft のブログ） |
| チケット（GitHub Issues） | GitHub の MCP か `gh` | 本リポジトリで使っている |

| 経路 | いつ使う | 中身の置き場所 |
|---|---|---|
| **MCP（推す）** | 要件定義チームのセッションで、要る期間・チャンネル・チケット・RFP を都度読む。チームメイトも案件のリポジトリの MCP の設定を読む（公式ドキュメント）。claude.ai のコネクタは、Claude Code に claude.ai のアカウントでログインしていれば自動で使える。**API キーや長期のトークンでのログインでは読み込まれない**（Claude Code の公式ドキュメント）ため、Actions の中では使えず、手元の要件定義のセッション専用になる | リポジトリに原文を置かない。要望一覧・RFP 項目一覧には出典（システム・ID・URL・ページ・取得日時）だけを残す |
| API（定期の取り込み） | 置かない（D-19）。MCP か公式の Plugin・Skill で読めないものが出たら、そのときに考える | — |

**取ってくるときの守り（案。どれも作っていない。確認事項一覧の AI-08-27・AI-08-28）:**

| 守り | 中身 |
|---|---|
| 読むだけ | 投稿・課題の作成・更新・削除・メールの送信・ファイルの変更の道具は、案件のリポジトリの `settings.json` の deny で止める。claude.ai のコネクタは、組織の設定で道具ごとに止められる（`blocked` にすると Claude Code は道具を見せない。公式ドキュメント）。トークンも読み取りの権限に絞る |
| 伏せ字 | 議事録・チャット・チケットについて、MCP の道具の出力を hooks H13（`PostToolUse`）が受け、顧客名・個人の名前・メールアドレス・電話番号を置き換えてから AI に渡す（`updatedToolOutput`。公式ドキュメント）。**個人の名前は、案件の中で同じ人を同じ記号（例: `P-07`）に置き換え、記号と実名の対応表は AI が読めない場所に置く案**（要望を出した人・決めた人を記号で追えるようにするため。役割で書く案もある。どちらにするかと伏せる範囲は N50）。置き換えた値は道具の出力の形に合わせる（合わないと元の出力が渡ることがある）。**置き換わるのは Claude が見る出力だけで、OpenTelemetry のスパンなどの計測は置き換える前の元の出力を記録する**（公式ドキュメント）ため、計測と実行の記録（H11）に元の顧客情報が残らないかを確かめる |
| 読む範囲 | 読むチャンネル・プロジェクト・期間を案件の設定に書き、それ以外は読まない |
| 認証情報 | `.mcp.json` には書かず、環境変数で渡す（`.mcp.json` は環境変数の展開に対応する。公式ドキュメント） |
| 記録 | どの道具で何を何件読んだかを実行の記録に残す（hooks H11） |

**RFP は 1 項目ずつに分ける。** `req-elicitor` が RFP を読み、要求・制約・前提・提出物・評価の基準を 1 項目ずつ `RFP-NNN` にし、出典（ファイル・ページ・スライド・シート とセル）を付ける。表・結合したセル・画像の中の文字は読み落としやすいので、項目の数をページごとに人が見る（確認事項一覧の AI-08-33）。**RFP の全項目が、要望・対象外（理由つき）・問合せのどれかに入っていることをプログラムで確かめる**（`spec-check`。§9.4）。原本はリポジトリに置かず、案件の SharePoint などに置く（D-17）。

**整理は `req-elicitor` が行う。** 取ってきた発言・チケットを次の順で整理し、入力の整理表と要望一覧にする。

1. 同じ話をまとめる（チャットと議事録とチケットで重なるもの）
2. 種類に分ける: 要望・課題・決定・質問・前提
3. 出典（システム・ID・URL・取得日時）を付ける
4. 言い方の割れと、決まっていないことを分ける。決まっていないことは `scope-analyst` のプレースホルダへ、顧客に聞くことは問合せの候補としてリードへ回す（§4.6）
5. 決定は決定の記録へ回す（誰がいつ決めたかを出典から引く。人は記号か役割で書く）

### 4.6 問合せ一覧 — 明確でない要件・設計できない粒度を顧客に聞く

**要件が明確でないものと、設計できない粒度の記載は、推測で埋めずに問合せ一覧にして顧客に聞く。** 候補はプログラムと AI が出し、問いの形に直すのはリード、送るのは PM だ。

| 項目 | 中身 |
|---|---|
| ID | `INQ-NNN` |
| 出典 | どこから出た問いか（`RFP-NNN`・`RQ`・`FN`・`NF`、設計チームからなら設計書の ID） |
| 種類 | 不明確（言葉の意味が割れる）・粒度の不足（設計に要る項目が無い）・矛盾（RFP の中、RFP と議事録）・抜け（RFP に無いが要る） |
| 問い | 顧客が「はい・いいえ」か選択肢で答えられる形にし、こちらの推す案を添える |
| 止まるもの | 答えが無いと止まる要件の ID と段（要件 / 設計 / 見積もり） |
| 回答期限 | 止まるものの予定から逆算する |
| 状態 | 下書き → 送付済み → 回答済み → 反映済み。答えが来ないまま進めるときは「仮置き」（PM が前提として書き、リスク `RK` を立てる） |
| 回答と反映先 | 回答の出典（回答の Excel・議事録・メール）と、反映した要件の ID |

**候補の見つけ方。** 機械で見つけられるものはプログラムで拾い、意味の判断だけを AI に任せる。

| 見つけ方 | 誰が | 中身（案） |
|---|---|---|
| 設計に要る項目の欠け | プログラム（`spec-check` の要件の検査） | 要件の種類ごとに設計に要る項目を決め、空なら候補にする。機能: 入力・出力・業務ルール・件数と頻度・権限・例外。帳票: 項目・出す契機・様式。外部 IF: 相手・方式・頻度・項目。非機能: 目標値と測り方 |
| 曖昧な言葉 | プログラム | 「適切に」「柔軟に」「迅速に」「など」「等」「必要に応じて」「随時」「容易に」のような言葉の辞書で拾う。辞書は案件ごとに育てる。拾うのは候補までで、問いにするかは AI と人が決める |
| 意味の割れ・矛盾・抜け | 各メンバーと `req-reviewer`（設計できる粒度の観点） | RFP と議事録の食い違い、RFP に無いが業務上要るものを候補にする |
| 設計できない | 設計チーム | 設計チームは顧客に直接聞かない。設計のリード（設計の担当）が候補を要件定義のリードに回し、回答を反映した要件の版（`req/vN+1`）を読む |

**回し方。**

1. メンバー・設計チームが候補を出し、リードが重なりをまとめて問いの形に直す
2. PM が確かめて顧客に送る。人が読む形は、問合せ一覧の YAML から Excel を生成する（送るのは人。コネクタのメールの送信は止めておく）
3. 回答を取り込む。顧客が Excel に書いて返したものは RFP と同じく読み、会議で答えたものは議事録から取る（§4.5）
4. `req-elicitor` が回答を要件に反映し、状態を反映済みにする。決まったことは決定の記録にも残す
5. 要件のタグを打つ前に、止まるものが設計の問合せが未回答で残っていないことを確かめる。**タグは人が手で打たず、PM が起動する workflow（`req-release`）が `spec-check` の要件の検査を通したときだけ打つ。** 人の手の push でタグを作れないよう、タグのルールセットで workflow の GitHub App だけを例外にする（GitHub のルールセットはタグにも効き、例外に GitHub App を指定できる。公式ドキュメント）。未回答が残っていれば打たない（仮置きにした分を除く）

**問合せ一覧は既定で Excel にし、顧客の指定があればその形式で対応する。やり取りは AI からも見られるようにする**（未決事項台帳の D-18）。置き場所の具体（GitHub で管理する / SharePoint を OneDrive で同期する など）は案件ごとに決める。回答期限の既定は決めていない。

### 4.7 用語集（ユビキタス言語） — 言葉の意味は人が決め、AI はそれに従う

**用語の意味は人（PM と業務の担当）が取りまとめて決め、AI は決まった用語だけで要件・Gherkin・設計の YAML を書く。** 顧客にも承認してもらうかは N51 で決める。 AI は、顧客の言い方と用語のずれを見つけて候補に上げるところまでを受け持ち、意味を決めない。

ユビキタス言語は、Eric Evans がドメイン駆動設計で使った言葉で、開発者と利用者のあいだで共通の厳密な言葉を作ることを指す。ソフトウェアのモデルに基づかせ、理解が深まるにつれて育てる。業務の専門家は伝わりにくい言葉に異を唱え、開発者は設計を誤らせる曖昧さや食い違いに目を光らせる（Fowler が引く Evans の言葉。[Martin Fowler「Ubiquitous Language」](https://martinfowler.com/bliki/UbiquitousLanguage.html)。Evans の原著は読んでいない。確認事項一覧の AI-08-36）。本書では、この「曖昧さを見つける」側を AI とプログラムに受け持たせる。

**置き場所と形（案）。** アプリのリポジトリの `docs/01-requirements/glossary.yaml` を原本にし、人が読む形（HTML・Excel）は生成する（§9.2）。成果物一覧の B-6「用語集（ユビキタス言語）」にあたる。初めは共通の知識の K1（業務用語）から引き、案件で決めた用語は案件のリポジトリに置く。共通へ戻すかは N51。

| 項目 | 中身 |
|---|---|
| ID | `TM-NNN` |
| 用語 | 要件・Gherkin・設計で使う言い方（1 つに決める） |
| 定義 | 何を指し、何を指さないか。数えられるもの（いつ発生し、いつ終わるか）まで書く |
| 文脈 | どの業務（`BP-NN`）での意味か。同じ言葉が業務によって意味を変えるなら、文脈ごとに別の行にする |
| 顧客の言い方 | 顧客が使う別の言い方。見つけたら用語に寄せる |
| 使わない言い方 | 紛らわしいので仕様書に書かない言い方 |
| 対応するもの | エンティティ・項目・状態の名前（設計の YAML の `entities/`、共通の知識の K3） |
| 例 | 当てはまる例と、当てはまらない例 |
| 出典 | 決めた根拠（`RFP-NNN`・議事録・`INQ-NNN` の回答） |
| 状態 | 候補 → 確定（確定にするのは人） |

**人と AI とプログラムの受け持ち。**

| 誰が | やること |
|---|---|
| 人（PM と業務の担当） | 用語を確定する。定義・文脈・使わない言い方を決める。**`glossary.yaml` を変える PR は PM か業務の担当の承認を必須にする**（CODEOWNERS。§9.4）。CODEOWNERS はファイル単位なので、`req-elicitor` が候補を足すだけの PR にも承認が要る。顧客にも承認してもらうかは N51 |
| `req-elicitor` | RFP・議事録を読むとき、顧客の言葉を用語に当てる。用語集に無い言葉・顧客の言い方が割れる言葉は、出典を付けて**候補**として足す。意味が分からないものは問合せ一覧へ（種類「不明確」。§4.6） |
| 要件定義・設計の各メンバー | 確定した用語だけで書く（Gherkin の決まりは [インプリメント設計「BDD のループ」](09-bdd-loop.md) §3.2 の 4）。新しい言葉が要るときは自分で定義せず、候補として要件定義のリードに回す |
| `req-reviewer` | 観点「顧客の言葉との対応」で、言い換えによって意味が変わっていないかを用語集に当てて見る |
| プログラム（`spec-check` の用語の検査） | 要件・Gherkin・設計の YAML に「使わない言い方」「顧客の言い方」が出たら指摘する。用語の「対応するもの」と設計の YAML のエンティティ名がずれたら指摘する。候補のままの用語を使った要件が残っていたら、要件のタグ（`req/vN`）を打たない。検査するのは要件・Gherkin・設計の YAML の本文の項目で、顧客の言葉をそのまま写す RFP 項目一覧の本文・要望の原文・問合せの問いと回答は対象外にする。止めるか警告にとどめるかは N51（案。作っていない。確認事項一覧の AI-08-37） |

実装チームは、アプリのリポジトリの CLAUDE.md から用語集へのリンクをたどり（§8.2）、テーブル・クラスの名前を「対応するもの」に合わせる。

[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) §5 の検査 V7（表・列の名前が業務用語集にあるか）は、製品の共通の知識 K1 に対する検査だ。本節の用語の検査は、案件の用語集に対する検査になる。

### 4.8 業務要件とシステム要件を分ける

**要件定義書一式の中身は、業務要件とシステム要件に分ける。** 業務要件では「誰の、どの業務を、どう変えたいか」を決める。システム要件では、それをシステムの機能要件と非機能要件として整理する。システム要件の 1 行ずつに、根拠になる業務要件の ID を持たせる。

公的な手引きも、この順で分けている。

| 手引き | 分け方 |
|---|---|
| デジタル庁「デジタル・ガバメント推進標準ガイドライン 実践ガイドブック」（DS-120、2026-06-12） | 要件定義は業務要件・機能要件・非機能要件の 3 種類（第 3 編第 5 章 Step.1）。業務要件は、業務フローや、業務をいつ・どういう役割の職員が行うのかといった業務の姿そのもので、実際に業務を行う人の視点に立たないと定義できない（第 3 編第 4 章 Step.7）。**業務要件定義書は発注者が作るもので、初案を事業者が作るかどうかなど作業の役割を調達仕様書に明示する**（同じ Step.7 のコラム）。機能要件と非機能要件は、既に定めた業務要件を満たすために情報システムに求める要件（第 3 編第 5 章 Step.5・Step.6） |
| デジタル庁「要件定義書標準テンプレート」（DS-120 の各種テンプレート、2026-07-15 更新） | 章が「業務要件定義」「機能要件定義」「非機能要件定義」の 3 つ。業務要件定義の節は、業務実施手順（業務範囲・業務フロー・業務の実施に必要な体制・入出力情報項目及び取扱量・管理対象情報一覧）・業務の規模・業務実施の時期・時間・業務の実施場所等・業務観点で管理すべき指標・情報システム化の範囲・業務の継続の方針等・情報セキュリティ対策の方針等 |
| IPA「ユーザのための要件定義ガイド 第 2 版」（2019）の解説資料（2020） | ビジネス要求定義（BR）とシステム化要求定義（SR）に分ける。BR では経営や業務に貢献する要求を見極め、要求を実現する新しい業務を作り上げる。SR では要求仕様を抜け・漏れ・あいまいなくシステム開発につなげる（資料の 27 枚目）。WBS の例も「ビジネス要件」と「システム要件」に分けて作業を並べる（49・50 枚目） |

手引きで確かめた範囲は確認事項一覧の AI-08-38。

| | 業務要件 | システム要件 |
|---|---|---|
| 問い | 誰の、どの業務を、どう変えたいか（PJ で達成したいこと・改善したいこと） | 業務要件を、システムの機能と非機能でどう実現するか |
| 書く中身 | 下の表 | 機能要件は、機能・画面・帳票・情報（データ）・外部 IF の 5 つ（DS-120 第 3 編第 5 章 Step.5）。非機能要件は、本書では IPA の非機能要求グレードの大項目で書く（DS-120 の 2026 年版は、目次では「ユーザビリティ及びアクセシビリティ」から「保守」までの 18 項目で「データマネジメント」が加わったが、本文は「17 個の内容（A～Q まで）」のままで食い違っている） |
| 書くメンバー | `biz-analyst` | 機能は `fr-analyst`、非機能は `nfr-analyst`（構成と利用技術は `system-architect`） |
| ID | 業務要件 `BR-NNN`・業務フロー `BP-NN` | 機能 `FN-NNN`・非機能 `NF-NN` |
| 定義できる人 | 業務を行う当事者。DS-120 は業務要件定義書を発注者が作るものとし、初案を事業者が作るかを調達仕様書に明示せよとする。本書の案では、`biz-analyst` が RFP・議事録から原案を書き、顧客の業務の担当が読み合わせで確かめる。原案を当社が書くことは契約（調達仕様）に書いておく前提（誰が書き誰が確定するかは N52） | 要件定義チームが書き、顧客と読み合わせる |

**業務要件の項目（案）。**

| 項目 | 中身 | 拠りどころ |
|---|---|---|
| 目的 | PJ で達成したいこと・改善したいこと。経営の目標とのつながり | IPA の WBS の例（KGI・KPI の作成） |
| 改善の対象（誰の業務か） | 業務を行う人の役割・部署・人数。ステークホルダー一覧の誰にあたるか | DS-120（業務をどういう役割の職員が行うか）・要件定義書標準テンプレート（業務の実施に必要な体制） |
| 今の業務と困りごと | As-Is の業務フローと、問題・改善したい点 | IPA の WBS の例（As-Is 業務フロー・業務改善要求） |
| あるべき業務 | To-Be の業務フロー（BPMN）と、変わる点（Before / After） | DS-120（新しい業務実施手順）・IPA の WBS の例（To-Be 業務フロー・現新比較表） |
| 業務の量と場面 | 規模（件数・人数）・時期と時間・場所・入出力の情報とその量 | DS-120・要件定義書標準テンプレート（入出力情報項目及び取扱量） |
| 管理する指標 | 改善できたかを測る指標と目標値 | DS-120（目標として管理すべき指標） |
| 業務ルール | 計算・判定・例外の決まり | 筆者の案（確認事項一覧の AI-08-39） |
| システム化の範囲 | 業務の段ごとに、システムでやるか・人がやるか・対象外か。例外の業務の扱い | DS-120（システム化の範囲）・IPA の WBS の例（例外業務のシステム化対応範囲） |
| 業務の継続 | システムが止まったときに業務をどう続けるか | 要件定義書標準テンプレート（業務の継続の方針等） |
| 業務用語 | 用語集（§4.7）の用語で書く | IPA の WBS の例（業務用語集の作成） |

業務の量と場面（規模・時期・場所）は、非機能要件（性能・規模・運用）の根拠になる。1 つの業務要件は複数の機能に分かれ、1 つの機能が複数の業務要件に使われることもある（DS-120 第 3 編第 5 章 Step.5）。そのため、業務要件と機能要件の対応は多対多で持つ（機能要件の行に根拠の業務要件 ID を 1 つ以上並べる）。

**つながりの検査（案。`spec-check` の要件の検査に足す。作っていない。確認事項一覧の AI-08-40）。**

| 検査 | 落ちるとき |
|---|---|
| 要望 → 業務要件 | 要望一覧で「要件にした」の行が、どの業務要件にもつながっていない |
| 業務要件 → 誰の業務か | 改善の対象が空か、ステークホルダー一覧に無い |
| 業務要件 → システム要件 | システム化の範囲で「システムでやる」とした業務要件が、どの機能要件・非機能要件にもつながっていない |
| システム要件 → 業務要件 | 根拠の業務要件を持たない機能要件・非機能要件がある（誰の業務も良くしない機能）。ただし、セキュリティ・法令・移行・保守など全体に効く非機能要件は、根拠に `BR-000`（全体）か制約の出典（`RFP-NNN` など）を置けば通す（案） |

**流れ（案）。** 段 2 で `biz-analyst` が業務要件を書き、顧客の業務の担当と読み合わせてから、段 3 でシステム要件に進む（§4.4 の 3）。DS-120 も、業務要件を関係者と共有し、変更の要望を反映してから後の工程へ渡すとしている（第 3 編第 4 章 Step.7）。この読み合わせを要件の承認とは別の関門にするかは N52。

---

## 5. 設計チーム

<!-- diagram:a-31 -->

<svg viewBox="0 0 1180 530" role="img" aria-label="設計チームの構成（案）。入力は承認済みの要件（req/vN）・知識・過去案件の設計・プロダクトの標準。リードは設計の担当と Skill design-team。先に system-architect が C4 のコンテナ図・配置・ADR・諸元を出す。並行して data-architect（エンティティ定義の YAML・ER・CRUD。DDL は生成器が作る）、module-designer（モジュール構成と主要なクラス）、function-designer（機能一覧・機能設計書・バッチ）、ux-designer（画面一覧・遷移図・画面設計書・帳票）、interface-designer（外部 IF・API・データフロー）が書く。そのあと spec-writer が Gherkin のシナリオと詳細の YAML を書き、test-designer が単体テスト仕様（パターン網羅と期待値）を書き、spec-challenger が攻める。リードは Skill trace-check で要件から機能・画面・API・データへの ID のつながりを検査する。担当は特許庁の設計書関連図、C4 モデル、arc42 と、BDD の記事（Cucumber・O'Reilly Radar）から引いた。design-reviewer が 3 観点で採点し、人が承認して仕様書を凍結（タグ spec/vN）し、実装チームへ渡す。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a31m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a31a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a31w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a31g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a31c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">設計チーム — 特許庁の設計書関連図・C4 モデル・arc42、BDD の記事から引いた担当</text>
  <rect x="20" y="112" width="180" height="198" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="133" font-size="13" font-weight="700" fill="var(--text)">入力</text>
  <text x="32" y="152" font-size="10.5" fill="var(--muted)">承認済みの要件</text>
  <text x="32" y="168" font-size="10.5" fill="var(--muted)">（タグ req/vN）</text>
  <text x="32" y="184" font-size="10.5" fill="var(--muted)">知識（K1〜K9）</text>
  <text x="32" y="200" font-size="10.5" fill="var(--muted)">過去案件の設計</text>
  <text x="32" y="216" font-size="10.5" fill="var(--muted)">プロダクトの標準</text>
  <rect x="240" y="44" width="600" height="54" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="252" y="65" font-size="13" font-weight="700" fill="var(--text)">リード: 設計の担当 + Skill design-team</text>
  <text x="252" y="84" font-size="10.5" fill="var(--muted)">要件の版を固定して読む。割り振り、ID のつながりを検査する（Skill trace-check）</text>
  <rect x="240" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="240" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="252" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">system-architect</text>
  <text x="252" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">アーキテクチャと諸元</text>
  <text x="252" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">C4 のコンテナ図・配置・ADR</text>
  <text x="252" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">C4・arc42（横断の概念）</text>
  <circle cx="416" cy="127" r="9" fill="var(--accent2)"/><text x="416" y="130.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">1</text>
  <rect x="445" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="445" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="457" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">data-architect</text>
  <text x="457" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">データ設計</text>
  <text x="457" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">エンティティ定義の YAML・ER・CRUD</text>
  <text x="457" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">特許庁: エンティティ一覧・定義</text>
  <circle cx="621" cy="127" r="9" fill="var(--accent2)"/><text x="621" y="130.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="650" y="112" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.4"/>
  <rect x="650" y="120" width="3.5" height="68" rx="1.5" fill="var(--accent2)"/>
  <text x="662" y="131" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">module-designer</text>
  <text x="662" y="149" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">モジュール構成とクラス</text>
  <text x="662" y="166" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">層・依存の向き・主要なクラス</text>
  <text x="662" y="184" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">arc42: ビルディングブロック</text>
  <circle cx="826" cy="127" r="9" fill="var(--accent2)"/><text x="826" y="130.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="240" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--text) 6%,var(--bg2))" stroke="var(--text)" stroke-width="1.4"/>
  <rect x="240" y="214" width="3.5" height="68" rx="1.5" fill="var(--text)"/>
  <text x="252" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">function-designer</text>
  <text x="252" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">機能とバッチ</text>
  <text x="252" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能一覧・機能設計書・バッチ</text>
  <text x="252" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">特許庁: 機能一覧・バッチ一覧</text>
  <circle cx="416" cy="221" r="9" fill="var(--text)"/><text x="416" y="224.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="445" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--text) 6%,var(--bg2))" stroke="var(--text)" stroke-width="1.4"/>
  <rect x="445" y="214" width="3.5" height="68" rx="1.5" fill="var(--text)"/>
  <text x="457" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">ux-designer</text>
  <text x="457" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">画面と帳票（UI/UX）</text>
  <text x="457" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">画面一覧・遷移図・画面設計書</text>
  <text x="457" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">特許庁: 画面一覧・遷移図</text>
  <circle cx="621" cy="221" r="9" fill="var(--text)"/><text x="621" y="224.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="650" y="206" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--text) 6%,var(--bg2))" stroke="var(--text)" stroke-width="1.4"/>
  <rect x="650" y="214" width="3.5" height="68" rx="1.5" fill="var(--text)"/>
  <text x="662" y="225" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">interface-designer</text>
  <text x="662" y="243" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">IF と API・入出力</text>
  <text x="662" y="260" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">外部 IF・API・データフロー</text>
  <text x="662" y="278" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">特許庁: 外部 IF・サービス IF</text>
  <circle cx="826" cy="221" r="9" fill="var(--text)"/><text x="826" y="224.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">2</text>
  <rect x="240" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="240" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="252" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">spec-writer</text>
  <text x="252" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">AI 用の設計書</text>
  <text x="252" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">Gherkin のシナリオと詳細 YAML</text>
  <text x="252" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">BDD（発見・定式化・自動化）</text>
  <circle cx="416" cy="315" r="9" fill="var(--accent)"/><text x="416" y="318.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">3</text>
  <rect x="445" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="445" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="457" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">test-designer</text>
  <text x="457" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">単体テスト仕様</text>
  <text x="457" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">パターン網羅と期待値（UT）</text>
  <text x="457" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">同値・境界値・決定表・状態遷移</text>
  <circle cx="621" cy="315" r="9" fill="var(--accent)"/><text x="621" y="318.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">3</text>
  <rect x="650" y="300" width="190" height="84" rx="8" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="650" y="308" width="3.5" height="68" rx="1.5" fill="var(--accent)"/>
  <text x="662" y="319" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">spec-challenger</text>
  <text x="662" y="337" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">仕様を攻める</text>
  <text x="662" y="354" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">抜け・矛盾・テストできない書き方</text>
  <text x="662" y="372" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent)">O'Reilly: 下書き → 攻める → 人</text>
  <circle cx="826" cy="315" r="9" fill="var(--accent)"/><text x="826" y="318.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--bg)">3</text>
  <path d="M200,196 L236,196" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a31m)"/>
  <path d="M540,98 L540,108" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a31m)"/>
  <rect x="240" y="410" width="600" height="54" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="252" y="431" font-size="13" font-weight="700" fill="var(--text)">design-reviewer ×3（新しい文脈で採点）</text>
  <text x="252" y="450" font-size="10.5" fill="var(--muted)">データ・セキュリティ・テストのしやすさの観点。0.85 未満なら 1 回だけ直す</text>
  <path d="M540,394 L540,406" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a31m)"/>
  <rect x="880" y="44" width="280" height="264" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="892" y="65" font-size="13" font-weight="700" fill="var(--text)">出すもの</text>
  <text x="892" y="84" font-size="10.5" fill="var(--muted)">docs/02-design/（人が読む・YAML が原本）</text>
  <text x="892" y="100" font-size="10.5" fill="var(--muted)">  機能一覧・機能設計書（FN）・バッチ（BT）</text>
  <text x="892" y="116" font-size="10.5" fill="var(--muted)">  画面一覧・遷移図・画面設計書（SC）・帳票</text>
  <text x="892" y="132" font-size="10.5" fill="var(--muted)">  外部 IF（IF）・API（API）・データフロー</text>
  <text x="892" y="148" font-size="10.5" fill="var(--muted)">  エンティティ・ER・CRUD マトリックス</text>
  <text x="892" y="164" font-size="10.5" fill="var(--muted)">  アーキテクチャ・ADR・諸元</text>
  <text x="892" y="180" font-size="10.5" fill="var(--muted)">  モジュール構成・クラス（MD）</text>
  <text x="892" y="196" font-size="10.5" fill="var(--muted)">specs/（AI 用の設計書）</text>
  <text x="892" y="212" font-size="10.5" fill="var(--muted)">  features/ … Gherkin（要件 ID のタグ）</text>
  <text x="892" y="228" font-size="10.5" fill="var(--muted)">  design/ … 画面・API・データ・ルール</text>
  <text x="892" y="244" font-size="10.5" fill="var(--muted)">  unit/ … 単体テスト仕様（UT）</text>
  <path d="M840,250 L876,250" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a31m)"/>
  <path d="M1020,308 L1020,318" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a31w)"/>
  <rect x="880" y="322" width="280" height="70" rx="10" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="1020.0" y="346.0" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">設計の承認（人）</text>
  <text x="1020.0" y="361.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">設計の担当・PM・業務の担当</text>
  <text x="1020.0" y="376.0" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">仕様書を凍結 → タグ spec/vN</text>
  <path d="M1020,392 L1020,420" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a31w)"/>
  <text x="1020" y="438" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">実装チームへ（spec/vN を読む）</text>
  <text x="20" y="494" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">番号は書く順: 1 を先に出し（ほかの前提）、2 は並行、3 は 2 のあとで書く。青 = 構造とデータ、無彩色 = 機能・画面・IF、緑 = AI 用の設計書。点線 = 採点だけするレビュアー</text>
  <text x="20" y="514" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">クラス設計は、モジュールの境界・依存の向き・業務の言葉と対応する主要なクラスまでを設計で決め、細かいクラス図はコードから生成して検査に使う（案）</text>
</svg>

<!-- /diagram:a-31 -->

### 5.1 設計書の種類を何から引いたか

| 出典 | 引いたもの |
|---|---|
| 特許庁「システム構築の各工程における成果物」の設計書関連図（様式案 1） | 業務フロー図 → 機能一覧 → 機能設計書、画面一覧 → 画面遷移図 → 画面設計書、外部インタフェース一覧、サービスインタフェース一覧、バッチ一覧、CRUD マトリックス、エンティティ一覧 → エンティティ定義書、概念 ER 図。**設計書どうしを ID（主キー・外部キー）でつなぐ**考え方 |
| C4 モデル（Simon Brown） | ソフトウェアシステム → コンテナ → コンポーネント → コードの 4 段の抽象と、それぞれの図（システムコンテキスト・コンテナ・コンポーネント・コード）、配置図 |
| arc42（12 章） | 導入と目標・制約・コンテキスト・解決の方針・**ビルディングブロック（ソースコードの構造とモジュール分割）**・実行時の動き・配置・横断的な概念・決定（ADR）・品質の要求・リスク・用語 |

様式案は特許庁自身が「様式や関連性を規定するものではない」と断っている。**本書は ID でつなぐ考え方を借り、項目は GrowthNow の台帳（K3）に合わせる。**

### 5.2 メンバー

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| リード（設計の担当のセッション + Skill `design-team`） | 要件の版を固定して読み、割り振り、設計書のつながり（§5.4）を検査する | 無し |
| `function-designer` | 機能一覧・機能設計書（入力・処理・出力）・バッチ一覧 | 無し |
| `ux-designer` | 画面一覧・画面遷移図・画面設計書（レイアウト・項目・動き）・帳票・UI の標準（[インプリメント設計「プロダクトの標準」](05-product-standards.md)） | `frontend-developer` の一部 |
| `interface-designer` | 外部 IF 一覧・IF 定義（方向・方式・頻度・項目）・API 一覧（サービス IF）・**データの入出力**（データフロー） | 無し |
| `data-architect` | データ設計: エンティティ一覧・定義・ER 図・CRUD マトリックス。台帳の差分（エンティティ定義の YAML）として出し、DDL は生成器が作る（§5.6。[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) の `model-gen`） | あり |
| `system-architect` | アーキテクチャ: C4 のコンテキスト・コンテナ図、配置、横断的な概念（認証・ログ・テナント）、ADR、**諸元**（件数・データ量・性能の目標とサイジング）、**技術スタックの確定**（要件定義の案を設計に合わせて確定する。D-21） | あり |
| `module-designer` | **モジュール構成**（C4 のコンポーネント・arc42 のビルディングブロック。層・パッケージ・依存の向き）と**クラス設計**（集約・エンティティ・値オブジェクトなど主要なドメインのクラス） | 無し |
| `spec-writer` | AI 用の設計書: Gherkin のシナリオと詳細の YAML（BDD の担当。出典は Cucumber と O'Reilly Radar。[インプリメント設計「BDD のループ」](09-bdd-loop.md) §3） | 無し |
| `test-designer` | **単体テスト仕様**: 詳細の YAML から単体テストのパターン（同値・境界値・決定表・状態遷移・エラー・権限・組み合わせ）と期待値を書く（§5.7） | `qa-lead` を直して使う |
| `spec-challenger` | 仕様の案を別の役割で攻める: 抜け・矛盾・テストできない書き方・要件 ID との対応漏れ。単体テスト仕様の抜けも攻める | 無し |
| `design-reviewer`（観点ごとに 3 つ） | データ・セキュリティ・テストのしやすさの観点で採点する | `/company-erp` の L2 と同じ形 |

**クラス設計の扱い（案）**: 細かいクラス図を設計書として先に書くと、AI がコードを書いた時点で食い違う。**設計で決めるのはモジュールの境界・依存の向き・主要なドメインのクラス（業務の言葉と対応するもの）まで**とし、細かいクラス図はコードから生成して、決まりに合っているかの検査に使う。

`spec-writer` と `spec-challenger` を分けたのは、O'Reilly Radar の記事が「AI が下書きし、別の AI が攻めてレビューし、人が承認した仕様」を勧めているためだ（§13）。

### 5.3 出すもの（基本設計書一式と AI 用の設計書）

置き場所は `docs/02-design/`（人が読む設計書）と `specs/`（AI 用の設計書）。**人が読む設計書も YAML を原本にし、人が読む形（HTML と M365 の Word・Excel・PowerPoint）はそこから生成する**（[インプリメント設計「ドキュメント生成」](06-docs-generation.md)。いまの変換は Markdown を原本にしているため、YAML からの生成は足す必要がある。確認事項一覧の AI-08-20）。AI が実装で読む本体は Gherkin で、YAML は Gherkin に書かない細部（画面の項目・API の入出力・データ・ルール）を補う中間点だ。

| 出すもの | 中身 | ID | 書くメンバー |
|---|---|---|---|
| 機能一覧・機能設計書 | 機能・入力・処理・出力・業務ルール | `FN-NNN`（要件から引き継ぐ） | `function-designer` |
| バッチ一覧 | 起動・周期・入出力 | `BT-NN` | `function-designer` |
| 画面一覧・画面遷移図・画面設計書 | 画面・遷移・レイアウト・項目・入力チェック | `SC-NNN` | `ux-designer` |
| 帳票一覧・帳票設計書 | 帳票・項目・出力の契機 | `RP-NN` | `ux-designer` |
| 外部 IF 一覧・IF 定義 | 相手・方向・方式・頻度・項目 | `IF-NN` | `interface-designer` |
| API 一覧・API 定義 | エンドポイント・入出力・エラー（OpenAPI） | `API-NNN` | `interface-designer` |
| データフロー（データの入出力） | どこから入り、どこへ出るか | — | `interface-designer` |
| エンティティ一覧・定義・ER 図・CRUD マトリックス | 台帳の差分・属性・型・制約・機能との CRUD。DDL とマイグレーションは YAML から生成する（§5.6） | エンティティ ID（台帳 K3） | `data-architect` |
| アーキテクチャ | C4 のコンテキスト・コンテナ図、配置、横断的な概念、ADR | `ADR-NNN` | `system-architect` |
| 諸元 | 件数・データ量・同時接続・応答時間の目標とサイジング | — | `system-architect` |
| モジュール構成・クラス設計 | 層・パッケージ・依存の向き・主要なドメインのクラス | `MD-NN` | `module-designer` |
| **AI 用の設計書** | Gherkin のシナリオ（`specs/features/`）と詳細の YAML（`specs/design/`） | シナリオに要件 ID のタグ | `spec-writer` |
| **単体テスト仕様** | 単体テストのパターン（網羅）と入力・期待値（`specs/unit/`。§5.7） | `UT-NNN` | `test-designer` |

### 5.4 設計書のつながりを ID で検査する

<!-- diagram:a-29 -->

<svg viewBox="0 0 1180 496" role="img" aria-label="設計書のつながり（案）。要望一覧（RQ）と業務要件・業務フロー（BR・BP）から機能一覧（FN）がつながり、機能 ID を画面一覧・画面設計書（SC）、API 一覧・定義、バッチ一覧（BT）、外部 IF 一覧（IF）が外部キーで持つ。CRUD マトリックスが機能とエンティティ（台帳 K3）をつなぎ、画面の項目と IF の項目はエンティティの属性を指す。シナリオ（*.feature）は要件 ID のタグで要望と機能を指し、テストと結果はシナリオを指す。trace-check の検査は、要望が業務要件を通じて機能につながらない・機能に画面や API が無い・項目が属性に無い・要件にシナリオが無いを見つける。特許庁の設計書関連図（様式案 1）の考え方を借りた。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a29m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a29a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a29w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a29g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a29c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">設計書のつながり — 一覧は 1 行を ID で特定し、ほかの設計書はその ID を外部キーで持つ</text>
  <rect x="20" y="60" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.5"/>
  <rect x="20" y="60" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent) 18%,var(--bg2))"/>
  <text x="30" y="77" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">要望一覧（要件定義）</text>
  <text x="30" y="100" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">RQ-001 要望・出典</text>
  <text x="30" y="116" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">扱い（要件にした／対象外）</text>
  <rect x="20" y="190" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.5"/>
  <rect x="20" y="190" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent) 18%,var(--bg2))"/>
  <text x="30" y="207" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">業務要件・業務フロー</text>
  <text x="30" y="230" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">BR-NNN 業務要件・BP-NN</text>
  <text x="30" y="246" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">要望 ID（FK）・誰の業務か</text>
  <rect x="270" y="120" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="270" y="120" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="280" y="137" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">機能一覧</text>
  <text x="280" y="160" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">FN-NNN 機能</text>
  <text x="280" y="176" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">業務要件 ID（多対多）・要望 ID（FK）</text>
  <rect x="520" y="48" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="520" y="48" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="530" y="65" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">画面一覧・画面設計書</text>
  <text x="530" y="88" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">SC-NNN 画面</text>
  <text x="530" y="104" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能 ID（FK）・画面の項目</text>
  <rect x="520" y="140" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="520" y="140" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="530" y="157" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">API 一覧・API 定義</text>
  <text x="530" y="180" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">API-NNN エンドポイント</text>
  <text x="530" y="196" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能 ID（FK）・入出力の項目</text>
  <rect x="520" y="232" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="520" y="232" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="530" y="249" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">バッチ一覧</text>
  <text x="530" y="272" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">BT-NN バッチ</text>
  <text x="530" y="288" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能 ID（FK）・入出力</text>
  <rect x="770" y="140" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.5"/>
  <rect x="770" y="140" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--ok) 18%,var(--bg2))"/>
  <text x="780" y="157" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">CRUD マトリックス</text>
  <text x="780" y="180" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">機能 ID × エンティティ ID</text>
  <text x="780" y="196" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">C / R / U / D</text>
  <rect x="770" y="262" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.5"/>
  <rect x="770" y="262" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--accent2) 18%,var(--bg2))"/>
  <text x="780" y="279" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">外部 IF 一覧・IF 定義</text>
  <text x="780" y="302" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">IF-NN 相手・方向・方式</text>
  <text x="780" y="318" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">機能 ID（FK）・項目の行き先</text>
  <rect x="970" y="60" width="190" height="60" rx="7" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.5"/>
  <rect x="970" y="60" width="190" height="24" rx="7" fill="color-mix(in srgb,var(--ok) 18%,var(--bg2))"/>
  <text x="980" y="77" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">エンティティ一覧・定義</text>
  <text x="980" y="100" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">エンティティ ID（台帳 K3）</text>
  <text x="980" y="116" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">属性・型・制約</text>
  <rect x="270" y="350" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.5"/>
  <rect x="270" y="350" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))"/>
  <text x="280" y="367" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">シナリオ（*.feature）</text>
  <text x="280" y="390" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">Scenario（要件 ID のタグ）</text>
  <text x="280" y="406" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">@RQ・@FN（FK）</text>
  <rect x="520" y="350" width="200" height="60" rx="7" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.5"/>
  <rect x="520" y="350" width="200" height="24" rx="7" fill="color-mix(in srgb,var(--warn) 18%,var(--bg2))"/>
  <text x="530" y="367" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">テストと結果</text>
  <text x="530" y="390" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">テスト（tests/）</text>
  <text x="530" y="406" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">シナリオ（FK）・結果</text>
  <path d="M120,190 L120,124" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M270,160 L224,100" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M270,175 L224,225" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M520,80 L474,150" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M520,170 L474,170" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M520,260 L474,190" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M770,172 L724,172" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a29m)"/>
  <path d="M970,172 L970,124" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#a29g)"/>
  <path d="M970,124 H974" stroke="none"/>
  <path d="M870,140 L966,100" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#a29g)"/>
  <path d="M870,262 L870,212" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#a29g)"/>
  <text x="878" y="242" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--ok)">項目の行き先</text>
  <path d="M720,64 L966,76" fill="none" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a29g)"/>
  <text x="845" y="60" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">画面の項目 = 属性</text>
  <path d="M370,350 L370,172" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a29w)"/>
  <path d="M270,392 L240,392 L240,84 L224,84" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a29w)"/>
  <path d="M520,380 L474,380" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a29w)"/>
  <rect x="770" y="340" width="390" height="112" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="782" y="361" font-size="13" font-weight="700" fill="var(--text)">検査（trace-check の案）</text>
  <text x="782" y="380" font-size="10.5" fill="var(--muted)">要件にした要望が、業務要件を通じて機能につながらない</text>
  <text x="782" y="396" font-size="10.5" fill="var(--muted)">機能に画面・API・バッチのどれもつながっていない</text>
  <text x="782" y="412" font-size="10.5" fill="var(--muted)">画面・API の項目がエンティティの属性に無い</text>
  <text x="782" y="428" font-size="10.5" fill="var(--muted)">要件に受け入れのシナリオが 1 本も無い</text>
  <text x="590" y="480" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">矢印 = 外部キー（矢印の元が、先の ID を持つ）。特許庁の設計書関連図（様式案 1）の考え方を借り、ID は本案件の台帳と要件の ID に合わせた（案）</text>
</svg>

<!-- /diagram:a-29 -->

特許庁の様式案と同じく、**一覧の設計書は 1 行を ID で特定し、ほかの設計書はその ID を外部キーとして持つ**。YAML にしておけば、つながりを機械で検査できる（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) の検査 V1〜V8 に足す案）。

| 検査（案） | 落ちるとき |
|---|---|
| 要件 → 機能 | 要望一覧で「要件にした」の行が、業務要件を通じてどの機能にもつながっていない（業務要件の検査は §4.8） |
| 機能 → 画面・バッチ・API | 機能に、画面・バッチ・API のどれもつながっていない |
| 機能 → エンティティ（CRUD） | 機能が使うエンティティが CRUD マトリックスに無い。誰も作らない（C の無い）エンティティがある |
| 画面・API → エンティティ | 画面の項目・API の項目が、エンティティの属性に無い |
| 外部 IF → エンティティ | IF の項目の行き先が無い |
| 要件 → シナリオ | 機能要件・非機能要件に、受け入れのシナリオ（要件 ID のタグ）が 1 本も無い |

### 5.5 流れ

1. 設計の担当が要件のタグを指定して Skill `design-team` を起動する
2. `system-architect` が先に C4 のコンテナ図と横断的な概念を出す（ほかのメンバーの前提になる）
3. 残りのメンバーが並行して書く。一度に立てるのは 3〜5 人（案）: 段 1 は `data-architect`・`module-designer`・`interface-designer`（データと構造）、段 2 は `function-designer`・`ux-designer`（機能と画面）。食い違いはメッセージで指摘し合う（Agent Teams を使う理由）
4. リードが §5.4 の検査を回し、`spec-writer` が AI 用の設計書を書き、`test-designer` が単体テスト仕様を書き（§5.7）、`spec-challenger` が攻める
5. `design-reviewer` が採点する。人（設計の担当・PM・業務の担当）が承認し、**設計のタグ（`spec/v1` など）を打って仕様書を凍結する**

**設計できない粒度の要件に当たったら、設計チームは推測で埋めずに問合せの候補を要件定義のリードに回す**（§4.6）。

### 5.6 DB の設計から DDL とスキーマのマイグレーションを作る

**詳細の YAML が補うのは、画面・API・データ・ルールの 4 つだ。** Gherkin は振る舞いを書き、項目や型は書かない。API は OpenAPI（YAML で書く。[データの置き場所と管理](../architecture/05-data-future.md) §1.6）、データはエンティティ台帳（K3）の YAML、画面とルールは本書で決める形の YAML で書く。

<!-- diagram:a-35 -->

<svg viewBox="0 0 1180 428" role="img" aria-label="DB の設計から DDL とスキーマのマイグレーションまで（案）。詳細の YAML は、画面は画面定義の YAML、API は OpenAPI、データはエンティティ定義の YAML、ルールは決定表の YAML で書き、振る舞いは Gherkin で書く。data-architect がエンティティ定義の YAML（台帳 K3 の差分）を書き、AI を使わない生成器が db/schema.sql（あるべき姿の DDL）を作る。Actions の db-migrate が PR ごとに差分を取り、次の版のマイグレーションを db/migrations/ に足して検査する（破壊的な変更・データ次第で失敗する変更・後方互換の崩れ・長いロック）。YAML と版はデータスチュワードが承認し（破壊的な変更はラベルで示す）、release の前に deploy-db が ECS の 1 回実行タスクで Aurora に当てる。名前の変更（YAML の renamed_from）とデータの移し替え（db/data/ に人が書く）は差分から作れない。道具は N15 で決める。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a35m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a35a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a35w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a35g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a35c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">DB の設計から DDL とスキーマのマイグレーションまで — AI は YAML だけを書き、DDL と版はプログラムと Actions が作る</text>
  <rect x="20" y="48" width="210" height="196" rx="9" fill="color-mix(in srgb,var(--text) 6%,var(--bg2))" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="69" font-size="13" font-weight="700" fill="var(--text)">何で起こすか（詳細の YAML）</text>
  <text x="32" y="88" font-size="10.5" fill="var(--muted)">振る舞い → Gherkin</text>
  <text x="32" y="104" font-size="10.5" fill="var(--muted)">画面 → 画面定義の YAML</text>
  <text x="32" y="120" font-size="10.5" fill="var(--muted)">API → OpenAPI</text>
  <text x="32" y="136" font-size="10.5" fill="var(--muted)">データ → エンティティ定義の YAML</text>
  <text x="32" y="152" font-size="10.5" fill="var(--muted)">ルール → 決定表の YAML</text>
  <text x="32" y="168" font-size="10.5" fill="var(--muted)">人が読む形はどれも生成する</text>
  <rect x="260" y="48" width="190" height="96" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="272" y="69" font-size="13" font-weight="700" fill="var(--text)">エンティティ定義</text>
  <text x="272" y="88" font-size="10.5" fill="var(--muted)">YAML（台帳 K3 の差分）</text>
  <text x="272" y="104" font-size="10.5" fill="var(--muted)">data-architect が書く</text>
  <text x="272" y="120" font-size="10.5" fill="var(--muted)">データスチュワードが承認</text>
  <rect x="480" y="48" width="150" height="96" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="492" y="69" font-size="13" font-weight="700" fill="var(--text)">生成器（プログラム）</text>
  <text x="492" y="88" font-size="10.5" fill="var(--muted)">AI を使わない</text>
  <text x="492" y="104" font-size="10.5" fill="var(--muted)">台帳（K3）の版と合わせる</text>
  <text x="492" y="120" font-size="10.5" fill="var(--muted)">テナントの表に RLS の</text>
  <text x="492" y="136" font-size="10.5" fill="var(--muted)">ひな形（N1・N16）</text>
  <rect x="660" y="48" width="140" height="96" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="672" y="69" font-size="13" font-weight="700" fill="var(--text)">db/schema.sql</text>
  <text x="672" y="88" font-size="10.5" fill="var(--muted)">あるべき姿の DDL</text>
  <text x="672" y="104" font-size="10.5" fill="var(--muted)">生成物。手で直さない</text>
  <rect x="830" y="48" width="160" height="96" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="842" y="69" font-size="13" font-weight="700" fill="var(--text)">Actions db-migrate</text>
  <text x="842" y="88" font-size="10.5" fill="var(--muted)">PR ごとに差分を取る</text>
  <text x="842" y="104" font-size="10.5" fill="var(--muted)">次の版を PR に足す</text>
  <text x="842" y="120" font-size="10.5" fill="var(--muted)">main を取り込んだら</text>
  <text x="842" y="136" font-size="10.5" fill="var(--muted)">作り直す</text>
  <rect x="1020" y="48" width="140" height="96" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="1032" y="69" font-size="13" font-weight="700" fill="var(--text)">db/migrations</text>
  <text x="1032" y="88" font-size="10.5" fill="var(--muted)">版つきの SQL</text>
  <text x="1032" y="104" font-size="10.5" fill="var(--muted)">マージ後は</text>
  <text x="1032" y="120" font-size="10.5" fill="var(--muted)">直さない</text>
  <path d="M230,96 L256,96" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a35m)"/>
  <path d="M450,96 L476,96" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a35m)"/>
  <path d="M630,96 L656,96" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a35m)"/>
  <path d="M800,96 L826,96" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a35m)"/>
  <path d="M990,96 L1016,96" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a35m)"/>
  <rect x="280" y="176" width="430" height="68" rx="9" fill="color-mix(in srgb,var(--warn) 6%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="292" y="197" font-size="13" font-weight="700" fill="var(--text)">検査（PR に結果を書く）</text>
  <text x="292" y="216" font-size="10.5" fill="var(--muted)">破壊的な変更（表・列の削除）・データ次第で失敗する変更（NOT NULL の追加など）</text>
  <text x="292" y="232" font-size="10.5" fill="var(--muted)">後方互換の崩れ・長いロック。同じ workflow で検査まで終える</text>
  <rect x="740" y="176" width="190" height="68" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="752" y="197" font-size="13" font-weight="700" fill="var(--text)">人の承認</text>
  <text x="752" y="216" font-size="10.5" fill="var(--muted)">データスチュワードが承認</text>
  <text x="752" y="232" font-size="10.5" fill="var(--muted)">破壊的な変更はラベルで示す</text>
  <rect x="960" y="176" width="200" height="68" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="972" y="197" font-size="13" font-weight="700" fill="var(--text)">反映</text>
  <text x="972" y="216" font-size="10.5" fill="var(--muted)">release の前に deploy-db</text>
  <text x="972" y="232" font-size="10.5" fill="var(--muted)">ECS の 1 回実行タスク → Aurora</text>
  <path d="M1090,144 L1090,160 L495,160 L495,172" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a35m)"/>
  <path d="M710,210 L736,210" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a35m)"/>
  <path d="M930,210 L956,210" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a35m)"/>
  <text x="280" y="276" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--muted)">差分から作れないもの（変え方の意図は差分に出ない）</text>
  <rect x="280" y="288" width="290" height="76" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="292" y="309" font-size="13" font-weight="700" fill="var(--text)">名前の変更（表・列）</text>
  <text x="292" y="328" font-size="10.5" fill="var(--muted)">差分では削除と追加に見え、データが消える</text>
  <text x="292" y="344" font-size="10.5" fill="var(--muted)">YAML の renamed_from から生成器が出す</text>
  <rect x="590" y="288" width="280" height="76" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="602" y="309" font-size="13" font-weight="700" fill="var(--text)">データの移し替え</text>
  <text x="602" y="328" font-size="10.5" fill="var(--muted)">空の列を埋める・表を分ける</text>
  <text x="602" y="344" font-size="10.5" fill="var(--muted)">db/data/ に人が書き、版と順番を合わせる</text>
  <rect x="890" y="288" width="270" height="76" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="902" y="309" font-size="13" font-weight="700" fill="var(--text)">道具が扱えないもの</text>
  <text x="902" y="328" font-size="10.5" fill="var(--muted)">RLS のポリシーは Atlas では有償版</text>
  <text x="902" y="344" font-size="10.5" fill="var(--muted)">道具は N15 で決める</text>
  <rect x="20" y="268" width="210" height="96" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="289" font-size="13" font-weight="700" fill="var(--text)">AI（data-architect）</text>
  <text x="32" y="308" font-size="10.5" fill="var(--muted)">YAML を書く・直す</text>
  <text x="32" y="324" font-size="10.5" fill="var(--muted)">DDL とマイグレーションは</text>
  <text x="32" y="340" font-size="10.5" fill="var(--muted)">書かない（hooks H3）</text>
  <text x="590" y="396" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。生成器と db-migrate は作っていない。差分を取る道具の候補は Atlas・sqldef・Alembic（N15）</text>
  <text x="590" y="414" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">台帳を正本にし DDL を台帳から作る方針（AI 駆動開発の将来像 §7.3）を、実装の手順まで下ろしたもの</text>
</svg>

<!-- /diagram:a-35 -->

| 何を | 何で起こすか | そこから作るもの |
|---|---|---|
| 振る舞い | Gherkin（`specs/features/`） | テスト（ステップ定義は `test-writer` が書く） |
| 画面 | 画面定義の YAML（`SC-NNN`） | 人が読む画面設計書 |
| API | OpenAPI（`API-NNN`） | 人が読む API 定義書 |
| データ | エンティティ定義の YAML（台帳 K3 の差分。`specs/design/{業務}/entities/`） | **DDL（`db/schema.sql`）とスキーマのマイグレーション（`db/migrations/`）**、人が読むエンティティ定義書・ER 図 |
| ルール | 決定表の YAML | 人が読む業務ルールの一覧 |

**DB の設計の原本はエンティティ定義の YAML にし、DDL は YAML からプログラム（生成器）で作る。** 台帳を正本にして DDL を台帳から作る方針（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §7.3）を、実装の手順まで下ろしたものだ。**本節のマイグレーションは DB のスキーマの版のことで、§7 の案件の種別（AX のマイグレーション）とは別だ。**生成器は AI を使わないプログラムにする（まだ作っていない。確認事項一覧の AI-08-22・AI-08-23）。同じ YAML から同じ DDL が出るので、AI や人の書き間違いが DDL に入らない。AI（`data-architect`）が書くのは YAML だけだ。

| # | 誰が | 何をする |
|---|---|---|
| 1 | `data-architect` | エンティティ定義の YAML（台帳の差分）を書き、PR を出す。PR には、変わった YAML から生成した HTML（エンティティ定義書・ER 図）のプレビューを `spec-check` が付ける |
| 2 | Actions `db-migrate`（PR ごと） | 生成器が、共通の知識の台帳（K3。版をタグで固定する。置き場所は N11）とアプリのリポジトリの差分を合わせて、`db/schema.sql`（あるべき姿の全体の DDL）を作る。差分を取る道具が、既存の版を当てた状態と `db/schema.sql` を比べ、次の版を作って PR に足す |
| 3 | 同じ workflow | 足した版を、**同じ workflow の中で**検査まで終え、結果を PR に書く: 破壊的な変更（表・列の削除）、データ次第で失敗する変更（行のある表への NOT NULL の追加など）、後方互換の崩れ、長いロック（Atlas では有償版の検査）。`GITHUB_TOKEN` で push したコミットでは別の workflow が起動しないため（GitHub の公式ドキュメント。PR の更新は承認待ちで起動する）、検査を別の workflow に分けない（確認事項一覧の AI-08-29） |
| 4 | 人 | データスチュワードが、生成した HTML と DDL・版を見て承認する（CODEOWNERS で `specs/design/{業務}/entities/` と `db/` をデータスチュワードに割り当てる）。検査が破壊的な変更を見つけたら PR にラベル `db:destructive` を付け、戻し方を書かせてから承認する |
| 5 | Actions `release`（アプリのリポジトリ） | アプリを出す前に `deploy-db` で当てる（[インフラ構成](../architecture/03-infrastructure.md) §8.2 の ECS の 1 回実行タスク。権限は §9.1） |

| 決まり（案） | 理由 |
|---|---|
| `db/schema.sql` と `db/migrations/` は AI も人も手で書かない。書けるのは workflow だけ（hooks H3・CODEOWNERS） | 生成物を手で直すと YAML とずれる |
| マージした版は直さない。直すときは次の版を足す | 当てた環境と当てていない環境で中身が変わる |
| 2 本の PR が同時に版を足すと順番がぶつかる。ルールセットでマージ前にブランチを最新にすることを必須にし（§9.4）、main を取り込んだら workflow が版を作り直す。版に紐づく `db/data/` の番号も付け直す | 版の順序を 1 本に保つ |
| テナントの表の `tenant_id` と RLS のポリシーは、生成器がひな形から出す（[インフラ構成](../architecture/03-infrastructure.md) §4.1）。全テナント共通のコードの表とリファレンス値を対象にするかは N1・N16 で未決のため、YAML に「テナントの表か」の印を持たせ、ひな形はその表だけに当てる | 書き忘れると他社のデータが見える |
| データ次第で失敗する変更（行のある表への NOT NULL の追加など）を検査が見つけたら、その PR では止め、2 段に分ける: 1 本目で NULL 可の列を足して `db/data/` で埋め、2 本目で NOT NULL にする | 1 つの版では、埋める前に制約がかかり失敗する |

**差分から作れないものがある。** 差分を取る道具は基本的に「今の形」と「あるべき形」しか見ないため、変え方の意図は読めない（道具によっては注釈で意図を受け取れる）。

| もの | なぜ作れないか | 扱い（案） |
|---|---|---|
| 名前の変更（表・列） | 差分では削除と追加に見え、データが消える。Alembic の公式ドキュメントも、表と列の名前の変更は検出できず、追加と削除の組になると書く | YAML に変更前の名前（`renamed_from`）を書き、生成器が道具の注釈（sqldef なら `-- @renamed from=`）に変換するか、名前の変更の SQL を出す |
| データの移し替え（空の列を埋める・表を分ける・コードを付け替える） | 構造ではなくデータの操作 | `db/data/` に人が書いてレビューし、版と順番を合わせる（当てる順は[インフラ構成](../architecture/03-infrastructure.md) §8.2） |
| 道具が扱えないもの | 道具によって扱える範囲が違う | 次の表。決めるのは N15 |

**差分を取る道具は N15（移行ツール）で決める。** 生成した `db/schema.sql`（SQL）を入力にできることが条件になる。 候補と、2026-12-19 に公式ドキュメントで確かめたこと:

| 候補 | 何をするか | 確かめたこと |
|---|---|---|
| Atlas | あるべき姿（SQL・HCL・ORM）と既存の版から、次の版の SQL を作る（`atlas migrate diff`） | オープンコア。PostgreSQL の表・列・索引・制約・外部キーは無償版で扱える。**RLS のポリシー・ビュー・関数・トリガー・パーティションは有償版**。**版の検査（lint）は有償版が要る**（Migration Linting のページ）。PostgreSQL のロックの検査も有償版。機能表は破壊的な変更などの規則を無償としているが、無償版で何が動くかは試していない（確認事項一覧の AI-08-21） |
| sqldef | あるべき姿の SQL と DB を比べ、差分の DDL を作って当てる | 1 つの SQL ファイルで全体を持つ作り。`-- @renamed from=` の注釈で表・列・索引の名前の変更を出せる。DB につながずに 2 つの SQL ファイルを比べるオフラインモード（CI 向け）がある（README）。版を残すなら、作った DDL を版として保存する工夫が要る |
| Alembic | ORM（SQLAlchemy）のモデルと DB を比べ、版を作る | 入力は SQLAlchemy のモデルで、`db/schema.sql` は読めない。使うなら生成器がモデルを出す必要がある。公式ドキュメントは生成物を「候補」と呼び、人が見て直す前提（言語が Python のとき。Q-38） |

RLS のポリシーを無償の道具で扱えない場合は、生成器がポリシーを別のファイルに出し、版を当てた後に毎回当て直す（何度当てても同じ結果になる書き方にする）案がある。

### 5.7 単体テスト仕様 — パターンを設計で決め、実装は起こすだけ

**単体テストのコードは実装の段で先に書く（TDD）が、どのパターンを確かめるかと期待値は設計で決める。** 実装の段で観点から選ばせると、書く AI と周回ごとにパターンが変わり、期待値もテストを書く側が決めることになる。そこで `test-designer` を設計チームに置き、詳細の YAML と同時に**単体テスト仕様**（`specs/unit/{業務}/`）を書かせ、設計の承認で一緒に凍結する（`spec/vN`）。

| 項目 | 中身 |
|---|---|
| ID | `UT-NNN`。対象のモジュール（`MD-NN`）・業務ルール・機能（`FN-NNN`）と要件 ID に紐づける |
| 対象 | 業務ルールの計算・入力チェック・状態の遷移・権限の判定（主要なドメインのクラスと関数。§5.2 のクラス設計の範囲） |
| 技法 | 同値分割・境界値・デシジョンテーブル・状態遷移・エラー・権限・組み合わせ（インプリメント設計「BDD のループ」 §5.1） |
| 出どころ | 詳細の YAML のどこから来たパターンか（決定表の規則の番号・項目 ID・状態・エラーのコード） |
| 入力と期待値 | パターンごとの具体の値。期待値は業務の担当が承認する |

**網羅したかどうかは、AI の判断ではなくプログラムで確かめる。** 詳細の YAML から「要るパターン」を数え、単体テスト仕様に抜けがないかを `spec-check` が検査する（案。作っていない。確認事項一覧の AI-08-24・AI-08-25）。

| 出どころ（詳細の YAML） | 網羅とみなす条件（案） |
|---|---|
| 決定表（ルールの YAML） | 規則（列）ごとに 1 パターン以上 |
| 入力チェック（画面・API の項目の型・桁・範囲） | 同値のまとまりごとに 1 つ、しきい値ごとに境界の両側 |
| 状態遷移（エンティティの状態） | 許す遷移ごとに 1 つ、許さない遷移を状態ごとに 1 つ以上 |
| エラー（OpenAPI のエラーのコード） | コードごとに 1 つ |
| 権限（役割） | 操作 × 役割の許可と拒否を 1 つずつ |
| 条件が多い組み合わせ | 2 つの条件のすべての組（ペアワイズ） |

実装の段での決まり（案）:

| 決まり | 理由 |
|---|---|
| `test-writer` は単体テスト仕様の 1 パターンを 1 テストに起こし、テストの名前に `UT-NNN` を入れる | 仕様とテストの対応を機械で追える |
| `ci` が対応を検査する: テストの無い `UT-NNN`、`UT-NNN` の無い単体テストを落とす。実装の細部のテストは `tests/unit/internal/` に置き、数えない | 抜けと、仕様の外で足したテストを見つける |
| 期待値は仕様から写し、テストを書く側では変えない。`specs/unit/**` は hooks H3 で守る | 期待値のぶれを止める |
| 実装の途中で仕様に無いパターンが要ると分かったら、テストを黙って足さず止めて設計へ戻す。単体テスト仕様の版を上げて人が承認する（インプリメント設計「BDD のループ」 §4.3） | 仕様とテストを同じ版に保つ |

**単体テスト仕様が受け持つのは単体の層だけだ。** API と E2E の層は Gherkin のシナリオとタグ（`@api`・`@e2e`）が受け持つ（インプリメント設計「BDD のループ」 §5.2）。

---

## 6. 実装チーム

実装チームは、凍結した仕様書を読んで BDD のループを回す。ループの中身（順番・止める条件・エビデンス）は [インプリメント設計「BDD のループ」](09-bdd-loop.md) に置く。

<!-- diagram:a-27 -->

<svg viewBox="0 0 1180 516" role="img" aria-label="BDD のループ（案）。実装チームが GitHub Actions で回す。1 読む: Issue のラベル loop:run で起動し、凍結した仕様書（spec/vN）・設計の YAML・知識を読む。2 test-writer が凍結した単体テスト仕様（設計チームの test-designer が書いたパターンと期待値）とシナリオの層のタグを読む。3 test-writer がステップ定義と単体テスト（1 パターン 1 テスト）を先に書き、落ちることを確かめる。4 implementer が実装する（仕様書と期待値は直せない）。5 単体・API・E2E の順に回し、落ちたら記録して 3・4 へ戻る（上限 5 周の案）。6 観点を分けた AI のレビュー。7 E2E とエビデンス（結果・スクリーンショット・動画・trace・ログ・版・費用・対応表）。8 人の受入（エビデンスを確かめて PR を承認）。上限・仕様の誤りの疑い・検査を弱めたい・費用の上限のときは人を呼んで止める。hooks・CODEOWNERS・ルールセットがループの外から合格の条件を守る。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a27m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a27a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a27w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a27g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a27c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">BDD のループ（実装チーム） — 凍結した仕様書を読み、E2E まで通してから人を呼ぶ</text>
  <rect x="20" y="70" width="270" height="104" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="91" font-size="13" font-weight="700" fill="var(--text)">1 読む</text>
  <text x="32" y="110" font-size="10.5" fill="var(--muted)">Issue に loop:run → Actions が起動</text>
  <text x="32" y="126" font-size="10.5" fill="var(--muted)">仕様書（spec/vN）・設計の YAML</text>
  <text x="32" y="142" font-size="10.5" fill="var(--muted)">知識（版を指定）を読む</text>
  <text x="278" y="91" text-anchor="end" font-size="10" font-weight="700" fill="var(--muted)">Skill build-loop</text>
  <rect x="310" y="70" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="322" y="91" font-size="13" font-weight="700" fill="var(--text)">2 テストの仕様を読む</text>
  <text x="322" y="110" font-size="10.5" fill="var(--muted)">単体テスト仕様（UT）と</text>
  <text x="322" y="126" font-size="10.5" fill="var(--muted)">シナリオの層のタグを読む</text>
  <text x="322" y="142" font-size="10.5" fill="var(--muted)">穴があれば止めて設計へ</text>
  <text x="568" y="91" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent)">test-writer</text>
  <rect x="600" y="70" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="612" y="91" font-size="13" font-weight="700" fill="var(--text)">3 テストを先に書く</text>
  <text x="612" y="110" font-size="10.5" fill="var(--muted)">ステップ定義と単体テスト</text>
  <text x="612" y="126" font-size="10.5" fill="var(--muted)">1 パターン 1 テスト（UT の ID）</text>
  <text x="612" y="142" font-size="10.5" fill="var(--muted)">落ちることを確かめる（赤）</text>
  <text x="858" y="91" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent)">test-writer</text>
  <rect x="890" y="70" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="902" y="91" font-size="13" font-weight="700" fill="var(--text)">4 実装する</text>
  <text x="902" y="110" font-size="10.5" fill="var(--muted)">API・画面・移行のコード</text>
  <text x="902" y="126" font-size="10.5" fill="var(--muted)">仕様書と期待値は直せない</text>
  <text x="902" y="142" font-size="10.5" fill="var(--muted)">（hooks H3 が止める）</text>
  <text x="1148" y="91" text-anchor="end" font-size="10" font-weight="700" fill="var(--ok)">implementer</text>
  <rect x="890" y="236" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="902" y="257" font-size="13" font-weight="700" fill="var(--text)">5 回す</text>
  <text x="902" y="276" font-size="10.5" fill="var(--muted)">単体 → API → E2E の順</text>
  <text x="902" y="292" font-size="10.5" fill="var(--muted)">E2E はプレビューの環境</text>
  <text x="902" y="308" font-size="10.5" fill="var(--muted)">落ちたら記録して戻る</text>
  <text x="1148" y="257" text-anchor="end" font-size="10" font-weight="700" fill="var(--ok)">Actions（ci・e2e）</text>
  <rect x="600" y="236" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="612" y="257" font-size="13" font-weight="700" fill="var(--text)">6 AI がレビューする</text>
  <text x="612" y="276" font-size="10.5" fill="var(--muted)">仕様との一致・セキュリティ</text>
  <text x="612" y="292" font-size="10.5" fill="var(--muted)">保守性と規約</text>
  <text x="612" y="308" font-size="10.5" fill="var(--muted)">指摘があれば 4 へ戻る</text>
  <text x="858" y="257" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent)">review ×3</text>
  <rect x="310" y="236" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="322" y="257" font-size="13" font-weight="700" fill="var(--text)">7 E2E とエビデンス</text>
  <text x="322" y="276" font-size="10.5" fill="var(--muted)">結果・スクリーンショット・動画</text>
  <text x="322" y="292" font-size="10.5" fill="var(--muted)">trace・ログ・版・費用</text>
  <text x="322" y="308" font-size="10.5" fill="var(--muted)">要件とシナリオの対応表</text>
  <text x="568" y="257" text-anchor="end" font-size="10" font-weight="700" fill="var(--accent)">evidence-reporter</text>
  <rect x="20" y="236" width="270" height="104" rx="9" fill="color-mix(in srgb,var(--warn) 12%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="32" y="257" font-size="13" font-weight="700" fill="var(--text)">8 人の受入</text>
  <text x="32" y="276" font-size="10.5" fill="var(--muted)">エビデンスを確かめる</text>
  <text x="32" y="292" font-size="10.5" fill="var(--muted)">PR を承認（CODEOWNERS）</text>
  <text x="32" y="308" font-size="10.5" fill="var(--muted)">→ マージとリリース</text>
  <text x="278" y="257" text-anchor="end" font-size="10" font-weight="700" fill="var(--warn)">PM・業務の担当</text>
  <path d="M290,122 L306,122" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M580,122 L596,122" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M870,122 L886,122" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M1025,174 L1025,232" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M890,288 L854,288" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M600,288 L564,288" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a27m)"/>
  <path d="M310,288 L274,288" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a27w)"/>
  <path d="M1160,288 H1172 V48 H735 V66" fill="none" stroke="var(--ng)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a27w)"/>
  <text x="950" y="43" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--ng)">落ちた: 失敗を記録して 3・4 へ戻る（上限 5 周の案）</text>
  <rect x="20" y="370" width="370" height="104" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="32" y="391" font-size="13" font-weight="700" fill="var(--text)">人を呼んで止める（loop:blocked）</text>
  <text x="32" y="410" font-size="10.5" fill="var(--muted)">やり直しの上限に達した</text>
  <text x="32" y="426" font-size="10.5" fill="var(--muted)">仕様の誤りの疑い（シナリオが矛盾する）</text>
  <text x="32" y="442" font-size="10.5" fill="var(--muted)">検査やテストを弱めたい</text>
  <text x="32" y="458" font-size="10.5" fill="var(--muted)">費用の上限に達した</text>
  <rect x="410" y="370" width="370" height="104" rx="9" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="422" y="391" font-size="13" font-weight="700" fill="var(--text)">ループの外で守る（AI が変えられない）</text>
  <text x="422" y="410" font-size="10.5" fill="var(--muted)">hooks H3: 仕様書（features・design・unit）と期待値の書き換えを止める</text>
  <text x="422" y="426" font-size="10.5" fill="var(--muted)">hooks H6: 速い検査が通るまで終わらせない</text>
  <text x="422" y="442" font-size="10.5" fill="var(--muted)">CODEOWNERS: specs/ は PM と業務の担当</text>
  <text x="422" y="458" font-size="10.5" fill="var(--muted)">ルールセット: main は PR と検査の合格が必須</text>
  <rect x="800" y="370" width="360" height="104" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="812" y="391" font-size="13" font-weight="700" fill="var(--text)">残すもの</text>
  <text x="812" y="410" font-size="10.5" fill="var(--muted)">エビデンス: Actions の成果物 → S3（AWS ができたら）</text>
  <text x="812" y="426" font-size="10.5" fill="var(--muted)">実行の記録: 周回の数・費用・人の介入</text>
  <text x="812" y="442" font-size="10.5" fill="var(--muted)">状態はランナーの外（Issue と PR）に置く</text>
  <text x="812" y="458" font-size="10.5" fill="var(--muted)">不安定なテストは隔離して Issue にする</text>
  <text x="590" y="500" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。上限の周回の数・費用の上限・E2E の道具（N43）は未決。合格の条件（仕様書と期待値）は、ループの中の AI が変えられない場所に置く</text>
</svg>

<!-- /diagram:a-27 -->

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| オーケストレーター（Skill `build-loop`） | 1 周を回す。状態を読み、次の Subagent を呼び、止める条件を判定する | 無し |
| `test-writer` | ステップ定義と単体テストを**先に**書き、失敗することを確かめる。単体テストは単体テスト仕様（§5.7）の 1 パターンを 1 テストに起こす | `test-engineer` を直して使う |
| `implementer` | API・画面・移行のコードを書く。**仕様書とテストの期待値は直せない**（§8.6 の hooks） | `backend-developer`・`frontend-developer` |
| `review-spec` / `review-security` / `review-quality` | 観点を分けたコードレビュー（仕様との一致・セキュリティ・保守性と規約） | `lead-developer` の一部 |
| `env-engineer` | 確定した技術スタックから、開発の前に環境（Dockerfile・`compose.yaml`・`.devcontainer/`）を作り、起動と疎通を確かめる（D-21。§8.9） | 無し |
| `release-engineer` | アプリのリポジトリの Actions（段階反映。[インプリメント設計「クラウド」](04-cloud.md)）。IaC は下のインフラのチームが書く（§8.9） | `ci-cd-engineer`・`cloud-engineer` |
| `evidence-reporter` | E2E の結果からエビデンスの要約・要件とシナリオの対応表を作り、PR に書く | 無し |
| `ops-analyst` | 運用: AWS Ops Agent の調査の結果と CloudWatch を読み、改善を Issue にする（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.11） | `sre-engineer` |

**インフラのリポジトリのチーム**（Skill `infra-team` が編成する。§8.9）。インフラの環境を IaC で作るのはこのチームで、アプリのリポジトリの実装チームは書かない。PoC（Vercel + Neon）は人の承認の環境を置かず、PR のマージで反映する（マージは人。アプリの `poc/` を出す `poc-deploy` は手で起動する）。AWS は plan まで進めて、環境ごとの人の承認で止める（承認なしで反映まで進めるかは N54）。

| メンバー（Subagent） | やること |
|---|---|
| `infra-architect` | アプリの確定した技術スタックと非機能要件から、環境の設計（`infra.yaml`）を書く |
| `iac-engineer` | `infra.yaml` から IaC を書く（Terraform を仮置き。何で書くかは N41 で未決）。手元は fmt・validate・plan まで |
| `infra-reviewer` | IaC の差分と plan を、セキュリティ・コスト・壊す変更・設計との一致の観点で採点する（読むだけ） |
| `deploy-engineer` | 反映の workflow を書き、反映の結果と疎通を確かめて記録する。反映そのものは Actions が行う |

---

## 7. 案件の種別 — マイグレーションは別のチームにする

**2026-12-22 の決定**: マイグレーションは別のチーム（`/mig-team`）にする。必ず呼ぶチームではない。汎用版（§8.9）での実装と試しは確かめていない（確認事項一覧の AI-08-53）。

<!-- diagram:a-33 -->

<svg viewBox="0 0 1180 540" role="img" aria-label="案件の種別とチーム（2026-12-22 の決定）。PJ 管理チームが案件の種別（スクラッチ・マイグレ・混在・未定）を確定する。人が選び、AI は RFP と食い違えば警告する。種別がマイグレか混在のときだけマイグレのチーム mig-team を呼ぶ。担当は legacy-analyst（現行の解析）と migration-mapper（非互換と変換の材料）。要件定義・設計・実装のチームはどの種別でも回す。データ移行は種別とは別の印 data_migration（既定は有）で決め、有なら移行計画書・照合とリハーサル・移行結果報告書を要件定義の移行計画の担当が主（インフラは副。照合の SQL は設計）で、移行設計書・対応表・移行ツール・変換仕様のデータの部分を設計が主で作る。移行手順書は全種別で作り、要件定義の移行計画の担当とインフラが主。共同の成果物は、現行を知る側が書くものはマイグレが主、新しい作りを決めるものは設計が主。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a33m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a33a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a33w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a33g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a33c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" font-size="13.5" font-weight="700" fill="var(--accent2)">案件の種別とチーム — マイグレは別のチーム、データ移行は別の印</text>
  <rect x="20" y="44" width="250" height="132" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="65" font-size="13" font-weight="700" fill="var(--text)">PJ 管理チーム</text>
  <text x="32" y="85" font-size="10.5" fill="var(--muted)">案件の種別を確定する</text>
  <text x="32" y="101" font-size="10.5" fill="var(--muted)">スクラッチ・マイグレ・混在・未定</text>
  <text x="32" y="121" font-size="10.5" fill="var(--muted)">人が選び、AI は RFP と</text>
  <text x="32" y="137" font-size="10.5" fill="var(--muted)">食い違えば警告する</text>
  <text x="32" y="161" font-size="10.5" fill="var(--muted)">データ移行の印（有・無）も決める</text>
  <rect x="330" y="44" width="830" height="132" rx="9" fill="color-mix(in srgb,var(--warn) 6%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="342" y="65" font-size="12" font-weight="700" fill="var(--warn)">マイグレのチーム /mig-team — 種別がマイグレか混在のときだけ呼ぶ（混在は現行を引き継ぐまとまりだけ）</text>
  <rect x="342" y="76" width="398" height="90" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="354" y="96" font-size="11.5" font-weight="700" fill="var(--text)">legacy-analyst（現行の解析）</text>
  <text x="354" y="115" font-size="10.5" fill="var(--muted)">現行資産一覧・現行仕様書</text>
  <text x="354" y="132" font-size="10.5" fill="var(--muted)">現新比較の方針と差の原因の分類（出力の比較）</text>
  <text x="354" y="149" font-size="10.5" fill="var(--muted)">凍結の後の現行の変更の追随</text>
  <rect x="750" y="76" width="398" height="90" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="762" y="96" font-size="11.5" font-weight="700" fill="var(--text)">migration-mapper（非互換と変換の材料）</text>
  <text x="762" y="115" font-size="10.5" fill="var(--muted)">非互換の一覧の下書き</text>
  <text x="762" y="132" font-size="10.5" fill="var(--muted)">プログラムやジョブの移し方の材料</text>
  <text x="762" y="149" font-size="10.5" fill="var(--muted)">トレーサビリティマトリックスの現行の列</text>
  <path d="M270,100 L326,100" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a33w)"/>
  <text x="299" y="90" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">マイグレ</text>
  <text x="299" y="116" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">混在</text>
  <text x="1160" y="204" text-anchor="end" font-size="11" font-weight="700" fill="var(--accent2)">どの種別でも回すチーム（人の関門の数と位置は同じ）</text>
  <rect x="330" y="214" width="250" height="66" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="342" y="235" font-size="13" font-weight="700" fill="var(--text)">要件定義チーム</text>
  <text x="342" y="253" font-size="10.5" fill="var(--muted)">次期の要件を決める</text>
  <text x="342" y="269" font-size="10.5" fill="var(--muted)">移行計画の担当を含む</text>
  <rect x="620" y="214" width="250" height="66" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="632" y="235" font-size="13" font-weight="700" fill="var(--text)">設計チーム</text>
  <text x="632" y="253" font-size="10.5" fill="var(--muted)">新しい作りを決める</text>
  <text x="632" y="269" font-size="10.5" fill="var(--muted)">変換仕様書・移行設計書は設計が主</text>
  <rect x="910" y="214" width="250" height="66" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="922" y="235" font-size="13" font-weight="700" fill="var(--text)">実装チーム</text>
  <text x="922" y="253" font-size="10.5" fill="var(--muted)">開発とテストのループ</text>
  <text x="922" y="269" font-size="10.5" fill="var(--muted)">移行ツールの実装を含む</text>
  <path d="M145,176 V247 H326" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a33m)"/>
  <text x="152" y="240" font-size="9.5" font-weight="700" fill="var(--muted)">全種別</text>
  <path d="M580,247 L616,247" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a33w)"/>
  <path d="M870,247 L906,247" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#a33w)"/>
  <text x="598" y="238" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">承認</text>
  <text x="888" y="238" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">承認</text>
  <path d="M455,176 L455,210" fill="none" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a33w)"/>
  <text x="465" y="190" font-size="9.5" font-weight="700" fill="var(--warn)">現行の側の材料を渡す（マイグレと混在のときだけ）</text>
  <rect x="20" y="304" width="1140" height="104" rx="9" fill="color-mix(in srgb,var(--accent) 6%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="32" y="325" font-size="12" font-weight="700" fill="var(--accent)">データ移行 — 種別とは別の印 data_migration（既定は「有」）。「有」なら種別に関わらず作る</text>
  <text x="32" y="346" font-size="10.5" fill="var(--muted)">移行計画書・移行設計書・データの対応表・移行ツール・データの照合と移行リハーサル・変換仕様書のデータの部分・移行結果報告書</text>
  <text x="32" y="363" font-size="10.5" fill="var(--muted)">主: 計画書・照合・リハーサル・結果報告書は migration-planner（インフラは副。照合の SQL は設計）。設計書・対応表・ツール・変換仕様は設計</text>
  <text x="32" y="379" font-size="10.5" fill="var(--muted)">マイグレの案件では、マイグレのチームが現行の側の材料を足す</text>
  <text x="32" y="398" font-size="11" font-weight="700" fill="var(--text)">移行手順書は、印が「無」でも全種別で作る（主は migration-planner とインフラ）</text>
  <rect x="20" y="424" width="560" height="70" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="32" y="445" font-size="12" font-weight="700" fill="var(--text)">共同の成果物の主と副</text>
  <text x="32" y="465" font-size="10.5" fill="var(--muted)">現行を知る側が書くもの → マイグレが主</text>
  <text x="32" y="482" font-size="10.5" fill="var(--muted)">新しい作りを決めるもの（変換仕様書・移行設計書の章） → 設計が主</text>
  <rect x="620" y="424" width="540" height="70" rx="9" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="890" y="452" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">受入（マイグレ・混在）: E2E のエビデンス + 現新比較の結果</text>
  <text x="890" y="474" text-anchor="middle" font-size="10" fill="var(--muted)">切り替えの判断は人だけが決める</text>
  <text x="590" y="524" text-anchor="middle" font-size="10.5" fill="var(--muted)">チームの分け方・担当・データ移行の印は決定（2026-12-22）。汎用版での実装と試しはまだ無い。PJ 管理チームの構成は本書に未記載</text>
</svg>

<!-- /diagram:a-33 -->

**案件の種別は PJ 管理チームが確定し、`/mig-team` を呼ぶかを決める。** 人が種別を選び、AI は選んだ種別を前提に RFP を読んで、食い違う記述があれば警告する。

| 種別 | `/mig-team` | `project.yaml` の `project_type` |
|---|---|---|
| スクラッチ | 呼ばない | `standard` |
| マイグレ | 呼ぶ | `migration` |
| 混在 | 呼ぶ。現行を引き継ぐまとまりだけを回す | `migration`（まとまりごとの種別は `scopes`） |
| 未定 | AI が RFP から判定し、人が確定してから上の 3 つに従う | 確定した値 |

**データ移行は、種別とは別の印 `data_migration`（既定は「有」）で決める。** フルスクラッチでもデータ移行がある案件があるためだ。

| 成果物・作業 | いつ作る | 主 |
|---|---|---|
| 移行手順書 | **全種別**（印が「無」でも作る） | 要件定義の移行計画の担当（`migration-planner`）・インフラ |
| 移行計画書・データの照合と移行リハーサル・移行結果報告書 | 印が「有」 | 要件定義の移行計画の担当（`migration-planner`。インフラは副。照合の SQL は設計） |
| 移行設計書（データの章）・データの対応表・移行ツール・変換仕様書のデータの部分 | 印が「有」 | 設計 |

印が「無」のとき、移行計画書は切り替えの章だけで作る案だ。

改修・保守は種別を足さず、スクラッチの扱いで小さく回す（[インプリメント設計「顧客からの改修受付」](07-change-intake.md)）。

### 7.1 別のチームにした理由

必ず呼ぶチームではないため、別のチームに分ける。決定（2026-12-22）の理由は次の 4 つだ。

| 理由 | 中身 |
|---|---|
| 呼ぶかどうかを 1 か所で決められる | 新規の案件では、マイグレのチームを読み込まない |
| 現行資産の扱いを 1 チームに閉じる | 現行資産は案件のリポジトリの外に置き、読むだけにする |
| 工程をまたぐ仕事をまとめる | 現行の解析から、現新比較・切り替えの材料まで |
| 混在の案件で回せる | 現行を引き継ぐまとまりだけを回す |

**気をつける所は、チームの間の受け渡しが増えること。** 共同の成果物は、成果物ごとに主と副を定義に書く。

IPA のシステム再構築ガイドのセミナー資料（2019 年）は、再構築では「現行踏襲」の「現行」が何かについてユーザ企業とベンダ企業の間でギャップが生じやすく、品質保証では業務継続性の担保が求められると述べ、最初の段階に現行システムの調査・分析を置く。**マイグレのチームは、この 2 点（現行の明確化・業務継続性）を受ける。** 現新比較の観点と差の分類（§7.4）は資料に無く、筆者の整理だ（確認事項一覧の AI-08-16）。

### 7.2 マイグレのチームの受け持ちと担当

**受け持ちは、現行のシステムを引き継ぐ部分だけ。** 出すのは、現行資産一覧・現行仕様書・非互換の一覧の下書き・プログラムやジョブの移し方の材料・出力の現新比較・現行の変更の追随。データ移行は受け持たず、現行の側の材料を足す。

| 担当 | 役目 | 主に出すもの |
|---|---|---|
| legacy-analyst | 現行の解析（現行のソース・DB・帳票・IF・バッチ・運用の記録を読む）。現新比較の方針と差の原因の分類、現行の変更の追随 | 現行資産一覧・現行仕様書（根拠つき）・現新比較方針書・現新比較の結果・追随の台帳 |
| migration-mapper | 非互換と変換の材料 | 非互換の一覧の下書き・プログラムやジョブの移し方の材料・トレーサビリティマトリックスの現行の列・照合の旧の側の材料 |

統括は `/mig-team`、レビューは要件定義と設計のレビュアーを共用する。非互換の直し方・変換仕様書・移行設計書の章は設計が主で、マイグレは材料を出す。移行の方式（リホスト・リライト・作り直し・製品への置き換え・版上げ）は、調査の後に人がまとまりごとに確定し、復元の深さと比べる範囲を変える。成果物一覧の D-5（移行要件）と G-5（移行方式の案）は、この方式とデータ移行の文書に当たる（[成果物一覧](../requirements-deliverables.md)）。

### 7.3 期待値は現行の動きから取る

マイグレ（混在を含む）のシナリオは「現行と同じ入力なら、新も現行と同じ結果を出す」を基本にする。この形のテストは characterization test（golden master とも呼ぶ。Michael Feathers の用語）で、既存のソフトウェアの実際の振る舞いを記録し、意図しない変化を見つける。Wikipedia の記事は、golden master は結果の正しさを示さず変化を見つけるだけだと注意し、揺れる値は golden master と結果の両方から伏せる必要があるとする。J. B. Rainsberger は、長い処理では golden master が取りうる出力のごく一部しか表さないことを挙げる（Feathers の原著は読んでいない。確認事項一覧の AI-08-17）。

| 決まり（案） | 理由 |
|---|---|
| 現行の出力（golden master）は `tests/golden/` に置き、仕様書と同じく AI が変えられない場所にする（hooks H3・CODEOWNERS） | 期待値の書き換えを止める |
| 現行の不具合を引き継ぐか直すかは人が決め、直すものは非互換の一覧かトレーサビリティマトリックスの「変える」に載せて「意図した差」にする | golden master は正しさを示さない |
| 日時・採番・並び順など揺れる値は、比べる前に伏せる。伏せる項目は現新比較方針書に書き、人が承認する | 揺れる値で毎回不一致になる |
| 入力は業務の期間（日次・月次・締め・年次）と境界から選び、件数で網羅したとは言わない | 長い処理では一部の出力しか見ていない |
| シナリオにタグを付ける: 現行と同じ `@asis`・意図して変える `@changed` | 人が受入で見る範囲を分ける |

### 7.4 現新比較の観点

<!-- diagram:a-34 -->

<svg viewBox="0 0 1180 484" role="img" aria-label="現新比較（案）。業務の期間と境界から選んだ同じ入力を、現行のシステムと新のシステムに流す。現行の出力は golden master として tests/golden/ に置き、AI は直せない。日時・採番・並び順など揺れる値を伏せてから、件数・合計・キー・値・処理の結果・期間の処理・時間・切替の観点で比べる。差は一致・許容する差（人が承認した範囲）・意図した差（非互換の一覧などに載せて人が承認したもの）・不一致（不具合か方針の漏れ、ループへ戻す）の 4 つに分ける。受入の証拠は観点ごとの差の件数と分類、不一致 0、承認した許容と意図の差の一覧。件数・合計・キー・値の照合はデータ移行の共通の作業で、処理の結果と期間の処理の比較はマイグレのチームが受け持つ。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a34m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a34a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a34w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a34g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a34c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">現新比較 — 同じ入力を現行と新に流し、揺れる値を伏せて比べ、差を 4 つに分ける</text>
  <rect x="20" y="48" width="190" height="176" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="69" font-size="13" font-weight="700" fill="var(--text)">同じ入力</text>
  <text x="32" y="88" font-size="10.5" fill="var(--muted)">業務の期間（日次・月次・締め・</text>
  <text x="32" y="104" font-size="10.5" fill="var(--muted)">年次）と境界から選ぶ</text>
  <text x="32" y="120" font-size="10.5" fill="var(--muted)">件数で網羅したと言わない</text>
  <text x="32" y="136" font-size="10.5" fill="var(--muted)">本番の写しを使うなら</text>
  <text x="32" y="152" font-size="10.5" fill="var(--muted)">どこでどう伏せるかは N48</text>
  <rect x="250" y="48" width="180" height="76" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="262" y="69" font-size="13" font-weight="700" fill="var(--text)">現行のシステム</text>
  <text x="262" y="88" font-size="10.5" fill="var(--muted)">顧客の環境で動かすか</text>
  <text x="262" y="104" font-size="10.5" fill="var(--muted)">出力をもらう</text>
  <rect x="250" y="148" width="180" height="76" rx="9" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="262" y="169" font-size="13" font-weight="700" fill="var(--text)">新のシステム</text>
  <text x="262" y="188" font-size="10.5" fill="var(--muted)">検証環境（BDD のループ）</text>
  <rect x="470" y="48" width="210" height="76" rx="9" fill="color-mix(in srgb,var(--warn) 6%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="482" y="69" font-size="13" font-weight="700" fill="var(--text)">現行の出力（golden master）</text>
  <text x="482" y="88" font-size="10.5" fill="var(--muted)">tests/golden/ に置く</text>
  <text x="482" y="104" font-size="10.5" fill="var(--muted)">AI は直せない（hooks H3）</text>
  <rect x="470" y="148" width="210" height="76" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="482" y="169" font-size="13" font-weight="700" fill="var(--text)">新の出力</text>
  <text x="482" y="188" font-size="10.5" fill="var(--muted)">DB の更新・帳票・IF・画面</text>
  <rect x="720" y="48" width="160" height="176" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="732" y="69" font-size="13" font-weight="700" fill="var(--text)">揺れる値を伏せる</text>
  <text x="732" y="88" font-size="10.5" fill="var(--muted)">日時・採番</text>
  <text x="732" y="104" font-size="10.5" fill="var(--muted)">並び順</text>
  <text x="732" y="120" font-size="10.5" fill="var(--muted)">伏せる項目は</text>
  <text x="732" y="136" font-size="10.5" fill="var(--muted)">現新比較方針書に書き</text>
  <text x="732" y="152" font-size="10.5" fill="var(--muted)">人が承認する</text>
  <rect x="920" y="48" width="240" height="176" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="932" y="69" font-size="13" font-weight="700" fill="var(--text)">比べる観点</text>
  <text x="932" y="88" font-size="10.5" fill="var(--muted)">件数（テーブルごと）</text>
  <text x="932" y="104" font-size="10.5" fill="var(--muted)">合計（金額・数量、科目別・月別）</text>
  <text x="932" y="120" font-size="10.5" fill="var(--muted)">キー（漏れ・余り・重複）</text>
  <text x="932" y="136" font-size="10.5" fill="var(--muted)">値（変換の規則どおりか）</text>
  <text x="932" y="152" font-size="10.5" fill="var(--muted)">処理の結果（DB・帳票・IF・画面）</text>
  <text x="932" y="168" font-size="10.5" fill="var(--muted)">期間の処理・時間・切替</text>
  <path d="M210,86 L246,86" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a34m)"/>
  <path d="M210,186 L246,186" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a34m)"/>
  <path d="M430,86 L466,86" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a34m)"/>
  <path d="M430,186 L466,186" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a34m)"/>
  <path d="M680,86 L716,86" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a34m)"/>
  <path d="M680,186 L716,186" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a34m)"/>
  <path d="M880,136 L916,136" fill="none" stroke="var(--muted)" stroke-width="1.8" marker-end="url(#a34m)"/>
  <path d="M1040,224 V246 H150 V258 M438,246 V258 M726,246 V258 M1014,246 V258" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="20" y="262" width="276" height="76" rx="9" fill="color-mix(in srgb,var(--ok) 6%,var(--bg2))" stroke="var(--ok)" stroke-width="1.8"/>
  <text x="32" y="283" font-size="13" font-weight="700" fill="var(--text)">一致</text>
  <text x="32" y="302" font-size="10.5" fill="var(--muted)">そのまま合格</text>
  <rect x="308" y="262" width="276" height="76" rx="9" fill="color-mix(in srgb,var(--text) 6%,var(--bg2))" stroke="var(--text)" stroke-width="1.8"/>
  <text x="320" y="283" font-size="13" font-weight="700" fill="var(--text)">許容する差</text>
  <text x="320" y="302" font-size="10.5" fill="var(--muted)">日時の形式・並び順・採番</text>
  <text x="320" y="318" font-size="10.5" fill="var(--muted)">伏せて比べる。人が承認した範囲だけ</text>
  <rect x="596" y="262" width="276" height="76" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="608" y="283" font-size="13" font-weight="700" fill="var(--text)">意図した差</text>
  <text x="608" y="302" font-size="10.5" fill="var(--muted)">仕様の変更・不具合の修正・端数処理</text>
  <text x="608" y="318" font-size="10.5" fill="var(--muted)">非互換の一覧などに載せ、人が承認する</text>
  <rect x="884" y="262" width="276" height="76" rx="9" fill="color-mix(in srgb,var(--warn) 6%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="896" y="283" font-size="13" font-weight="700" fill="var(--text)">不一致</text>
  <text x="896" y="302" font-size="10.5" fill="var(--muted)">不具合か方針の漏れ</text>
  <text x="896" y="318" font-size="10.5" fill="var(--muted)">ループへ戻す（AI は分類し直せない）</text>
  <rect x="20" y="360" width="1140" height="46" rx="10" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="590.0" y="379.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">受入の証拠: 観点ごとの差の件数と分類・不一致 0・承認した許容と意図の差の一覧（BDD のループの 7 と 8）</text>
  <text x="590.0" y="394.5" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">現新比較の結果は E2E のエビデンスと一緒に PR に付ける</text>
  <text x="590" y="432" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。golden master は現行の動きを記録するだけで、正しさは示さない（characterization test）。現行の不具合を引き継ぐか直すかは人が決める</text>
  <text x="590" y="450" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">許容する差の範囲と合格の条件を誰が決めるかは N47</text>
  <text x="590" y="470" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--accent)">件数・合計・キー・値の照合はデータ移行の共通の作業、処理の結果・期間の処理の比較はマイグレのチーム（§7.4 の表）</text>
</svg>

<!-- /diagram:a-34 -->

| 観点 | 受け持ち | 比べるもの | 合格の条件（案） |
|---|---|---|---|
| 件数 | データの照合（共通） | 移行前後のテーブルごとの件数 | 一致（捨てると決めたものを除く） |
| 合計 | データの照合（共通） | 金額・数量の合計（コントロールトータル。科目別・月別） | 一致（端数処理を変えた場合は、新しい規則で計算し直した値と一致） |
| キー | データの照合（共通） | 主キーの突き合わせ（漏れ・余り・重複） | 漏れ・余り 0 |
| 値 | データの照合（共通） | 項目ごとの値（コード値の変換・桁・端数） | データの対応表の変換の規則どおり |
| 処理の結果 | 現新比較（マイグレ） | 同じ入力を現行と新に流した結果（DB の更新・帳票・IF ファイル・画面） | 差が全部、許容する差か意図した差に分類されている |
| 期間の処理 | 現新比較（マイグレ） | 月次・締め・年次を、特定の日付のデータで流した結果 | 同上（業務継続性） |
| 時間 | 現新比較（マイグレ。案） | バッチの処理時間・画面の応答 | 現行の業務の時間帯に収まる |
| 切替 | 移行リハーサル（共通） | リハーサルの所要時間・戻しの手順 | 決めた切替の時間に収まり、戻しを 1 回は試した |

データの照合と移行リハーサルは、印 `data_migration` が「有」なら種別に関わらず行う（§7）。マイグレの案件では、同じ回で現新比較を回す。

| 差の分類 | 中身 | 扱い |
|---|---|---|
| 一致 | — | そのまま合格 |
| 許容する差 | 日時の形式・並び順・採番（業務の値でないもの） | 伏せて比べる。伏せる範囲は人が承認する |
| 意図した差 | 仕様の変更・現行の不具合の修正・端数処理の変更 | 非互換の一覧かトレーサビリティマトリックスに載せ、人が承認したものだけ |
| 不一致 | 上のどれでもない | 不具合か方針の漏れ。ループへ戻す。**AI が「許容」「意図」に分類し直すことは許さない**（現新比較方針書と非互換の一覧は hooks H3・H12 で守る案） |

許容する差の範囲と合格の条件を誰が決めるかは N47 で決める。

### 7.5 ループと人の確認

実装はインプリメント設計「BDD のループ」 §4 のループをそのまま使い、テストの観点に現新比較を足す（インプリメント設計「BDD のループ」 §4.6）。差の原因の分類の案は `legacy-analyst` が付け、結果の記録は道具が行う。原因の分類（分かっている差・不具合・データ）と差の分類（一致・許容・意図・不一致）は別で、AI が付けてよいのは原因の分類の案だけであり、許容・意図への振り分けは人の承認が要る。比べる回は、パイロット移行・移行リハーサル・並行稼働に合わせる。人の受入では、E2E のエビデンスに加えて、現新比較の結果（観点ごとの差の件数と分類・不一致 0・承認した許容と意図の差の一覧）を確かめる。

**現新比較には本番に近いデータが要る。** 一方、インプリメント設計「BDD のループ」 §6.2 は検証環境に本物の顧客のデータを使わないとしている。現行のソースと本番の写しを、どこで（顧客の環境か検証環境か）、どう伏せて AI に扱わせるかは N48 で決める。現行のシステムを AI が直接動かせない場合は、顧客の環境で現行を動かして出力を受け取る形になる。

---

## 8. 用意する部品（ハーネス）

<!-- diagram:a-32 -->

<svg viewBox="0 0 1180 498" role="img" aria-label="ハーネスの部品と hooks（案）。置き場所は 3 つ: 汎用版のリポジトリ（案件へ写して同期する。Skill: req-team・design-team・build-loop など約 20、Subagent 約 30、hooks のスクリプト、検査とテンプレート、マイグレのチーム（/mig-team））、アプリのリポジトリ（CLAUDE.md 200 行未満、対象パスつきのルール、settings.json と .mcp.json）、各人の手元（Agent Teams を有効にする設定）。hooks はセッションの流れの各時点で効く: SessionStart で状態を読む、UserPromptSubmit で顧客名を警告、PreToolUse で仕様書と期待値の書き換え・force push と本番の操作・書いてよい場所の外への書き込みを止める、PostToolUse で整形・lint と、MCP の出力（チケット・チャット・議事録）を伏せ字に置き換える、SubagentStop で出力の形、TaskCompleted と TeammateIdle で成果物と検査、Stop で速い検査が通るまで続けさせる、PreCompact で途中の状態、SessionEnd で実行の記録。Subagent の定義に書いた hooks は、プロジェクトの Subagent では -p で動かず、Plugin の Subagent では無視されるため、案件の設定に置く。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a32m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a32a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a32w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a32g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a32c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">ハーネスの部品 — どこに置き、hooks がセッションのどの時点で効くか</text>
  <rect x="20" y="44" width="360" height="150" rx="9" fill="color-mix(in srgb,var(--accent2) 5%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="32" y="65" font-size="13" font-weight="700" fill="var(--text)">汎用版のリポジトリ（写して同期する）</text>
  <text x="32" y="84" font-size="10.5" fill="var(--muted)">Skill: req-team・design-team・build-loop</text>
  <text x="32" y="100" font-size="10.5" fill="var(--muted)">  req-extract・estimate・design-docs</text>
  <text x="32" y="116" font-size="10.5" fill="var(--muted)">  trace-check・spec-gen・test-plan</text>
  <text x="32" y="132" font-size="10.5" fill="var(--muted)">  e2e-evidence・review・status ほか</text>
  <text x="32" y="148" font-size="10.5" fill="var(--muted)">Subagent 約 30・マイグレのチーム（/mig-team）</text>
  <text x="32" y="164" font-size="10.5" fill="var(--muted)">hooks のスクリプト（H1〜H13）</text>
  <text x="32" y="180" font-size="10.5" fill="var(--muted)">検査のスクリプト・テンプレート</text>
  <rect x="410" y="44" width="360" height="150" rx="9" fill="color-mix(in srgb,var(--text) 5%,var(--bg2))" stroke="var(--text)" stroke-width="1.8"/>
  <text x="422" y="65" font-size="13" font-weight="700" fill="var(--text)">アプリのリポジトリ（案件ごと）</text>
  <text x="422" y="84" font-size="10.5" fill="var(--muted)">CLAUDE.md（200 行未満）</text>
  <text x="422" y="100" font-size="10.5" fill="var(--muted)">  チームと触ってよい場所・人の関門</text>
  <text x="422" y="116" font-size="10.5" fill="var(--muted)">  やってはいけないこと・完了の言い方</text>
  <text x="422" y="132" font-size="10.5" fill="var(--muted)">.claude/rules/（対象パスつき）</text>
  <text x="422" y="148" font-size="10.5" fill="var(--muted)">  requirements・design・spec-writing</text>
  <text x="422" y="164" font-size="10.5" fill="var(--muted)">  testing・coding・infra・security</text>
  <text x="422" y="180" font-size="10.5" fill="var(--muted)">.claude/settings.json・.mcp.json（版を固定）</text>
  <rect x="800" y="44" width="360" height="150" rx="9" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="812" y="65" font-size="13" font-weight="700" fill="var(--text)">各人の手元（~/.claude/）</text>
  <text x="812" y="84" font-size="10.5" fill="var(--muted)">Agent Teams を有効にする設定</text>
  <text x="812" y="100" font-size="10.5" fill="var(--muted)">  （実験的。要件定義と設計の人だけ）</text>
  <text x="812" y="116" font-size="10.5" fill="var(--muted)">表示の好み</text>
  <text x="812" y="132" font-size="10.5" fill="var(--muted)"></text>
  <text x="812" y="148" font-size="10.5" fill="var(--muted)">※ 定義に書いた hooks は、プロジェクトの</text>
  <text x="812" y="164" font-size="10.5" fill="var(--muted)">  Subagent では -p で動かず、Plugin の</text>
  <text x="812" y="180" font-size="10.5" fill="var(--muted)">  Subagent では無視される → 案件の設定へ</text>
  <text x="20" y="230" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--text)">hooks が効く時点（1 セッションの流れ）</text>
  <line x1="40" y1="262" x2="1150" y2="262" stroke="var(--border2)" stroke-width="3"/>
  <circle cx="70" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="70" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">SessionStart</text>
  <text x="70" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H1 状態を読む</text>
  <circle cx="190" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="190" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">UserPromptSubmit</text>
  <text x="190" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H2 顧客名を警告</text>
  <circle cx="330" cy="262" r="6" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="330" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">PreToolUse</text>
  <text x="330" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H3 仕様書の書き換え</text>
  <text x="330" y="301" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">止める</text>
  <text x="330" y="330" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H4 force push・本番</text>
  <text x="330" y="345" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">止める</text>
  <text x="330" y="374" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H12 書いてよい場所</text>
  <text x="330" y="389" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">止める</text>
  <circle cx="480" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="480" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">PostToolUse</text>
  <text x="480" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H5 整形・lint・構文</text>
  <text x="480" y="330" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H13 MCP の出力を伏せる</text>
  <text x="480" y="345" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">置き換える</text>
  <circle cx="630" cy="262" r="6" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="630" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">SubagentStop</text>
  <text x="630" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H7 出力の形・証拠</text>
  <text x="630" y="301" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">続けさせる</text>
  <circle cx="770" cy="262" r="6" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="770" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TaskCompleted</text>
  <text x="770" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H8 成果物と検査</text>
  <text x="770" y="301" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">止める</text>
  <text x="770" y="328" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">TeammateIdle</text>
  <text x="770" y="344" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H9 未提出なら続ける</text>
  <circle cx="920" cy="262" r="6" fill="var(--accent2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="920" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Stop</text>
  <text x="920" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H6 速い検査</text>
  <text x="920" y="301" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--warn)">続けさせる</text>
  <circle cx="1020" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="1020" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">PreCompact</text>
  <text x="1020" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H10 途中の状態</text>
  <circle cx="1110" cy="262" r="6" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2"/>
  <text x="1110" y="250" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">SessionEnd</text>
  <text x="1110" y="286" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">H11 実行の記録</text>
  <rect x="20" y="380" width="560" height="76" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8"/>
  <text x="32" y="401" font-size="13" font-weight="700" fill="var(--text)">H3 が要の理由</text>
  <text x="32" y="420" font-size="10.5" fill="var(--muted)">AI は、通らないテストを消す・期待値を書き換える・検査の仕掛けを触る近道を取ることがある</text>
  <text x="32" y="436" font-size="10.5" fill="var(--muted)">合格の条件（仕様書と期待値）を、ループの中の AI が変えられない場所に置く（agent_type で判定）</text>
  <rect x="600" y="380" width="560" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="612" y="401" font-size="13" font-weight="700" fill="var(--text)">公式の決まり（2026-12-18 に確認）</text>
  <text x="612" y="420" font-size="10.5" fill="var(--muted)">Stop で続けさせるのは連続 8 回で打ち切り（環境変数で変更可）</text>
  <text x="612" y="436" font-size="10.5" fill="var(--muted)">TaskCompleted・TeammateIdle は終了コード 2 で完了を止めて差し戻す（Agent Teams）</text>
  <text x="590" y="482" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。取り方は D-17・D-19（MCP で都度読み、原文を置かない。RFP は伏せない）、議事録などの伏せ字の範囲は N50、Skill と Subagent の数は試しに 1 機能を通してから見直す</text>
</svg>

<!-- /diagram:a-32 -->

### 8.1 どこに置くか

| 置き場所 | 置くもの | 理由 |
|---|---|---|
| **汎用版のリポジトリ（`SAS-Sasao/growthnow-harness`）** | 3 チームとインフラのチームの Skill・Subagent・hooks のスクリプト・ルールのひな形・検査と生成のスクリプト・Actions・Issue のテンプレート・文書の様式の目録・マイグレのチーム（`/mig-team`。§7） | 案件をまたいで同じものを使う。`/new-project` で案件のリポジトリを作るときに写し、直しは `/sync-projects` が PR で届ける（D-20。§8.9） |
| 案件のリポジトリ（アプリ・インフラ） | 汎用版から写したもの一式（版と各ファイルのハッシュは `.harness/lock.yaml`）と、CLAUDE.md・`project.yaml`（案件の種別 `project_type`）・`.claude/rules/` の案件の固有分・`.mcp.json`・案件固有の Skill | 案件の言葉・決まり・権限。写したものの実体があるので、案件の中で読める（直したものは同期で衝突として PR に出る） |
| 各人の手元（`~/.claude/`） | Agent Teams を有効にする設定・表示の好み | チームを作るのは手元の対話のセッションだけ |

**本リポジトリ（cc-sier）は Skill の原本を `plugins/` に置き、手でコピーして同期している。手の同期は守られていない**（[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) §2.3）。**ハーネスは汎用版のリポジトリから写して配り、同期はコマンドに寄せる（D-20）。** 同期は `.harness/lock.yaml` の版を基準に、汎用版の今・案件の今と 3 方向で比べ、案件で書き換えたファイルは上書きせず `.harness/conflicts/` に置いて、PR で人に決めてもらう。手の同期が守られない問題は、lock と PR で機械に寄せる。前の版の案（Plugin で配る）は §12。

### 8.2 CLAUDE.md（アプリのリポジトリのルート）

公式ドキュメントは CLAUDE.md を **1 ファイル 200 行未満**にし、一部のファイルにだけ効く指示は `.claude/rules/` の対象パスつきのルールへ移すよう勧めている。

| 章（案） | 中身 |
|---|---|
| この案件 | 目的・顧客の業務（伏せた名前で）・用語集へのリンク |
| 案件の種別（`project_type`） | `standard` か `migration`（§7。混在は `migration` で、まとまりごとの種別は `scopes`。データ移行の印 `data_migration` も書く）。正本は `project.yaml` の `project_type` で、CLAUDE.md には作るときに同じ値を差し込み、正本の場所を書く（汎用版 0.2.0 の `payload/CLAUDE.md`）。マイグレのチームの定義は汎用版から写したもの（`.claude/`）に置く案 |
| 3 つのチームと触ってよい場所 | 要件定義 → `docs/01-requirements/`、設計 → `docs/02-design/`・`specs/`、実装 → `src/`・`tests/`（データ移行が「有」なら `migration/` も）。IaC はインフラのリポジトリ |
| 人の関門 | 要件の承認・設計の承認（仕様書の凍結）・受入。**関門を越えずに次へ進まない** |
| やってはいけないこと | 仕様書とテストの期待値を実装で直す・検査を弱める・本番の操作・秘密情報の読み出し・force push |
| 完了の言い方 | 主張ではなく証拠（コマンドと出力、エビデンスの場所）を書く |
| 詳細 | `.claude/rules/` の一覧 |

### 8.3 ルール（`.claude/rules/`。対象パスつき）

| ファイル（案） | 効く場所 | 中身 |
|---|---|---|
| `requirements.md` | `docs/01-requirements/**` | ID の付け方・出典の書き方・未決の書き方（疑問形で、決める人と期限） |
| `design.md` | `docs/02-design/**` | 設計書の ID と外部キー・YAML の形・書き出しの決まり |
| `spec-writing.md` | `specs/**` | Gherkin の書き方（宣言的に・業務の言葉で・1 シナリオ 1 振る舞い・要件 ID のタグ）。インプリメント設計「BDD のループ」 §3.2 |
| `testing.md` | `tests/**` | テストの層・名前・テストデータ・不安定なテストの扱い |
| `coding.md` | `src/**` | 規約・モジュールの依存の向き（設計のモジュール構成）・ログ |
| `migration.md` | `migration/**`・`tests/golden/**` | データ移行の決まり（印が「有」なら全種別）。現新比較の決まり・golden master を直さない・伏せる項目は現新比較方針書から読む（マイグレ・混在） |
| `infra.md` | インフラのリポジトリ全体 | IaC の決まり（何で書くかは N41 で未決）・本番に触れる変更は人の承認 |
| `security.md` | 全体 | 秘密情報・個人情報・顧客名の扱い |
| `presentation.md` | `docs/**` | 人が読む形の決まり: 図の粒度・色・題と凡例、様式の選び方（§8.8） |

### 8.4 Skill の一覧

| Skill（案） | チーム | 起動 | やること |
|---|---|---|---|
| `req-team` | 要件定義 | 人（PM） | 要件定義チームを編成し、§4.4 の流れと問合せ一覧（§4.6）を回す |
| `req-extract` | 要件定義 | `req-elicitor` が使う | RFP の読み方（項目への分け方・出典の付け方）と、議事録・チケット・チャットの MCP での取り込み（読む範囲・読むだけの道具）と整理の型（§4.5） |
| `req-docs` | 要件定義 | メンバーが使う | §4.3 の各文書のひな形と書き方 |
| `estimate` | 要件定義 | `estimator` が使う | 過去案件の型を項目で引き、工数と金額の案を出す |
| `design-team` | 設計 | 人（設計の担当） | 設計チームを編成し、§5.5 の流れを回す |
| `model-gen`・`arch-gen` | 設計 | メンバーが使う | データモデル・アプリ構成（[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md)） |
| `design-docs` | 設計 | メンバーが使う | §5.3 の各設計書の YAML の形と書き出し |
| `trace-check` | 設計 | リードが使う | §5.4 の ID のつながりの検査 |
| `spec-gen` | 設計 | `spec-writer` が使う | Gherkin と詳細の YAML を書く（インプリメント設計「BDD のループ」 §3） |
| `build-loop` | 実装 | 2 つの経路: 手元は `/pj` から（G1）。G2 からは Issue のラベル `loop:run`（Actions） | BDD のループの 1 周を回す（インプリメント設計「BDD のループ」 §4） |
| `test-plan` | 設計 | `test-designer` が使う | 単体テスト仕様の書き方と網羅の条件（§5.7・インプリメント設計「BDD のループ」 §5） |
| `e2e-evidence` | 実装 | `evidence-reporter` が使う | E2E の実行とエビデンスのまとめ（インプリメント設計「BDD のループ」 §6） |
| `mig-team` | マイグレ（種別がマイグレか混在のときだけ） | `/pj` か人 | マイグレのチームを編成し、現行の解析と材料づくりを回す（§7.2） |
| `compare` | マイグレ | `legacy-analyst` が使う | 現新比較の回し方・伏せ方・差の原因の分類の案（許容・意図への振り分けは人。§7.4・§7.5） |
| `review` | 共通 | PR | 観点を分けたレビュー（L2 の形） |
| `status` | 共通 | 人 | 案件の状態（関門・未決・ループの回数・費用）を答える |
| `doc-render` | 共通 | メンバーが使う | YAML の原本から人が読む形を作る。HTML は本 PJ の図の粒度、Word・Excel・PowerPoint は様式に流し込む（§8.8） |
| `pj` | 共通（入口） | 人 | 案件の作業の入口。Q&A でメタ情報（入口・範囲・環境・実行時間の上限・入力のパス）を聞いて実行の記録に残し、範囲のチームの Skill を順に呼ぶ（§8.9） |
| `env-setup` | 実装 | `/pj`（設計の凍結の後） | `env-engineer` を呼び、開発の環境を用意する（D-21） |
| `poc` | 要件定義（PoC） | `/pj` の入口「PoC」 | `poc-builder` を呼んで `poc/` に一部の機能を作り、Vercel + Neon に出す（§8.9） |
| `infra-team` | インフラ（インフラのリポジトリ） | 人 | インフラのチームを編成し、環境の設計 → IaC → plan のレビュー → 反映（PoC）か承認待ち（AWS）まで進める（§6・§8.9） |
| `new-project`・`sync-projects` | 汎用版のリポジトリだけ | 人（ハーネスの担当） | 案件のリポジトリを作る / 汎用版の直しを、選んだ案件のリポジトリへ同期の PR で届ける（D-20。§8.9）。案件のリポジトリには写さない |
| `doc-talk` | 共通（壁打ち） | `/pj` の入口「壁打ち」 | 人が成果物を見ながら指摘し、AI が原本の YAML・目録の体裁・図の指定を直して見せる。チームは編成しない。案件の中で直せない指摘は汎用版への要望に書く（§8.9） |
| `visual-check` | 共通 | 各チームのリードが PR の前に使う | 人が読む形（HTML・Word・Excel・PowerPoint）と画面の見かけを実際に描いて確かめ、崩れを直す（直すのは 1 回まで。残りは PR に書く） |
| `frontend-design` | 設計・実装（画面） | `ux-designer`・`implementer`・`poc-builder` が従う | Anthropic の公式の Plugin（`frontend-design@claude-plugins-official`）の Skill。ハーネスではないため写さず、案件の設定の `enabledPlugins` と Actions の `plugins` で入れる（§8.9） |

**Skill の長さは本文 2,000 語以内に収め、ひな形は `references/` に出す**（本リポジトリの Skill の決まりと同じ）。

**入口は `/pj` の 1 つで、チームの Skill は `/pj` から順に呼ばれる**（汎用版 0.2.0 の `payload/.claude/skills/pj/SKILL.md`）。入口が初回なら `/req-team` →（フェーズゲート: 要件の承認 `req/vN`）→ `/design-team` →（フェーズゲート: 設計の凍結 `spec/vN`）→ `/env-setup` → `/build-loop`（feature ごと）→ インフラのリポジトリの `/infra-team` の順で、Q&A で選んだ範囲まで進む。改訂は `tools/impact.py` で変わった範囲を出し、当たるチームだけを同じ順に呼ぶ。PoC は `/poc`、壁打ちは `/doc-talk` を呼ぶ。`/pj` はフェーズゲートを越えず、承認の手順を案内して止まる。2026-12-22 の決定では、種別がマイグレか混在のときだけ、`/pj` が要件定義チームの前に `/mig-team` を呼ぶ（汎用版 0.2.0 には無い）。

### 8.5 Subagent の一覧

§4.2・§5.2・§6・§7.2 のメンバーと、§8.9 の担当をまとめたもの。**定義の項目は公式ドキュメントで確かめた**（`tools`・`disallowedTools`・`model`・`permissionMode`・`maxTurns`・`skills`・`isolation` など）。

| Subagent | チーム | 使える道具（案） | 許さないこと（hooks H3・H4・H12 と設定の deny） | モデル（案） |
|---|---|---|---|---|
| `req-elicitor`・`stakeholder-analyst`・`scope-analyst`・`biz-analyst`・`fr-analyst`・`nfr-analyst`・`risk-manager`・`pm-planner`・`estimator` | 要件定義 | 読む・書く（`docs/01-requirements/` だけ）・MCP（チケット・チャットは読み取り） | コードと仕様書を書く | 既定のモデル |
| `function-designer`・`ux-designer`・`interface-designer`・`module-designer`・`spec-writer`・`spec-challenger` | 設計 | 読む・書く（`docs/02-design/`・`specs/`） | コードを書く | 既定のモデル |
| `data-architect`・`system-architect` | 要件定義・設計 | 読む・書く・Bash（検査のスクリプト） | 本番の操作 | 上位のモデル |
| `test-designer` | 設計 | 読む・書く（`specs/unit/`） | コードとテストを書く | 既定のモデル |
| `test-writer` | 実装 | 読む・書く（`tests/`）・Bash（テストの実行） | 仕様書（単体テスト仕様を含む）を書く | 既定のモデル |
| `implementer` | 実装 | 読む・書く（`src/`）・Bash | **仕様書とテストの期待値を書く**・force push・本番の操作 | 既定のモデル |
| `review-*`・`req-reviewer`・`design-reviewer` | 共通 | 読むだけ | 書く | 上位のモデル |
| `release-engineer` | 実装 | 読む・書く（アプリのリポジトリの `.github/workflows/`。インフラのリポジトリは下のインフラのチームが書く） | 本番への反映（Actions だけが行う） | 既定のモデル |
| `env-engineer` | 実装 | 読む・書く（Dockerfile・`docker/`・`compose.yaml`・`.devcontainer/`）・Bash | 環境のファイル以外を書く | 既定のモデル |
| `poc-builder` | 要件定義（PoC） | 読む・書く（`poc/` だけ）・Bash | `src/`・`specs/`・`tests/` を書く | 既定のモデル |
| `legacy-analyst`・`migration-mapper` | マイグレ（種別がマイグレか混在のときだけ） | 読む（現行のソース・DB の写し）・書く（`docs/01-requirements/`・`docs/02-design/` の移行の一覧・`docs/00-project/` の追随の台帳と結果の台帳の現新比較の部分。置き場所は案） | コードを書く・現行のシステムに書き込む | 既定のモデル |
| `evidence-reporter`・`ops-analyst` | 実装 | 読む・Bash（読み取りのコマンド） | 書く（PR のコメントだけ可） | 既定のモデル |
| `infra-architect`・`iac-engineer`・`deploy-engineer` | インフラ（インフラのリポジトリ） | 読む・書く（順に `infra.yaml` と `docs/`、`envs/` と `modules/`、`.github/workflows/` と `docs/runs/`）・Bash | state・`*.tfvars`・`.env` を書く・本番への反映（Actions が人の承認の後に行う） | `infra-architect` は上位、ほかは既定のモデル |
| `infra-reviewer` | インフラ | 読む・Bash | 書く | 上位のモデル |

モデルの使い分けは案で、費用を測ってから決める（X-10）。

**定義のどの項目が効くかは、置き場所と動かし方で変わる**（公式ドキュメント）。そのため、書き込みの範囲と外部接続は定義ではなく、案件のリポジトリの設定と hooks で絞る。

| 動かし方 | 効かない項目 | 本書での扱い |
|---|---|---|
| Plugin で配った Subagent | `hooks`・`mcpServers`・`permissionMode` は無視される | hooks は案件の `settings.json` に置く（§8.6。汎用版から写すので Plugin では配らない。D-20）。MCP は `.mcp.json`、権限は `settings.json` の permissions で絞る（§8.7） |
| チームメイト（Agent Teams） | `skills` は効かない。`disallowedTools` は in-process 表示のときだけ効き、`mcpServers` は in-process では無視される | Skill と MCP は案件のリポジトリから読ませる。表の「使える道具」は `tools` で絞り、書いてよいパスは hooks H12 で止める |
| Actions の Subagent（`-p`） | プロジェクトの Subagent の定義に書いた hooks は動かない | 同上（hooks は案件の設定） |

### 8.6 hooks の一覧

**hooks はリポジトリの `settings.json` に置く（汎用版から写す。D-20）。** 公式ドキュメントでは、Subagent の定義（フロントマター）に書いた hooks は、そのフォルダの信頼を受け入れたあとにしか動かず、**`-p` のセッションは受け入れたことにならない**。そのため、プロジェクトの Subagent の定義に書いた hooks は Actions で回す実装のループ（`-p`）では動かず、Plugin の Subagent では定義の hooks がそもそも無視される。どの Subagent で起きたかは、hooks の入力の `agent_type` で見分けられる。

| # | 契機（イベント） | 対象 | やること | 止めるか |
|---|---|---|---|---|
| H1 | `SessionStart` | — | 状態を読む: ブランチ・Issue・関門の状態・ループの回数・未決の一覧を要約して渡す | — |
| H2 | `UserPromptSubmit` | — | 顧客名・個人の名前・メールアドレスらしき文字列を見つけたら警告する（要件定義の入力。伏せる範囲は N50） | 警告 |
| H3 | `PreToolUse` | `Edit`・`Write` | **合格の条件を守る**: `specs/features/**`・`specs/design/**`（データの対応表を含む）・`specs/unit/**`・`tests/golden/**` と、確定したテストの期待値（`tests/steps/`・`tests/unit/` のうち、PR の本文の状態の表で「確定」とした版）を、`agent_type` が `implementer`・`review-*`・`release-engineer`・`legacy-analyst`・`migration-mapper` のときに書き換えたら止める。生成物の `db/schema.sql`・`db/migrations/**` は全員について止める（§5.6）。`test-writer` はループの段 3 では書けるが、確定のあとは止める（インプリメント設計「BDD のループ」 §4.4）。現新比較方針書と非互換の一覧の「許容」「意図」の列は、合意の後は AI が書き換えられないようにする（全員について。パスは案: `04-plan/compare-policy.yaml`・`docs/02-design/08-migration/incompatibilities.yaml`） | 止める |
| H12 | `PreToolUse` | `Edit`・`Write` | **書いてよい場所を絞る**: `agent_type` ごとに書いてよいパス（§8.5 の表）以外への書き込みを止める | 止める |
| H4 | `PreToolUse` | `Bash` | force push・本番の AWS への書き込み・秘密情報の読み出しを止める。H3・H12 で守るパス（`specs/`・確定したテスト）へ Bash で書き込むコマンド（`sed -i`・リダイレクトなど）も止める。コマンドの文字列で見分けるため漏れは残り、最後は CODEOWNERS と `spec-check` がマージの段で止める | 止める |
| H5 | `PostToolUse` | `Edit`・`Write` | 整形・lint・Gherkin の構文の検査（非同期） | 警告 |
| H13 | `PostToolUse` | MCP の道具（`mcp__…`） | チケット・チャット・議事録の出力から（RFP は伏せない。D-19）顧客名・個人の名前・メールアドレス・電話番号を伏せ字に置き換えてから AI に渡す（`updatedToolOutput`。§4.5。伏せる範囲は N50） | 置き換える |
| H6 | `Stop` | — | 速い検査（型・lint・単体テスト）を走らせ、落ちていれば終わらせずに続けさせる。**公式の決まりで、連続 8 回続けさせると打ち切られる**（環境変数で上限を変えられる） | 続けさせる |
| H7 | `SubagentStop` | レビュアー | 出力が決めた JSON の形か、エビデンスのファイルがあるか | 続けさせる |
| H8 | `TaskCompleted` | Agent Teams | 担当の成果物のファイルがあり、ID のつながりの検査（§5.4）が通ったときだけ完了にする | 止める |
| H9 | `TeammateIdle` | Agent Teams | 担当の成果物が未提出なら続けさせる | 続けさせる |
| H10 | `PreCompact` | — | 途中の状態（ループの回数・残りのシナリオ）を書き出す | — |
| H11 | `SessionEnd` | — | 実行の記録（使った知識の版・回数・費用・人の介入）を残す（X-09） | — |

H3 を置く理由: AI のエージェントは、通らないテストを消す・期待値を書き換える・検査の仕掛けを触る、という近道を取ることが報告されている（§13 の aq.dev の記事）。**ループの合格の条件を、ループの中の AI が変えられないようにする。**

### 8.7 設定（`settings.json`）と外部接続（`.mcp.json`・claude.ai のコネクタ）

| 設定 | 中身（案） |
|---|---|
| `permissions.deny` | `Bash(git push --force*)`・本番の AWS への書き込みのコマンド・`.env` などの読み出し |
| `permissions.allow` | テストの実行・lint・`gh` の読み取り |
| 環境変数（Actions） | `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`（本リポジトリの決まり: ヘッドレスで Subagent の完了を待たずに終わるのを防ぐ） |
| 環境変数（手元） | `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`（要件定義・設計の人の手元だけ） |

| 外部接続（MCP） | 使うチーム | 権限（案） | 確かめたこと |
|---|---|---|---|
| GitHub | 全チーム | `gh` コマンドで足りるなら MCP を使わない | — |
| チケット（Backlog・Jira）・チャット（Slack） | 要件定義 | 読み取り。プロジェクト・チャンネルを限る | 公式の MCP サーバーがある（§4.5） |
| Microsoft 365（SharePoint・OneDrive・Outlook・Teams） | 要件定義 | 読み取り。書き込みの道具は組織の設定で止める | **`.mcp.json` には書かない。** claude.ai のコネクタとして claude.ai の組織の設定で管理し、版は案件の側で固定できない（§4.5）。手元のファイルは Plugin `document-skills` |
| Playwright | 実装（E2E の調査） | 検証環境だけ | — |
| AWS（IaC の MCP・AWS MCP Server） | 設計・実装 | 読み取り（AWS MCP Server は read-only mode がある） | [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.10 |

**`.mcp.json` に書く MCP サーバーは版を固定する**（固定していなかったため再現できなくなった実例がある）。claude.ai のコネクタは版を固定できないため、道具の名前と出力の形が変わっても H13 が効くかを、実行の記録で見る。コネクタが Agent Teams のチームメイトのセッションでも使えるかは確かめていない（確認事項一覧の AI-08-32）。


### 8.8 人が読む形の表現 — 図の粒度と様式

**人が読む形は、HTML ならこの ERP PJ の文書の図と同じ粒度で描き、Word・Excel・PowerPoint なら決まった様式に流し込む。** 原本はどちらも YAML で、人が読む形は生成する（§5.3）。

**HTML の図の粒度。** 本 PJ の ERP 文書の図に合わせる。本 PJ の図（`docs/erp` の MD の 69 枚。同じ図は 1 回と数えた。2026-12-19 に SVG を数えた）は、次のとおりだ。

| 見るところ | 本 PJ の図の実測 | 決まり（案） |
|---|---|---|
| 大きさ | 幅の中央値 1,180（最小 668・最大 1,960） | 横幅 1,180 前後で描き、画面に合わせて縮める |
| 箱の数 | 長方形の数の中央値 19（9 割が 49 以下） | 1 枚で 1 つの問いに答える（図の棚卸しの 5W2H のどれか）。描き込みすぎたら図を分ける |
| 文字 | 大きさは 10.5 がいちばん多く、次が 10・9.5（おおむね 9〜12）。1 行の字数の中央値 9 | 箱の中は短い語句で書き、説明は本文と図の説明文（`aria-label`）に回す |
| 題・凡例 | 上端に言い切りの題、下端に凡例と「案」「未確認」の注記 | 同じ |
| 色 | テーマ（明るい・暗い）に追従する変数の色。強調だけ固定色 | 同じ |
| 作り方 | 生成のスクリプト（`tools/visual/gen-erp-diagrams.py` の箱・メンバー・矢印・関門の部品）か、配置が込み入るものは draw.io を原本にして SVG に変換する。文字で図を描かない | 同じ部品を汎用版のリポジトリに移し、案件のリポジトリの生成で使う（移し方は N53） |

生成した HTML は、本 PJ と同じくブラウザで撮って崩れ（図の潰れ・はみ出し・文字の重なり）を見る（本リポジトリの `capture-visual.sh` と同じ形）。

**Word・Excel・PowerPoint は決まった様式を使う。** 顧客の指定があればそれを使う（問合せ一覧の D-18 と同じ考え）。指定が無ければ社内の標準を使うが、まだ無いので、**仮に公的な様式を使う**。

| 文書 | 形式 | 仮の様式 | 出典と使用条件 |
|---|---|---|---|
| 要件定義書（業務要件・機能要件・非機能要件） | Word | デジタル庁「要件定義書標準テンプレート」 | [DS-120 の各種テンプレート](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/9117f22a/20260715_resources_standard_guidelines_guideline_07.zip)。公共データ利用規約（PDL1.0）: 出典を書き、加工したら加工した旨と主体を書く |
| 非機能要件の詳細 | Excel | IPA「非機能要求グレード 2018」の活用シート | [IPA](https://www.ipa.go.jp/archive/digital/iot-en-ci/jyouryuu/hikinou/ent03-b.html)。Excel 形式は改変・再配布を許す。使用条件を添え、著作権表示を書く |
| WBS・スケジュール | Excel | デジタル庁「WBS例」 | DS-120 の各種テンプレート（PDL1.0） |
| 課題・リスク管理表 | Excel | デジタル庁「課題管理の書式例」。リスクは「リスク分析の検討事項」を観点として使う（リスク管理表そのものの公的な様式は見つけていない） | 同上 |
| PJ 計画書 | Word | デジタル庁「プロジェクト計画書テンプレート例」 | 同上 |
| 現状分析（As-Is の業務） | Word | デジタル庁「現状分析結果報告書テンプレート例」 | 同上 |
| 受入テスト計画書 | Word | デジタル庁「受入テスト計画書テンプレート例」 | 同上 |
| 問合せ一覧 | Excel | 公的な様式は見つけていない。§4.6 の列で作る | — |
| 説明の資料 | PowerPoint | 公的な説明資料の様式は見つけていない。DS-120 の ZIP に PowerPoint のファイルはあるが、様式として使えるかは確かめていない | — |

デジタル庁の様式は政府の情報システムの調達向けで、ISMAP など政府向けの項目を含む。民間の案件では、その項目を削るか置き換えて使う（加工した旨を書く）。

**作り方（案）。** 様式は汎用版の文書の目録（`docs/documents.yaml`）と `templates/` に置き（共通・仮）、顧客の指定の様式は案件のリポジトリの `docs/templates/` に置く。Skill `doc-render` が YAML の原本を様式に流し込み、Anthropic の公式の Plugin `document-skills`（docx・xlsx・pptx）で書き出す。変換の方式（体裁をテンプレートに任せるか）は [インプリメント設計「ドキュメント生成」](06-docs-generation.md) §2 と合わせる。社内の標準の様式を作るか・図の部品をどう汎用版に移すかは N53。様式で確かめた範囲は確認事項一覧の AI-08-41〜43。


### 8.9 汎用版のリポジトリと、試しで分かったこと

本節は汎用版 0.2.0（[growthnow-harness の PR #1](https://github.com/SAS-Sasao/growthnow-harness/pull/1)。2026-12-19 マージ）の時点の記述である。以降の版で変わったことは[汎用版の改版履歴](https://sas-sasao.github.io/growthnow-harness/changelog.html)を見る。

**ハーネスの実体は、汎用版のリポジトリ `SAS-Sasao/growthnow-harness` に置いた（D-20）。** 案件のリポジトリは汎用版の `/new-project` で作り、以降の作業は案件のリポジトリのチームで行う。汎用版を直したら `/sync-projects` で、当てるリポジトリを選んで同期の PR を出す。実行手順書は [GrowthNow ハーネス（GitHub Pages）](https://sas-sasao.github.io/growthnow-harness/) に置く。**案件から汎用版への要望は、案件の `docs/00-project/harness-feedback.yaml` に書き、汎用版の担当が `bin/collect_feedback.py` で集めて汎用版を直し、`/sync-projects` で案件へ戻す。**

| 置き場所（汎用版） | 中身 |
|---|---|
| `harness.yaml` | 何を配るか。同期で上書きするもの（`sync`）と、作るときに 1 度だけ写すもの（`template`）・置き換える値 |
| `payload/` | アプリのリポジトリに写すもの（担当・Skill・hooks・ルール・検査と生成のスクリプト・Actions・文書の目録・ひな形） |
| `payload-infra/` | インフラのリポジトリに写すもの（インフラのチーム・IaC の骨組み・反映の Actions） |
| `bin/`・`.claude/skills/` | 管理コマンド `/new-project`（Q&A でリポジトリ名・公開か非公開か・案件の種別（project_type）・インフラのリポジトリを作るかを聞く）と `/sync-projects`（`.harness/lock.yaml` を基準に 3 方向で比べ、案件で変えたファイルは上書きせず衝突として PR に出す） |
| `docs/` | 汎用版の設計と実行手順書（MD が原本。HTML を生成して Pages に出す） |

**汎用版 0.2.0 で足したもの。** どれも PR #1 で入れた（経緯は[改版履歴](../revision-history.md)）。

| 項目 | 中身 |
|---|---|
| 入口 `/pj` の Q&A | 入口（初回・改訂・PoC・続き・壁打ち）・どのチームまで進めるか・環境（PoC は Vercel + Neon / AWS / 作らない）・入力のパスと実行時間の上限（**既定 180 分**）を聞く。聞くのはメタ情報だけで、要件の中身は聞かない。答えは実行の記録に残し、次の起動の既定にする |
| 改訂の伝わり方 | 問合せの回答・議事録が来たら、決定（`DC-NNN`）を起こしてから要件を直す。`tools/impact.py` が版の間で変わった ID と、それを参照する下流（設計・仕様・単体テスト仕様）を出し、範囲に当たるチームだけを要件 → 設計 → テスト → 実装 → インフラの順に回す |
| PoC | 要件定義の途中で画面の動きを見せるため、凍結していない仕様で一部の機能だけを `poc/` に作り、Vercel + Neon に出す。顧客の反応は要望と決定として要件に戻す。本体へ持ち上げるかは人が決める |
| 技術選定の段（D-21） | 要件定義の `system-architect` がアーキテクチャ全体図と技術スタックの**案**を、設計の `system-architect` が設計に合わせて**確定**を書き、実装の `env-engineer` が開発の前に環境（Dockerfile・`compose.yaml`）を用意する。既定は開発が Ubuntu と Docker、RDB は PostgreSQL |
| インフラのチーム | インフラのリポジトリに `infra-architect`・`iac-engineer`・`infra-reviewer`・`deploy-engineer`。IaC を何で書くかは N41 で未決のため Terraform を仮置きにした。PoC は人の承認の環境を置かず、PR のマージで反映する（マージは人。`poc-deploy` は手で起動）。AWS は plan まで進めて、環境ごとの人の承認で止める（承認なしで反映まで進めるかは N54） |
| 画面 | `ux-designer` と画面を作る担当は Skill `frontend-design` に従い、決まりきった見た目を避ける。項目と動きの原本は設計の YAML |
| 原本の YAML の置き場所と `meta` | 要件は `00-input`〜`04-plan` と `shared`、設計は `00-architecture`〜`05-modules` に工程の順で分ける。各 YAML の先頭の `meta.renders_to` に、どの文書の何章の元かを書く（複数の文書にまたがってよい）。生成では文書の様式（`docs/documents.yaml`）の章の順に集め、文書から元の YAML を引く逆向きの目次も出す |
| 決定の記録と実行の記録 | `docs/00-project/decisions.yaml`（`DC-NNN`。決めたこと・日・役割・根拠・影響する ID）と `docs/00-project/runs/`（入口・Q&A の答え・読んだ版・結果・PR）。要件と設計の行は `decided_by` で決定を指す |
| チームの終わり方 | 各チームの最後は、検査 → 人が読む形の生成 → コミット → ドラフトの PR まで進めて止まる |

**試しの結果。** 架空の案件（医療機器の卸の販売管理。BtoB・フルスクラッチ）の RFP で、要件定義チームをヘッドレスで回した（2026-12-19。汎用版を作る前に、試しのリポジトリ `growthnow-trial-app` に入れたハーネスで回した）。数は試しのリポジトリのコミットと、試しのセッションの記録から取った。試しのリポジトリの PR #2 の本文は同期のたびに書き換わり、いまはこれらの数を載せていないため出典にしない。

| 見たもの | 結果 | 出典 |
|---|---|---|
| 出したもの | RFP 項目 80 → 要望 40・業務要件 24・業務フロー 9・機能要件 44・非機能要件 44・構成 25・問合せ 101・未決 18・用語の候補 41・WBS 69 行・見積もり 59 行 | 試しのリポジトリのコミット `e273099`（2026-12-19 18:29。段 4 と再採点の後）の `docs/01-requirements/*.yaml` の各一覧の件数（2026-12-21 に数えた。未決は `scope.yaml` の `Q-NN`） |
| レビュー（4 観点） | 網羅 0.94／整合 0.73 → 0.84 → 0.90／顧客の言葉との対応 0.84 → 0.89／設計できる粒度 0.49 → 0.80 → 0.86。4 観点とも最後は合格の線（0.85）を超えた | 試しのセッション（`8ceb6207`。手元の `~/.claude/projects/` の下の記録で、リポジトリには無い）のレビュアーの出力。1 回目は 2026-12-19 17:55〜17:57、最後の採点は 18:27 |
| 承認の検査（`--release req`） | エラー 105 件（未回答の問合せ 78・候補のままの用語 27）。どちらも人の作業待ちで、想定どおり | `e273099` の中身を取り出して `tools/spec_check.py --release req` を回し直し、同じ数（R6 78・T2 27）を得た（2026-12-21）。コミットの本文は、落ちる検査（R6・T2）だけを書き件数は書いていない |
| 時間と費用 | 1 回目は上限 50 分で段 4 の途中で止まり、同じセッションを `--resume` で再開して約 17 分で終えた。費用は 1 回目の終わりで 26.64 USD、再開を足した累計で 41.97 USD（再開分は差の 15.33 USD） | 上限 50 分はコミット `ca93e37` の本文。経過と費用は試しのセッションの記録の `cost-state` の 2 行（1 回目の終わり: 経過 2,962,605 ms・26.64 USD、再開の後: 3,974,914 ms・41.97 USD）。開始の時刻が同じで経過が足し上がっているため、後の行を累計と読んだ |

問合せの数は時点で違う。**92 件**は 1 回目の終わり（コミット `ca93e37`。2026-12-19 18:11）で、再開の起動の時点もこの中身だった。**101 件**は再開して段 4 と再採点を終えた後（`e273099`。18:29）。**78 件**は、その 101 件のうち止まるもの（`stage`）が「要件」か「設計」で、回答の無いもの（検査 R6 の条件）だ。

**試しで分かったことと、汎用版での直し方。** 直しは汎用版 0.2.0 に入れた（PR #1）。直した後に要件定義チームを回し直して効いたかは確かめていない（確認事項一覧の AI-08-50）。

| # | 分かったこと | 直し方 |
|---|---|---|
| 1 | 担当に Bash が無く、終わりの条件の検査を自分で回せない。毎回リードが回した | 要件・設計の担当に検査を回させ、自分のファイルのエラーを 0 にしてから返す |
| 2 | 問合せの番号が二重になる（担当が仮の番号で返し、リードが振り直す往復） | 担当ごとの候補ファイルに書き、`tools/inquiries.py merge` が番号を振って参照を置き換える |
| 3 | 参照が両方向か（問合せの `blocks` と各行の `inquiry`）を検査が見ない。1 回目は 308 件ずれていた | 検査 B1 と `tools/inquiries.py link` |
| 4 | 用語集が空から始まり、「確定した用語だけで書く」を最初は守れない。候補の警告が 27 行並ぶ | 候補の警告を件数の 1 行にまとめる（承認のときは 1 件ずつエラー）。避ける語と「発注元」の言い方の衝突を直す |
| 5 | RFP の言葉を写した箇所にも、曖昧な言葉の警告（A2）が掛かる | 「」で囲んだ引用は A2 の対象外にする |
| 6 | YAML の形の決まりに穴がある（入力の整理・状態の遷移・計画の WBS 以外の欄・リスクの出典・`question` の形） | 形の定義に足す |
| 7 | 役割の曖昧さ（WBS をどの担当が書くか）。設計で止まる問合せまで要件の承認を止める | WBS は `pm-planner` が持つ。要件の承認を止めるのは stage が「要件」の問合せだけにする |
| 8 | 起動時の hooks の問合せの数が実際と違った（再開の起動で 52 件と表示、その時点の実際は 92 件） | YAML を読んで数える |
| 9 | 生成した文書の見出しが YAML のキー名のまま。入れ子の表が 1 つのセルにまとまる | 見出しを日本語にし、入れ子は小さな表で出す |
| 10 | 一時のスクリプトの置き場所・上限の時間・BR-000 の扱いが担当に伝わっていない | 置き場所を `.claude/state/tmp/` に決める。上限は Q&A で聞く。BR-000 をレビューの観点に書く |

確かめていないことは[確認事項一覧](../verification-items.md)の AI-08-44〜52 に置く。

---

## 9. GitHub のリポジトリの扱い

<!-- diagram:a-28 -->

<svg viewBox="0 0 1180 588" role="img" aria-label="GitHub のリポジトリと AWS の置き場所（案）。案件ごとのリポジトリはアプリ（{案件}-app）とインフラ（{案件}-infra）の 2 つ。アプリには docs/01-requirements（タグ req/vN、承認は PM）、docs/02-design、specs/features（Gherkin、タグ spec/vN、承認は PM と業務の担当）、specs/design（詳細の YAML・対応表）、src と tests、.claude を置き、workflows は spec-check・ci・review・build-loop・e2e・release（アプリの反映だけ）。案件のメンバーが毎日触るのはアプリだけ。インフラには環境ごとの IaC と、差分の確認・反映の workflows を置き、環境を変える権限はここだけに渡す。Issue はアプリにだけ立て、インフラの PR はアプリの Issue を指す。ハーネス（汎用版。案件へ写して同期する）と知識は案件をまたぐ共通のもので、案件のメンバーは汎用版を直さず、知識は読むだけ。Projects は 1 枚に両方の Issue・PR を載せる。AWS は直近に検証環境とエビデンスの置き場所（S3）、近い将来に仕様のカタログ（GitHub から同期）、G3 でループを回すランナーに使う。" style="width:100%;height:auto;min-width:min(100%,967px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="a28m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="a28a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker><marker id="a28w" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker><marker id="a28g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker><marker id="a28c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
  <text x="20" y="24" text-anchor="start" font-size="13.5" font-weight="700" fill="var(--accent2)">GitHub のリポジトリと AWS の置き場所 — 案件ごとにアプリとインフラの 2 つ。正本と承認は GitHub</text>
  <text x="20" y="48" text-anchor="start" font-size="11" font-weight="700" fill="var(--muted)">共通（案件のメンバーは触らない）</text>
  <rect x="20" y="58" width="250" height="120" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="32" y="79" font-size="13" font-weight="700" fill="var(--text)">ハーネス（汎用版）</text>
  <text x="32" y="98" font-size="10.5" fill="var(--muted)">3 チームの Skill・Subagent</text>
  <text x="32" y="114" font-size="10.5" fill="var(--muted)">hooks のスクリプト・検査</text>
  <text x="32" y="130" font-size="10.5" fill="var(--muted)">マイグレのチーム（/mig-team）</text>
  <text x="32" y="146" font-size="10.5" fill="var(--muted)">写して配り、同期は PR</text>
  <rect x="20" y="196" width="250" height="120" rx="9" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8"/>
  <text x="32" y="217" font-size="13" font-weight="700" fill="var(--text)">知識</text>
  <text x="32" y="236" font-size="10.5" fill="var(--muted)">K1〜K10（業務・データの型・台帳</text>
  <text x="32" y="252" font-size="10.5" fill="var(--muted)">判定・アーキ・決定・過去案件）</text>
  <text x="32" y="268" font-size="10.5" fill="var(--muted)">読むだけ。持ち主ごとに承認</text>
  <text x="32" y="284" font-size="10.5" fill="var(--muted)">置き場所は未決（N11）</text>
  <text x="145" y="342" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">版を指定して読む</text>
  <text x="145" y="358" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">（どの版の知識で作ったかを残す）</text>
  <rect x="320" y="40" width="440" height="330" rx="10" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="334" y="62" text-anchor="start" font-size="13" font-weight="700" fill="var(--text)">{案件}-app — 案件のメンバーが毎日触る</text>
  <text x="334" y="86" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">置き場所</text>
  <text x="480" y="86" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">中身</text>
  <text x="616" y="86" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">タグ</text>
  <text x="670" y="86" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">承認</text>
  <line x1="330" y1="92" x2="750" y2="92" stroke="var(--border)"/>
  <text x="334" y="108" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">docs/01-requirements/</text>
  <text x="480" y="108" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">要件定義書一式</text>
  <text x="616" y="108" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">req/vN</text>
  <text x="670" y="108" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">PM</text>
  <line x1="330" y1="120" x2="750" y2="120" stroke="var(--border)"/>
  <text x="334" y="136" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">docs/02-design/</text>
  <text x="480" y="136" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">基本設計書一式</text>
  <text x="616" y="136" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">—</text>
  <text x="670" y="136" text-anchor="start" font-size="9.5" font-weight="400" fill="var(--muted)">設計の担当</text>
  <line x1="330" y1="148" x2="750" y2="148" stroke="var(--border)"/>
  <text x="334" y="164" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">specs/features/</text>
  <text x="480" y="164" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">Gherkin（受け入れの条件）</text>
  <text x="616" y="164" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">spec/vN</text>
  <text x="670" y="164" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">PM・業務の担当</text>
  <line x1="330" y1="176" x2="750" y2="176" stroke="var(--border)"/>
  <text x="334" y="192" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">specs/design/</text>
  <text x="480" y="192" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">詳細の YAML・対応表</text>
  <text x="616" y="192" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">spec/vN</text>
  <text x="670" y="192" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">PM・業務の担当</text>
  <line x1="330" y1="204" x2="750" y2="204" stroke="var(--border)"/>
  <text x="334" y="220" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">src/・tests/</text>
  <text x="480" y="220" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">コードとテスト（golden）</text>
  <text x="616" y="220" text-anchor="start" font-size="10" font-weight="700" fill="var(--accent2)">vX.Y.Z</text>
  <text x="670" y="220" text-anchor="start" font-size="9.5" font-weight="400" fill="var(--muted)">開発の担当</text>
  <line x1="330" y1="232" x2="750" y2="232" stroke="var(--border)"/>
  <text x="334" y="248" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">.claude/・CLAUDE.md</text>
  <text x="480" y="248" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">案件の設定・種別・hooks</text>
  <text x="616" y="248" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">—</text>
  <text x="670" y="248" text-anchor="start" font-size="9.5" font-weight="400" fill="var(--muted)">ハーネスの担当</text>
  <rect x="334" y="270" width="412" height="88" rx="8" fill="color-mix(in srgb,var(--ok) 7%,var(--bg2))" stroke="var(--ok)" stroke-width="1.4"/>
  <text x="346" y="290" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">.github/workflows/</text>
  <text x="346" y="308" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">spec-check・ci・review・build-loop（loop:run）・e2e</text>
  <text x="346" y="324" text-anchor="start" font-size="10" font-weight="400" fill="var(--muted)">release: アプリとスキーマの反映だけ（環境は変えない）</text>
  <text x="346" y="344" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--ok)">ルールセット: PR 必須・検査の合格・CODEOWNERS・force push 禁止</text>
  <rect x="320" y="400" width="440" height="128" rx="10" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="334" y="422" text-anchor="start" font-size="13" font-weight="700" fill="var(--text)">{案件}-infra — インフラの担当と IaC を書く担当だけ</text>
  <text x="334" y="444" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">IaC: 環境ごと（プレビュー・検証・本番）。何で書くかは N41</text>
  <text x="334" y="462" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">workflows: 差分の確認（PR ごと）・反映（マージ後。本番は人の承認）</text>
  <text x="334" y="480" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--warn)">環境（ネットワーク・DB の設定・IAM）を変える権限はここだけ</text>
  <text x="334" y="498" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">Issue は立てない。PR はアプリの Issue を指す</text>
  <text x="334" y="516" text-anchor="start" font-size="10.5" font-weight="400" fill="var(--muted)">環境の変更はインフラの PR を先にマージする</text>
  <path d="M540,400 L540,374" fill="none" stroke="var(--muted)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a28m)"/>
  <text x="548" y="390" text-anchor="start" font-size="9.5" font-weight="400" fill="var(--muted)">接続先などは AWS 側から読む（二重に持たない）</text>
  <path d="M270,108 L316,108" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#a28a)"/>
  <text x="293" y="100" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">導入</text>
  <path d="M270,256 L316,256" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#a28a)"/>
  <text x="293" y="248" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent2)">読む</text>
  <rect x="20" y="400" width="250" height="128" rx="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.8"/>
  <text x="32" y="421" font-size="13" font-weight="700" fill="var(--text)">Projects（案件ボード 1 枚）</text>
  <text x="32" y="440" font-size="10.5" fill="var(--muted)">アプリとインフラの Issue・PR を</text>
  <text x="32" y="456" font-size="10.5" fill="var(--muted)">1 枚に載せる</text>
  <text x="32" y="472" font-size="10.5" fill="var(--muted)">自動で載せる workflow は</text>
  <text x="32" y="488" font-size="10.5" fill="var(--muted)">リポジトリごと（Free は 1 つまで）</text>
  <rect x="810" y="40" width="350" height="488" rx="10" fill="color-mix(in srgb,var(--accent) 5%,var(--bg2))" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="824" y="62" text-anchor="start" font-size="13" font-weight="700" fill="var(--text)">AWS</text>
  <rect x="826" y="76" width="318" height="92" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="838" y="97" font-size="13" font-weight="700" fill="var(--text)">直近: 検証環境（ECS・Aurora）</text>
  <text x="838" y="116" font-size="10.5" fill="var(--muted)">インフラのリポジトリが IaC で作る</text>
  <text x="838" y="132" font-size="10.5" fill="var(--muted)">E2E の実行先（いまは Vercel のプレビュー）</text>
  <text x="838" y="148" font-size="10.5" fill="var(--muted)">AI に書き込みの鍵は渡さない（OIDC）</text>
  <rect x="826" y="180" width="318" height="76" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="838" y="201" font-size="13" font-weight="700" fill="var(--text)">直近: エビデンスの置き場所（S3）</text>
  <text x="838" y="220" font-size="10.5" fill="var(--muted)">いまは Actions の成果物（保存の期間は未確認）</text>
  <text x="838" y="236" font-size="10.5" fill="var(--muted)">現新比較の結果もここへ</text>
  <rect x="826" y="268" width="318" height="92" rx="9" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4"/>
  <text x="838" y="289" font-size="13" font-weight="700" fill="var(--text)">近い将来: 仕様のカタログ</text>
  <text x="838" y="308" font-size="10.5" fill="var(--muted)">ファイル: S3（GitHub から同期）</text>
  <text x="838" y="324" font-size="10.5" fill="var(--muted)">項目の対応: Glue Data Catalog の業務文脈</text>
  <text x="838" y="340" font-size="10.5" fill="var(--muted)">AI へ: AWS Context か Bedrock KB</text>
  <rect x="826" y="372" width="318" height="48" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="838" y="393" font-size="13" font-weight="700" fill="var(--text)">G3: ループを回すランナー（ECS など）</text>
  <path d="M746,300 L786,300 L786,130 L822,130" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#a28c)"/>
  <text x="778" y="296" text-anchor="end" font-size="9.5" font-weight="700" fill="var(--accent)">アプリ</text>
  <path d="M760,450 L798,450 L798,150 L822,150" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#a28c)"/>
  <text x="790" y="446" text-anchor="end" font-size="9.5" font-weight="700" fill="var(--accent)">環境</text>
  <path d="M746,316 L774,316 L774,226 L822,226" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#a28c)"/>
  <path d="M746,336 L762,336 L762,314 L822,314" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#a28c)"/>
  <text x="590" y="556" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">全体が案。仕様書の正本はアプリのリポジトリに残し、AWS のカタログへは同期だけ（正本を移すかは N44）。2 つに分けるかは N46</text>
  <text x="590" y="574" text-anchor="middle" font-size="10.5" font-weight="400" fill="var(--muted)">AWS Context は東京で提供されていない。検証環境はまだ無い（D-12）</text>
</svg>

<!-- /diagram:a-28 -->

### 9.1 リポジトリの分け方 — 案件ごとに 2 つ

**案件ごとのリポジトリは、アプリ（`{案件}-app`）とインフラ（`{案件}-infra`）の 2 つにする案だ（N46）。** GitHub に慣れた人が少ないことを前提に、案件のメンバーが毎日触るのはアプリのリポジトリ 1 つで済むようにする。ハーネスは汎用版の持ち物で、案件のメンバーは直さない（直すと同期で衝突として PR に出る。不具合は汎用版への要望 `docs/00-project/harness-feedback.yaml` に残す。§8.9）。知識は読むだけ。

| リポジトリ | 中身 | 案件のメンバー | 直す人 | 版の付け方 |
|---|---|---|---|---|
| **アプリ**（案件ごと） | 要件定義書・設計書・**仕様書**（Gherkin・詳細の YAML）・コード・テスト・アプリの CI | **毎日触る** | 3 チームと人 | 要件のタグ・設計（仕様）のタグ・リリースのタグ |
| **インフラ**（案件ごと） | IaC（環境ごと）・反映の workflow | インフラの担当だけ | インフラのチーム（`infra-architect`・`iac-engineer`・`deploy-engineer`。`infra-reviewer` は読むだけ。§6・§8.9）と、承認する人（インフラの担当） | 反映のタグ |
| ハーネス（共通。汎用版のリポジトリ） | 3 チームの Skill・Subagent・hooks・ルールのひな形・検査のスクリプト・テンプレート・マイグレのチーム（`/mig-team`） | 触らない（案件のリポジトリを作るときに写し、直しは同期の PR で受け取る） | ハーネスの担当。外側のループ（振り返り）の改善案を人がチェックして取り込む | 汎用版の版（`harness.yaml` の version と `.harness/lock.yaml`） |
| 知識（共通） | K1〜K10（業務・データの型・台帳・判定・アーキ・決定・過去案件・開発の仕方） | 触らない（読むだけ） | 持ち主ごと（CODEOWNERS）。置き場所は N11 で未決 | 知識のタグ |

アプリとインフラを分ける理由:

| 理由 | 中身 |
|---|---|
| 権限 | 環境（ネットワーク・DB のインスタンスと設定・IAM）を変える権限を、インフラのリポジトリの Actions だけに渡す。アプリのリポジトリに渡すのは、アプリの反映（イメージの登録とサービスの更新）と、DB のスキーマの反映（`deploy-db`。移行用のタスクだけを動かせる権限: そのタスクの `ecs:RunTask` と、移行用のタスクロールへの `iam:PassRole`）だけ。どちらも GitHub OIDC で、信頼の条件でリポジトリを絞る（案。確認事項一覧の AI-08-14） |
| レビュー | 環境の変更（費用・セキュリティ・本番）を、アプリの変更とは別の人が別の観点で見る |
| 変える頻度 | アプリは毎日、環境はまれ。インフラのリポジトリを触る人は少なくてよい |

2 つをまたぐときの決まり（案）:

| # | 決まり | 理由 |
|---|---|---|
| 1 | Issue はアプリのリポジトリにだけ立てる。インフラの PR は本文にアプリの Issue（`{組織}/{案件}-app#123` の形）を書く | 探す場所を 1 つにする |
| 2 | Projects（案件ボード）は 1 枚にし、両方の Issue・PR を載せる | Projects はほかのリポジトリの Issue・PR を載せられる。自動で載せる workflow はリポジトリごとに要り、作れる数は GitHub Free 1・Pro と Team 5・Enterprise Cloud 20（公式ドキュメント）。2 つを自動で載せるには Free では足りない（確認事項一覧の AI-08-15） |
| 3 | 環境の変更が要るときは、インフラの PR を先にマージし、アプリの PR はそのあと | アプリが、まだ無い環境を前提にしない |
| 4 | 接続先などの環境の値はアプリのリポジトリに書かず、AWS 側（Parameter Store など）から読む | 同じ値を 2 か所で持たない |
| 5 | 実装のループがインフラを読む必要があるときは、Actions でインフラのリポジトリを読み取りだけで取り出す | 書き込みはインフラのチームとインフラの担当に限る（§8.9） |

**仕様書をアプリのリポジトリに置く理由**: 仕様・実装・テストを同じ Git で版管理し、仕様の変更とコードの変更を同じ PR で見られるようにする（BDD の記事の主張と同じ。インプリメント設計「BDD のループ」 §2）。仕様だけ別のリポジトリにすると、どの版の仕様でどのコードが通ったかが追えなくなる。

### 9.2 2 つのリポジトリの構成（案）

```
{案件}-app/
├── CLAUDE.md               §8.2。案件の種別（project_type）も書く（正本は project.yaml）
├── project.yaml            案件の種別（project_type）・data_migration・インフラのリポジトリの名前（infra_repo）・/pj の既定
├── .claude/
│   ├── settings.json       権限・hooks（H1〜H13）。汎用版から写す
│   ├── rules/              §8.3
│   └── skills/ agents/     汎用版から写したものと、案件固有のもの
├── .harness/lock.yaml      写した汎用版の版とファイルのハッシュ（同期のコマンドが使う）
├── .mcp.json               版を固定。チケット・チャットの MCP（認証情報は環境変数）。M365 は claude.ai のコネクタで、ここには書かない
├── docs/
│   ├── 00-project/         決定の記録（decisions.yaml。DC-NNN）と実行の記録（runs/。/pj の答え・読んだ版・結果）。§8.9
│   ├── 01-requirements/    要件定義書一式（業務要件・システム要件）・RFP 項目一覧・問合せ一覧・用語集（YAML が原本。人が読む形は生成する。RFP の原本は置かない）
│   ├── 02-design/          基本設計書一式（同上）
│   └── templates/          顧客の指定の様式（Word・Excel・PowerPoint。§8.8）
├── specs/
│   ├── features/{業務}/    Gherkin（*.feature）。AI が読む本体
│   ├── design/{業務}/      詳細の YAML（画面・API・ルール、entities/ にエンティティ定義。データ移行が有なら対応表も）
│   └── unit/{業務}/        単体テスト仕様（UT-NNN。パターンと期待値）
├── db/
│   ├── schema.sql          あるべき姿の DDL（YAML から生成。手で直さない）
│   ├── migrations/         スキーマの版（SQL。Actions が PR に足す）
│   ├── reference/          リファレンス値（インフラ構成 §8.2 の ②）
│   └── data/               データの移し替え（人が書く）
├── src/
├── poc/                    PoC（凍結していない仕様で一部の機能だけ。poc-builder が作る。§8.9）
├── Dockerfile・compose.yaml 開発の環境（env-engineer が作る。D-21）
├── migration/              移行のスクリプト（データ移行が「有」のとき）
├── tests/
│   ├── steps/              ステップ定義
│   ├── golden/             現行の出力（マイグレ・混在だけ）
│   ├── unit/
│   └── e2e/
└── .github/
    └── workflows/          §9.4

{案件}-infra/
├── CLAUDE.md               IaC の決まり（短く）
├── infra.yaml              環境の設計（infra-architect が書く。§8.9）
├── .claude/
│   └── settings.json       権限・hooks（本番への書き込みを止める）
├── envs/
│   ├── preview/            E2E のプレビューの環境
│   ├── staging/            検証環境
│   └── prod/               本番（変更は人の承認）
├── modules/
└── .github/
    └── workflows/          差分の確認（PR ごと）・反映（マージ後。本番は人の承認）
```

汎用版 0.2.0 のインフラのひな形（`payload-infra/`）は、環境を `envs/poc/`（Vercel + Neon）と `envs/aws/` の 2 つに分けている。上の preview・staging・prod の分け方とはまだ揃えていない（§8.9）。

取り込んだ議事録・チケット・チャットと RFP の原本はリポジトリに置かない（D-17）。要望一覧・RFP 項目一覧の出典は元の場所へのリンクだけにする。議事録を MD ファイルなど AI が判断しやすい形で運用する場合の置き場所は、[PJ 運営ガイド](../pj-operation-guide.md)で整理してから本書に合わせる。

### 9.3 Issue・ラベル・ブランチ

| もの | 決まり（案） |
|---|---|
| ラベル | `team:req` / `team:design` / `team:build`、`gate:req-approval` / `gate:spec-freeze` / `gate:acceptance`、`loop:run`（ループの起動）、`loop:blocked`（人を呼んだ） |
| Issue | アプリのリポジトリにだけ立てる。要件定義・設計は案件の Issue 1 本にチェックリスト。実装は**シナリオのまとまり（feature）ごとに 1 本** |
| ブランチ | `{type}/{日付}-{概要}`（インプリメント設計「GitHub」 §2 の形）に揃え、`{type}` にチームを入れる: `req/{日付}-{概要}`・`design/{日付}-{概要}`・`build/{日付}-{feature}`。ループは 1 feature 1 ブランチ。チームを `{type}` にするのは、ブランチ名からどのチームの作業か（どの CODEOWNERS とどの hooks が効くか）を読めるようにするため |
| Projects | 案件ボード。列は関門に合わせる（要件 → 要件の承認待ち → 設計 → 設計の承認待ち → 実装のループ → 受入待ち → 完了） |
| タグ | `req/vN`（要件の承認）・`spec/vN`（設計の承認と仕様書の凍結）・`vX.Y.Z`（リリース） |

### 9.4 守る設定と Actions

| 設定 | 中身（案） |
|---|---|
| CODEOWNERS | `docs/01-requirements/` → PM（用語集 `glossary.yaml` は PM と業務の担当。§4.7）、`docs/02-design/` → 設計の担当、**`specs/features/`・`specs/design/` → PM と業務の担当（受け入れの条件と、その期待値の細部だから）**、`specs/unit/` → 設計の担当と業務の担当（期待値）、`specs/design/{業務}/entities/`・`db/` → データスチュワード（§5.6）、`tests/golden/` → 業務の担当（マイグレ・混在）、`tests/steps/` → 開発の担当。インフラのリポジトリは全体をインフラの担当 |
| ルールセット（main の保護） | PR 必須・検査の合格が必須・CODEOWNERS の承認が必須・force push の禁止・**マージ前にブランチを最新にすることを必須**（スキーマのマイグレーションの版がぶつからないように。§5.6） |
| `spec-check` | PR ごと。Gherkin の構文・タグ（要件 ID が実在するか）・§5.4 の ID のつながり。業務要件のつながり（§4.8 の 4 つの検査。案）。用語の検査（§4.7。止めるか警告にとどめるかは N51）。単体テスト仕様の網羅（§5.7）。凍結した版から `specs/` が変わっていたら人の承認を要求する。変わった YAML から生成した HTML のプレビューを PR に付け、承認する人はそれを見る。要件の PR では、RFP の全項目の行き先と、設計に要る項目・曖昧な言葉・未回答の問合せ（§4.6）を見る |
| `req-release` | PM が起動する。要件の検査（RFP の行き先・未回答の問合せ・業務要件のつながり・候補のままの用語。用語で止めるかは N51）を通したら、要件のタグ（`req/vN`）を打つ。タグはこの workflow だけが打てる（タグのルールセット。§4.6） |
| `build-loop` | ラベル `loop:run` で起動。claude-code-action でループを回す（インプリメント設計「BDD のループ」 §4） |
| `db-migrate` | エンティティ定義の YAML が変わった PR ごと。DDL を生成し、スキーマの次の版を PR に足し、同じ workflow の中で検査する（§5.6） |
| `ci` | 型・lint・単体テスト・API のテスト。単体テストと単体テスト仕様の対応（`UT-NNN`）を検査する（§5.7） |
| `e2e` | プレビューの環境に出して E2E を回し、エビデンスを成果物として残す（インプリメント設計「BDD のループ」 §6）。プレビューの環境は、インフラのリポジトリで前もって作った共有の環境とし、アプリのリポジトリはサービスの更新だけを行う（案。確認事項一覧の AI-08-30） |
| `review` | 観点を分けた AI のレビュー（本リポジトリの `claude-code-review.yml` と同じ形） |
| `release` | アプリを反映する（GitHub OIDC。環境は変えない。[インプリメント設計「クラウド」](04-cloud.md)） |
| `poc-deploy` | 人が手で起動する。`poc/` を Vercel + Neon に出す（§8.9） |
| インフラの workflow | インフラのリポジトリで、PR ごとに差分を確かめ、マージ後に反映する。本番は環境ごとの承認を通す |
| `sync-catalog`（近い将来） | 承認した仕様書と設計の項目を AWS のカタログへ同期する（§10.2） |

**本リポジトリは CODEOWNERS もルールセットも使っていない**（[インプリメント設計「GitHub」](03-github.md) §3）。案件の 2 つのリポジトリでは最初から入れる。

---

## 10. AWS の扱い

### 10.1 直近（検証環境ができてから）

| 使うところ | 中身（案） | いま |
|---|---|---|
| E2E の実行先 | PoC 段階は Vercel のプレビュー（D-12）。AWS の検証環境ができたら、IaC で作った検証環境（ECS・Aurora）に出して E2E を回す | 検証環境は無い（D-12） |
| エビデンスの置き場 | Actions の成果物（artifact）。検証環境ができたら S3 に移す | — |
| 認証 | GitHub OIDC。長期の鍵を置かず、AI に書き込みの鍵を渡さない。環境を変えるロールはインフラのリポジトリだけ、アプリのリポジトリはアプリとスキーマの反映だけ（§9.1） | 本リポジトリでは使っていない |
| 環境のデータ・運用 | [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.10・§9.11 のとおり（IaC・AWS Ops Agent は読み取りから） | — |

### 10.2 近い将来 — 仕様書を AWS のカタログで管理する

仕様書を AWS のカタログで管理したい意向があり、直近は GitHub に置く案だ。[データの置き場所と管理](../architecture/05-data-future.md) と同じく、**版と承認は GitHub に残し、Actions が AWS へ同期する**形を案にする。

| 置くもの | AWS の置き場所（案） | 理由・未確認 |
|---|---|---|
| 仕様書のファイル（Gherkin・YAML・設計書の書き出し） | S3 | 文書の置き場所 |
| 仕様の項目（要件・機能・シナリオ・エンティティの対応） | Glue Data Catalog の業務文脈 | Glue Data Catalog はデータのメタデータの置き場所で、**文書そのものを置く所ではない**。項目の対応だけを載せる案。東京で使えるかは未確認（[データの置き場所と管理](../architecture/05-data-future.md) §9.1、確認事項一覧の AI-08-9） |
| エージェントへの渡し方 | AWS Context（MCP）か、Bedrock のナレッジベース | AWS Context は東京で提供されていない（[データの置き場所と管理](../architecture/05-data-future.md)） |
| エビデンス | S3（保存の期間は契約と監査で決める） | — |

**正本を AWS へ移すかは決めていない**（§11 の N44）。移すなら、承認（CODEOWNERS）と版（タグ）を AWS 側でどう持つかを先に決める必要がある。

### 10.3 ループを回す場所

GitHub が用意する使い捨ての Ubuntu から始め、回数が増えたら AWS 上の自前のランナー（ECS など）に移す案だ（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §9.7。N32 の候補: オーケストレーターの置き場所）。実行の時間の上限と費用は未確認（確認事項一覧の AI-08-10）。

---

## 11. 決めること

| # | 決めること | 選択肢（案） | 本書の推し |
|---|---|---|---|
| N43 | BDD の実行の道具（Gherkin をどう動かすか） | playwright-bdd（Playwright のランナーで動かす） / Cucumber.js と Playwright | playwright-bdd（インプリメント設計「BDD のループ」 §6.1） |
| N44 | 仕様書（Gherkin・AI 用の設計書）の正本をいつ AWS のカタログへ移すか | GitHub のまま同期だけ / 正本ごと移す | GitHub を正本にし、同期だけ（§10.2） |
| N45 | 要件定義チームに顧客の RFP・議事録・チャット・チケットを読ませてよい範囲（伏せ字・置き場所・契約） | MCP で都度読み、原文を置かない / API で取り込み、伏せ字で置く / 読ませない | **決定（D-17）**: MCP で都度読み、原文を置かない。議事録の運用の形は PJ 運営ガイドで整理してから合わせる |
| N31（既存） | 過去の受託・SES の知識をどこまで Claude Code に読ませてよいか | 決まるまで `estimator` は過去案件の型（K9）を引けない | 未決のまま |
| N11（既存） | 知識をどのリポジトリに置くか | 製品のリポジトリの中 / 知識専用 | 未決のまま |
| N32 の候補（既存） | オーケストレーターの置き場所 | GitHub Actions / AWS 上のワークフロー | G1〜G2 は Actions |
| N15（既存） | 移行ツール（差分を取る道具）を何にするか | Atlas / sqldef / Alembic（生成器がモデルを出す場合）ほか | 差分から次の版を作れて、RLS のポリシーを扱えるもの（§5.6） |
| N46 | 案件のリポジトリをアプリとインフラの 2 つにするか | 2 つ / 1 つ（パスと環境の承認で分ける） | 2 つ（§9.1） |
| N47 | マイグレーションの現新比較で、許容する差の範囲と合格の条件を誰が決めるか | 顧客の業務の担当 / PM / 両方の合意 | 顧客の業務の担当が決め、PM が記録する |
| N48 | 現行のソースと本番のデータの写しを、どこで・どう伏せて AI に扱わせるか | 顧客の環境で動かす / 伏せて検証環境へ持ち出す / 出力だけを受け取る | 契約を確かめてから。決まるまで現新比較は出力を受け取る形 |
| N49 | 問合せ一覧を顧客とどの形でやり取りするか。回答期限の既定をどうするか | Excel を送る / 顧客のチケット管理に起票する / 共有の SharePoint のリスト | **決定（D-18）**: 既定は Excel、顧客の指定があればその形式。やり取りは AI からも見られるようにし、置き場所は案件ごとに決める。回答期限の既定は未決 |
| N50 | 議事録・チャット・チケットの伏せ方（伏せる範囲・人の仮の名前）。RFP の時点の AI 利用の合意がその後の会議にも及ぶか | 同じ人を同じ記号にする / 役割で書く | 記号にする案（§4.5）。RFP と取り込みの経路は D-19 で決めた（RFP は伏せない。API は置かず MCP か公式の Plugin・Skill） |
| N51 | 用語集で案件ごとに決めた用語を、共通の知識の K1 へ戻すか。用語の検査で止めるか警告にとどめるか。用語集を顧客にも承認してもらうか | 案件だけ / K1 へ戻す（伏せて）。止める / 警告。顧客も承認する / 社内（PM と業務の担当）で確定する | 案件だけで始める。使わない言い方は止め、候補のままの用語は要件のタグの前に止める。顧客の承認は要件の読み合わせ（§4.4 の 5）で一緒に取る |
| N52 | 業務要件を誰が書き、誰が確定するか。業務要件の読み合わせを、要件の承認とは別の関門にするか | 顧客が書く / `biz-analyst` が原案を書き顧客の業務の担当が確定する。要件の承認の中で行う / 別の関門にする | `biz-analyst` が原案を書き、顧客の業務の担当が確定する。原案を当社が書くことは契約に書く（DS-120 は業務要件定義書を発注者が作るものとする）。関門は増やさず、段 2 の終わりに読み合わせる |
| N53 | Word・Excel・PowerPoint の社内の標準の様式を作るか。それまで公的な様式（デジタル庁・IPA）を仮に使うか。説明の資料の様式。図の部品をどうハーネスに移すか | 公的な様式のまま / 社内で作る。部品をそのまま移す / 案件ごとに写す | 試しのリポジトリでは公的な様式で始め、使ってから社内の標準を決める。図の部品は汎用版に移す |
| N54 | インフラのチームが AWS の環境を、人の承認なしで反映まで進めてよいか（オーナーの言葉は「自立でデプロイまで」。D-21） | 承認なしで反映まで / plan まで進めて環境ごとの人の承認で止める | plan まで進めて人の承認で止める（汎用版 0.2.0 の形。本番に触れる変更は人の承認とする §8.3 の `infra.md` に合わせた。§6・§8.9） |

N43〜N54 は[未決事項台帳](../open-questions.md)の起票前の候補に足した。**N45 と N49 は決定し、台帳の D-17・D-18 に移した。N50 のうち RFP と取り込みの経路も決定し、D-19 に移した**（上の表の行は経緯として残す）。**作る順（G1 で 1 機能を通す）はインプリメント設計「BDD のループ」 §8 に置く。**

**ハーネスの配り方は D-20、技術選定の既定と段の分け方は D-21 で決定済み。** IaC を何で書くか（N41）は未決のまま、汎用版では Terraform を仮置きにした（§8.9）。AWS を人の承認なしで反映まで進めるか（N54）も未決。

---

## 12. 採らなかった案

| 案 | 採らなかった理由 |
|---|---|
| 3 チームを 1 つのチームにまとめる | 1 セッションに 1 チームで入れ子にできず、チームメイトは 3〜5 人が勧められている。要件・設計・実装は承認の関門で区切られ、同時には動かない（§2・§3） |
| Agent Teams を使わず、全部 Subagent で回す | 要件の抜けや設計の食い違いは、観点の違う担当が互いに指摘し合う場面で見つかる。Subagent は結果を親に返すだけで、担当どうしが話さない。ただし Agent Teams は実験的なので、同じ定義を Subagent として呼ぶ逃げ道は残す（§3） |
| 実装も Agent Teams で回す | ヘッドレス（Actions）ではチームメイトを作れない。無人で何周も回すには向かない（§3） |
| 単体テストの観点を実装のループの中で選ぶ（前の版の案） | 書く AI と周回ごとにパターンが変わり、期待値をテストを書く側が決めることになる（§5.7） |
| 仕様書だけを別のリポジトリに置く | どの版の仕様でどのコードが通ったかが追えなくなる（§9.1） |
| 業務フローを機能要件の中に置き、業務要件を分けない（前の版） | 誰の業務を良くするかが書かれず、根拠の無い機能を検査で拾えない（§4.8） |
| AI に用語を確定させる | 意味の取り違えを防ぐという目的に反する。意味を決めるのは業務を知る人で、AI は候補を上げるまで（§4.7） |
| 用語集を置かず、レビューだけで言葉の揺れを見る | 揺れを拾うのが毎回のレビューの判断任せになり、エンティティの名前との対応を機械で確かめられない（§4.7） |
| 用語を共通の知識 K1 だけで持つ | 顧客ごとの言い方や、案件の中だけの意味を持てない（§4.7。K1 へ戻すかは N51） |
| 案件を 1 つのリポジトリにまとめる（アプリと IaC を同じ所に） | 案件のメンバーが触る場所は 1 つで済むが、環境を変える権限とレビューをアプリと分けにくい。パスと環境の承認でも分けられるため、2 つにする利点は権限とレビューの分けやすさにある（N46） |
| 知識も案件のリポジトリに入れる | 案件ごとに複製され、直しが案件の数だけ要る。ハーネスは写して配ることにしたが（D-20）、直しは同期のコマンドが届ける。知識にはその仕組みが無い |
| ハーネスを Plugin で配る（前の版の案） | Plugin で配った Subagent では hooks・MCP・権限のモードが無視される（§8.5）。案件のリポジトリに実体を置けば、案件の中で読める（直したものは同期で衝突として PR に出る）。更新は `/sync-projects` の PR で届け、手の同期が守られない問題は `.harness/lock.yaml` と PR で機械に寄せる（D-20） |
| 型ごとに要件定義・設計・実装のチームを別に持つ（マイグレーション専用の 3 チーム） | 関門・Skill・hooks・ルールが型の数だけ増え、ハーネスの担当が持ちきれない。足すのは、現行を引き継ぐ部分だけを受け持つマイグレのチーム 1 つにする（§7） |
| チームを増やさず、各チームに担当と検査を足す（前の版の案） | 新規の案件でも現行の担当と検査をチームに抱え、呼ぶかどうかを 1 か所で決められない。混在の案件で現行を引き継ぐまとまりだけを回せない（§7.1） |
| Subagent の定義に hooks・MCP・権限を書く | Plugin で配ると無視され、`-p` では hooks が動かない（§8.5） |
| 仕様書の正本を最初から AWS のカタログに置く | 承認（CODEOWNERS）と版（タグ）を AWS 側で持つ方法が決まっていない（§10.2。N44） |

---

## 13. 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| Claude Code 公式ドキュメント（agent-teams・sub-agents・hooks・skills・memory・headless・github-actions） | curl で Markdown を取得（2026-12-18） | §3・§8 |
| [Project Management Body of Knowledge（Wikipedia）](https://en.wikipedia.org/wiki/Project_Management_Body_of_Knowledge) | curl（15,782 字） | 第 8 版（2025）が 6 つの原則と 7 つのパフォーマンス領域を持つこと |
| [PMBOK Guide 7th vs 8th Edition（BrainBOK）](https://www.brainbok.com/blog/pmp/pmbok-guide-7th-vs-8th-edition-what-has-changed) | curl（28,839 字）。**二次情報** | 7 つの領域の名前・40 のプロセスと旧プロセスとの対応 |
| [Ubiquitous Language（Martin Fowler の bliki、2006-10-31）](https://martinfowler.com/bliki/UbiquitousLanguage.html) | curl（1,705 字）。Evans の原著は読んでいない | §4.7 |
| [デジタル・ガバメント推進標準ガイドライン 実践ガイドブック（DS-120、デジタル庁、2026-06-12）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) | curl で PDF を取得（460 ページ・24,998,886 バイト）。pypdf で抜き出して読んだのは第 3 編第 4 章 Step.7（PDF の 182〜184 ページ）、第 3 編第 5 章 Step.1・Step.5・Step.6（PDF の 189・202〜203・223 ページ）と、非機能要件の目次（PDF の 187 ページ）。先に 2024-05-31 版で読み、2026 年版で同じ文があることを確かめた | §4.8 |
| [DS-120 の各種テンプレート（ZIP、2026-07-15 更新）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/9117f22a/20260715_resources_standard_guidelines_guideline_07.zip) | curl（7,963,827 バイト）。中のファイル名と、要件定義書標準テンプレート（docx）の見出しを抜き出して読んだ。中身の本文は読んでいない。使用条件はデジタル庁のサイトの利用規約（公共データ利用規約 PDL1.0。出典を書き、加工したら加工した旨と主体を書く） | §4.8・§8.8 |
| [非機能要求グレード（IPA）](https://www.ipa.go.jp/archive/digital/iot-en-ci/jyouryuu/hikinou/ent03-b.html) | curl でページと一括ダウンロードの ZIP（10,081,446 バイト）を取得し、ファイル名と使用条件のページを読んだ。活用シート（xls）の中身は開いていない | §8.8 |
| [ユーザが自ら実践！最新事例で学ぶ要件定義の勘どころ 第一部 全体概要（IPA、2020）](https://www.ipa.go.jp/files/000085749.pdf) | curl で PDF を取得（76 枚・39,688 字）。「ユーザのための要件定義ガイド 第 2 版」の解説資料で、ガイドの本体（498 ページ）は読んでいない | §4.8 |
| PMI の公式ページ（`pmi.org/standards/pmbok`） | curl を拒まれた（エラーのページだけ） | — |
| [特許庁 設計書関連図（様式案 1）](https://www.jpo.go.jp/system/laws/sesaku/gyomu/document/system_kouchiku_17/yosiki_1.pdf) | curl で PDF を取得して読んだ（1 ページ・252,319 バイト。User-Agent を付けないと 403 を返す） | §5.1・§5.4 |
| [C4 モデル](https://c4model.com/) | curl（733 字。トップページの概要だけ） | §5.1 |
| [arc42 の 12 章](https://arc42.org/overview) | curl（2,144 字） | §5.1 |
| [Why AI Coding Agents Still Need Clear Specs（O'Reilly Radar）](https://oreillyradar.substack.com/p/why-ai-coding-agents-still-need-clear) | curl（14,386 字） | §5.2（下書き・攻めるレビュー・人の承認） |
| [Executable Specs as Guardrails for AI Coding Agents（aq.dev。ベンダーの記事）](https://aq.dev/guides/executable-specs-for-ai-coding-agents/) | curl（14,174 字） | §8.6 の H3 の理由 |
| [レガシー刷新の勘どころ（IPA のセミナー資料、2019 年。システム再構築を成功に導くユーザガイドの解説）](https://www.ipa.go.jp/archive/files/000073571.pdf) | curl で PDF を取得して読んだ（39 ページ・12,114 字）。ガイドの本体は読んでいない | §7.1（現行踏襲の「現行」のギャップ・業務継続性・現行システムの調査・分析） |
| [Characterization test（Wikipedia）](https://en.wikipedia.org/wiki/Characterization_test) | curl（7,448 字） | §7.3（golden master は正しさを示さない・揺れる値を伏せる） |
| [Surviving Legacy Code with Golden Master and Sampling（J. B. Rainsberger）](https://blog.thecodewhisperer.com/permalink/surviving-legacy-code-with-golden-master-and-sampling) | curl（14,743 字） | §7.3（golden master は出力のごく一部しか表さない） |
| [Backlog MCP Server（ヌーラボ、GitHub の README）](https://github.com/nulab/backlog-mcp-server) | curl（31,065 字。ナビゲーションを含む） | §4.5 |
| [Atlassian MCP server（Atlassian Support）](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/) | curl（6,950 字） | §4.5 |
| [Slack MCP Server（Slack の開発者向けドキュメント）](https://docs.slack.dev/ai/slack-mcp-server/) | curl（14,828 字） | §4.5 |
| [Microsoft 365 connector（Claude の公式ドキュメント）](https://claude.com/docs/connectors/microsoft/365) | curl（15,724 字） | §0・§4.5・§8.7 |
| [Connect Claude Code to tools via MCP（Claude Code の公式ドキュメント）](https://code.claude.com/docs/en/mcp) | curl（197,878 字。claude.ai のコネクタの節と組織の道具の設定の節を読んだ） | §4.5 |
| [Tools reference（Claude Code の公式ドキュメント）](https://code.claude.com/docs/en/tools-reference) | curl（91,655 字。Read の PDF の節を読んだ） | §4.5 |
| [anthropics/skills（GitHub の README）](https://github.com/anthropics/skills) | curl（5,547 字） | §4.5・§8.8 |
| [anthropics/claude-plugins-official（marketplace.json）](https://github.com/anthropics/claude-plugins-official) | curl（190,849 バイト。Microsoft・Office・Teams・SharePoint などで検索し、Microsoft 365 の Plugin が無いことを確かめた） | §0 |
| [microsoft/markitdown（GitHub の README）](https://github.com/microsoft/markitdown) | curl（21,555 字） | §4.5 |
| [Work IQ MCP overview（Microsoft Learn）](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/work-iq/mcp/overview)・[Work IQ のブログ（2026-06-02）](https://devblogs.microsoft.com/microsoft365dev/work-iq-production-ready-intelligence-for-every-agent/) | curl（4,623 字・15,573 字） | §4.5 |
| [Triggering a workflow（GitHub Docs）](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow) | curl（34,737 字） | §5.6（GITHUB_TOKEN で起きたイベントでは別の workflow が起動しない） |
| [About rulesets（GitHub Docs）](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) | curl（10,377 字） | §4.6（ルールセットはタグにも効き、例外に GitHub App を指定できる） |
| [Automatic Schema Migration Planning（Atlas）](https://atlasgo.io/versioned/diff) と [Feature Compatibility](https://atlasgo.io/features)・[Migration Linting](https://atlasgo.io/versioned/lint)・[HCL の Row Level Security](https://atlasgo.io/atlas-schema/hcl) | curl（38,477 字・15,806 字・26,985 字・91,984 字。字数はナビゲーションを含む） | §5.6（差分からマイグレーションを作る・無償版と有償版の範囲） |
| [Auto Generating Migrations（Alembic）](https://alembic.sqlalchemy.org/en/latest/autogenerate.html) | curl（39,185 字） | §5.6（生成物は候補・名前の変更は検出できない） |
| [sqldef（GitHub の README）](https://github.com/sqldef/sqldef) | curl（12,644 字） | §5.6 |
| [Adding items automatically（GitHub Docs）](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/adding-items-automatically) と [Adding items to your project](https://docs.github.com/en/issues/planning-and-tracking-with-projects/managing-items-in-your-project/adding-items-to-your-project) | curl（5,663 字・8,734 字） | §9.1（Projects にほかのリポジトリの Issue・PR を載せる・自動で載せる workflow の数） |

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [インプリメント設計「BDD のループ」](09-bdd-loop.md) — 実装チームのループ・仕様書の形・エビデンス
- [インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) — Subagent・Skill の作り方の決まり
- [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) — `model-gen`・`arch-gen`・検査 V1〜V8
- [インプリメント設計「GitHub」](03-github.md) / [インプリメント設計「クラウド」](04-cloud.md)
- [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) — ソフトウェアファクトリー（§9）
