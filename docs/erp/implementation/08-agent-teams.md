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

1. **チームは要件定義・設計・実装の 3 つと、インフラのリポジトリのチーム。3 つのチームの間に人の関門を 3 つ置く。** 関門は要件の承認・設計の承認（仕様書の凍結）・受入（E2E まで通したところで人がエビデンスを確かめる）だ（§2。[インプリメント設計「BDD のループ」](09-bdd-loop.md)）。インフラの環境は、設計で確定した技術スタックから、インフラのチームがインフラのリポジトリで IaC で作る（§6・[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1）
2. **チームの構成は、要件定義は PMBOK 第 8 版の 7 つのパフォーマンス領域、設計は特許庁の設計書関連図と C4 モデル・arc42 から引いた**（[インプリメント設計「要件定義チーム」](11-requirements-team.md)・[インプリメント設計「設計チーム」](13-design-team.md)。出典はこの頁の「出典」）
3. **要件定義と設計は手元の対話のセッションで、実装は GitHub Actions で回す（実装も G1 は手元で試し、G2 から Actions）。** Claude Code の Agent Teams（複数のセッションが話し合うチーム）は実験的な機能で、対話のセッションでしか作れないためだ（§3）
4. **hooks と権限は案件のリポジトリの設定（`settings.json`）に置き、Subagent の定義には置かない。** プロジェクトの Subagent の定義に書いた hooks は `-p` のセッションでは動かず、Plugin の Subagent では hooks・MCP・権限のモードが無視されるためだ（[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §5・§6）
5. **案件ごとのリポジトリはアプリとインフラ（IaC）の 2 つで、仕様書（Gherkin と詳細の YAML）はアプリのリポジトリに置き、コードと同じ PR で変える**（[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md)）。**ハーネスは汎用版のリポジトリ（`SAS-Sasao/growthnow-harness`）から写して配る（決定 D-20。[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §1・[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1）**。AWS のカタログ（S3・Glue Data Catalog・AWS Context）へは近い将来に GitHub から同期する案で、正本を移すかは未決（N44。[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §5）
6. **マイグレーションは別のチーム（`/mig-team`）にする。必ず呼ぶチームではない（決定 2026-12-22）。** 案件の種別がマイグレか混在のときだけ呼び、データ移行は種別とは別の印 `data_migration` で決める（[インプリメント設計「マイグレーションのチーム」](14-migration-team.md)）
7. **AI が読む本体は Gherkin（振る舞い）で、細部は詳細の YAML で補う。** Gherkin は顧客・PM・業務の担当も直接読んで承認する。**人が読む文書（HTML と Word・Excel・PowerPoint）は YAML から生成し**（YAML は人と AI の間の中間点）、DB の DDL とマイグレーションも YAML からプログラムで作る（[インプリメント設計「設計チーム」](13-design-team.md) §3・§6）
8. **単体テストのパターン（網羅の仕様と期待値）は、設計チームが詳細設計と同時に書き、仕様書と一緒に凍結する。** 実装チームはテストコードに起こす（TDD）だけにし、網羅はプログラムで判定する（[インプリメント設計「設計チーム」](13-design-team.md) §7）
9. **要件定義の入力（顧客の RFP・チャット・議事録・チケット）は MCP（公式の Plugin・Skill があればそれ）で読み、API での取り込みは置かない（D-19）。整理まで要件定義チームが行う。** RFP と Microsoft 365 の議事録・チャットは claude.ai の **Microsoft 365 のコネクタ**で読む案だ（Anthropic の公式の Plugin の一覧に Microsoft 365 の Plugin は無い）。議事録・チャット・チケットは伏せ字にしてから AI に渡し、RFP は伏せない（D-19。[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §1）
10. **要件が明確でないもの・設計できない粒度の記載は、問合せ一覧（`INQ-NNN`）にして顧客に聞く。** 問いの形にするのは AI、送るのは PM で、設計できない粒度の問合せが残ったままでは要件を承認しない（[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §2）
11. **用語の意味は人が用語集（ユビキタス言語。`TM-NNN`）で決め、AI は確定した用語だけで書く。** AI は顧客の言い方とのずれを候補に上げ、プログラム（`spec-check`）が使わない言い方とエンティティ名のずれを拾う（[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §3）
12. **要件定義の出すものは、業務要件とシステム要件に分ける。** 業務要件（`BR-NNN`）で誰の業務を、どう変えたいかを決め、システム要件（機能要件 `FN`・非機能要件 `NF`）は 1 行ずつ根拠の業務要件を持つ（[インプリメント設計「要件定義チーム」](11-requirements-team.md) §5）
13. **人が読む形は、HTML ならこの ERP PJ の図と同じ粒度で描き、Word・Excel・PowerPoint なら決まった様式に流し込む。** 様式は顧客の指定 → 社内の標準 → 仮に公的な様式（デジタル庁・IPA）の順で使う（[インプリメント設計「ドキュメント生成」](06-docs-generation.md) §3）
14. **技術スタックは、要件定義チームが全体図と案を出し、設計チームが確定し、実装チームが開発の前に環境を用意する（決定 D-21）。** 既定は開発が Ubuntu と Docker、RDB は PostgreSQL で、変えるときは理由を決定の記録に書く。案件の作業の入口は `/pj` の 1 つで、範囲・環境・上限を人が Q&A で選ぶ（[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1。試しで分かったことも同じ節）

---

## 1. 扱う仕組み

[システムインプリメント設計（親）](../system-implementation-design.md) §3 の仕組みのうち、本書が受け持つもの。実装の工程（L-08 実装・L-09 テスト・L-10 受入判定）は [インプリメント設計「BDD のループ」](09-bdd-loop.md) に置く。

| # | 仕組み | 本書で書くこと | ほかのサブ設計との分担 |
|---|---|---|---|
| L-02 | 要求ヒアリング | 顧客の RFP と議事録・チケット・チャットから要望を抜き出し、明確でないものを問合せ一覧にする（[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §1・§2） | — |
| L-03 | 要件定義 | 要件定義チームの構成と出すもの（[インプリメント設計「要件定義チーム」](11-requirements-team.md)） | — |
| L-04 | 見積もり | 工数・金額の見積もりの案（[インプリメント設計「要件定義チーム」](11-requirements-team.md)。金額を決めるのは人） | — |
| L-06 | 詳細設計 | 設計チームの構成と出すもの・設計書のつながり（[インプリメント設計「設計チーム」](13-design-team.md)） | AI 用の設計書の形はインプリメント設計「BDD のループ」 §3 |
| L-05・L-07 | 基本設計・設計レビュー | 設計チームの中での位置（[インプリメント設計「設計チーム」](13-design-team.md)） | 生成と検査の中身は「知識からデータモデル・アプリ構成を作る」 |
| X-01〜X-03・X-07 | Subagent・Skill・ルール・権限 | 3 チームで要る一覧と設定（[インプリメント設計「ハーネスの部品」](15-harness-parts.md)） | 作り方の決まり（命名・粒度・同期）は「AI 駆動開発の環境」 |
| X-09 | 記録と学習 | 実行の記録を残す hooks（[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §6 の H11） | — |
| L-13 | IaC | IaC をインフラのリポジトリに分けて置く（[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §1） | IaC の書き方（N41）は [インプリメント設計「クラウド」](04-cloud.md) |
| （親に項目なし） | マイグレーション | 種別がマイグレか混在の案件だけ呼ぶ別のチーム。データ移行は種別とは別の印で決める（[インプリメント設計「マイグレーションのチーム」](14-migration-team.md)） | 移行要件・移行方式は[成果物一覧](../requirements-deliverables.md)の D-5・G-5 |

[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md)は Subagent・Skill の**作り方の決まり**（命名・粒度・同期）を持ち、本書は**何を作るかの一覧**を持つ。

---

## 2. 全体像 — 3 つのチームと、人の関門

3 つのチームが人の関門をはさんで進む形を示す。左から右へチームの順に読み、下でハーネスと、版とファイルの置き場所（GitHub・AWS）を確かめる。

<!-- diagram:a-26 -->

<svg viewBox="0 -28 1084 724" role="img" aria-label="3 つのエージェントチームと人の関門の案。顧客との接点を要件定義チームが読み、要件の承認を経て設計チーム、設計の承認を経て実装チームへ渡る。実装の後に人がエビデンスを確かめる受入がある。下はハーネスと、GitHub と AWS の置き場所。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aTM" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bTM" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="208" y="0" width="224" height="270" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="534" y="0" width="224" height="270" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="860" y="0" width="224" height="270" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <path d="M180 130 L208 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <path d="M432 130 L453 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <path d="M513 130 L534 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <path d="M758 130 L779 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <path d="M839 130 L860 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <path d="M972 270 L972 292" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <path d="M432 454 L534 454" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <path d="M758 454 L860 454" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <path d="M646 488 L646 514" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aTM)"/>
  <path d="M972 488 L972 514" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aTM)"/>
  <text x="320" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">要件定義チーム</text>
  <text x="320" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">手元・Agent Teams</text>
  <g><title>Claude</title><rect x="218.0" y="13.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(221.1,16.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="214" y="48" width="212" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="320" y="68" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">リード: PM</text>
  <text x="320" y="85" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill req-team</text>
  <rect x="214" y="104" width="212" height="98" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="320" y="123.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">担当の受け持ち</text>
  <text x="320" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要望の抽出・スコープ・WBS</text>
  <text x="320" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能・非機能・構成と利用技術</text>
  <text x="320" y="174.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PJ 計画・課題とリスク・見積もり</text>
  <text x="320" y="191.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">問合せ一覧・レビュー 4 観点</text>
  <rect x="214" y="210" width="212" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="320" y="231" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出すもの</text>
  <text x="320" y="248" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">docs/01-requirements/</text>
  <text x="646" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">設計チーム</text>
  <text x="646" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">手元・Agent Teams</text>
  <g><title>Claude</title><rect x="544.0" y="13.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(547.1,16.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <rect x="540" y="48" width="212" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="68" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">リード: 設計の担当</text>
  <text x="646" y="85" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill design-team</text>
  <rect x="540" y="104" width="212" height="98" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="123.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">担当の受け持ち</text>
  <text x="646" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能・画面・IF・API・データ</text>
  <text x="646" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アーキテクチャ・諸元・モジュール</text>
  <text x="646" y="174.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI 用の設計書・単体テスト仕様</text>
  <text x="646" y="191.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">攻めるレビュー・3 観点</text>
  <rect x="540" y="210" width="212" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="231" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出すもの</text>
  <text x="646" y="248" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">docs/02-design/・specs/</text>
  <text x="972" y="20" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">実装チーム</text>
  <text x="972" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Actions・Subagent</text>
  <g><title>Claude</title><rect x="870.0" y="13.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(873.1,16.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <g><title>GitHub Actions</title><rect x="1052.0" y="13.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1055.1,16.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <rect x="866" y="48" width="212" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="972" y="68" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">オーケストレーター</text>
  <text x="972" y="85" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill build-loop</text>
  <rect x="866" y="104" width="212" height="98" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="972" y="123.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">担当の受け持ち</text>
  <text x="972" y="140.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">テストを先に書く（仕様から起こす）</text>
  <text x="972" y="157.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">実装（仕様書と期待値は直せない）</text>
  <text x="972" y="174.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">観点別のレビュー・リリース</text>
  <text x="972" y="191.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">エビデンス・運用の調査</text>
  <rect x="866" y="210" width="212" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="972" y="231" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出すもの</text>
  <text x="972" y="248" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">src/・tests/（IaC は別）</text>
  <rect x="0" y="48" width="180" height="164" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="6.0" y="119.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,122.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="104" y="75" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客との接点</text>
  <text x="104" y="92" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RFP・議事録・チャット</text>
  <text x="104" y="109" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">チケット（Backlog・</text>
  <text x="104" y="126" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Jira・GitHub Issues）</text>
  <text x="104" y="143" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ MCP で読む</text>
  <text x="104" y="160" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（読むだけ）</text>
  <text x="104" y="177" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存資料</text>
  <text x="104" y="194" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">過去案件の知識（K9）</text>
  <path d="M483 109 L513 130 L483 151 L453 130 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="483" y="134.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">承認</text>
  <text x="483" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">要件の承認</text>
  <text x="483" y="170" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">タグ req/vN</text>
  <path d="M809 109 L839 130 L809 151 L779 130 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="809" y="134.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">承認</text>
  <text x="809" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">設計の承認</text>
  <text x="809" y="170" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">タグ spec/vN</text>
  <path d="M972 292 L1006 314 L972 336 L938 314 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="972" y="318.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">受入</text>
  <text x="928" y="303" text-anchor="end" font-size="12" font-weight="700" fill="var(--text)">受入: 人がエビデンスを確かめる</text>
  <text x="928" y="322" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">PR を承認（CODEOWNERS）→ リリース</text>
  <rect x="0" y="348" width="1084" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="6.0" y="363.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,366.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="556" y="370" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ハーネス — 汎用版から案件へ写し、直しは同期の PR で届けて 3 チームを囲む</text>
  <text x="556" y="387" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CLAUDE.md（200 行未満）・ルール（対象パスつき）・Skill・Subagent・hooks H1〜H13（案件の設定に置く）・settings.json（権限）・.mcp.json（版を固定）</text>
  <rect x="0" y="416" width="180" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="6.0" y="443.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,446.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="104" y="433" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub（正本）</text>
  <text x="104" y="450" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件ごとに 2 つ: アプリ</text>
  <text x="104" y="467" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">とインフラ。版はタグ</text>
  <text x="104" y="484" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認は CODEOWNERS</text>
  <rect x="208" y="420" width="224" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="320" y="441.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">docs/01-requirements/</text>
  <text x="320" y="458.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要件定義書一式（YAML が原本）</text>
  <text x="320" y="475.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">タグ req/vN（要件の承認）</text>
  <rect x="534" y="420" width="224" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="441.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">docs/02-design/・specs/</text>
  <text x="646" y="458.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">設計書・Gherkin・詳細の YAML</text>
  <text x="646" y="475.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">タグ spec/vN（仕様書の凍結）</text>
  <rect x="860" y="420" width="224" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="972" y="441.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">src/・tests/ と IaC</text>
  <text x="972" y="458.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IaC はインフラのリポジトリ</text>
  <text x="972" y="475.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">タグ vX.Y.Z（リリース）</text>
  <text x="483" y="446" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="809" y="446" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <rect x="0" y="514" width="180" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="6.0" y="556.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,559.1) scale(0.395) translate(-0,-0)"><g id="TMi0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="TMi0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="TMi0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="104" y="563" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS</text>
  <text x="104" y="580" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">直近と近い将来</text>
  <text x="320" y="571" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（要件定義では使わない）</text>
  <rect x="534" y="514" width="224" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon S3</title><rect x="540.0" y="518.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(543.1,521.6) scale(0.24688) translate(-0,-0)"><g id="TMi1Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="TMi1Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="TMi1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="TMi1Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="TMi1Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>AWS Glue</title><rect x="540.0" y="543.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(543.1,546.6) scale(0.24688) translate(-0,-0)"><g id="TMi2Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="TMi2Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="TMi2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="TMi2AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS</title><rect x="540.0" y="568.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(543.1,571.6) scale(0.395) translate(-0,-0)"><g id="TMi3Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="TMi3Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="TMi3Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>GitHub</title><rect x="540.0" y="593.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(543.1,596.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="660" y="537" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕様のカタログ</text>
  <text x="660" y="555" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">（近い将来）</text>
  <text x="660" y="572" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">S3・Glue の業務文脈・</text>
  <text x="660" y="589" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Context</text>
  <text x="660" y="606" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GitHub から同期（N44）</text>
  <rect x="860" y="514" width="224" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>OpenID Connect</title><rect x="866.0" y="531.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(869.1,534.1) scale(0.65833) translate(-0,-0)"><g fill="#F78C40"><path d="M14.54.889l-3.63 1.773v18.17c-4.15-.52-7.27-2.78-7.27-5.5 0-2.58 2.8-4.75 6.63-5.41v-2.31C4.42 8.322 0 11.502 0 15.332c0 3.96 4.74 7.24 10.91 7.78l3.63-1.71V.888m.64 6.724v2.31c1.43.25 2.71.7 3.76 1.31l-1.97 1.11 7.03 1.53-.5-5.21-1.87 1.06c-1.74-1.06-3.96-1.81-6.45-2.11z"/></g></g></g>
  <g><title>Amazon S3</title><rect x="866.0" y="556.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(869.1,559.1) scale(0.24688) translate(-0,-0)"><g id="TMi4Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="TMi4Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="TMi4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="TMi4Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="TMi4Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>GitHub Actions</title><rect x="866.0" y="581.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(869.1,584.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="986" y="537.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検証環境とエビデンス</text>
  <text x="986" y="554.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IaC で作った環境で E2E</text>
  <text x="986" y="571.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（反映の権限は OIDC）</text>
  <text x="986" y="588.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">エビデンスは S3</text>
  <text x="986" y="605.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（いまは Actions の成果物）</text>
  <text x="0" y="640" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全体が案。3 チームは Claude Code で動く。チーム間はファイルとタグで渡し、会話では渡さない。環境は、インフラのリポジトリのチーム（infra-team）が IaC で作る</text>
  <text x="0" y="658" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">種別がマイグレか混在の案件は、要件定義の前にマイグレのチームも呼ぶ（マイグレーションのチームの図「案件の種別とチーム」）</text>
  <text x="10" y="688" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M64 675 L78 684 L64 693 L50 684 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="84" y="688" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">人の関門</text>
  <rect x="150.0" y="676" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="182" y="688" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">近い将来に作る</text>
  <path d="M284.0 684 L318.0 684" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aTM)"/>
  <text x="324" y="688" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">渡す・読む</text>
  <path d="M402.0 684 L436.0 684" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aTM)"/>
  <text x="442" y="688" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">近い将来の同期</text>
</svg>

<!-- /diagram:a-26 -->

| | 要件定義チーム | 設計チーム | 実装チーム |
|---|---|---|---|
| 入力 | 顧客の RFP・議事録・チケット（Backlog・GitHub Issues）・チャット・既存資料、過去案件の知識（K9） | 承認済みの要件定義書、知識（K1〜K9）、過去案件の設計 | 凍結した仕様書（Gherkin・AI 用の設計書）、基本設計書、知識 |
| 出すもの | 要件定義書一式（[インプリメント設計「要件定義チーム」](11-requirements-team.md) §3） | 基本設計書一式と AI 用の設計書（[インプリメント設計「設計チーム」](13-design-team.md) §3） | コード・テスト・IaC・エビデンス（「BDD のループ」） |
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
| Subagent の定義をチームメイトに使える。ただしチームメイトに効くのは定義の一部だけ（効かない項目は [インプリメント設計「ハーネスの部品」](15-harness-parts.md) §5 の表） | **同じ Subagent の定義を、手元ではチームメイト、Actions では Subagent として使い回す。** 要件定義・設計のチームは **in-process 表示（全員が 1 つの端末の中で動く既定の表示）で動かす**。Skill と MCP は定義ではなく案件のリポジトリの設定から読ませる（[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §5） |
| チームメイトの数に上限は無いが、トークンは人数に比例し、調整の手間も増える。**まず 3〜5 人から始める**よう勧めている | [インプリメント設計「要件定義チーム」](11-requirements-team.md)・[インプリメント設計「設計チーム」](13-design-team.md)のメンバーは役割の定義（Subagent）で、**一度に立てるのは段階ごとに 3〜5 人**にする（[インプリメント設計「要件定義チーム」](11-requirements-team.md) §4・[インプリメント設計「設計チーム」](13-design-team.md) §5） |
| `TeammateIdle`・`TaskCreated`・`TaskCompleted` の hooks で、終了コード 2 を返すと完了を止めて差し戻せる | 「成果物が無いのに完了」を止める品質ゲートにする（[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §6） |

| チーム | 動かし方（案） | 理由 |
|---|---|---|
| 要件定義 | 手元。PM が話すセッションをリードにし、[インプリメント設計「要件定義チーム」](11-requirements-team.md) §2 のメンバーをチームメイトにする | 顧客の言葉の解釈に人の判断が要る。観点の違う担当が互いの抜けを指摘し合う場面が多い |
| 設計 | 手元。設計の担当が話すセッションをリードにし、[インプリメント設計「設計チーム」](13-design-team.md) §2 のメンバーをチームメイトにする | IF・データ・画面が互いに食い違いやすく、担当どうしの突き合わせが要る |
| 実装 | G1 は手元のセッションで試し、G2 から GitHub Actions（claude-code-action・ヘッドレス）。オーケストレーターの Skill が Subagent を順に呼ぶ（インプリメント設計「BDD のループ」 §8） | 無人で何周も回す。ヘッドレスでは Agent Teams が作れない。並列は G3 で複数のランナーに分ける |

Agent Teams を使わなくても、**同じ Subagent の定義を Subagent として呼べば同じ形で動く**（Agent Teams は実験的なので、使えないときの逃げ道として残す）。

---

## 6. 実装チーム

実装チームは、凍結した仕様書を読んで BDD のループを回す。ループの中身（順番・止める条件・エビデンス）は [インプリメント設計「BDD のループ」](09-bdd-loop.md) に置く。

図は、仕様書を読んでから人の受入までの 1 周と、戻る条件・止める条件を示す。1 周の順に読む。

<!-- diagram:a-27 -->

<svg viewBox="0 -28 1084 850" role="img" aria-label="BDD のループ（案）。担当ごとの横の帯に、1 読む、2 テストの仕様を読む、3 テストを先に書く、4 実装する、5 回す、6 AI がレビューする、7 E2E とエビデンス、8 人の受入を並べた業務フロー。5 で落ちたら 3・4 へ戻り、6 の指摘は 4 へ戻る。下に、人を呼んで止める条件、ループの外で合格の条件を守る仕組み、残すもの。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA27" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA27" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="34" width="1084" height="116" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="34" width="134" height="116" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="150" width="1084" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="150" width="134" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="236" width="1084" height="86" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="236" width="134" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="322" width="1084" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="322" width="134" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="422" width="1084" height="86" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="422" width="134" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="508" width="1084" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="508" width="134" height="86" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,542.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <path d="M205 56 L205 68" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M240 105 L303 105 L303 156" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M354 193 L366 193" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M417 230 L417 279 L480 279" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M531 242 L531 105 L594 105" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M696 105 L759 105 L759 328" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M810 365 L873 365 L873 428" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M924 465 L987 465 L987 514" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M1038 551 L1057 551" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA27)"/>
  <path d="M645 68 L645 22 L417 22 L417 156" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <path d="M645 142 L645 279 L582 279" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <path d="M759 402 L759 414 L531 414 L531 316" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <text x="9" y="88.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">build-loop と</text>
  <text x="9" y="105.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <g><title>GitHub Actions</title><rect x="9.0" y="46.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(12.1,49.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>Claude</title><rect x="35.0" y="46.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(38.1,49.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="9" y="198" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">test-writer</text>
  <g><title>Claude</title><rect x="113.0" y="184.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(115.5,186.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="9" y="284" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">implementer</text>
  <g><title>Claude</title><rect x="113.0" y="270.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(115.5,272.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="9" y="368.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">review-*</text>
  <text x="9" y="385.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（3 観点）</text>
  <g><title>Claude</title><rect x="113.0" y="363.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(115.5,365.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="9" y="461.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">evidence-</text>
  <text x="9" y="478.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">reporter</text>
  <g><title>Claude</title><rect x="113.0" y="456.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(115.5,458.5) scale(0.54167) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="31" y="547.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PM・業務の</text>
  <text x="31" y="564.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">担当</text>
  <rect x="138" y="68" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="189" y="84" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">読む</text>
  <text x="189" y="101" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">凍結した仕様書と</text>
  <text x="189" y="118" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">設計の YAML・</text>
  <text x="189" y="135" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識を読む</text>
  <circle cx="144" cy="64" r="9" fill="var(--text)"/>
  <text x="144" y="68.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="252" y="156" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="303" y="171.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">テストの</text>
  <text x="303" y="189.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕様を読む</text>
  <text x="303" y="206.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">穴があれば</text>
  <text x="303" y="223.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止めて設計へ</text>
  <circle cx="258" cy="152" r="9" fill="var(--text)"/>
  <text x="258" y="156.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="366" y="156" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="417" y="171.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">テストを</text>
  <text x="417" y="189.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">先に書く</text>
  <text x="417" y="206.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">落ちるのを</text>
  <text x="417" y="223.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確かめる（赤）</text>
  <circle cx="372" cy="152" r="9" fill="var(--text)"/>
  <text x="372" y="156.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="480" y="242" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="531" y="266.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">実装する</text>
  <text x="531" y="283.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様書と期待値</text>
  <text x="531" y="300.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">は直せない</text>
  <circle cx="486" cy="238" r="9" fill="var(--text)"/>
  <text x="486" y="242.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="594" y="68" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="645" y="92.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">回す</text>
  <text x="645" y="109.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">単体→API</text>
  <text x="645" y="126.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→E2E の順</text>
  <circle cx="600" cy="64" r="9" fill="var(--text)"/>
  <text x="600" y="68.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="708" y="328" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="759" y="344" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レビュー</text>
  <text x="759" y="361" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様との一致</text>
  <text x="759" y="378" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">セキュリティ</text>
  <text x="759" y="395" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">保守性と規約</text>
  <circle cx="714" cy="324" r="9" fill="var(--text)"/>
  <text x="714" y="328.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="822" y="428" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="873" y="443.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">E2E と</text>
  <text x="873" y="461.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">エビデンス</text>
  <text x="873" y="478.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">証拠をまとめる</text>
  <text x="873" y="495.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">道具は未決 N43</text>
  <circle cx="828" cy="424" r="9" fill="var(--text)"/>
  <text x="828" y="428.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <rect x="936" y="514" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="987" y="538.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人の受入</text>
  <text x="987" y="555.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PR を承認し</text>
  <text x="987" y="572.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージ・リリース</text>
  <circle cx="942" cy="510" r="9" fill="var(--text)"/>
  <text x="942" y="514.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">8</text>
  <circle cx="205" cy="48" r="8" fill="var(--text)"/>
  <text x="221" y="52.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Issue に loop:run</text>
  <circle cx="1066" cy="551" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1066" cy="551" r="5" fill="var(--text)"/>
  <text x="531" y="15" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">落ちた: 失敗を記録して 3・4 へ戻る（上限 5 周の案）</text>
  <text x="622" y="408" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">指摘があれば 4 へ戻る</text>
  <rect x="0" y="608" width="356" height="156" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="639.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人を呼んで止める（loop:blocked）</text>
  <text x="10" y="656.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">やり直しの上限に達した（5 周の案）</text>
  <text x="10" y="673.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">仕様の誤りの疑い（シナリオが矛盾する）</text>
  <text x="10" y="690.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検査やテストを弱めたい</text>
  <text x="10" y="707.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">費用の上限に達した（額は未決）</text>
  <text x="10" y="724.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ほかの条件は、BDD のループ §4.3</text>
  <text x="10" y="741.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)"> </text>
  <rect x="364" y="608" width="356" height="156" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="374" y="639.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ループの外で守る（AI が変えられない）</text>
  <text x="374" y="656.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks H3: 仕様書と期待値の書き換えを止める</text>
  <text x="374" y="673.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（features・design・unit）</text>
  <text x="374" y="690.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks H6: 速い検査が通るまで終わらせない</text>
  <text x="374" y="707.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS: specs/ は PM と業務の担当</text>
  <text x="374" y="724.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ルールセット: main は PR と検査の合格が必須</text>
  <text x="374" y="741.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)"> </text>
  <rect x="728" y="608" width="356" height="156" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="734.0" y="650.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(737.1,653.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>Amazon S3</title><rect x="734.0" y="675.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(737.1,678.1) scale(0.24688) translate(-0,-0)"><g id="A27i0Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A27i0Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A27i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A27i0Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A27i0Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>AWS</title><rect x="734.0" y="700.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(737.1,703.1) scale(0.395) translate(-0,-0)"><g id="A27i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A27i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A27i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="766" y="639.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">残すもの</text>
  <text x="766" y="656.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">エビデンス: 結果・スクリーンショット・動画・</text>
  <text x="766" y="673.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">trace・ログ・版・費用・対応表</text>
  <text x="766" y="690.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Actions の成果物 → S3（AWS ができたら）</text>
  <text x="766" y="707.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">実行の記録: 周回の数・費用・人の介入</text>
  <text x="766" y="724.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">状態はランナーの外（Issue と PR）に置く</text>
  <text x="766" y="741.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">不安定なテストは隔離して Issue にする</text>
  <text x="542" y="784" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。周回の上限の数・費用の上限の額・E2E の道具（N43）は未決。合格の条件（仕様書と期待値）は、ループの中の AI が変えられない場所に置く</text>
  <text x="10" y="812" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="808" r="9.5" fill="var(--text)"/><text x="59" y="812.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="812" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">段の順番</text>
  <circle cx="149.0" cy="808" r="8" fill="var(--text)"/>
  <text x="164" y="812" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="227.0" cy="808" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="227.0" cy="808" r="5" fill="var(--text)"/>
  <text x="242" y="812" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="296.0" y="800" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="328" y="812" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">合格の条件を守る所</text>
  <path d="M454.0 808 L488.0 808" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA27)"/>
  <text x="494" y="812" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">次の段へ</text>
  <path d="M560.0 808 L594.0 808" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <text x="600" y="812" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">戻り</text>
</svg>

<!-- /diagram:a-27 -->

| メンバー（Subagent） | やること | 手元の資産 |
|---|---|---|
| オーケストレーター（Skill `build-loop`） | 1 周を回す。状態を読み、次の Subagent を呼び、止める条件を判定する | 無し |
| `test-writer` | ステップ定義と単体テストを**先に**書き、失敗することを確かめる。単体テストは単体テスト仕様（[インプリメント設計「設計チーム」](13-design-team.md) §7）の 1 パターンを 1 テストに起こす | `test-engineer` を直して使う |
| `implementer` | API・画面・移行のコードを書く。**仕様書とテストの期待値は直せない**（[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §6 の hooks） | `backend-developer`・`frontend-developer` |
| `review-spec` / `review-security` / `review-quality` | 観点を分けたコードレビュー（仕様との一致・セキュリティ・保守性と規約） | `lead-developer` の一部 |
| `env-engineer` | 確定した技術スタックから、開発の前に環境（Dockerfile・`compose.yaml`・`.devcontainer/`）を作り、起動と疎通を確かめる（D-21。[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1） | 無し |
| `release-engineer` | アプリのリポジトリの Actions（段階反映。[インプリメント設計「クラウド」](04-cloud.md)）。IaC は下のインフラのチームが書く（[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1） | `ci-cd-engineer`・`cloud-engineer` |
| `evidence-reporter` | E2E の結果からエビデンスの要約・要件とシナリオの対応表を作り、PR に書く | 無し |
| `ops-analyst` | 運用: AWS Ops Agent の調査の結果と CloudWatch を読み、改善を Issue にする（[環境のコード化と、運用保守の AI との協業](../architecture/11-env-and-operation.md) §2） | `sre-engineer` |

**インフラのリポジトリのチーム**（Skill `infra-team` が編成する。[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1）。インフラの環境を IaC で作るのはこのチームで、アプリのリポジトリの実装チームは書かない。反映の止め方は次のとおりだ。

- PoC（Vercel + Neon）は人の承認の環境を置かず、PR のマージで反映する（マージは人。アプリの `poc/` を出す `poc-deploy` は手で起動する）
- AWS は plan まで進めて、環境ごとの人の承認で止める（承認なしで反映まで進めるかは未決。N54）

| メンバー（Subagent） | やること |
|---|---|
| `infra-architect` | アプリの確定した技術スタックと非機能要件から、環境の設計（`infra.yaml`）を書く |
| `iac-engineer` | `infra.yaml` から IaC を書く（Terraform を仮置き。何で書くかは未決（N41））。手元は fmt・validate・plan まで |
| `infra-reviewer` | IaC の差分と plan を、セキュリティ・コスト・壊す変更・設計との一致の観点で採点する（読むだけ） |
| `deploy-engineer` | 反映の workflow を書き、反映の結果と疎通を確かめて記録する。反映そのものは Actions が行う |

---

## 11. 決めること

| # | 決めること | 選択肢（案） | 本書の推し |
|---|---|---|---|
| N43 | BDD の実行の道具（Gherkin をどう動かすか） | playwright-bdd（Playwright のランナーで動かす） / Cucumber.js と Playwright | playwright-bdd（インプリメント設計「BDD のループ」 §6.1） |
| N44 | 仕様書（Gherkin・AI 用の設計書）の正本をいつ AWS のカタログへ移すか | GitHub のまま同期だけ / 正本ごと移す | GitHub を正本にし、同期だけ（[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §5.2） |
| N45 | 要件定義チームに顧客の RFP・議事録・チャット・チケットを読ませてよい範囲（伏せ字・置き場所・契約） | MCP で都度読み、原文を置かない / API で取り込み、伏せ字で置く / 読ませない | **決定（D-17）**: MCP で都度読み、原文を置かない。議事録の運用の形は PJ 運営ガイドで整理してから合わせる |
| N31（既存） | 過去の受託・SES の知識をどこまで Claude Code に読ませてよいか | 決まるまで `estimator` は過去案件の型（K9）を引けない | 未決のまま |
| N11（既存） | 知識をどのリポジトリに置くか | 製品のリポジトリの中 / 知識専用 | 未決のまま |
| N32 の候補（既存） | オーケストレーターの置き場所 | GitHub Actions / AWS 上のワークフロー | G1〜G2 は Actions |
| N15（既存） | 移行ツール（差分を取る道具）を何にするか | Atlas / sqldef / Alembic（生成器がモデルを出す場合）ほか | 差分から次の版を作れて、RLS のポリシーを扱えるもの（[インプリメント設計「設計チーム」](13-design-team.md) §6） |
| N46 | 案件のリポジトリをアプリとインフラの 2 つにするか | 2 つ / 1 つ（パスと環境の承認で分ける） | 2 つ（[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §1） |
| N47 | マイグレーションの現新比較で、許容する差の範囲と合格の条件を誰が決めるか | 顧客の業務の担当 / PM / 両方の合意 | 顧客の業務の担当が決め、PM が記録する |
| N48 | 現行のソースと本番のデータの写しを、どこで・どう伏せて AI に扱わせるか | 顧客の環境で動かす / 伏せて検証環境へ持ち出す / 出力だけを受け取る | 契約を確かめてから。決まるまで現新比較は出力を受け取る形 |
| N49 | 問合せ一覧を顧客とどの形でやり取りするか。回答期限の既定をどうするか | Excel を送る / 顧客のチケット管理に起票する / 共有の SharePoint のリスト | **決定（D-18）**: 既定は Excel、顧客の指定があればその形式。やり取りは AI からも見られるようにし、置き場所は案件ごとに決める。回答期限の既定は未決 |
| N50 | 議事録・チャット・チケットの伏せ方（伏せる範囲・人の仮の名前）。RFP の時点の AI 利用の合意がその後の会議にも及ぶか | 同じ人を同じ記号にする / 役割で書く | 記号にする案（[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §1）。RFP と取り込みの経路は D-19 で決めた（RFP は伏せない。API は置かず MCP か公式の Plugin・Skill） |
| N51 | 用語集で案件ごとに決めた用語を、共通の知識の K1 へ戻すか。用語の検査で止めるか警告にとどめるか。用語集を顧客にも承認してもらうか | 案件だけ / K1 へ戻す（伏せて）。止める / 警告。顧客も承認する / 社内（PM と業務の担当）で確定する | 案件だけで始める。使わない言い方は止め、候補のままの用語は要件のタグの前に止める。顧客の承認は要件の読み合わせ（[インプリメント設計「要件定義チーム」](11-requirements-team.md) §4 の 5）で一緒に取る |
| N52 | 業務要件を誰が書き、誰が確定するか。業務要件の読み合わせを、要件の承認とは別の関門にするか | 顧客が書く / `biz-analyst` が原案を書き顧客の業務の担当が確定する。要件の承認の中で行う / 別の関門にする | `biz-analyst` が原案を書き、顧客の業務の担当が確定する。原案を当社が書くことは契約に書く（DS-120 は業務要件定義書を発注者が作るものとする）。関門は増やさず、段 2 の終わりに読み合わせる |
| N53 | Word・Excel・PowerPoint の社内の標準の様式を作るか。それまで公的な様式（デジタル庁・IPA）を仮に使うか。説明の資料の様式。図の部品をどうハーネスに移すか | 公的な様式のまま / 社内で作る。部品をそのまま移す / 案件ごとに写す | 試しのリポジトリでは公的な様式で始め、使ってから社内の標準を決める。図の部品は汎用版に移す |
| N54 | インフラのチームが AWS の環境を、人の承認なしで反映まで進めてよいか（オーナーの言葉は「自立でデプロイまで」。D-21） | 承認なしで反映まで / plan まで進めて環境ごとの人の承認で止める | plan まで進めて人の承認で止める（汎用版 0.2.0 の形。本番に触れる変更は人の承認とする [インプリメント設計「ハーネスの部品」](15-harness-parts.md) §3 の `infra.md` に合わせた。§6・[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1） |

N43〜N54 は[未決事項台帳](../open-questions.md)の起票前の候補だ。**N45 と N49 は決定し、台帳の D-17・D-18 に移した。N50 のうち RFP と取り込みの経路も決定し、D-19 に移した**（上の表の行は経緯として残す）。**作る順（G1 で 1 機能を通す）はインプリメント設計「BDD のループ」 §8 に置く。**

**ハーネスの配り方は D-20、技術選定の既定と段の分け方は D-21 で決定済み。** IaC を何で書くか（N41）は未決のまま、汎用版では Terraform を仮置きにした（[インプリメント設計「汎用版と試しの結果」](17-harness-trial.md) §1）。AWS を人の承認なしで反映まで進めるか（N54）も未決。

---

## 12. 採らなかった案

| 案 | 採らなかった理由 |
|---|---|
| 3 チームを 1 つのチームにまとめる | 1 セッションに 1 チームで入れ子にできず、チームメイトは 3〜5 人が勧められている。要件・設計・実装は承認の関門で区切られ、同時には動かない（§2・§3） |
| Agent Teams を使わず、全部 Subagent で回す | 要件の抜けや設計の食い違いは、観点の違う担当が互いに指摘し合う場面で見つかる。Subagent は結果を親に返すだけで、担当どうしが話さない。ただし Agent Teams は実験的なので、同じ定義を Subagent として呼ぶ逃げ道は残す（§3） |
| 実装も Agent Teams で回す | ヘッドレス（Actions）ではチームメイトを作れない。無人で何周も回すには向かない（§3） |
| 単体テストの観点を実装のループの中で選ぶ（前の版の案） | 書く AI と周回ごとにパターンが変わり、期待値をテストを書く側が決めることになる（[インプリメント設計「設計チーム」](13-design-team.md) §7） |
| 仕様書だけを別のリポジトリに置く | どの版の仕様でどのコードが通ったかが追えなくなる（[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §1） |
| 業務フローを機能要件の中に置き、業務要件を分けない（前の版） | 誰の業務を良くするかが書かれず、根拠の無い機能を検査で拾えない（[インプリメント設計「要件定義チーム」](11-requirements-team.md) §5） |
| AI に用語を確定させる | 意味の取り違えを防ぐという目的に反する。意味を決めるのは業務を知る人で、AI は候補を上げるまで（[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §3） |
| 用語集を置かず、レビューだけで言葉の揺れを見る | 揺れを拾うのが毎回のレビューの判断任せになり、エンティティの名前との対応を機械で確かめられない（[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §3） |
| 用語を共通の知識 K1 だけで持つ | 顧客ごとの言い方や、案件の中だけの意味を持てない（[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §3。K1 へ戻すかは N51） |
| 案件を 1 つのリポジトリにまとめる（アプリと IaC を同じ所に） | 案件のメンバーが触る場所は 1 つで済むが、環境を変える権限とレビューをアプリと分けにくい。パスと環境の承認でも分けられるため、2 つにする利点は権限とレビューの分けやすさにある（N46） |
| 知識も案件のリポジトリに入れる | 案件ごとに複製され、直しが案件の数だけ要る。ハーネスは写して配ることにしたが（D-20）、直しは同期のコマンドが届ける。知識にはその仕組みが無い |
| ハーネスを Plugin で配る（前の版の案） | Plugin で配った Subagent では hooks・MCP・権限のモードが無視される（[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §5）。案件のリポジトリに実体を置けば、案件の中で読める（直したものは同期で衝突として PR に出る）。更新は `/sync-projects` の PR で届け、手の同期が守られない問題は `.harness/lock.yaml` と PR で機械に寄せる（D-20） |
| 型ごとに要件定義・設計・実装のチームを別に持つ（マイグレーション専用の 3 チーム） | 関門・Skill・hooks・ルールが型の数だけ増え、ハーネスの担当が持ちきれない。足すのは、現行を引き継ぐ部分だけを受け持つマイグレのチーム 1 つにする（[インプリメント設計「マイグレーションのチーム」](14-migration-team.md)） |
| チームを増やさず、各チームに担当と検査を足す（前の版の案） | 新規の案件でも現行の担当と検査をチームに抱え、呼ぶかどうかを 1 か所で決められない。混在の案件で現行を引き継ぐまとまりだけを回せない（[インプリメント設計「マイグレーションのチーム」](14-migration-team.md) §1） |
| Subagent の定義に hooks・MCP・権限を書く | Plugin で配ると無視され、`-p` では hooks が動かない（[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §5） |
| 仕様書の正本を最初から AWS のカタログに置く | 承認（CODEOWNERS）と版（タグ）を AWS 側で持つ方法が決まっていない（[インプリメント設計「案件のリポジトリと AWS」](16-project-repo.md) §5.2。N44） |

---

## 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| Claude Code 公式ドキュメント（agent-teams・sub-agents・hooks・skills・memory・headless・github-actions） | curl で Markdown を取得（2026-12-18） | §3・[インプリメント設計「ハーネスの部品」](15-harness-parts.md) |
| [Project Management Body of Knowledge（Wikipedia）](https://en.wikipedia.org/wiki/Project_Management_Body_of_Knowledge) | curl（15,782 字） | §0・第 8 版（2025）が 6 つの原則と 7 つのパフォーマンス領域を持つこと |
| [PMBOK Guide 7th vs 8th Edition（BrainBOK）](https://www.brainbok.com/blog/pmp/pmbok-guide-7th-vs-8th-edition-what-has-changed) | curl（28,839 字）。**二次情報** | §0・7 つの領域の名前・40 のプロセスと旧プロセスとの対応 |
| [デジタル・ガバメント推進標準ガイドライン 実践ガイドブック（DS-120、デジタル庁、2026-06-12）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf) | curl で PDF を取得（460 ページ・24,998,886 バイト）。pypdf で抜き出して読んだのは第 3 編第 4 章 Step.7（PDF の 182〜184 ページ）、第 3 編第 5 章 Step.1・Step.5・Step.6（PDF の 189・202〜203・223 ページ）と、非機能要件の目次（PDF の 187 ページ）。先に 2024-05-31 版で読み、2026 年版で同じ文があることを確かめた | §11・[インプリメント設計「要件定義チーム」](11-requirements-team.md) §5 |
| [特許庁 設計書関連図（様式案 1）](https://www.jpo.go.jp/system/laws/sesaku/gyomu/document/system_kouchiku_17/yosiki_1.pdf) | curl で PDF を取得して読んだ（1 ページ・252,319 バイト。User-Agent を付けないと 403 を返す） | §0・[インプリメント設計「設計チーム」](13-design-team.md) §1・§4 |
| [C4 モデル](https://c4model.com/) | curl（733 字。トップページの概要だけ） | §0・[インプリメント設計「設計チーム」](13-design-team.md) §1 |
| [arc42 の 12 章](https://arc42.org/overview) | curl（2,144 字） | §0・[インプリメント設計「設計チーム」](13-design-team.md) §1 |
| [Microsoft 365 connector（Claude の公式ドキュメント）](https://claude.com/docs/connectors/microsoft/365) | curl（15,724 字） | §0・[インプリメント設計「要件定義の入力・問合せ・用語集」](12-requirements-input.md) §1・[インプリメント設計「ハーネスの部品」](15-harness-parts.md) §7 |
| [anthropics/claude-plugins-official（marketplace.json）](https://github.com/anthropics/claude-plugins-official) | curl（190,849 バイト。Microsoft・Office・Teams・SharePoint などで検索し、Microsoft 365 の Plugin が無いことを確かめた） | §0 |

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md)
- [インプリメント設計「BDD のループ」](09-bdd-loop.md) — 実装チームのループ・仕様書の形・エビデンス
- [インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) — Subagent・Skill の作り方の決まり
- [インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) — `model-gen`・`arch-gen`・検査 V1〜V8
- [インプリメント設計「GitHub」](03-github.md) / [インプリメント設計「クラウド」](04-cloud.md)
- [ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) — ソフトウェアファクトリー
