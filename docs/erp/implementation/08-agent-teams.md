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

1. **チームは要件定義・設計・実装の 3 つと、インフラのリポジトリのチーム。3 つのチームの間に人の関門を 3 つ置く。** 関門は要件の承認・設計の承認（仕様書の凍結）・受入（E2E まで通したところで人がエビデンスを確かめる）だ（§2。[インプリメント設計「BDD のループ」](09-bdd-loop.md)）。インフラの環境は、設計で確定した技術スタックから、インフラのチームがインフラのリポジトリで IaC で作る（§6・§8.9）
2. **チームの構成は、要件定義は PMBOK 第 8 版の 7 つのパフォーマンス領域、設計は特許庁の設計書関連図と C4 モデル・arc42 から引いた**（§4・§5。出典は §13）
3. **要件定義と設計は手元の対話のセッションで、実装は GitHub Actions で回す（実装も G1 は手元で試し、G2 から Actions）。** Claude Code の Agent Teams（複数のセッションが話し合うチーム）は実験的な機能で、対話のセッションでしか作れないためだ（§3）
4. **hooks と権限は案件のリポジトリの設定（`settings.json`）に置き、Subagent の定義には置かない。** プロジェクトの Subagent の定義に書いた hooks は `-p` のセッションでは動かず、Plugin の Subagent では hooks・MCP・権限のモードが無視されるためだ（§8.5・§8.6）
5. **案件ごとのリポジトリはアプリとインフラ（IaC）の 2 つで、仕様書（Gherkin と詳細の YAML）はアプリのリポジトリに置き、コードと同じ PR で変える**（§9）。**ハーネスは汎用版のリポジトリ（`SAS-Sasao/growthnow-harness`）から写して配る（決定 D-20。§8.1・§8.9）**。AWS のカタログ（S3・Glue Data Catalog・AWS Context）へは近い将来に GitHub から同期する案で、正本を移すかは未決（N44。§10）
6. **マイグレーションは別のチーム（`/mig-team`）にする。必ず呼ぶチームではない（決定 2026-12-22）。** 案件の種別がマイグレか混在のときだけ呼び、データ移行は種別とは別の印 `data_migration` で決める（§7）
7. **AI が読む本体は Gherkin（振る舞い）で、細部は詳細の YAML で補う。** Gherkin は顧客・PM・業務の担当も直接読んで承認する。**人が読む文書（HTML と Word・Excel・PowerPoint）は YAML から生成し**（YAML は人と AI の間の中間点）、DB の DDL とマイグレーションも YAML からプログラムで作る（§5.3・§5.6）
8. **単体テストのパターン（網羅の仕様と期待値）は、設計チームが詳細設計と同時に書き、仕様書と一緒に凍結する。** 実装チームはテストコードに起こす（TDD）だけにし、網羅はプログラムで判定する（§5.7）
9. **要件定義の入力（顧客の RFP・チャット・議事録・チケット）は MCP（公式の Plugin・Skill があればそれ）で読み、API での取り込みは置かない（D-19）。整理まで要件定義チームが行う。** RFP と Microsoft 365 の議事録・チャットは claude.ai の **Microsoft 365 のコネクタ**で読む案だ（Anthropic の公式の Plugin の一覧に Microsoft 365 の Plugin は無い）。議事録・チャット・チケットは伏せ字にしてから AI に渡し、RFP は伏せない（D-19。§4.5）
10. **要件が明確でないもの・設計できない粒度の記載は、問合せ一覧（`INQ-NNN`）にして顧客に聞く。** 問いの形にするのは AI、送るのは PM で、設計できない粒度の問合せが残ったままでは要件を承認しない（§4.6）
11. **用語の意味は人が用語集（ユビキタス言語。`TM-NNN`）で決め、AI は確定した用語だけで書く。** AI は顧客の言い方とのずれを候補に上げ、プログラム（`spec-check`）が使わない言い方とエンティティ名のずれを拾う（§4.7）
12. **要件定義の出すものは、業務要件とシステム要件に分ける。** 業務要件（`BR-NNN`）で誰の業務を、どう変えたいかを決め、システム要件（機能要件 `FN`・非機能要件 `NF`）は 1 行ずつ根拠の業務要件を持つ（§4.8）
13. **人が読む形は、HTML ならこの ERP PJ の図と同じ粒度で描き、Word・Excel・PowerPoint なら決まった様式に流し込む。** 様式は顧客の指定 → 社内の標準 → 仮に公的な様式（デジタル庁・IPA）の順で使う（§8.8）
14. **技術スタックは、要件定義チームが全体図と案を出し、設計チームが確定し、実装チームが開発の前に環境を用意する（決定 D-21）。** 既定は開発が Ubuntu と Docker、RDB は PostgreSQL で、変えるときは理由を決定の記録に書く。案件の作業の入口は `/pj` の 1 つで、範囲・環境・上限を人が Q&A で選ぶ（§8.9。試しで分かったことも同じ節）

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

3 つのチームが人の関門をはさんで進む形を示す。左から右へチームの順に読み、下でハーネスと、版とファイルの置き場所（GitHub・AWS）を確かめる。

<!-- diagram:a-26 -->

<svg viewBox="0 -28 1084 724" class="fit" data-name="14" role="img" aria-label="3 つのエージェントチームと人の関門の案。顧客との接点を要件定義チームが読み、要件の承認を経て設計チーム、設計の承認を経て実装チームへ渡る。実装の後に人がエビデンスを確かめる受入がある。下はハーネスと、GitHub と AWS の置き場所。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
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
  <text x="0" y="658" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">種別がマイグレか混在の案件は、要件定義の前にマイグレのチームも呼ぶ（§7 の図「案件の種別とチーム」）</text>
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
| Subagent の定義をチームメイトに使える。ただしチームメイトに効くのは定義の一部だけ（効かない項目は §8.5 の表） | **同じ Subagent の定義を、手元ではチームメイト、Actions では Subagent として使い回す。** 要件定義・設計のチームは **in-process 表示（全員が 1 つの端末の中で動く既定の表示）で動かす**。Skill と MCP は定義ではなく案件のリポジトリの設定から読ませる（§8.5） |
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

要件定義チームの構成を示す。上のリードから、担当、出すものとレビュー、人の関門の順に読む。

<!-- diagram:a-30 -->

<svg viewBox="0 -28 1084 728" class="fit" data-name="14" role="img" aria-label="要件定義チームの構成の案。リードが上、担当 10 人がその下、出すものと 4 観点のレビュアーがさらに下。要件の承認を通ると設計チームへ渡る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aRT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bRT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="208" y="80" width="876" height="280" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="480" y="388" width="604" height="152" rx="4" fill="var(--bg2)" stroke="var(--muted)"/>
  <path d="M646 56 L646 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M180 220 L208 220" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M419 220 L443 220" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M332 360 L332 388" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M782 360 L782 388" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M822 588 L928 588" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <path d="M782 540 L782 566" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aRT)"/>
  <rect x="208" y="0" width="876" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="214.0" y="17.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(217.1,20.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="660" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">リード: PM のセッション（Claude Code） + Skill req-team</text>
  <text x="660" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">計画・割り振り・突き合わせ。問合せ一覧（INQ）をまとめ、PM が顧客に送る</text>
  <rect x="0" y="80" width="180" height="280" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="90" y="165" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入力（MCP で読む）</text>
  <text x="90" y="182" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RFP（PDF・Word・</text>
  <text x="90" y="199" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PPT・Excel）</text>
  <text x="90" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">議事録・チャット（M365）</text>
  <text x="90" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">チケット（Backlog・Jira）</text>
  <text x="90" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">議事録などは H13 で</text>
  <text x="90" y="267" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伏せ字にして渡す</text>
  <text x="90" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">過去案件の型（K9）</text>
  <rect x="216" y="90" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355.333" y="109" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">req-elicitor</text>
  <text x="355.333" y="126" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RFP・入力の取り込み</text>
  <text x="355.333" y="143" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RFP 項目（RFP）・要望一覧（RQ）</text>
  <text x="355.333" y="160" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: スコープ（引き出し）</text>
  <rect x="506.667" y="90" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="109" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">stakeholder-analyst</text>
  <text x="646" y="126" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ステークホルダー</text>
  <text x="646" y="143" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決める人・関心・会議体</text>
  <text x="646" y="160" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: ステークホルダー</text>
  <rect x="797.333" y="90" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="936.667" y="109" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">scope-analyst</text>
  <text x="936.667" y="126" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スコープと WBS</text>
  <text x="936.667" y="143" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">対象・対象外・未決（Q）</text>
  <text x="936.667" y="160" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: スコープ（定義・構造）</text>
  <rect x="216" y="180" width="203" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="317.5" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">biz-analyst</text>
  <text x="317.5" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務要件</text>
  <text x="317.5" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">誰の業務をどう変えるか</text>
  <text x="317.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SIer 固有（BR）</text>
  <rect x="443" y="180" width="203" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="544.5" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">fr-analyst</text>
  <text x="544.5" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">システム要件: 機能</text>
  <text x="544.5" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能・画面・帳票・IF</text>
  <text x="544.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SIer 固有（FN）</text>
  <rect x="658" y="180" width="203" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="759.5" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">nfr-analyst</text>
  <text x="759.5" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">システム要件: 非機能</text>
  <text x="759.5" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非機能要求グレード</text>
  <text x="759.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SIer 固有（NF）</text>
  <rect x="873" y="180" width="203" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="974.5" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">system-architect</text>
  <text x="974.5" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">構成と利用技術</text>
  <text x="974.5" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ハード・OS・ミドル</text>
  <text x="974.5" y="250" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SIer 固有</text>
  <rect x="216" y="270" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355.333" y="289" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">pm-planner</text>
  <text x="355.333" y="306" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PJ 計画書・日程</text>
  <text x="355.333" y="323" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">体制・会議体・変更管理</text>
  <text x="355.333" y="340" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: ガバナンス・日程・資源</text>
  <rect x="506.667" y="270" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="289" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">risk-manager</text>
  <text x="646" y="306" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">課題とリスク</text>
  <text x="646" y="323" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">影響・対応・期限・持ち主</text>
  <text x="646" y="340" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: リスク</text>
  <rect x="797.333" y="270" width="278.667" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="936.667" y="289" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">estimator</text>
  <text x="936.667" y="306" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見積もり（案）</text>
  <text x="936.667" y="323" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">工数・金額。過去案件が根拠</text>
  <text x="936.667" y="340" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PMBOK: ファイナンス</text>
  <rect x="208" y="388" width="248" height="152" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="332" y="434.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">req-reviewer ×4</text>
  <text x="332" y="451.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">新しい文脈で採点だけする</text>
  <text x="332" y="468.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">網羅・整合・顧客の言葉との</text>
  <text x="332" y="485.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">対応・設計できる粒度か</text>
  <text x="332" y="502.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">0.85 未満なら 1 回だけ直す</text>
  <text x="496" y="412" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">出すもの（docs/01-requirements/）</text>
  <text x="496" y="436" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">RFP 項目一覧・入力の整理表</text>
  <text x="496" y="454" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要望一覧（RQ）・スコープ定義</text>
  <text x="496" y="472" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決の一覧（Q）・問合せ一覧（INQ）</text>
  <text x="496" y="490" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ステークホルダー一覧・会議体</text>
  <text x="496" y="508" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">WBS・スケジュール</text>
  <text x="496" y="526" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">課題・リスク管理表（IS・RK）</text>
  <text x="786" y="436" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">PJ 計画書</text>
  <text x="786" y="454" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">業務要件（BR・BP。誰の業務か）</text>
  <text x="786" y="472" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">システム要件: 機能（FN）・非機能（NF）</text>
  <text x="786" y="490" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">構成の全体イメージ・利用技術</text>
  <text x="786" y="508" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">見積もり（工数・金額）</text>
  <text x="786" y="526" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">用語集（TM。確定は人）</text>
  <path d="M782 566 L822 588 L782 610 L742 588 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="782" y="592.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">承認</text>
  <text x="730" y="576" text-anchor="end" font-size="14" font-weight="700" fill="var(--text)">要件の承認（人の関門）</text>
  <text x="730" y="594" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">顧客と読み合わせ・設計を止める問合せは回答済み</text>
  <text x="730" y="611" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">金額は人が決める → タグ req/vN</text>
  <rect x="928" y="562" width="156" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1006" y="584" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">設計チームへ</text>
  <text x="1006" y="601" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">req/vN を読む</text>
  <text x="0" y="644" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全体が案。メンバーどうしは直接メッセージで食い違いを指摘し合う（Agent Teams）</text>
  <text x="0" y="662" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">「PMBOK:」は PMBOK ガイド第 8 版の領域から引いた担当、「SIer 固有」は PMBOK に無い担当。領域の名前は二次情報で、PMI の原文では確かめていない</text>
  <text x="10" y="692" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M64 679 L78 688 L64 697 L50 688 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="84" y="692" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">人の関門</text>
  <path d="M150.0 688 L184.0 688" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aRT)"/>
  <text x="190" y="692" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">渡す</text>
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
| `req-elicitor` | **顧客の RFP を読み、出典つきの RFP 項目一覧にする。** 議事録・チケット・チャットも取り込み、出典つきの要望一覧にする（詳しくは下） | 無し |
| `stakeholder-analyst` | ステークホルダー一覧（誰が何を決め、何に関心があるか）・会議体・コミュニケーション計画 | 無し |
| `scope-analyst` | 要望を対象・対象外・**プレースホルダ（決まっていないこと）**に分ける。WBS（スコープの構造） | `project-manager` の一部 |
| `biz-analyst` | **業務要件**: 誰の業務を、どう変えたいか。改善の対象（役割・部署）・As-Is と To-Be の業務フロー・業務の量と場面・管理する指標・業務ルール・システム化の範囲・業務の継続など（項目は §4.8 の表） | 無し |
| `fr-analyst` | **システム要件の機能要件**: 業務要件から機能・画面・帳票・情報（データ）・外部 IF を取り出す。1 行ずつ根拠の業務要件 ID を持つ（§4.8） | 無し |
| `nfr-analyst` | **システム要件の非機能要件**: 可用性・性能・運用・移行・セキュリティ・環境の要求と目標値。業務の量と場面を根拠にする（§4.8） | 無し |
| `system-architect` | システム構成の全体イメージ・利用技術（ハード・OS・ミドルウェア・ソフトウェア）と選んだ理由 | あり（`.claude/agents/`） |
| `pm-planner` | PJ 計画書（目的・体制・日程・会議体・成果物・変更管理）・スケジュール | `project-manager` を直して使う |
| `risk-manager` | 課題・リスク管理表（影響・確からしさ・対応・期限・持ち主） | 無し |
| `estimator` | 工数・金額の見積もり。**過去案件の型（K9）を項目で引いて根拠にする**。金額は案で、決めるのは人 | 無し |
| `req-reviewer`（観点ごとに 4 つ） | 新しい文脈で採点する。観点は下の 4 つ | `/company-erp` の L2 と同じ形 |

`req-elicitor` のやること:

- RFP（PDF・Word・PowerPoint・Excel）を 1 項目ずつに分け、出典（ファイル・ページ・スライド・シート とセル）を付ける
- 議事録・チケット・チャットを MCP で取り込み（§4.5）、整理して要望を抜き出し、**出典**を付けて要望一覧にする
- 言い方の割れと、決まっていないことを分ける
- 問合せの回答を要件に反映する
- **顧客の言葉を用語集に当て、無い言葉・割れる言葉を出典つきで用語集の候補に足す**（§4.7）

`estimator` が引ける過去の知識の範囲は未決（N31）。似た文の検索はしない（[ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) §3・§8）。

`req-reviewer` の 4 つの観点:

- 網羅: RFP の項目と要望が要件のどこに入ったか
- 整合: 文書どうしの食い違い
- 顧客の言葉との対応: 言い換えで意味が変わっていないか
- **設計できる粒度か**: 設計チームが聞き返さずに設計できるか。足りなければ問合せの候補にする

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
3. リードが段階ごとにチームメイトを 3〜5 人立てる（案）。メンバーは互いの出したものを読み、食い違いをメッセージで指摘する
   - 段 1（何を作るか）: `req-elicitor`・`stakeholder-analyst`・`scope-analyst`
   - 段 2（業務要件: 誰の業務を、どう変えるか）: `biz-analyst`・`stakeholder-analyst`・`scope-analyst`。顧客の業務の担当と読み合わせる（別の関門にするかは未決。N52）
   - 段 3（システム要件と構成）: `fr-analyst`・`nfr-analyst`・`system-architect`
   - 段 4（計画・リスク・見積もり）: `pm-planner`・`risk-manager`・`estimator`
4. `req-reviewer` が 4 観点で採点する。0.85 未満なら 1 回だけ直す（本リポジトリの L2 と同じ決まり）。**要件の段ごとに、リードが問合せ一覧をまとめ、PM が顧客に送る**（§4.6）
5. PM が顧客と読み合わせ、承認したら要件のタグ（`req/v1` など）を打つ。**設計できない粒度の問合せ（止まるものが設計）が未回答のままなら打たない**（PM が仮置きにした分を除く。§4.6）。**承認していない版を設計チームは読まない**

### 4.5 入力の取り込み — RFP・議事録・チャット・チケット

**顧客の RFP・チャット・議事録・チケットは、人が貼り付けるのではなく MCP（または API）で取ってくる。** 取ってきた中身を整理するところまで要件定義チームが受け持つ（`req-elicitor` と Skill `req-extract`）。

| 入力 | 取り方の候補 | 2026-12-19 に公式で確かめたこと |
|---|---|---|
| チケット（Backlog） | Backlog MCP Server（ヌーラボ） | Backlog の API を使う MCP サーバー。API キーで動く。課題の作成・更新・削除の道具も持つ（README） |
| チケット（Jira・Confluence） | Atlassian MCP Server | Atlassian の公式。v2 が出ており、2027-03-01 に v1 の利用は v2 の道具に切り替わる |
| チャット（Slack） | Slack MCP Server | Slack の公式。メッセージの検索・取得ができ、送信の道具も持つ。MCP のクライアントはワークスペースの管理者が承認する |
| RFP・資料（SharePoint・OneDrive にある PDF・Word・PowerPoint・Excel） | claude.ai の Microsoft 365 のコネクタ（Anthropic が提供） | Word・Excel・PowerPoint（古い `.doc`・`.xls`・`.ppt` を含む）と PDF を読める。OneNote は読めない（Claude の公式ドキュメント。接続の条件は下） |
| RFP（メールの添付などで手元にあるファイル） | Claude Code の Read（PDF）と、Anthropic の公式の Plugin `document-skills`（docx・pdf・pptx・xlsx の Skill） | Read は PDF を読む。`document-skills` は Plugin として入れる（README）。RFP は伏せない（D-19。詳しくは下） |
| 議事録・チャット（Microsoft 365・Teams） | claude.ai の Microsoft 365 のコネクタ。代わりに Microsoft の Work IQ MCP | コネクタは Teams のチャット・チャンネルと**会議の文字起こし**を読める。文字起こしには Teams の管理者の設定が要る。Work IQ MCP は使った分の課金（下） |
| チケット（GitHub Issues） | GitHub の MCP か `gh` | 本リポジトリで使っている |

- SharePoint・OneDrive のコネクタ: 仕事用のアカウントでは、組織の管理者が接続を用意し、Microsoft Entra の全体管理者が承認する。書き込み（ファイルの作成・削除、メールの送信）は管理者が許したときだけ（Claude の公式ドキュメント）
- Read: PDF が 10 ページを超えると、1 回 20 ページまでに分けて読む（ページを画像にする poppler が要る）
- `document-skills`: Anthropic の skills のリポジトリから入れる（README）。Word・PowerPoint・Excel を Markdown に変える道具には Microsoft の MarkItDown もある（README）
- 手元の RFP の扱い: 出す時点で AI を使うことの合意を顧客と取るため伏せない（D-19）。そのため、この経路が hooks H13（MCP の道具だけが対象）を通らなくても構わない
- 会議の文字起こし: Microsoft は既定で文字起こしをアプリに読ませないため、Teams の管理者の設定が要る（Claude の公式ドキュメント）
- Work IQ MCP: 2026-06-16 に一般提供（Microsoft のブログ）

| 経路 | いつ使う | 中身の置き場所 |
|---|---|---|
| **MCP（推す）** | 要件定義チームのセッションで、要る期間・チャンネル・チケット・RFP を都度読む。claude.ai のコネクタは手元の要件定義のセッション専用になる（下） | リポジトリに原文を置かない。要望一覧・RFP 項目一覧には出典（システム・ID・URL・ページ・取得日時）だけを残す |
| API（定期の取り込み） | 置かない（D-19）。MCP か公式の Plugin・Skill で読めないものが出たら、そのときに考える | — |

- MCP の設定: チームメイトも案件のリポジトリの MCP の設定を読む（公式ドキュメント）
- claude.ai のコネクタ: Claude Code に claude.ai のアカウントでログインしていれば自動で使える。**API キーや長期のトークンでのログインでは読み込まれない**（Claude Code の公式ドキュメント）ため、Actions の中では使えない

**取ってくるときの守り（案。どれも作っていない。確認事項一覧の AI-08-27・AI-08-28）:**

| 守り | 中身 |
|---|---|
| 読むだけ | 投稿・課題の作成・更新・削除・メールの送信・ファイルの変更の道具は、案件のリポジトリの `settings.json` の deny で止める。トークンも読み取りの権限に絞る |
| 伏せ字 | 議事録・チャット・チケットの MCP の道具の出力を hooks H13 が受け、顧客名・個人の名前・メールアドレス・電話番号を置き換えてから AI に渡す（詳しくは下） |
| 読む範囲 | 読むチャンネル・プロジェクト・期間を案件の設定に書き、それ以外は読まない |
| 認証情報 | `.mcp.json` には書かず、環境変数で渡す（`.mcp.json` は環境変数の展開に対応する。公式ドキュメント） |
| 記録 | どの道具で何を何件読んだかを実行の記録に残す（hooks H11） |

読むだけの守りについて: claude.ai のコネクタは、組織の設定で道具ごとに止められる（`blocked` にすると Claude Code は道具を見せない。公式ドキュメント）。

伏せ字の決まり:

- hooks H13（`PostToolUse`）が道具の出力を受け、置き換えた出力を返す（`updatedToolOutput`。公式ドキュメント）
- **個人の名前は、案件の中で同じ人を同じ記号（例: `P-07`）に置き換え、記号と実名の対応表は AI が読めない場所に置く案**。要望を出した人・決めた人を記号で追えるようにするためだ。役割で書く案もあり、どちらにするかと伏せる範囲は未決（N50）
- 置き換えた値は道具の出力の形に合わせる（合わないと元の出力が渡ることがある）
- **置き換わるのは Claude が見る出力だけで、OpenTelemetry のスパンなどの計測は置き換える前の元の出力を記録する**（公式ドキュメント）。計測と実行の記録（H11）に元の顧客情報が残らないかを確かめる

**RFP は 1 項目ずつに分ける。** `req-elicitor` が RFP を読み、要求・制約・前提・提出物・評価の基準を 1 項目ずつ `RFP-NNN` にし、出典（ファイル・ページ・スライド・シート とセル）を付ける。

- 表・結合したセル・画像の中の文字は読み落としやすいので、項目の数をページごとに人が見る（確認事項一覧の AI-08-33）
- **RFP の全項目が、要望・対象外（理由つき）・問合せのどれかに入っていることをプログラムで確かめる**（`spec-check`。§9.4）
- 原本はリポジトリに置かず、案件の SharePoint などに置く（D-17）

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
5. 要件のタグを打つ前に、止まるものが設計の問合せが未回答で残っていないことを確かめる
   - **タグは人が手で打たず、PM が起動する workflow（`req-release`）が `spec-check` の要件の検査を通したときだけ打つ。** 未回答が残っていれば打たない（仮置きにした分を除く）
   - 人の手の push でタグを作れないよう、タグのルールセットで workflow の GitHub App だけを例外にする（GitHub のルールセットはタグにも効き、例外に GitHub App を指定できる。公式ドキュメント）

**問合せ一覧は既定で Excel にし、顧客の指定があればその形式で対応する。やり取りは AI からも見られるようにする**（未決事項台帳の D-18）。置き場所の具体（GitHub で管理する / SharePoint を OneDrive で同期する など）は案件ごとに決める。回答期限の既定は決めていない。

### 4.7 用語集（ユビキタス言語） — 言葉の意味は人が決め、AI はそれに従う

**用語の意味は人（PM と業務の担当）が取りまとめて決め、AI は決まった用語だけで要件・Gherkin・設計の YAML を書く。** 顧客にも承認してもらうかは未決（N51）。AI は、顧客の言い方と用語のずれを見つけて候補に上げるところまでを受け持ち、意味を決めない。

ユビキタス言語は、Eric Evans がドメイン駆動設計で使った言葉で、開発者と利用者のあいだで共通の厳密な言葉を作ることを指す。ソフトウェアのモデルに基づかせ、理解が深まるにつれて育てる。

業務の専門家は伝わりにくい言葉に異を唱え、開発者は設計を誤らせる曖昧さや食い違いに目を光らせる（Fowler が引く Evans の言葉。[Martin Fowler「Ubiquitous Language」](https://martinfowler.com/bliki/UbiquitousLanguage.html)。Evans の原著は読んでいない。確認事項一覧の AI-08-36）。本書では、この「曖昧さを見つける」側を AI とプログラムに受け持たせる。

**置き場所と形（案）。** アプリのリポジトリの `docs/01-requirements/glossary.yaml` を原本にし、人が読む形（HTML・Excel）は生成する（§9.2）。成果物一覧の B-6「用語集（ユビキタス言語）」にあたる。初めは共通の知識の K1（業務用語）から引き、案件で決めた用語は案件のリポジトリに置く。共通へ戻すかは未決（N51）。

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
| 人（PM と業務の担当） | 用語を確定する。定義・文脈・使わない言い方を決める。**`glossary.yaml` を変える PR は PM か業務の担当の承認を必須にする**（CODEOWNERS。§9.4） |
| `req-elicitor` | RFP・議事録を読むとき、顧客の言葉を用語に当てる。用語集に無い言葉・顧客の言い方が割れる言葉は、出典を付けて**候補**として足す。意味が分からないものは問合せ一覧へ（種類「不明確」。§4.6） |
| 要件定義・設計の各メンバー | 確定した用語だけで書く（Gherkin の決まりは [インプリメント設計「BDD のループ」](09-bdd-loop.md) §3.2 の 4）。新しい言葉が要るときは自分で定義せず、候補として要件定義のリードに回す |
| `req-reviewer` | 観点「顧客の言葉との対応」で、言い換えによって意味が変わっていないかを用語集に当てて見る |
| プログラム（`spec-check` の用語の検査） | 使わない言い方・顧客の言い方と、エンティティ名とのずれを指摘する。候補のままの用語を使った要件が残れば、要件のタグ（`req/vN`）を打たない（詳しくは下） |

CODEOWNERS はファイル単位なので、`req-elicitor` が候補を足すだけの PR にも承認が要る。顧客にも承認してもらうかは未決（N51）。

用語の検査（案。作っていない。確認事項一覧の AI-08-37）:

- 要件・Gherkin・設計の YAML に「使わない言い方」「顧客の言い方」が出たら指摘する
- 用語の「対応するもの」と、設計の YAML のエンティティ名がずれたら指摘する
- 検査するのは要件・Gherkin・設計の YAML の本文の項目だ。顧客の言葉をそのまま写す RFP 項目一覧の本文・要望の原文・問合せの問いと回答は対象外にする
- 止めるか警告にとどめるかは未決（N51）

実装チームは、アプリのリポジトリの CLAUDE.md から用語集へのリンクをたどり（§8.2）、テーブル・クラスの名前を「対応するもの」に合わせる。

[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) §5 の検査 V7（表・列の名前が業務用語集にあるか）は、製品の共通の知識 K1 に対する検査だ。本節の用語の検査は、案件の用語集に対する検査になる。

### 4.8 業務要件とシステム要件を分ける

**要件定義書一式の中身は、業務要件とシステム要件に分ける。** 業務要件では「誰の、どの業務を、どう変えたいか」を決める。システム要件では、それをシステムの機能要件と非機能要件として整理する。システム要件の 1 行ずつに、根拠になる業務要件の ID を持たせる。

公的な手引きも、この順で分けている。

| 手引き | 分け方 |
|---|---|
| デジタル庁「デジタル・ガバメント推進標準ガイドライン 実践ガイドブック」（DS-120、2026-06-12） | 要件定義は業務要件・機能要件・非機能要件の 3 種類（第 3 編第 5 章 Step.1）。業務要件は業務の姿そのもので、業務要件定義書は発注者が作る（下） |
| デジタル庁「要件定義書標準テンプレート」（DS-120 の各種テンプレート、2026-07-15 更新） | 章が「業務要件定義」「機能要件定義」「非機能要件定義」の 3 つ。業務要件定義の節は、業務実施手順（業務範囲・業務フロー・業務の実施に必要な体制・入出力情報項目及び取扱量・管理対象情報一覧）・業務の規模・業務実施の時期・時間・業務の実施場所等・業務観点で管理すべき指標・情報システム化の範囲・業務の継続の方針等・情報セキュリティ対策の方針等 |
| IPA「ユーザのための要件定義ガイド 第 2 版」（2019）の解説資料（2020） | ビジネス要求定義（BR）とシステム化要求定義（SR）に分ける。WBS の例も「ビジネス要件」と「システム要件」に分ける（下） |

- DS-120 の業務要件は、業務フローや、業務をいつ・どういう役割の職員が行うのかといった業務の姿そのもので、実際に業務を行う人の視点に立たないと定義できない（第 3 編第 4 章 Step.7）
- DS-120 は、**業務要件定義書は発注者が作るもので、初案を事業者が作るかどうかなど作業の役割を調達仕様書に明示する**とする（同じ Step.7 のコラム）
- DS-120 の機能要件と非機能要件は、既に定めた業務要件を満たすために情報システムに求める要件（第 3 編第 5 章 Step.5・Step.6）
- IPA の解説資料では、BR で経営や業務に貢献する要求を見極め、要求を実現する新しい業務を作り上げる。SR では要求仕様を抜け・漏れ・あいまいなくシステム開発につなげる（資料の 27 枚目。WBS の例は 49・50 枚目）

手引きで確かめた範囲は確認事項一覧の AI-08-38。

| | 業務要件 | システム要件 |
|---|---|---|
| 問い | 誰の、どの業務を、どう変えたいか（PJ で達成したいこと・改善したいこと） | 業務要件を、システムの機能と非機能でどう実現するか |
| 書く中身 | 下の表 | 機能要件は、機能・画面・帳票・情報（データ）・外部 IF の 5 つ（DS-120 第 3 編第 5 章 Step.5）。非機能要件は、本書では IPA の非機能要求グレードの大項目で書く（DS-120 の食い違いは下） |
| 書くメンバー | `biz-analyst` | 機能は `fr-analyst`、非機能は `nfr-analyst`（構成と利用技術は `system-architect`） |
| ID | 業務要件 `BR-NNN`・業務フロー `BP-NN` | 機能 `FN-NNN`・非機能 `NF-NN` |
| 定義できる人 | 業務を行う当事者。本書の案では、`biz-analyst` が原案を書き、顧客の業務の担当が読み合わせで確かめる（下） | 要件定義チームが書き、顧客と読み合わせる |

- 非機能要件の項目: DS-120 の 2026 年版は、目次では「ユーザビリティ及びアクセシビリティ」から「保守」までの 18 項目で「データマネジメント」が加わったが、本文は「17 個の内容（A～Q まで）」のままで食い違っている
- 業務要件を定義する人: DS-120 は業務要件定義書を発注者が作るものとし、初案を事業者が作るかを調達仕様書に明示せよとする
- 本書の案の前提: `biz-analyst` は RFP・議事録から原案を書く。原案を当社が書くことは契約（調達仕様）に書いておく（誰が書き誰が確定するかは未決。N52）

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

**流れ（案）。** 段 2 で `biz-analyst` が業務要件を書き、顧客の業務の担当と読み合わせてから、段 3 でシステム要件に進む（§4.4 の 3）。DS-120 も、業務要件を関係者と共有し、変更の要望を反映してから後の工程へ渡すとしている（第 3 編第 4 章 Step.7）。この読み合わせを要件の承認とは別の関門にするかは未決（N52）。

---

## 5. 設計チーム

設計チームの構成を示す。上のリードから、担当、出すものとレビュー、人の関門の順に読む。番号は書く順だ。

<!-- diagram:a-31 -->

<svg viewBox="0 -28 1084 784" class="fit" data-name="14" role="img" aria-label="設計チームの構成の案。リードが上、担当 9 人がその下で、番号は書く順。出すものと 3 観点のレビュアーがさらに下。設計の承認を通ると実装チームへ渡る。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aDT" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bDT" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="208" y="80" width="876" height="342" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="480" y="450" width="604" height="164" rx="4" fill="var(--bg2)" stroke="var(--muted)"/>
  <path d="M646 56 L646 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M180 251 L208 251" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M332 422 L332 450" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M782 422 L782 450" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M822 662 L928 662" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <path d="M782 614 L782 640" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aDT)"/>
  <rect x="208" y="0" width="876" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="214.0" y="17.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(217.1,20.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="660" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">リード: 設計の担当のセッション（Claude Code） + Skill design-team</text>
  <text x="660" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要件の版を固定して読む。割り振り、ID のつながりを検査する（Skill trace-check）</text>
  <rect x="0" y="80" width="180" height="342" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="90" y="213" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入力</text>
  <text x="90" y="230" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">承認済みの要件</text>
  <text x="90" y="247" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（タグ req/vN）</text>
  <text x="90" y="264" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識（K1〜K9）</text>
  <text x="90" y="281" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">過去案件の設計</text>
  <text x="90" y="298" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プロダクトの標準</text>
  <text x="216" y="101" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">構造とデータ</text>
  <rect x="216" y="116" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355" y="133" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">system-architect</text>
  <text x="355" y="150" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アーキテクチャと諸元</text>
  <text x="355" y="167" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">C4 のコンテナ図・配置・ADR</text>
  <text x="355" y="184" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">C4・arc42（横断の概念）</text>
  <circle cx="222" cy="112" r="9" fill="var(--text)"/>
  <text x="222" y="116.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="507" y="116" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="133" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">data-architect</text>
  <text x="646" y="150" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ設計</text>
  <text x="646" y="167" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">エンティティ定義の YAML・ER・CRUD</text>
  <text x="646" y="184" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁: エンティティ一覧・定義</text>
  <circle cx="513" cy="112" r="9" fill="var(--text)"/>
  <text x="513" y="116.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="798" y="116" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="937" y="133" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">module-designer</text>
  <text x="937" y="150" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">モジュール構成とクラス</text>
  <text x="937" y="167" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">層・依存の向き・主要なクラス</text>
  <text x="937" y="184" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">arc42: ビルディングブロック</text>
  <circle cx="804" cy="112" r="9" fill="var(--text)"/>
  <text x="804" y="116.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="216" y="212" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">機能・画面・IF</text>
  <rect x="216" y="227" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">function-designer</text>
  <text x="355" y="261" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能とバッチ</text>
  <text x="355" y="278" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">機能一覧・機能設計書・バッチ</text>
  <text x="355" y="295" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁: 機能一覧・バッチ一覧</text>
  <circle cx="222" cy="223" r="9" fill="var(--text)"/>
  <text x="222" y="227.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="507" y="227" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ux-designer</text>
  <text x="646" y="261" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面と帳票（UI/UX）</text>
  <text x="646" y="278" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面一覧・遷移図・画面設計書</text>
  <text x="646" y="295" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁: 画面一覧・遷移図</text>
  <circle cx="513" cy="223" r="9" fill="var(--text)"/>
  <text x="513" y="227.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="798" y="227" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="937" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">interface-designer</text>
  <text x="937" y="261" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IF と API・入出力</text>
  <text x="937" y="278" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外部 IF・API・データフロー</text>
  <text x="937" y="295" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁: 外部 IF・サービス IF</text>
  <circle cx="804" cy="223" r="9" fill="var(--text)"/>
  <text x="804" y="227.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="216" y="323" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">AI 用の設計書</text>
  <rect x="216" y="338" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="355" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">spec-writer</text>
  <text x="355" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI 用の設計書</text>
  <text x="355" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Gherkin のシナリオと詳細 YAML</text>
  <text x="355" y="406" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">BDD（発見・定式化・自動化）</text>
  <circle cx="222" cy="334" r="9" fill="var(--text)"/>
  <text x="222" y="338.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="507" y="338" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="646" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">test-designer</text>
  <text x="646" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">単体テスト仕様</text>
  <text x="646" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">パターン網羅と期待値（UT）</text>
  <text x="646" y="406" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">同値・境界値・決定表・状態遷移</text>
  <circle cx="513" cy="334" r="9" fill="var(--text)"/>
  <text x="513" y="338.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="798" y="338" width="278" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="937" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">spec-challenger</text>
  <text x="937" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様を攻める</text>
  <text x="937" y="389" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">抜け・矛盾・テストできない書き方</text>
  <text x="937" y="406" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">O'Reilly: 下書き → 攻める → 人</text>
  <circle cx="804" cy="334" r="9" fill="var(--text)"/>
  <text x="804" y="338.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="208" y="450" width="248" height="164" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="332" y="502.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">design-reviewer ×3</text>
  <text x="332" y="519.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">新しい文脈で採点だけする</text>
  <text x="332" y="536.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ・セキュリティ・</text>
  <text x="332" y="553.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">テストのしやすさの観点</text>
  <text x="332" y="570.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">0.85 未満なら 1 回だけ直す</text>
  <text x="494" y="474" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">出すもの</text>
  <text x="494" y="496" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">docs/02-design/（人が読む・YAML が原本）</text>
  <text x="494" y="514" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能一覧・機能設計書（FN）・バッチ（BT）</text>
  <text x="494" y="531" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">画面一覧・遷移図・画面設計書（SC）・帳票</text>
  <text x="494" y="548" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外部 IF（IF）・API（API）・データフロー</text>
  <text x="494" y="565" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">エンティティ・ER・CRUD マトリックス</text>
  <text x="494" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アーキテクチャ・ADR・諸元</text>
  <text x="494" y="599" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">モジュール構成・クラス（MD）</text>
  <text x="810" y="496" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">specs/（AI 用の設計書）</text>
  <text x="810" y="514" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">features/ … Gherkin（要件 ID のタグ）</text>
  <text x="810" y="531" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">design/ … 画面・API・データ・ルール</text>
  <text x="810" y="548" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">unit/ … 単体テスト仕様（UT）</text>
  <path d="M782 640 L822 662 L782 684 L742 662 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="782" y="666.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">承認</text>
  <text x="730" y="650" text-anchor="end" font-size="14" font-weight="700" fill="var(--text)">設計の承認（人の関門）</text>
  <text x="730" y="668" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">設計の担当・PM・業務の担当</text>
  <text x="730" y="685" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">仕様書を凍結 → タグ spec/vN</text>
  <rect x="928" y="636" width="156" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1006" y="658" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">実装チームへ</text>
  <text x="1006" y="675" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">spec/vN を読む</text>
  <text x="0" y="718" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">全体が案</text>
  <text x="10" y="748" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="744" r="9.5" fill="var(--text)"/><text x="59" y="748.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="748" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">書く順。1 を先に出し（ほかの前提）、2 は並行、3 は 2 のあと</text>
  <path d="M468.64 735 L482.64 744 L468.64 753 L454.64 744 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="488.64" y="748" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">人の関門</text>
  <path d="M554.64 744 L588.64 744" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aDT)"/>
  <text x="594.64" y="748" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">渡す</text>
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
| `data-architect` | データ設計: エンティティ一覧・定義・ER 図・CRUD マトリックス。台帳の差分（エンティティ定義の YAML）として出し、DDL は生成器が作る（§5.6）。[インプリメント設計「知識からデータモデル・アプリ構成を作る」](02-knowledge-generation.md) の `model-gen` を使う | あり |
| `system-architect` | アーキテクチャ: C4 のコンテキスト・コンテナ図、配置、横断的な概念（認証・ログ・テナント）、ADR、**諸元**（件数・データ量・性能の目標とサイジング）、**技術スタックの確定**（要件定義の案を設計に合わせて確定する。D-21） | あり |
| `module-designer` | **モジュール構成**（C4 のコンポーネント・arc42 のビルディングブロック。層・パッケージ・依存の向き）と**クラス設計**（集約・エンティティ・値オブジェクトなど主要なドメインのクラス） | 無し |
| `spec-writer` | AI 用の設計書: Gherkin のシナリオと詳細の YAML（BDD の担当。出典は Cucumber と O'Reilly Radar。[インプリメント設計「BDD のループ」](09-bdd-loop.md) §3） | 無し |
| `test-designer` | **単体テスト仕様**: 詳細の YAML から単体テストのパターン（同値・境界値・決定表・状態遷移・エラー・権限・組み合わせ）と期待値を書く（§5.7） | `qa-lead` を直して使う |
| `spec-challenger` | 仕様の案を別の役割で攻める: 抜け・矛盾・テストできない書き方・要件 ID との対応漏れ。単体テスト仕様の抜けも攻める | 無し |
| `design-reviewer`（観点ごとに 3 つ） | データ・セキュリティ・テストのしやすさの観点で採点する | `/company-erp` の L2 と同じ形 |

**クラス設計の扱い（案）**: 細かいクラス図を設計書として先に書くと、AI がコードを書いた時点で食い違う。**設計で決めるのはモジュールの境界・依存の向き・主要なドメインのクラス（業務の言葉と対応するもの）まで**とし、細かいクラス図はコードから生成して、決まりに合っているかの検査に使う。

`spec-writer` と `spec-challenger` を分けたのは、O'Reilly Radar の記事が「AI が下書きし、別の AI が攻めてレビューし、人が承認した仕様」を勧めているためだ（§13）。

### 5.3 出すもの（基本設計書一式と AI 用の設計書）

置き場所は `docs/02-design/`（人が読む設計書）と `specs/`（AI 用の設計書）。**人が読む設計書も YAML を原本にし、人が読む形（HTML と M365 の Word・Excel・PowerPoint）はそこから生成する**（[インプリメント設計「ドキュメント生成」](06-docs-generation.md)。いまの変換は Markdown を原本にしているため、YAML からの生成は足す必要がある。確認事項一覧の AI-08-20）。

AI が実装で読む本体は Gherkin で、YAML は Gherkin に書かない細部を補う中間点だ（§5.6）。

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

設計書どうしが、どの ID でつながるかを示す。ある設計書の行の ID を、どの設計書が外部キーで持つかをたどって読む。

<!-- diagram:a-29 -->

<svg viewBox="0 -28 1084 691" class="fit" data-name="14" role="img" aria-label="設計書のつながり（案）の ER 図。要望一覧と業務要件から機能一覧がつながり、画面一覧、API 一覧、バッチ一覧、外部 IF 一覧が機能 ID を持つ。CRUD マトリックスが機能とエンティティをつなぐ。画面の項目と外部 IF の項目はエンティティの属性を指す。シナリオは要件 ID と機能 ID のタグを持ち、テストと結果はシナリオを指す。下に trace-check の検査。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA29" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="528" width="1084" height="66" rx="4" fill="var(--bg4)" stroke="var(--muted)"/>
  <path d="M141 180 L141 102" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 120 L276 120 L276 66 L256 66" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 170 L276 170 L276 216 L256 216" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 146 L536 146" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 56 L554 56 L554 146" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 262 L554 262 L554 146" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 352 L554 352 L554 146" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M986 240 L986 412 L500 412 L500 172" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M986 168 L986 92" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M772 56 L888 56" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M772 352 L840 352 L840 90 L888 90" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M416 434 L416 172" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 470 L10 470 L10 66 L26 66" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 470 L536 470" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="26" y="30" width="230" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="27" y="31" width="228" height="25" rx="3" fill="var(--bg2)"/><line x1="26" y1="56" x2="256" y2="56" stroke="var(--muted)" stroke-width="1"/>
  <text x="141" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">要望一覧（要件定義）</text>
  <text x="35" y="74" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">RQ-001 要望・出典</text>
  <text x="35" y="93" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">扱い（要件にした／対象外）</text>
  <rect x="26" y="180" width="230" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="27" y="181" width="228" height="25" rx="3" fill="var(--bg2)"/><line x1="26" y1="206" x2="256" y2="206" stroke="var(--muted)" stroke-width="1"/>
  <text x="141" y="198" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">業務要件・業務フロー</text>
  <text x="35" y="224" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">BR-NNN 業務要件・BP-NN</text>
  <text x="35" y="243" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要望 ID（FK）・誰の業務か</text>
  <rect x="296" y="100" width="240" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="297" y="101" width="238" height="25" rx="3" fill="var(--bg2)"/><line x1="296" y1="126" x2="536" y2="126" stroke="var(--muted)" stroke-width="1"/>
  <text x="416" y="118" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">機能一覧</text>
  <text x="305" y="144" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">FN-NNN 機能</text>
  <text x="305" y="163" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">業務要件 ID（多対多）・要望 ID（FK）</text>
  <rect x="572" y="20" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="573" y="21" width="198" height="25" rx="3" fill="var(--bg2)"/><line x1="572" y1="46" x2="772" y2="46" stroke="var(--muted)" stroke-width="1"/>
  <text x="672" y="38" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">画面一覧・画面設計書</text>
  <text x="581" y="64" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">SC-NNN 画面</text>
  <text x="581" y="83" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID（FK）・画面の項目</text>
  <rect x="572" y="110" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="573" y="111" width="198" height="25" rx="3" fill="var(--bg2)"/><line x1="572" y1="136" x2="772" y2="136" stroke="var(--muted)" stroke-width="1"/>
  <text x="672" y="128" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API 一覧・API 定義</text>
  <text x="581" y="154" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">API-NNN エンドポイント</text>
  <text x="581" y="173" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID（FK）・入出力の項目</text>
  <rect x="572" y="226" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="573" y="227" width="198" height="25" rx="3" fill="var(--bg2)"/><line x1="572" y1="252" x2="772" y2="252" stroke="var(--muted)" stroke-width="1"/>
  <text x="672" y="244" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">バッチ一覧</text>
  <text x="581" y="270" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">BT-NN バッチ</text>
  <text x="581" y="289" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID（FK）・入出力</text>
  <rect x="572" y="316" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="573" y="317" width="198" height="25" rx="3" fill="var(--bg2)"/><line x1="572" y1="342" x2="772" y2="342" stroke="var(--muted)" stroke-width="1"/>
  <text x="672" y="334" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部 IF 一覧・IF 定義</text>
  <text x="581" y="360" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">IF-NN 相手・方向・方式</text>
  <text x="581" y="379" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID（FK）・項目の行き先</text>
  <rect x="888" y="20" width="196" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="889" y="21" width="194" height="25" rx="3" fill="var(--bg2)"/><line x1="888" y1="46" x2="1084" y2="46" stroke="var(--muted)" stroke-width="1"/>
  <text x="986" y="38" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">エンティティ一覧・定義</text>
  <text x="897" y="64" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">エンティティ ID（台帳 K3）</text>
  <text x="897" y="83" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">属性・型・制約</text>
  <rect x="888" y="168" width="196" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/><rect x="889" y="169" width="194" height="25" rx="3" fill="var(--bg2)"/><line x1="888" y1="194" x2="1084" y2="194" stroke="var(--muted)" stroke-width="1"/>
  <text x="986" y="186" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">CRUD マトリックス</text>
  <text x="897" y="212" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能 ID × エンティティ ID</text>
  <text x="897" y="231" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">C / R / U / D</text>
  <rect x="296" y="434" width="240" height="72" rx="4" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.2"/><rect x="297" y="435" width="238" height="25" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))"/><line x1="296" y1="460" x2="536" y2="460" stroke="var(--warn)" stroke-width="1"/>
  <text x="416" y="452" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">シナリオ（*.feature）</text>
  <text x="305" y="478" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Scenario（要件 ID のタグ）</text>
  <text x="305" y="497" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">@RQ・@FN（FK）</text>
  <rect x="572" y="434" width="200" height="72" rx="4" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.2"/><rect x="573" y="435" width="198" height="25" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))"/><line x1="572" y1="460" x2="772" y2="460" stroke="var(--warn)" stroke-width="1"/>
  <text x="672" y="452" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">テストと結果</text>
  <text x="581" y="478" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">テスト（tests/）</text>
  <text x="581" y="497" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">シナリオ（FK）・結果</text>
  <path d="M147 180 L141 170 L135 180" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M135 102 L141 112 L147 102" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 114 L286 120 L296 126" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M263 72 L263 60" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 164 L286 170 L296 176" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M256 222 L266 216 L256 210" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 140 L562 146 L572 152" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M543 152 L543 140" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 50 L562 56 L572 62" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 256 L562 262 L572 268" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 346 L562 352 L572 358" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M980 240 L986 250 L992 240" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M494 179 L506 179" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M992 168 L986 158 L980 168" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M980 99 L992 99" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="830" y="48" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">画面の項目</text>
  <path d="M772 62 L782 56 L772 50" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M888 50 L878 56 L888 62" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="830" y="73" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">= 属性</text>
  <text x="848" y="370" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">項目の行き先</text>
  <path d="M772 358 L782 352 L772 346" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M888 84 L878 90 L888 96" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M422 434 L416 424 L410 434" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M410 179 L422 179" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M296 464 L286 470 L296 476" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M19 60 L19 72" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M572 464 L562 470 L572 476" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M543 476 L543 464" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="12" y="548" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">検査（trace-check の案）— 次などを見つけたら落とす。全部は図の下の表</text>
  <text x="12" y="568" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要件にした要望が、業務要件を通じて機能につながらない</text>
  <text x="560" y="568" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">機能に画面・API・バッチのどれもつながっていない</text>
  <text x="12" y="586" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">画面・API の項目がエンティティの属性に無い</text>
  <text x="560" y="586" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要件に受け入れのシナリオが 1 本も無い</text>
  <text x="542" y="614" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">特許庁の設計書関連図（様式案 1）の考え方を借り、ID は本案件の台帳と要件の ID に合わせた（案）</text>
  <text x="542" y="632" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 と多の別も案で、実際の件数では確かめていない</text>
  <text x="10" y="655" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="643" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="82" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要件と設計の文書</text>
  <rect x="196" y="643" width="26" height="16" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="228" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">テストの側</text>
  <path d="M306 651 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M330 645 L320 651 L330 657" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="336" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">多の側</text>
  <path d="M390 651 h24" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <path d="M407 645 L407 657" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="420" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">1 の側</text>
  <path d="M475.92 651 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="515.92" y="655" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">項目が属性を指す</text>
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

**詳細の YAML が補うのは、画面・API・データ・ルールの 4 つだ。** Gherkin は振る舞いを書き、項目や型は書かない。API は OpenAPI（YAML で書く。[サービス HUB の作り方](../architecture/12-service-hub.md) §4）、データはエンティティ台帳（K3）の YAML、画面とルールは本書で決める形の YAML で書く。

詳細の YAML から DDL とスキーマのマイグレーションができて、DB に反映されるまでの流れを示す。誰が何を書き、どこで人が承認するかを読む。

<!-- diagram:a-35 -->

<svg viewBox="0 -28 1084 530" class="fit" data-name="14" role="img" aria-label="DB の設計から DDL とスキーマのマイグレーションまで（案）。AI はエンティティ定義の YAML だけを書き、生成器が DDL を作り、Actions の db-migrate が次の版のマイグレーションを PR に足して検査する。人が承認してから deploy-db で当てる。下に、差分から作れないもの。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA35" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA35" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="0" width="92" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="92" width="1084" height="102" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="92" width="92" height="102" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="194" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="194" width="92" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,231.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <path d="M116 46 L128 46" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M188 86 L188 143 L259 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M379 143 L390 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M510 143 L521 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M641 143 L652 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M772 143 L783 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M843 188 L843 200" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M903 240 L985 240 L985 188" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <path d="M1056 143 L1065 143" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA35)"/>
  <text x="9" y="51" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AI</text>
  <text x="9" y="139.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生成器と</text>
  <text x="9" y="156.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <text x="31" y="245" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <g><title>Claude</title><rect x="34.0" y="35.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(37.1,38.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <g><title>GitHub Actions</title><rect x="72.0" y="142.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(74.5,144.5) scale(0.54167) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <rect x="128" y="6" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="188" y="24.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">エンティティ</text>
  <text x="188" y="42.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">定義の YAML</text>
  <text x="188" y="59.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳 K3 の差分</text>
  <text x="188" y="76.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">data-architect</text>
  <rect x="259" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="319" y="130.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生成器</text>
  <text x="319" y="147.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI を使わない</text>
  <text x="319" y="164.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS の対象は未決</text>
  <rect x="285.24" y="86" width="89.76" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="330.12" y="99.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N1・N16</text>
  <rect x="390" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="450" y="121.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">db/</text>
  <text x="450" y="139.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">schema.sql</text>
  <text x="450" y="156.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">あるべき姿の DDL</text>
  <text x="450" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">生成物。直さない</text>
  <rect x="521" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="527.0" y="132.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(530.1,135.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="595" y="121.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <text x="595" y="139.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">db-migrate</text>
  <text x="595" y="156.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分で次の版を</text>
  <text x="595" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PR に足す</text>
  <rect x="652" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="712" y="121.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">db/</text>
  <text x="712" y="139.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">migrations</text>
  <text x="712" y="156.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">版つきの SQL</text>
  <text x="712" y="173.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージ後は直さない</text>
  <rect x="783" y="98" width="120" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="843" y="130.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検査</text>
  <text x="843" y="147.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">破壊的な変更など</text>
  <text x="843" y="164.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">同じ workflow で</text>
  <rect x="783" y="200" width="120" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="843" y="227.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人の承認</text>
  <text x="843" y="244.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データスチュワード</text>
  <text x="843" y="261.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">が承認する</text>
  <rect x="914" y="98" width="142" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="920.0" y="107.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(923.1,110.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>Amazon ECS</title><rect x="920.0" y="132.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(923.1,135.1) scale(0.24688) translate(-0,-0)"><g id="A35i0Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A35i0Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A35i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A35i0Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon Aurora</title><rect x="920.0" y="157.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(923.1,160.1) scale(0.24688) translate(-0,-0)"><g id="A35i1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A35i1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A35i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A35i1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="999" y="113.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">反映</text>
  <text x="999" y="130.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">release の前に</text>
  <text x="999" y="147.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">deploy-db で</text>
  <text x="999" y="164.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS の 1 回実行</text>
  <text x="999" y="181.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ Aurora</text>
  <text x="274" y="34" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AI（data-architect）は YAML を書く・直すだけ。</text>
  <text x="274" y="56" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">DDL とマイグレーションは書かない（hooks H3）</text>
  <circle cx="108" cy="46" r="8" fill="var(--text)"/>
  <circle cx="1074" cy="143" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1074" cy="143" r="5" fill="var(--text)"/>
  <text x="0" y="314" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">差分から作れないもの（変え方の意図は差分に出ない）</text>
  <rect x="0" y="326" width="356" height="86" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="178" y="356.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">名前の変更（表・列）</text>
  <text x="178" y="373.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">差分では削除と追加に見え、データが消える</text>
  <text x="178" y="390.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">YAML の renamed_from から生成器が出す</text>
  <rect x="364" y="326" width="356" height="86" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="542" y="356.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データの移し替え</text>
  <text x="542" y="373.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">空の列を埋める・表を分ける</text>
  <text x="542" y="390.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">db/data/ に人が書き、版と順番を合わせる</text>
  <rect x="728" y="326" width="356" height="86" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="906" y="356.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">道具が扱えないもの</text>
  <text x="906" y="373.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS のポリシーは Atlas では有償版</text>
  <text x="906" y="390.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">道具は N15 で決める</text>
  <rect x="1016.16" y="314" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1048.08" y="327.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N15</text>
  <text x="542" y="438" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。生成器と db-migrate は作っていない。差分を取る道具の候補は Atlas・sqldef・Alembic（N15 で未決）</text>
  <text x="542" y="456" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">台帳を正本にし DDL を台帳から作る方針（AI 駆動開発の将来像 §7.3）を、実装の手順まで下ろしたもの</text>
  <text x="10" y="492" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="488" r="8" fill="var(--text)"/>
  <text x="74" y="492" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="137.0" cy="488" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="137.0" cy="488" r="5" fill="var(--text)"/>
  <text x="152" y="492" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="206.0" y="479" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="224.0" y="492.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="248" y="492" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決の項目</text>
  <path d="M326.0 488 L360.0 488" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA35)"/>
  <text x="366" y="492" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
</svg>

<!-- /diagram:a-35 -->

| 何を | 何で起こすか | そこから作るもの |
|---|---|---|
| 振る舞い | Gherkin（`specs/features/`） | テスト（ステップ定義は `test-writer` が書く） |
| 画面 | 画面定義の YAML（`SC-NNN`） | 人が読む画面設計書 |
| API | OpenAPI（`API-NNN`） | 人が読む API 定義書 |
| データ | エンティティ定義の YAML（台帳 K3 の差分。`specs/design/{業務}/entities/`） | **DDL（`db/schema.sql`）とスキーマのマイグレーション（`db/migrations/`）**、人が読むエンティティ定義書・ER 図 |
| ルール | 決定表の YAML | 人が読む業務ルールの一覧 |

**DB の設計の原本はエンティティ定義の YAML にし、DDL は YAML からプログラム（生成器）で作る。** 台帳を正本にして DDL を台帳から作る方針（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) §7.3）を、実装の手順まで下ろしたものだ。

- **本節のマイグレーションは DB のスキーマの版のことで、§7 の案件の種別（AX のマイグレーション）とは別だ**
- 生成器は AI を使わないプログラムにする（まだ作っていない。確認事項一覧の AI-08-22・AI-08-23）
- 同じ YAML から同じ DDL が出るので、AI や人の書き間違いが DDL に入らない。AI（`data-architect`）が書くのは YAML だけだ

| # | 誰が | 何をする |
|---|---|---|
| 1 | `data-architect` | エンティティ定義の YAML（台帳の差分）を書き、PR を出す。PR には、変わった YAML から生成した HTML（エンティティ定義書・ER 図）のプレビューを `spec-check` が付ける |
| 2 | Actions `db-migrate`（PR ごと） | 生成器が、共通の知識の台帳（K3。版をタグで固定する。置き場所は N11）とアプリのリポジトリの差分を合わせて、`db/schema.sql`（あるべき姿の全体の DDL）を作る。差分を取る道具が、既存の版を当てた状態と `db/schema.sql` を比べ、次の版を作って PR に足す |
| 3 | 同じ workflow | 足した版を、**同じ workflow の中で**検査まで終え、結果を PR に書く（下） |
| 4 | 人 | データスチュワードが、生成した HTML と DDL・版を見て承認する（CODEOWNERS で `specs/design/{業務}/entities/` と `db/` をデータスチュワードに割り当てる）。検査が破壊的な変更を見つけたら PR にラベル `db:destructive` を付け、戻し方を書かせてから承認する |
| 5 | Actions `release`（アプリのリポジトリ） | アプリを出す前に `deploy-db` で当てる（[Aurora と Glue への反映](../architecture/16-aurora-glue.md) §2 の ECS の 1 回実行タスク。権限は §9.1） |

段 3 の検査:

- 見るもの: 破壊的な変更（表・列の削除）、データ次第で失敗する変更（行のある表への NOT NULL の追加など）、後方互換の崩れ、長いロック（Atlas では有償版の検査）
- 検査を別の workflow に分けない理由: `GITHUB_TOKEN` で push したコミットでは別の workflow が起動しないため（GitHub の公式ドキュメント。PR の更新は承認待ちで起動する。確認事項一覧の AI-08-29）

| 決まり（案） | 理由 |
|---|---|
| `db/schema.sql` と `db/migrations/` は AI も人も手で書かない。書けるのは workflow だけ（hooks H3・CODEOWNERS） | 生成物を手で直すと YAML とずれる |
| マージした版は直さない。直すときは次の版を足す | 当てた環境と当てていない環境で中身が変わる |
| 2 本の PR が同時に版を足すと順番がぶつかる。ルールセットでマージ前にブランチを最新にすることを必須にし（§9.4）、main を取り込んだら workflow が版を作り直す。版に紐づく `db/data/` の番号も付け直す | 版の順序を 1 本に保つ |
| テナントの表の `tenant_id` と RLS のポリシーは、生成器がひな形から出す（[インフラ構成](../architecture/03-infrastructure.md) §4.1）。全テナント共通のコードの表とリファレンス値を対象にするかは未決（N1・N16）のため、YAML に「テナントの表か」の印を持たせ、ひな形はその表だけに当てる | 書き忘れると他社のデータが見える |
| データ次第で失敗する変更（行のある表への NOT NULL の追加など）を検査が見つけたら、その PR では止め、2 段に分ける: 1 本目で NULL 可の列を足して `db/data/` で埋め、2 本目で NOT NULL にする | 1 つの版では、埋める前に制約がかかり失敗する |

**差分から作れないものがある。** 差分を取る道具は基本的に「今の形」と「あるべき形」しか見ないため、変え方の意図は読めない（道具によっては注釈で意図を受け取れる）。

| もの | なぜ作れないか | 扱い（案） |
|---|---|---|
| 名前の変更（表・列） | 差分では削除と追加に見え、データが消える。Alembic の公式ドキュメントも、表と列の名前の変更は検出できず、追加と削除の組になると書く | YAML に変更前の名前（`renamed_from`）を書き、生成器が道具の注釈（sqldef なら `-- @renamed from=`）に変換するか、名前の変更の SQL を出す |
| データの移し替え（空の列を埋める・表を分ける・コードを付け替える） | 構造ではなくデータの操作 | `db/data/` に人が書いてレビューし、版と順番を合わせる（当てる順は[Aurora と Glue への反映](../architecture/16-aurora-glue.md) §2） |
| 道具が扱えないもの | 道具によって扱える範囲が違う | 次の表。どの道具にするかは未決（N15） |

**差分を取る道具は、移行ツールの未決事項（N15）で決める。** 生成した `db/schema.sql`（SQL）を入力にできることが条件になる。 候補と、2026-12-19 に公式ドキュメントで確かめたこと:

| 候補 | 何をするか | 確かめたこと |
|---|---|---|
| Atlas | あるべき姿（SQL・HCL・ORM）と既存の版から、次の版の SQL を作る（`atlas migrate diff`） | オープンコア。PostgreSQL の表・列・索引・制約・外部キーは無償版で扱える。**RLS のポリシーなどは有償版**（下） |
| sqldef | あるべき姿の SQL と DB を比べ、差分の DDL を作って当てる | 1 つの SQL ファイルで全体を持つ作り。`-- @renamed from=` の注釈で表・列・索引の名前の変更を出せる。DB につながずに 2 つの SQL ファイルを比べるオフラインモード（CI 向け）がある（README）。版を残すなら、作った DDL を版として保存する工夫が要る |
| Alembic | ORM（SQLAlchemy）のモデルと DB を比べ、版を作る | 入力は SQLAlchemy のモデルで、`db/schema.sql` は読めない。使うなら生成器がモデルを出す必要がある。公式ドキュメントは生成物を「候補」と呼び、人が見て直す前提（言語が Python のとき。Q-38） |

Atlas で確かめた範囲（確認事項一覧の AI-08-21）:

- 無償版: PostgreSQL の表・列・索引・制約・外部キー
- 有償版: **RLS のポリシー・ビュー・関数・トリガー・パーティション**、**版の検査（lint）**（Migration Linting のページ）、PostgreSQL のロックの検査
- 未確認: 機能表は破壊的な変更などの規則を無償としているが、無償版で何が動くかは試していない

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

図は、仕様書を読んでから人の受入までの 1 周と、戻る条件・止める条件を示す。1 周の順に読む。

<!-- diagram:a-27 -->

<svg viewBox="0 -28 1464 680" class="fit" data-name="14" role="img" aria-label="BDD のループ（案）。左は担当ごとの横の帯に、1 読む、2 テストの仕様を読む、3 テストを先に書く、4 実装する、5 回す、6 AI がレビューする、7 E2E とエビデンス、8 人の受入を並べた業務フロー。5 で落ちたら 3・4 へ戻り、6 の指摘は 4 へ戻る。右に、人を呼んで止める条件、ループの外で合格の条件を守る仕組み、残すもの。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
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
  <text x="189" y="84.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">読む</text>
  <text x="189" y="101.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">凍結した仕様書と</text>
  <text x="189" y="118.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">設計の YAML・</text>
  <text x="189" y="135.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識を読む</text>
  <circle cx="144" cy="64" r="9" fill="var(--text)"/>
  <text x="144" y="68.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="252" y="156" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="303" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">テストの</text>
  <text x="303" y="190" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕様を読む</text>
  <text x="303" y="207" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">穴があれば</text>
  <text x="303" y="224" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止めて設計へ</text>
  <circle cx="258" cy="152" r="9" fill="var(--text)"/>
  <text x="258" y="156.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="366" y="156" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="417" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">テストを</text>
  <text x="417" y="190" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">先に書く</text>
  <text x="417" y="207" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">落ちるのを</text>
  <text x="417" y="224" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確かめる（赤）</text>
  <circle cx="372" cy="152" r="9" fill="var(--text)"/>
  <text x="372" y="156.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="480" y="242" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="531" y="267" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">実装する</text>
  <text x="531" y="284" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様書と期待値</text>
  <text x="531" y="301" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">は直せない</text>
  <circle cx="486" cy="238" r="9" fill="var(--text)"/>
  <text x="486" y="242.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="594" y="68" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="645" y="93" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">回す</text>
  <text x="645" y="110" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">単体→API</text>
  <text x="645" y="127" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→E2E の順</text>
  <circle cx="600" cy="64" r="9" fill="var(--text)"/>
  <text x="600" y="68.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="708" y="328" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="759" y="344.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レビュー</text>
  <text x="759" y="361.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様との一致</text>
  <text x="759" y="378.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">セキュリティ</text>
  <text x="759" y="395.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">保守性と規約</text>
  <circle cx="714" cy="324" r="9" fill="var(--text)"/>
  <text x="714" y="328.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="822" y="428" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="873" y="444" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">E2E と</text>
  <text x="873" y="462" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">エビデンス</text>
  <text x="873" y="479" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">証拠をまとめる</text>
  <text x="873" y="496" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">道具は未決 N43</text>
  <circle cx="828" cy="424" r="9" fill="var(--text)"/>
  <text x="828" y="428.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <rect x="936" y="514" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="987" y="539" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人の受入</text>
  <text x="987" y="556" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PR を承認し</text>
  <text x="987" y="573" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マージ・リリース</text>
  <circle cx="942" cy="510" r="9" fill="var(--text)"/>
  <text x="942" y="514.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">8</text>
  <circle cx="205" cy="48" r="8" fill="var(--text)"/>
  <text x="221" y="52.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Issue に loop:run</text>
  <circle cx="1066" cy="551" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1066" cy="551" r="5" fill="var(--text)"/>
  <text x="531" y="15" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">落ちた: 失敗を記録して 3・4 へ戻る（上限 5 周の案）</text>
  <text x="622" y="408" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">指摘があれば 4 へ戻る</text>
  <rect x="1100" y="34" width="364" height="176" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1110" y="76" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人を呼んで止める（loop:blocked）</text>
  <text x="1110" y="93" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">やり直しの上限に達した（5 周の案）</text>
  <text x="1110" y="110" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">仕様の誤りの疑い（シナリオが矛盾する）</text>
  <text x="1110" y="127" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検査やテストを弱めたい</text>
  <text x="1110" y="144" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">費用の上限に達した（額は未決）</text>
  <text x="1110" y="161" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ほかの条件は、BDD のループ §4.3</text>
  <text x="1110" y="178" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)"> </text>
  <rect x="1100" y="226" width="364" height="176" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="1110" y="268" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ループの外で守る（AI が変えられない）</text>
  <text x="1110" y="285" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks H3: 仕様書と期待値の書き換えを止める</text>
  <text x="1110" y="302" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（features・design・unit）</text>
  <text x="1110" y="319" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks H6: 速い検査が通るまで終わらせない</text>
  <text x="1110" y="336" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">CODEOWNERS: specs/ は PM と業務の担当</text>
  <text x="1110" y="353" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ルールセット: main は PR と検査の合格が必須</text>
  <text x="1110" y="370" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)"> </text>
  <rect x="1100" y="418" width="364" height="176" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="1106.0" y="470.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1109.1,473.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <g><title>Amazon S3</title><rect x="1106.0" y="495.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1109.1,498.1) scale(0.24688) translate(-0,-0)"><g id="A27i0Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A27i0Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A27i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A27i0Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A27i0Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>AWS</title><rect x="1106.0" y="520.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(1109.1,523.1) scale(0.395) translate(-0,-0)"><g id="A27i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A27i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A27i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="1138" y="460" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">残すもの</text>
  <text x="1138" y="477" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">エビデンス: 結果・スクリーンショット・動画・</text>
  <text x="1138" y="494" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">trace・ログ・版・費用・対応表</text>
  <text x="1138" y="511" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Actions の成果物 → S3（AWS ができたら）</text>
  <text x="1138" y="528" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">実行の記録: 周回の数・費用・人の介入</text>
  <text x="1138" y="545" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">状態はランナーの外（Issue と PR）に置く</text>
  <text x="1138" y="562" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">不安定なテストは隔離して Issue にする</text>
  <text x="732" y="614" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。周回の上限の数・費用の上限の額・E2E の道具（N43）は未決。合格の条件（仕様書と期待値）は、ループの中の AI が変えられない場所に置く</text>
  <text x="10" y="642" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="638" r="9.5" fill="var(--text)"/><text x="59" y="642.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">段の順番</text>
  <circle cx="149.0" cy="638" r="8" fill="var(--text)"/>
  <text x="164" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="227.0" cy="638" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="227.0" cy="638" r="5" fill="var(--text)"/>
  <text x="242" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="296.0" y="630" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="328" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">合格の条件を守る所</text>
  <path d="M454.0 638 L488.0 638" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA27)"/>
  <text x="494" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">次の段へ</text>
  <path d="M560.0 638 L594.0 638" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <text x="600" y="642" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">戻り</text>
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
| `ops-analyst` | 運用: AWS Ops Agent の調査の結果と CloudWatch を読み、改善を Issue にする（[環境のコード化と、運用保守の AI との協業](../architecture/11-env-and-operation.md) §2） | `sre-engineer` |

**インフラのリポジトリのチーム**（Skill `infra-team` が編成する。§8.9）。インフラの環境を IaC で作るのはこのチームで、アプリのリポジトリの実装チームは書かない。反映の止め方は次のとおりだ。

- PoC（Vercel + Neon）は人の承認の環境を置かず、PR のマージで反映する（マージは人。アプリの `poc/` を出す `poc-deploy` は手で起動する）
- AWS は plan まで進めて、環境ごとの人の承認で止める（承認なしで反映まで進めるかは未決。N54）

| メンバー（Subagent） | やること |
|---|---|
| `infra-architect` | アプリの確定した技術スタックと非機能要件から、環境の設計（`infra.yaml`）を書く |
| `iac-engineer` | `infra.yaml` から IaC を書く（Terraform を仮置き。何で書くかは未決（N41））。手元は fmt・validate・plan まで |
| `infra-reviewer` | IaC の差分と plan を、セキュリティ・コスト・壊す変更・設計との一致の観点で採点する（読むだけ） |
| `deploy-engineer` | 反映の workflow を書き、反映の結果と疎通を確かめて記録する。反映そのものは Actions が行う |

---

## 7. 案件の種別 — マイグレーションは別のチームにする

**2026-12-22 の決定**: マイグレーションは別のチーム（`/mig-team`）にする。必ず呼ぶチームではない。汎用版（§8.9）での実装と試しは確かめていない（確認事項一覧の AI-08-53）。

案件の種別ごとに呼ぶチームと、データ移行の成果物の受け持ちを示す。種別を確定するところから読む。

<!-- diagram:a-33 -->

<svg viewBox="0 -28 1084 630" class="fit" data-name="14" role="img" aria-label="案件の種別とチーム（2026-12-22 の決定）。PJ 管理チームが種別を確定し、マイグレか混在のときだけマイグレのチーム /mig-team を呼ぶ。マイグレのチームは現行の側の材料を要件定義に渡す。要件定義、設計、実装のチームはどの種別でも回す。データ移行は種別とは別の印 data_migration で決め、移行手順書は全種別で作る。下に共同の成果物の主と副、受入。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA33" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="472" y="0" width="612" height="148" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <rect x="0" y="296" width="1084" height="154" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M250 74 L472 74" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA33)"/>
  <path d="M125 148 L125 242 L270 242" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA33)"/>
  <path d="M490 148 L490 206" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA33)"/>
  <path d="M500 242 L570 242" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA33)"/>
  <path d="M800 242 L870 242" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA33)"/>
  <rect x="0" y="0" width="250" height="148" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="125" y="36" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PJ 管理チーム</text>
  <text x="125" y="53" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案件の種別を確定する</text>
  <text x="125" y="70" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スクラッチ・マイグレ・混在・未定</text>
  <text x="125" y="87" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人が選び、AI は RFP と</text>
  <text x="125" y="104" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">食い違えば警告する</text>
  <text x="125" y="121" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データ移行の印（有・無）も決める</text>
  <text x="484" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">マイグレのチーム /mig-team — 種別がマイグレか混在のときだけ呼ぶ</text>
  <text x="484" y="40" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">混在は、現行を引き継ぐまとまりだけを回す</text>
  <rect x="482" y="50" width="292" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="628" y="65.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">legacy-analyst（現行の解析）</text>
  <text x="628" y="82.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現行資産一覧・現行仕様書</text>
  <text x="628" y="99.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現新比較の方針と差の原因の分類</text>
  <text x="628" y="116.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（出力の比較）</text>
  <text x="628" y="133.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">凍結の後の現行の変更の追随</text>
  <rect x="782" y="50" width="292" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="928" y="65.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">migration-mapper</text>
  <text x="928" y="82.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非互換と変換の材料</text>
  <text x="928" y="99.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非互換の一覧の下書き</text>
  <text x="928" y="116.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プログラムやジョブの移し方の材料</text>
  <text x="928" y="133.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">トレーサビリティマトリックスの現行の列</text>
  <text x="1078" y="192" text-anchor="end" font-size="12" font-weight="700" fill="var(--muted)">どの種別でも回すチーム（人の関門の数と位置は同じ）</text>
  <rect x="270" y="206" width="230" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="385" y="229.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">要件定義チーム</text>
  <text x="385" y="246.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">次期の要件を決める</text>
  <text x="385" y="263.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">移行計画の担当を含む</text>
  <rect x="570" y="206" width="230" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="685" y="229.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">設計チーム</text>
  <text x="685" y="246.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">新しい作りを決める</text>
  <text x="685" y="263.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">変換仕様書・移行設計書は設計が主</text>
  <rect x="870" y="206" width="214" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="977" y="229.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">実装チーム</text>
  <text x="977" y="246.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発とテストのループ</text>
  <text x="977" y="263.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">移行ツールの実装を含む</text>
  <text x="361" y="48" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">マイグレ・混在</text>
  <text x="361" y="65" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">のときだけ呼ぶ</text>
  <text x="133" y="214" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">全種別</text>
  <text x="498" y="172" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">現行の側の材料を渡す（マイグレと混在のときだけ）</text>
  <text x="535" y="234" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認</text>
  <text x="835" y="234" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認</text>
  <text x="12" y="318" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ移行 — 種別とは別の印 data_migration（既定は「有」）で決める。マイグレの案件では、マイグレのチームが現行の側の材料を足す</text>
  <rect x="12" y="330" width="420" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="22" y="362" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">「有」なら種別に関わらず作る。主は migration-planner</text>
  <text x="22" y="379" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行計画書・データの照合と移行リハーサル・</text>
  <text x="22" y="396" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行結果報告書</text>
  <text x="22" y="413" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">インフラは副。照合の SQL は設計</text>
  <rect x="442" y="330" width="370" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="452" y="370.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">「有」なら作る。主は設計</text>
  <text x="452" y="387.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行設計書・データの対応表・移行ツール・</text>
  <text x="452" y="404.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">変換仕様書のデータの部分</text>
  <rect x="822" y="330" width="250" height="106" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="832" y="362" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全種別で作る（印が「無」でも）</text>
  <text x="832" y="379" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">移行手順書</text>
  <text x="832" y="396" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">主は migration-planner と</text>
  <text x="832" y="413" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">インフラ</text>
  <rect x="0" y="466" width="560" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="489.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共同の成果物の主と副</text>
  <text x="10" y="506.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">現行を知る側が書くもの → マイグレが主</text>
  <text x="10" y="523.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">新しい作りを決めるもの（変換仕様書・移行設計書の章） → 設計が主</text>
  <rect x="570" y="466" width="514" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="580" y="489.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">受入（マイグレ・混在）</text>
  <text x="580" y="506.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">E2E のエビデンス + 現新比較の結果</text>
  <text x="580" y="523.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">切り替えの判断は人だけが決める</text>
  <text x="542" y="564" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">チームの分け方・担当・データ移行の印は決定（2026-12-22）。汎用版での実装と試しはまだ無い。PJ 管理チームの構成は本書に未記載</text>
  <text x="10" y="594" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50 590 L84 590" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA33)"/>
  <text x="90" y="594" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
  <path d="M132.0 590 L166.0 590" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA33)"/>
  <text x="172" y="594" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">条件つき（マイグレ・混在のときだけ）</text>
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

マイグレ（混在を含む）のシナリオは「現行と同じ入力なら、新も現行と同じ結果を出す」を基本にする。この形のテストは characterization test（golden master とも呼ぶ。Michael Feathers の用語）で、既存のソフトウェアの実際の振る舞いを記録し、意図しない変化を見つける。

- Wikipedia の記事は、golden master は結果の正しさを示さず変化を見つけるだけだと注意し、揺れる値は golden master と結果の両方から伏せる必要があるとする
- J. B. Rainsberger は、長い処理では golden master が取りうる出力のごく一部しか表さないことを挙げる
- Feathers の原著は読んでいない（確認事項一覧の AI-08-17）

| 決まり（案） | 理由 |
|---|---|
| 現行の出力（golden master）は `tests/golden/` に置き、仕様書と同じく AI が変えられない場所にする（hooks H3・CODEOWNERS） | 期待値の書き換えを止める |
| 現行の不具合を引き継ぐか直すかは人が決め、直すものは非互換の一覧かトレーサビリティマトリックスの「変える」に載せて「意図した差」にする | golden master は正しさを示さない |
| 日時・採番・並び順など揺れる値は、比べる前に伏せる。伏せる項目は現新比較方針書に書き、人が承認する | 揺れる値で毎回不一致になる |
| 入力は業務の期間（日次・月次・締め・年次）と境界から選び、件数で網羅したとは言わない | 長い処理では一部の出力しか見ていない |
| シナリオにタグを付ける: 現行と同じ `@asis`・意図して変える `@changed` | 人が受入で見る範囲を分ける |

### 7.4 現新比較の観点

現行と新のシステムに同じ入力を流し、出力の差を分類するまでの流れを示す。入力から順に読む。

<!-- diagram:a-34 -->

<svg viewBox="0 -28 1084 520" class="fit" data-name="14" role="img" aria-label="現新比較（案）。業務の期間と境界から選んだ同じ入力を、現行と新のシステムに流し、揺れる値を伏せてから比べる。差は一致、許容する差、意図した差、不一致の 4 つに分ける。不一致はループへ戻す。受入の証拠は、観点ごとの差の件数と分類、不一致 0、承認した許容と意図の差の一覧。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA34" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA34" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1084" height="100" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="0" width="56" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="100" width="1084" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="100" width="56" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M78 100 L100 100" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M268 50 L292 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M268 150 L292 150" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M450 50 L472 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M450 150 L472 150" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M660 50 L684 50" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M660 150 L684 150" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M832 100 L856 100" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M970 186 L970 214 L131 214 L131 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M405 214 L405 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M679 214 L679 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <path d="M953 214 L953 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA34)"/>
  <text x="9" y="55" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">現行</text>
  <text x="9" y="155" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">新</text>
  <rect x="100" y="14" width="168" height="172" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="184" y="36.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同じ入力</text>
  <text x="184" y="53.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の期間（日次・</text>
  <text x="184" y="70.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">月次・締め・年次）</text>
  <text x="184" y="87.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">と境界から選ぶ</text>
  <text x="184" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数で網羅したと</text>
  <text x="184" y="121.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">言わない。本番の写し</text>
  <text x="184" y="138.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">を使うとき、どこで・</text>
  <text x="184" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どう伏せるかは</text>
  <text x="184" y="172.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">N48（未決）</text>
  <rect x="292" y="12" width="158" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="371" y="37.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">現行のシステム</text>
  <text x="371" y="54.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客の環境で</text>
  <text x="371" y="71.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">動かすか出力をもらう</text>
  <rect x="292" y="112" width="158" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="371" y="137.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">新のシステム</text>
  <text x="371" y="154.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検証環境</text>
  <text x="371" y="171.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（BDD のループ）</text>
  <rect x="472" y="12" width="188" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="566" y="29" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">現行の出力</text>
  <text x="566" y="46" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">golden master</text>
  <text x="566" y="63" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">tests/golden/ に置く。</text>
  <text x="566" y="80" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI は直せない（hooks H3）</text>
  <rect x="472" y="112" width="188" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="566" y="137.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">新の出力</text>
  <text x="566" y="154.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DB の更新・帳票・</text>
  <text x="566" y="171.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IF・画面</text>
  <rect x="684" y="14" width="148" height="172" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="758" y="61.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">揺れる値を</text>
  <text x="758" y="79.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">伏せる</text>
  <text x="758" y="96.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">日時・採番・並び順</text>
  <text x="758" y="113.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伏せる項目は</text>
  <text x="758" y="130.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現新比較方針書に</text>
  <text x="758" y="147.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">書き、人が承認する</text>
  <rect x="856" y="14" width="228" height="172" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="970" y="53.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">比べる観点</text>
  <text x="970" y="70.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数（テーブルごと）</text>
  <text x="970" y="87.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">合計（金額・数量。科目別・月別）</text>
  <text x="970" y="104.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">キー（漏れ・余り・重複）</text>
  <text x="970" y="121.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">値（変換の規則どおりか）</text>
  <text x="970" y="138.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">処理の結果（DB・帳票・IF・画面）</text>
  <text x="970" y="155.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">期間の処理・時間・切替</text>
  <circle cx="70" cy="100" r="8" fill="var(--text)"/>
  <rect x="0" y="236" width="262" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="131" y="270" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">一致</text>
  <text x="131" y="287" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">そのまま合格</text>
  <rect x="274" y="236" width="262" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="405" y="261.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">許容する差</text>
  <text x="405" y="278.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">日時の形式・並び順・採番</text>
  <text x="405" y="295.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伏せて比べる。人が承認した範囲だけ</text>
  <rect x="468.16" y="224" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="500.08" y="237.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N47</text>
  <rect x="548" y="236" width="262" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="679" y="261.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">意図した差</text>
  <text x="679" y="278.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕様の変更・不具合の修正・端数処理</text>
  <text x="679" y="295.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">非互換の一覧などに載せ、人が承認</text>
  <rect x="822" y="236" width="262" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="953" y="261.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">不一致</text>
  <text x="953" y="278.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">不具合か方針の漏れ</text>
  <text x="953" y="295.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ループへ戻す（AI は分類し直せない）</text>
  <rect x="0" y="332" width="1084" height="54" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="542" y="355" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受入の証拠: 観点ごとの差の件数と分類・不一致 0・承認した許容と意図の差の一覧（BDD のループの 7 と 8）</text>
  <text x="542" y="372" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現新比較の結果は E2E のエビデンスと一緒に PR に付ける</text>
  <rect x="1016.16" y="320" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1048.08" y="333.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N47</text>
  <text x="542" y="412" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。golden master は現行の動きを記録するだけで、正しさは示さない（characterization test）。現行の不具合を引き継ぐか直すかは人が決める</text>
  <text x="542" y="430" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">許容する差の範囲と合格の条件を誰が決めるかは N47（未決）</text>
  <text x="542" y="448" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">件数・合計・キー・値の照合はデータ移行の共通の作業。処理の結果と期間の処理の比較はマイグレのチーム（§7.4 の表）</text>
  <text x="10" y="482" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="478" r="8" fill="var(--text)"/>
  <text x="74" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <rect x="128.0" y="470" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="160" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">人の受入に出す物</text>
  <rect x="274.0" y="469" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="292.0" y="482.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="316" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決の項目</text>
  <path d="M394.0 478 L428.0 478" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA34)"/>
  <text x="434" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れ</text>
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

許容する差の範囲と合格の条件を誰が決めるかは未決（N47）。

### 7.5 ループと人の確認

実装はインプリメント設計「BDD のループ」 §4 のループをそのまま使い、テストの観点に現新比較を足す（インプリメント設計「BDD のループ」 §4.6）。比べる回は、パイロット移行・移行リハーサル・並行稼働に合わせる。

- 差の原因の分類の案は `legacy-analyst` が付け、結果の記録は道具が行う
- 原因の分類（分かっている差・不具合・データ）と差の分類（一致・許容・意図・不一致）は別だ。AI が付けてよいのは原因の分類の案だけで、許容・意図への振り分けは人の承認が要る
- 人の受入では、E2E のエビデンスに加えて、現新比較の結果（観点ごとの差の件数と分類・不一致 0・承認した許容と意図の差の一覧）を確かめる

**現新比較には本番に近いデータが要る。** 一方、インプリメント設計「BDD のループ」 §6.2 は検証環境に本物の顧客のデータを使わないとしている。現行のソースと本番の写しを、どこで（顧客の環境か検証環境か）、どう伏せて AI に扱わせるかは未決（N48）。現行のシステムを AI が直接動かせない場合は、顧客の環境で現行を動かして出力を受け取る形になる。

---

## 8. 用意する部品（ハーネス）

ハーネスの部品をどこに置き、hooks がセッションのどの時点で効くかを示す。置き場所と、時点ごとの hooks を読む。

<!-- diagram:a-32 -->

<svg viewBox="0 -28 1464 738" class="fit" data-name="14" role="img" aria-label="ハーネスの部品と hooks（案）。左の上は置き場所の 3 つ（汎用版のリポジトリ、アプリのリポジトリ、各人の手元）。左の下は 1 セッションの流れの各時点で効く hooks H1〜H13。H3、H4、H12、H8 は止め、H7、H6 は続けさせ、H13 は伏せ字に置き換える。右は、H3 が要の理由と、hooks の公式の決まり。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA32" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA32" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="30" y="204" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="204" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="252" width="1054" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="252" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="300" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="300" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="348" width="1054" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="348" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="396" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="396" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="444" width="1054" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="444" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="492" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="492" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="540" width="1054" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="540" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="30" y="588" width="1054" height="48" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="30" y="588" width="170" height="48" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M12 224 L12 615" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA32)"/>
  <rect x="0" y="0" width="356" height="166" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="6.0" y="59.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,62.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>Claude</title><rect x="6.0" y="84.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,87.6) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="38" y="28.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">汎用版のリポジトリ（写して同期する）</text>
  <text x="38" y="45.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Skill: req-team・design-team・build-loop</text>
  <text x="38" y="62.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">req-extract・estimate・design-docs</text>
  <text x="38" y="79.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">trace-check・spec-gen・test-plan</text>
  <text x="38" y="96.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">e2e-evidence・review・status ほか</text>
  <text x="38" y="113.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Subagent 約 30・マイグレのチーム（/mig-team）</text>
  <text x="38" y="130.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks のスクリプト（H1〜H13）</text>
  <text x="38" y="147.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検査のスクリプト・テンプレート</text>
  <rect x="364" y="0" width="356" height="166" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="370.0" y="59.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(373.1,62.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>Claude</title><rect x="370.0" y="84.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(373.1,87.6) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="402" y="28.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">アプリのリポジトリ（案件ごと）</text>
  <text x="402" y="45.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">CLAUDE.md（200 行未満）。中身はチームと</text>
  <text x="402" y="62.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">触ってよい場所・人の関門・やってはいけない</text>
  <text x="402" y="79.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">こと・完了の言い方</text>
  <text x="402" y="96.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">.claude/rules/（対象パスつき）: requirements・</text>
  <text x="402" y="113.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">design・spec-writing・testing・coding・infra・</text>
  <text x="402" y="130.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">security</text>
  <text x="402" y="147.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">.claude/settings.json・.mcp.json（版を固定）</text>
  <rect x="728" y="0" width="356" height="166" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="734.0" y="72.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(737.1,75.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="766" y="62.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">各人の手元（~/.claude/）</text>
  <text x="766" y="79.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Agent Teams を有効にする設定</text>
  <text x="766" y="96.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（実験的。要件定義と設計の人だけ）</text>
  <text x="766" y="113.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">表示の好み</text>
  <text x="30" y="192" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">hooks が効く時点（上から下へ、1 セッションの流れ）</text>
  <text x="39" y="233" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">SessionStart</text>
  <rect x="212" y="207" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="233" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H1 状態を読む</text>
  <text x="39" y="281" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">UserPromptSubmit</text>
  <rect x="212" y="255" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="272.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H2 顧客名</text>
  <text x="352" y="289.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">警告</text>
  <text x="39" y="329" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PreToolUse</text>
  <rect x="212" y="303" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="352" y="320.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H3 仕様書の書き換え</text>
  <text x="352" y="337.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止める</text>
  <rect x="502" y="303" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="642" y="320.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H4 force push・本番</text>
  <text x="642" y="337.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止める</text>
  <rect x="792" y="303" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="932" y="320.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H12 書いてよい場所</text>
  <text x="932" y="337.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">止める</text>
  <text x="39" y="377" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PostToolUse</text>
  <rect x="212" y="351" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="368.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H5 整形・lint・構文</text>
  <text x="352" y="385.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">警告</text>
  <rect x="502" y="351" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="642" y="368.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H13 MCP の出力を伏せる</text>
  <text x="642" y="385.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">置き換える</text>
  <text x="39" y="425" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">SubagentStop</text>
  <rect x="212" y="399" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="416.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H7 出力の形・証拠</text>
  <text x="352" y="433.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">続けさせる</text>
  <text x="39" y="464.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">TaskCompleted</text>
  <text x="39" y="481.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">TeammateIdle</text>
  <rect x="212" y="447" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="464.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H8 成果物と検査</text>
  <text x="352" y="481.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TaskCompleted で止める</text>
  <rect x="502" y="447" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="642" y="464.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H9 未提出なら続ける</text>
  <text x="642" y="481.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TeammateIdle で続けさせる</text>
  <text x="39" y="521" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Stop</text>
  <rect x="212" y="495" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="512.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H6 速い検査</text>
  <text x="352" y="529.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">続けさせる</text>
  <text x="39" y="569" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PreCompact</text>
  <rect x="212" y="543" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="569" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H10 途中の状態</text>
  <text x="39" y="617" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">SessionEnd</text>
  <rect x="212" y="591" width="280" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="352" y="617" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">H11 実行の記録</text>
  <circle cx="12" cy="216" r="8" fill="var(--text)"/>
  <circle cx="12" cy="624" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="12" cy="624" r="5" fill="var(--text)"/>
  <rect x="1100" y="0" width="364" height="201" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1110" y="71.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">H3 が要の理由</text>
  <text x="1110" y="88.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">AI は、通らないテストを消す・期待値を書き換える・</text>
  <text x="1110" y="105.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">検査の仕掛けを触る近道を取ることがある。合格の条件</text>
  <text x="1110" y="122.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（仕様書と期待値）を、ループの中の AI が変えられない</text>
  <text x="1110" y="139.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">場所に置く（agent_type で判定）</text>
  <rect x="1100" y="217" width="364" height="201" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1110" y="288.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">公式の決まり（2026-12-18 に確認）</text>
  <text x="1110" y="305.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Stop で続けさせるのは連続 8 回で打ち切り</text>
  <text x="1110" y="322.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（環境変数で変更可）</text>
  <text x="1110" y="339.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">TaskCompleted・TeammateIdle は終了コード 2 で</text>
  <text x="1110" y="356.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">完了を止めて差し戻す（Agent Teams）</text>
  <rect x="1100" y="434" width="364" height="201" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1110" y="514" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Subagent の定義に書いた hooks</text>
  <text x="1110" y="531" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">プロジェクトの Subagent では -p で動かず、</text>
  <text x="1110" y="548" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Plugin の Subagent では無視される</text>
  <text x="1110" y="565" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">→ 案件の設定（settings.json）に置く</text>
  <text x="732" y="656" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。取り方は D-17・D-19（MCP で都度読み、原文を置かない。RFP は伏せない）。議事録などの伏せ字の範囲は N50（未決）</text>
  <text x="732" y="674" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Skill と Subagent の数は、試しに 1 機能を通してから見直す</text>
  <text x="10" y="702" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="698" r="8" fill="var(--text)"/>
  <text x="74" y="702" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり（セッション）</text>
  <circle cx="221.0" cy="698" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="221.0" cy="698" r="5" fill="var(--text)"/>
  <text x="236" y="702" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="290.0" y="690" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="322" y="702" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要の hook（合格の条件を守る）</text>
  <path d="M518.8 698 L552.8 698" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA32)"/>
  <text x="558.8" y="702" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">時間の順</text>
</svg>

<!-- /diagram:a-32 -->

### 8.1 どこに置くか

| 置き場所 | 置くもの | 理由 |
|---|---|---|
| **汎用版のリポジトリ（`SAS-Sasao/growthnow-harness`）** | 3 チームとインフラのチームの Skill・Subagent・hooks のスクリプト・ルールのひな形・検査と生成のスクリプト・Actions・Issue のテンプレート・文書の様式の目録・マイグレのチーム（`/mig-team`。§7） | 案件をまたいで同じものを使う。`/new-project` で案件のリポジトリを作るときに写し、直しは `/sync-projects` が PR で届ける（D-20。§8.9） |
| 案件のリポジトリ（アプリ・インフラ） | 汎用版から写したもの一式（版と各ファイルのハッシュは `.harness/lock.yaml`）と、CLAUDE.md・`project.yaml`（案件の種別 `project_type`）・`.claude/rules/` の案件の固有分・`.mcp.json`・案件固有の Skill | 案件の言葉・決まり・権限。写したものの実体があるので、案件の中で読める（直したものは同期で衝突として PR に出る） |
| 各人の手元（`~/.claude/`） | Agent Teams を有効にする設定・表示の好み | チームを作るのは手元の対話のセッションだけ |

**本リポジトリ（cc-sier）は Skill の原本を `plugins/` に置き、手でコピーして同期している。手の同期は守られていない**（[インプリメント設計「AI 駆動開発の環境」](01-claude-code.md) §2.3）。**ハーネスは汎用版のリポジトリから写して配り、同期はコマンドに寄せる（D-20）。**

- 同期は `.harness/lock.yaml` の版を基準に、汎用版の今・案件の今と 3 方向で比べる
- 案件で書き換えたファイルは上書きせず `.harness/conflicts/` に置き、PR で人に決めてもらう
- 手の同期が守られない問題は、lock と PR で機械に寄せる。前の版の案（Plugin で配る）は §12

### 8.2 CLAUDE.md（アプリのリポジトリのルート）

公式ドキュメントは CLAUDE.md を **1 ファイル 200 行未満**にし、一部のファイルにだけ効く指示は `.claude/rules/` の対象パスつきのルールへ移すよう勧めている。

| 章（案） | 中身 |
|---|---|
| この案件 | 目的・顧客の業務（伏せた名前で）・用語集へのリンク |
| 案件の種別（`project_type`） | `standard` か `migration`。正本は `project.yaml` の `project_type`（§7。詳しくは下） |
| 3 つのチームと触ってよい場所 | 要件定義 → `docs/01-requirements/`、設計 → `docs/02-design/`・`specs/`、実装 → `src/`・`tests/`（データ移行が「有」なら `migration/` も）。IaC はインフラのリポジトリ |
| 人の関門 | 要件の承認・設計の承認（仕様書の凍結）・受入。**関門を越えずに次へ進まない** |
| やってはいけないこと | 仕様書とテストの期待値を実装で直す・検査を弱める・本番の操作・秘密情報の読み出し・force push |
| 完了の言い方 | 主張ではなく証拠（コマンドと出力、エビデンスの場所）を書く |
| 詳細 | `.claude/rules/` の一覧 |

案件の種別の書き方:

- 混在は `migration` で、まとまりごとの種別は `scopes`。データ移行の印 `data_migration` も書く
- CLAUDE.md には作るときに `project.yaml` と同じ値を差し込み、正本の場所を書く（汎用版 0.2.0 の `payload/CLAUDE.md`）
- マイグレのチームの定義は、汎用版から写したもの（`.claude/`）に置く案

### 8.3 ルール（`.claude/rules/`。対象パスつき）

| ファイル（案） | 効く場所 | 中身 |
|---|---|---|
| `requirements.md` | `docs/01-requirements/**` | ID の付け方・出典の書き方・未決の書き方（疑問形で、決める人と期限） |
| `design.md` | `docs/02-design/**` | 設計書の ID と外部キー・YAML の形・書き出しの決まり |
| `spec-writing.md` | `specs/**` | Gherkin の書き方（宣言的に・業務の言葉で・1 シナリオ 1 振る舞い・要件 ID のタグ）。インプリメント設計「BDD のループ」 §3.2 |
| `testing.md` | `tests/**` | テストの層・名前・テストデータ・不安定なテストの扱い |
| `coding.md` | `src/**` | 規約・モジュールの依存の向き（設計のモジュール構成）・ログ |
| `migration.md` | `migration/**`・`tests/golden/**` | データ移行の決まり（印が「有」なら全種別）。現新比較の決まり・golden master を直さない・伏せる項目は現新比較方針書から読む（マイグレ・混在） |
| `infra.md` | インフラのリポジトリ全体 | IaC の決まり（何で書くかは未決（N41））・本番に触れる変更は人の承認 |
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

**入口は `/pj` の 1 つで、チームの Skill は `/pj` から順に呼ばれる**（汎用版 0.2.0 の `payload/.claude/skills/pj/SKILL.md`）。`/pj` はフェーズゲートを越えず、承認の手順を案内して止まる。

| `/pj` の入口 | 呼ぶ順 |
|---|---|
| 初回 | `/req-team` →（フェーズゲート: 要件の承認 `req/vN`）→ `/design-team` →（フェーズゲート: 設計の凍結 `spec/vN`）→ `/env-setup` → `/build-loop`（feature ごと）→ インフラのリポジトリの `/infra-team`。Q&A で選んだ範囲まで進む |
| 改訂 | `tools/impact.py` で変わった範囲を出し、当たるチームだけを初回と同じ順に呼ぶ |
| PoC | `/poc` |
| 壁打ち | `/doc-talk` |

2026-12-22 の決定では、種別がマイグレか混在のときだけ、`/pj` が要件定義チームの前に `/mig-team` を呼ぶ（汎用版 0.2.0 には無い）。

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
| チームメイト（Agent Teams） | `skills` は効かない。`disallowedTools` は in-process 表示（全員が 1 つの端末の中で動く既定の表示）のときだけ効き、`mcpServers` は in-process では無視される | Skill と MCP は案件のリポジトリから読ませる。表の「使える道具」は `tools` で絞り、書いてよいパスは hooks H12 で止める |
| Actions の Subagent（`-p`） | プロジェクトの Subagent の定義に書いた hooks は動かない | 同上（hooks は案件の設定） |

### 8.6 hooks の一覧

**hooks はリポジトリの `settings.json` に置く（汎用版から写す。D-20）。** Subagent の定義に書いた hooks では、Actions のループで効かないためだ。

- 公式ドキュメントでは、Subagent の定義（フロントマター）に書いた hooks は、そのフォルダの信頼を受け入れたあとにしか動かない。**`-p` のセッションは受け入れたことにならない**
- そのため、プロジェクトの Subagent の定義に書いた hooks は Actions で回す実装のループ（`-p`）では動かない。Plugin の Subagent では定義の hooks がそもそも無視される
- どの Subagent で起きたかは、hooks の入力の `agent_type` で見分けられる

| # | 契機（イベント） | 対象 | やること | 止めるか |
|---|---|---|---|---|
| H1 | `SessionStart` | — | 状態を読む: ブランチ・Issue・関門の状態・ループの回数・未決の一覧を要約して渡す | — |
| H2 | `UserPromptSubmit` | — | 顧客名・個人の名前・メールアドレスらしき文字列を見つけたら警告する（要件定義の入力。伏せる範囲は N50） | 警告 |
| H3 | `PreToolUse` | `Edit`・`Write` | **合格の条件を守る**: 仕様書と、確定したテストの期待値の書き換えを止める。生成物の DDL とマイグレーションの書き換えも止める（下） | 止める |
| H12 | `PreToolUse` | `Edit`・`Write` | **書いてよい場所を絞る**: `agent_type` ごとに書いてよいパス（§8.5 の表）以外への書き込みを止める | 止める |
| H4 | `PreToolUse` | `Bash` | force push・本番の AWS への書き込み・秘密情報の読み出しを止める。H3・H12 で守るパスへ Bash で書き込むコマンドも止める（下） | 止める |
| H5 | `PostToolUse` | `Edit`・`Write` | 整形・lint・Gherkin の構文の検査（非同期） | 警告 |
| H13 | `PostToolUse` | MCP の道具（`mcp__…`） | チケット・チャット・議事録の出力から（RFP は伏せない。D-19）顧客名・個人の名前・メールアドレス・電話番号を伏せ字に置き換えてから AI に渡す（`updatedToolOutput`。§4.5。伏せる範囲は N50） | 置き換える |
| H6 | `Stop` | — | 速い検査（型・lint・単体テスト）を走らせ、落ちていれば終わらせずに続けさせる。**公式の決まりで、連続 8 回続けさせると打ち切られる**（環境変数で上限を変えられる） | 続けさせる |
| H7 | `SubagentStop` | レビュアー | 出力が決めた JSON の形か、エビデンスのファイルがあるか | 続けさせる |
| H8 | `TaskCompleted` | Agent Teams | 担当の成果物のファイルがあり、ID のつながりの検査（§5.4）が通ったときだけ完了にする | 止める |
| H9 | `TeammateIdle` | Agent Teams | 担当の成果物が未提出なら続けさせる | 続けさせる |
| H10 | `PreCompact` | — | 途中の状態（ループの回数・残りのシナリオ）を書き出す | — |
| H11 | `SessionEnd` | — | 実行の記録（使った知識の版・回数・費用・人の介入）を残す（X-09） | — |

H3 が止める範囲:

| 守るもの | 止める相手 |
|---|---|
| `specs/features/**`・`specs/design/**`（データの対応表を含む）・`specs/unit/**`・`tests/golden/**` | `agent_type` が `implementer`・`review-*`・`release-engineer`・`legacy-analyst`・`migration-mapper` |
| 確定したテストの期待値（`tests/steps/`・`tests/unit/` のうち、PR の本文の状態の表で「確定」とした版） | 同じ。`test-writer` はループの段 3 では書けるが、確定のあとは止める（インプリメント設計「BDD のループ」 §4.4） |
| 生成物の `db/schema.sql`・`db/migrations/**`（§5.6） | 全員 |
| 現新比較方針書と非互換の一覧の「許容」「意図」の列（合意の後。パスは案: `04-plan/compare-policy.yaml`・`docs/02-design/08-migration/incompatibilities.yaml`） | 全員（AI） |

H4 が Bash で止める書き込みは、`specs/`・確定したテストへの `sed -i`・リダイレクトなどだ。コマンドの文字列で見分けるため漏れは残り、最後は CODEOWNERS と `spec-check` がマージの段で止める。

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
| AWS（IaC の MCP・AWS MCP Server） | 設計・実装 | 読み取り（AWS MCP Server は read-only mode がある） | [環境のコード化と、運用保守の AI との協業](../architecture/11-env-and-operation.md) §1 |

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

**作り方（案）。** 様式は汎用版の文書の目録（`docs/documents.yaml`）と `templates/` に置き（共通・仮）、顧客の指定の様式は案件のリポジトリの `docs/templates/` に置く。Skill `doc-render` が YAML の原本を様式に流し込み、Anthropic の公式の Plugin `document-skills`（docx・xlsx・pptx）で書き出す。

変換の方式（体裁をテンプレートに任せるか）は [インプリメント設計「ドキュメント生成」](06-docs-generation.md) §2 と合わせる。社内の標準の様式を作るか・図の部品をどう汎用版に移すかは未決（N53）。様式で確かめた範囲は確認事項一覧の AI-08-41〜43。


### 8.9 汎用版のリポジトリと、試しで分かったこと

本節は汎用版 0.2.0（[growthnow-harness の PR #1](https://github.com/SAS-Sasao/growthnow-harness/pull/1)。2026-12-19 マージ）の時点の記述である。以降の版で変わったことは[汎用版の改版履歴](https://sas-sasao.github.io/growthnow-harness/changelog.html)を見る。

**ハーネスの実体は、汎用版のリポジトリ `SAS-Sasao/growthnow-harness` に置いた（D-20）。** 案件のリポジトリは汎用版の `/new-project` で作り、以降の作業は案件のリポジトリのチームで行う。汎用版を直したら `/sync-projects` で、当てるリポジトリを選んで同期の PR を出す。実行手順書は [GrowthNow ハーネス（GitHub Pages）](https://sas-sasao.github.io/growthnow-harness/) に置く。

**案件から汎用版への要望は、案件の `docs/00-project/harness-feedback.yaml` に書き、汎用版の担当が `bin/collect_feedback.py` で集めて汎用版を直し、`/sync-projects` で案件へ戻す。**

| 置き場所（汎用版） | 中身 |
|---|---|
| `harness.yaml` | 何を配るか。同期で上書きするもの（`sync`）と、作るときに 1 度だけ写すもの（`template`）・置き換える値 |
| `payload/` | アプリのリポジトリに写すもの（担当・Skill・hooks・ルール・検査と生成のスクリプト・Actions・文書の目録・ひな形） |
| `payload-infra/` | インフラのリポジトリに写すもの（インフラのチーム・IaC の骨組み・反映の Actions） |
| `bin/`・`.claude/skills/` | 管理コマンド `/new-project`（Q&A でリポジトリ名・公開か非公開か・案件の種別（project_type）・インフラのリポジトリを作るかを聞く）と `/sync-projects`（同期の比べ方は §8.1） |
| `docs/` | 汎用版の設計と実行手順書（MD が原本。HTML を生成して Pages に出す） |

**汎用版 0.2.0 で足したもの。** どれも PR #1 で入れた（経緯は[改版履歴](../revision-history.md)）。

| 項目 | 中身 |
|---|---|
| 入口 `/pj` の Q&A | 案件の作業のメタ情報を聞く。要件の中身は聞かない（下） |
| 改訂の伝わり方 | 問合せの回答・議事録が来たら、決定（`DC-NNN`）を起こしてから要件を直す。`tools/impact.py` が版の間で変わった ID と、それを参照する下流（設計・仕様・単体テスト仕様）を出し、範囲に当たるチームだけを要件 → 設計 → テスト → 実装 → インフラの順に回す |
| PoC | 要件定義の途中で画面の動きを見せるため、凍結していない仕様で一部の機能だけを `poc/` に作り、Vercel + Neon に出す。顧客の反応は要望と決定として要件に戻す。本体へ持ち上げるかは人が決める |
| 技術選定の段（D-21） | 要件定義の `system-architect` がアーキテクチャ全体図と技術スタックの**案**を、設計の `system-architect` が設計に合わせて**確定**を書き、実装の `env-engineer` が開発の前に環境（Dockerfile・`compose.yaml`）を用意する。既定は開発が Ubuntu と Docker、RDB は PostgreSQL |
| インフラのチーム | インフラのリポジトリに `infra-architect`・`iac-engineer`・`infra-reviewer`・`deploy-engineer`。IaC を何で書くかは未決（N41）のため Terraform を仮置きにした。反映の止め方は §6（AWS を人の承認なしで反映まで進めるかは未決 N54） |
| 画面 | `ux-designer` と画面を作る担当は Skill `frontend-design` に従い、決まりきった見た目を避ける。項目と動きの原本は設計の YAML |
| 原本の YAML の置き場所と `meta` | 要件と設計の YAML を工程の順に分けて置く。各 YAML の先頭の `meta.renders_to` に、どの文書の何章の元かを書く（下） |
| 決定の記録と実行の記録 | `docs/00-project/decisions.yaml`（`DC-NNN`。決めたこと・日・役割・根拠・影響する ID）と `docs/00-project/runs/`（入口・Q&A の答え・読んだ版・結果・PR）。要件と設計の行は `decided_by` で決定を指す |
| チームの終わり方 | 各チームの最後は、検査 → 人が読む形の生成 → コミット → ドラフトの PR まで進めて止まる |

入口と置き場所の中身:

- `/pj` の Q&A で聞くもの: 入口（初回・改訂・PoC・続き・壁打ち）・どのチームまで進めるか・環境（PoC は Vercel + Neon / AWS / 作らない）・入力のパス・実行時間の上限（**既定 180 分**）。答えは実行の記録に残し、次の起動の既定にする
- YAML の置き場所: 要件は `00-input`〜`04-plan` と `shared`、設計は `00-architecture`〜`05-modules`
- `meta.renders_to`: 複数の文書にまたがってよい。生成では文書の様式（`docs/documents.yaml`）の章の順に集め、文書から元の YAML を引く逆向きの目次も出す

**試しの結果。** 架空の案件（医療機器の卸の販売管理。BtoB・フルスクラッチ）の RFP で、要件定義チームをヘッドレスで回した（2026-12-19。汎用版を作る前に、試しのリポジトリ `growthnow-trial-app` に入れたハーネスで回した）。数は試しのリポジトリのコミットと、試しのセッションの記録から取った。試しのリポジトリの PR #2 の本文は書き換わるため、出典にしない。

| 見たもの | 結果 | 出典 |
|---|---|---|
| 出したもの | RFP 項目 80 → 要望 40・業務要件 24・業務フロー 9・機能要件 44・非機能要件 44・構成 25・問合せ 101・未決 18・用語の候補 41・WBS 69 行・見積もり 59 行 | 試しのリポジトリの YAML の件数（出典 1） |
| レビュー（4 観点） | 網羅 0.94／整合 0.73 → 0.84 → 0.90／顧客の言葉との対応 0.84 → 0.89／設計できる粒度 0.49 → 0.80 → 0.86。4 観点とも最後は合格の線（0.85）を超えた | 試しのセッション（`8ceb6207`。手元の `~/.claude/projects/` の下の記録で、リポジトリには無い）のレビュアーの出力。1 回目は 2026-12-19 17:55〜17:57、最後の採点は 18:27 |
| 承認の検査（`--release req`） | エラー 105 件（未回答の問合せ 78・候補のままの用語 27）。どちらも人の作業待ちで、想定どおり | `e273099` の中身を取り出して `tools/spec_check.py --release req` を回し直し、同じ数（R6 78・T2 27）を得た（2026-12-21）。コミットの本文は、落ちる検査（R6・T2）だけを書き件数は書いていない |
| 時間と費用 | 1 回目は上限 50 分で段 4 の途中で止まり、同じセッションを `--resume` で再開して約 17 分で終えた。費用は 1 回目の終わりで 26.64 USD、再開を足した累計で 41.97 USD（再開分は差の 15.33 USD） | コミットの本文と、試しのセッションの記録（出典 2） |

- 出典 1: 試しのリポジトリのコミット `e273099`（2026-12-19 18:29。段 4 と再採点の後）の `docs/01-requirements/*.yaml` の各一覧の件数（2026-12-21 に数えた。未決は `scope.yaml` の `Q-NN`）
- 出典 2: 上限 50 分はコミット `ca93e37` の本文。経過と費用は試しのセッションの記録の `cost-state` の 2 行（1 回目の終わり: 経過 2,962,605 ms・26.64 USD、再開の後: 3,974,914 ms・41.97 USD）。開始の時刻が同じで経過が足し上がっているため、後の行を累計と読んだ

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

案件ごとの 2 つのリポジトリと、共通のハーネス・知識、AWS の置き場所の関係を示す。どこに何を置き、誰が承認するかを読む。

<!-- diagram:a-28 -->

<svg viewBox="0 -28 1084 624" class="fit" data-name="14" role="img" aria-label="GitHub のリポジトリと AWS の置き場所（案）。案件ごとのリポジトリはアプリとインフラの 2 つ。左は案件をまたぐ共通のハーネスと知識、案件ボードの Projects。右は AWS の検証環境、エビデンスの置き場所、仕様のカタログ、ループを回すランナー。アプリの workflow がアプリの反映を、インフラのリポジトリが環境を受け持つ。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aA28" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bA28" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="224" y="0" width="496" height="316" rx="8" fill="var(--bg2)" stroke="var(--muted)"/>
  <line x1="234" y1="58" x2="710" y2="58" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="82" x2="710" y2="82" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="106" x2="710" y2="106" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="130" x2="710" y2="130" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="154" x2="710" y2="154" stroke="var(--border2)" stroke-width="1"/>
  <line x1="234" y1="178" x2="710" y2="178" stroke="var(--border2)" stroke-width="1"/>
  <rect x="224" y="378" width="496" height="136" rx="8" fill="var(--bg2)" stroke="var(--muted)"/>
  <rect x="809" y="0" width="274" height="474" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <g><title>AWS Cloud</title><rect x="818.0" y="6.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(821.1,9.1) scale(0.395) translate(-0,-0)"><g id="A28i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A28i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A28i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS</title><rect x="818.0" y="7.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(820.8,9.8) scale(0.36) translate(-0,-0)"><g id="A28i1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A28i1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A28i1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <path d="M196 96 L224 96" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <path d="M196 236 L224 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <path d="M470 378 L470 316" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA28)"/>
  <path d="M712 232 L730 232 L730 100 L818 100" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <path d="M712 260 L752 260 L752 190 L818 190" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <path d="M712 290 L774 290 L774 300 L818 300" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA28)"/>
  <path d="M720 436 L796 436 L796 116 L818 116" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aA28)"/>
  <text x="0" y="16" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">共通（案件のメンバーは触らない）</text>
  <rect x="0" y="34" width="196" height="124" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="6.0" y="72.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,75.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>Claude</title><rect x="6.0" y="97.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,100.6) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="38" y="49.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ハーネス（汎用版）</text>
  <text x="38" y="66.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">3 チームの Skill・</text>
  <text x="38" y="83.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Subagent</text>
  <text x="38" y="100.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">hooks のスクリプト・検査</text>
  <text x="38" y="117.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">マイグレのチーム</text>
  <text x="38" y="134.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（/mig-team）</text>
  <text x="38" y="151.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">写して配り、同期は PR</text>
  <rect x="0" y="172" width="196" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="10" y="198" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">知識</text>
  <text x="10" y="215" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">K1〜K10（業務・データの型・</text>
  <text x="10" y="232" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">台帳・判定・アーキ・決定・</text>
  <text x="10" y="249" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">過去案件）</text>
  <text x="10" y="266" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">読むだけ。持ち主ごとに承認</text>
  <text x="10" y="283" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">置き場所は未決（N11）</text>
  <text x="95" y="320" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">版を指定して読む</text>
  <text x="95" y="337" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（どの版の知識で作ったかを残す）</text>
  <rect x="0" y="372" width="196" height="142" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="6.0" y="432.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,435.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="38" y="396" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Projects</text>
  <text x="38" y="414" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（案件ボード 1 枚）</text>
  <text x="38" y="431" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">アプリとインフラの</text>
  <text x="38" y="448" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Issue・PR を 1 枚に</text>
  <text x="38" y="465" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">自動で載せる workflow は</text>
  <text x="38" y="482" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">リポジトリごと（Free は</text>
  <text x="38" y="499" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 つまで）</text>
  <g><title>GitHub</title><rect x="234.0" y="8.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(236.8,10.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="262" y="23" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">{案件}-app — 案件のメンバーが毎日触る</text>
  <text x="234" y="50" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">置き場所</text>
  <text x="399" y="50" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">中身</text>
  <text x="564" y="50" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">タグ</text>
  <text x="622" y="50" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">承認</text>
  <text x="234" y="74" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">docs/01-requirements/</text>
  <text x="399" y="74" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">要件定義書一式</text>
  <text x="564" y="74" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">req/vN</text>
  <text x="622" y="74" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">PM</text>
  <text x="234" y="98" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">docs/02-design/</text>
  <text x="399" y="98" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">基本設計書一式</text>
  <text x="564" y="98" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">—</text>
  <text x="622" y="98" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">設計の担当</text>
  <text x="234" y="122" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">specs/features/</text>
  <text x="399" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Gherkin（受け入れの条件）</text>
  <text x="564" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">spec/vN</text>
  <text x="622" y="122" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">PM・業務の担当</text>
  <text x="234" y="146" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">specs/design/</text>
  <text x="399" y="146" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">詳細の YAML・対応表</text>
  <text x="564" y="146" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">spec/vN</text>
  <text x="622" y="146" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">PM・業務の担当</text>
  <text x="234" y="170" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">src/・tests/</text>
  <text x="399" y="170" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">コードとテスト（golden）</text>
  <text x="564" y="170" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">vX.Y.Z</text>
  <text x="622" y="170" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">開発の担当</text>
  <text x="234" y="194" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">.claude/・CLAUDE.md</text>
  <text x="399" y="194" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案件の設定・種別・hooks</text>
  <text x="564" y="194" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">—</text>
  <text x="622" y="194" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ハーネスの担当</text>
  <rect x="232" y="214" width="480" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="238.0" y="249.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(241.1,252.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="270" y="239" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">.github/workflows/（GitHub Actions）</text>
  <text x="270" y="256" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">spec-check・ci・review・build-loop（loop:run）・e2e</text>
  <text x="270" y="273" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">release: アプリとスキーマの反映だけ（環境は変えない）</text>
  <text x="270" y="290" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ルールセット: PR 必須・検査の合格・CODEOWNERS・force push 禁止</text>
  <g><title>GitHub</title><rect x="234.0" y="386.0" width="20.0" height="20.0" rx="4.0" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(236.8,388.8) scale(0.6) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="262" y="401" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">{案件}-infra — インフラの担当と IaC を書く担当だけ</text>
  <text x="262" y="424" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">IaC: 環境ごと（プレビュー・検証・本番）。Terraform を仮置き（未決 N41）</text>
  <text x="262" y="443" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Actions: 差分の確認（PR ごと）・反映（マージ後。本番は人の承認）</text>
  <text x="262" y="462" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">環境（ネットワーク・DB の設定・IAM）を変える権限はここだけ</text>
  <text x="262" y="481" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">Issue は立てない。PR はアプリの Issue を指す</text>
  <text x="262" y="500" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">環境の変更はインフラの PR を先にマージする</text>
  <g><title>Terraform</title><rect x="235.0" y="411.0" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(237.5,413.5) scale(0.54167) translate(-0,-0)"><g fill="#844FBA"><path d="M1.44 0v7.575l6.561 3.79V3.787zm21.12 4.227l-6.561 3.791v7.574l6.56-3.787zM8.72 4.23v7.575l6.561 3.787V8.018zm0 8.405v7.575L15.28 24v-7.578z"/></g></g></g>
  <g><title>GitHub Actions</title><rect x="235.0" y="430.5" width="18.0" height="18.0" rx="3.6" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(237.5,433) scale(0.54167) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="848" y="22" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AWS</text>
  <rect x="818" y="36" width="256" height="112" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon ECS</title><rect x="824.0" y="43.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,46.6) scale(0.24688) translate(-0,-0)"><g id="A28i2Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i2Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A28i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A28i2Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon Aurora</title><rect x="824.0" y="68.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,71.6) scale(0.24688) translate(-0,-0)"><g id="A28i3Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i3Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="A28i3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="A28i3Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Vercel</title><rect x="824.0" y="93.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,96.6) scale(0.65833) translate(-0,-0)"><g fill="#000000"><path d="m12 1.608 12 20.784H0Z"/></g></g></g>
  <g><title>OpenID Connect</title><rect x="824.0" y="118.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,121.6) scale(0.65833) translate(-0,-0)"><g fill="#F78C40"><path d="M14.54.889l-3.63 1.773v18.17c-4.15-.52-7.27-2.78-7.27-5.5 0-2.58 2.8-4.75 6.63-5.41v-2.31C4.42 8.322 0 11.502 0 15.332c0 3.96 4.74 7.24 10.91 7.78l3.63-1.71V.888m.64 6.724v2.31c1.43.25 2.71.7 3.76 1.31l-1.97 1.11 7.03 1.53-.5-5.21-1.87 1.06c-1.74-1.06-3.96-1.81-6.45-2.11z"/></g></g></g>
  <text x="960" y="54" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">直近: 検証環境（ECS・Aurora）</text>
  <text x="960" y="71" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">インフラのリポジトリが IaC で作る</text>
  <text x="960" y="88" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">E2E の実行先（いまは</text>
  <text x="960" y="105" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Vercel のプレビュー）</text>
  <text x="960" y="122" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI に書き込みの鍵は渡さない</text>
  <text x="960" y="139" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（OIDC）</text>
  <path d="M818.0,162.0 V256.0 H1074.0 V162.0 H925.5 L910.2,156.0 H821.0 L818.0,162.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <g><title>Amazon S3</title><rect x="824.0" y="185.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,188.6) scale(0.24688) translate(-0,-0)"><g id="A28i4Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i4Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A28i4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A28i4Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A28i4Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>GitHub Actions</title><rect x="824.0" y="210.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,213.6) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="960" y="179" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">直近: エビデンスの</text>
  <text x="960" y="197" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">置き場所（S3）</text>
  <text x="960" y="214" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">いまは Actions の成果物</text>
  <text x="960" y="231" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（保存の期間は未確認）</text>
  <text x="960" y="248" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現新比較の結果もここへ</text>
  <rect x="818" y="264" width="256" height="134" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon S3</title><rect x="824.0" y="270.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,273.1) scale(0.24688) translate(-0,-0)"><g id="A28i5Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i5Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="A28i5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A28i5Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="A28i5Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>GitHub</title><rect x="824.0" y="295.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,298.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>AWS Glue</title><rect x="824.0" y="320.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,323.1) scale(0.24688) translate(-0,-0)"><g id="A28i6Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i6Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="A28i6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="A28i6AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>AWS</title><rect x="824.0" y="345.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,348.1) scale(0.395) translate(-0,-0)"><g id="A28i7Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="A28i7Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="A28i7Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon Bedrock</title><rect x="824.0" y="370.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,373.1) scale(0.24688) translate(-0,-0)"><g id="A28i8Icon-Architecture/48/Arch_Amazon-Bedrock_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i8Icon-Architecture-BG/48/Machine-Learning" fill="#01A88D"> <rect id="A28i8Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="A28i8Icon-Service/48/Amazon-Bedrock_48" transform="translate(10.000000, 10.000000)" fill="#FFFFFF"> <path d="M41,20.9998818 C40.448,20.9998818 40,20.5508818 40,19.9998818 C40,19.4488818 40.448,18.9998818 41,18.9998818 C41.552,18.9998818 42,19.4488818 42,19.9998818 C42,20.5508818 41.552,20.9998818 41,20.9998818 L41,20.9998818 Z M16.977,41.8478818 L13.774,40.1018818 L17.515,37.8568818 L16.485,36.1428818 L11.738,38.9908818 L7,36.4058818 L7,30.5658818 L11.515,27.8568818 L10.485,26.1428818 L6,28.8338818 L2,26.4338818 L2,22.6178818 L7.447,19.8948818 L6.553,18.1048818 L2,20.3818818 L2,17.6178818 L6.956,15.1398818 L11,17.5658818 L11,20.3818818 L7.553,22.1048818 L8.447,23.8948818 L12.003,22.1168818 L15.557,23.8768818 L16.443,22.0848818 L13,20.3798818 L13,17.5658818 L17.515,14.8568818 C17.815,14.6768818 18,14.3508818 18,13.9998818 L18,8.99988178 L16,8.99988178 L16,13.4338818 L12,15.8338818 L8,13.4338818 L8,6.58788178 L11,4.92188178 L11,10.9998818 L13,10.9998818 L13,3.81088178 L16.024,2.12988178 L21.002,4.61588178 L21.001,26.4498818 L10.463,33.1558818 L11.537,34.8438818 L21.001,28.8218818 L21,39.4338818 L16.977,41.8478818 Z M38,28.9998818 C38.552,28.9998818 39,29.4488818 39,29.9998818 C39,30.5508818 38.552,30.9998818 38,30.9998818 C37.448,30.9998818 37,30.5508818 37,29.9998818 C37,29.4488818 37.448,28.9998818 38,28.9998818 L38,28.9998818 Z M30,38.9998818 C29.448,38.9998818 29,38.5508818 29,37.9998818 C29,37.4488818 29.448,36.9998818 30,36.9998818 C30.552,36.9998818 31,37.4488818 31,37.9998818 C31,38.5508818 30.552,38.9998818 30,38.9998818 L30,38.9998818 Z M32,5.99988178 C32.552,5.99988178 33,6.44888178 33,6.99988178 C33,7.55088178 32.552,7.99988178 32,7.99988178 C31.448,7.99988178 31,7.55088178 31,6.99988178 C31,6.44888178 31.448,5.99988178 32,5.99988178 L32,5.99988178 Z M41,16.9998818 C39.698,16.9998818 38.598,17.8388818 38.184,18.9998818 L23.001,18.9998818 L23.001,14.9998818 L32,14.9998818 C32.553,14.9998818 33,14.5518818 33,13.9998818 L33,9.81588178 C34.161,9.40188178 35,8.30188178 35,6.99988178 C35,5.34588178 33.654,3.99988178 32,3.99988178 C30.346,3.99988178 29,5.34588178 29,6.99988178 C29,8.30188178 29.839,9.40188178 31,9.81588178 L31,12.9998818 L23.001,12.9998818 L23.002,3.99788178 C23.002,3.61888178 22.788,3.27288178 22.449,3.10388178 L16.447,0.104881781 C16.151,-0.0421182195 15.803,-0.0341182195 15.515,0.125881781 L6.515,5.12588178 C6.197,5.30188178 6,5.63688178 6,5.99988178 L6,13.3818818 L0.553,16.1048818 C0.214,16.2748818 0,16.6208818 0,16.9998818 L0,26.9998818 C0,27.3508818 0.185,27.6768818 0.485,27.8568818 L5,30.5658818 L5,36.9998818 C5,37.3658818 5.2,37.7028818 5.521,37.8778818 L16.521,43.8778818 C16.671,43.9588818 16.835,43.9998818 17,43.9998818 C17.179,43.9998818 17.356,43.9518818 17.515,43.8568818 L22.515,40.8568818 C22.815,40.6768818 23,40.3508818 23,39.9998818 L23,32.9998818 L29,32.9998818 L29,35.1838818 C27.839,35.5978818 27,36.6978818 27,37.9998818 C27,39.6538818 28.346,40.9998818 30,40.9998818 C31.654,40.9998818 33,39.6538818 33,37.9998818 C33,36.6978818 32.161,35.5978818 31,35.1838818 L31,31.9998818 C31,31.4478818 30.553,30.9998818 30,30.9998818 L23,30.9998818 L23.001,26.9998818 L33.586,26.9998818 L35.301,28.7148818 C35.113,29.1058818 35,29.5378818 35,29.9998818 C35,31.6538818 36.346,32.9998818 38,32.9998818 C39.654,32.9998818 41,31.6538818 41,29.9998818 C41,28.3458818 39.654,26.9998818 38,26.9998818 C37.538,26.9998818 37.106,27.1128818 36.715,27.3008818 L34.707,25.2928818 C34.52,25.1048818 34.266,24.9998818 34,24.9998818 L23.001,24.9998818 L23.001,20.9998818 L38.184,20.9998818 C38.598,22.1608818 39.698,22.9998818 41,22.9998818 C42.654,22.9998818 44,21.6538818 44,19.9998818 C44,18.3458818 42.654,16.9998818 41,16.9998818 L41,16.9998818 Z" id="A28i8Fill-3"></path> </g> </g></g></g>
  <text x="960" y="293" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">近い将来: 仕様のカタログ</text>
  <text x="960" y="310" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ファイル: S3（GitHub から同期）</text>
  <text x="960" y="327" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">項目の対応: Glue Data Catalog の</text>
  <text x="960" y="344" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務文脈</text>
  <text x="960" y="361" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI へ: AWS Context か</text>
  <text x="960" y="378" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Bedrock KB</text>
  <rect x="818" y="406" width="256" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon ECS</title><rect x="824.0" y="424.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(827.1,427.1) scale(0.24688) translate(-0,-0)"><g id="A28i9Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="A28i9Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="A28i9Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="A28i9Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="960" y="431" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">G3: ループを回すランナー</text>
  <text x="960" y="448" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS など</text>
  <text x="210" y="88" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">導入</text>
  <text x="210" y="228" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">読む</text>
  <text x="478" y="352" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">接続先などは AWS 側から読む（二重に持たない）</text>
  <text x="736" y="94" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">アプリ</text>
  <text x="724" y="430" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">環境</text>
  <text x="542" y="536" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全体が案。仕様書の正本はアプリのリポジトリに残し、AWS のカタログへは同期だけ（正本を移すかは N44）。2 つに分けるかは N46</text>
  <text x="542" y="554" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Context は東京で提供されていない。検証環境はまだ無い（D-12）</text>
  <text x="10" y="582" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,572.0 V588.0 H76.0 V572.0 H60.9 L59.4,568.0 H53.0 L50.0,572.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイルの置き場</text>
  <rect x="196.0" y="570" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="228" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">まだ無い（直近・近い将来・G3）</text>
  <path d="M427.91999999999996 578 L461.91999999999996 578" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aA28)"/>
  <text x="467.92" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">導入・読む・反映</text>
  <path d="M581.92 578 L615.92 578" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aA28)"/>
  <text x="621.92" y="582" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">参照・後で同期</text>
</svg>

<!-- /diagram:a-28 -->

### 9.1 リポジトリの分け方 — 案件ごとに 2 つ

**案件ごとのリポジトリは、アプリ（`{案件}-app`）とインフラ（`{案件}-infra`）の 2 つにする案だ（N46）。** GitHub に慣れた人が少ないことを前提に、案件のメンバーが毎日触るのはアプリのリポジトリ 1 つで済むようにする。

ハーネスは汎用版の持ち物で、案件のメンバーは直さない（直すと同期で衝突として PR に出る。不具合は汎用版への要望 `docs/00-project/harness-feedback.yaml` に残す。§8.9）。

| リポジトリ | 中身 | 案件のメンバー | 直す人 | 版の付け方 |
|---|---|---|---|---|
| **アプリ**（案件ごと） | 要件定義書・設計書・**仕様書**（Gherkin・詳細の YAML）・コード・テスト・アプリの CI | **毎日触る** | 3 チームと人 | 要件のタグ・設計（仕様）のタグ・リリースのタグ |
| **インフラ**（案件ごと） | IaC（環境ごと）・反映の workflow | インフラの担当だけ | インフラのチーム（`infra-architect`・`iac-engineer`・`deploy-engineer`。`infra-reviewer` は読むだけ。§6・§8.9）と、承認する人（インフラの担当） | 反映のタグ |
| ハーネス（共通。汎用版のリポジトリ） | 3 チームの Skill・Subagent・hooks・ルールのひな形・検査のスクリプト・テンプレート・マイグレのチーム（`/mig-team`） | 触らない（案件のリポジトリを作るときに写し、直しは同期の PR で受け取る） | ハーネスの担当。外側のループ（振り返り）の改善案を人がチェックして取り込む | 汎用版の版（`harness.yaml` の version と `.harness/lock.yaml`） |
| 知識（共通） | K1〜K10（業務・データの型・台帳・判定・アーキ・決定・過去案件・開発の仕方） | 触らない（読むだけ） | 持ち主ごと（CODEOWNERS）。置き場所は未決（N11） | 知識のタグ |

アプリとインフラを分ける理由:

| 理由 | 中身 |
|---|---|
| 権限 | 環境を変える権限はインフラのリポジトリの Actions だけに、アプリとスキーマの反映の権限はアプリのリポジトリに渡す（下） |
| レビュー | 環境の変更（費用・セキュリティ・本番）を、アプリの変更とは別の人が別の観点で見る |
| 変える頻度 | アプリは毎日、環境はまれ。インフラのリポジトリを触る人は少なくてよい |

権限の分け方（案。確認事項一覧の AI-08-14）:

- 環境（ネットワーク・DB のインスタンスと設定・IAM）を変える権限は、インフラのリポジトリの Actions だけに渡す
- アプリのリポジトリに渡すのは、アプリの反映（イメージの登録とサービスの更新）と、DB のスキーマの反映（`deploy-db`）だけ
- `deploy-db` の権限は移行用のタスクだけを動かせるもの: そのタスクの `ecs:RunTask` と、移行用のタスクロールへの `iam:PassRole`
- どちらも GitHub OIDC で、信頼の条件でリポジトリを絞る

2 つをまたぐときの決まり（案）:

| # | 決まり | 理由 |
|---|---|---|
| 1 | Issue はアプリのリポジトリにだけ立てる。インフラの PR は本文にアプリの Issue（`{組織}/{案件}-app#123` の形）を書く | 探す場所を 1 つにする |
| 2 | Projects（案件ボード）は 1 枚にし、両方の Issue・PR を載せる | Projects はほかのリポジトリの Issue・PR を載せられる。2 つを自動で載せるには GitHub Free では足りない（下） |
| 3 | 環境の変更が要るときは、インフラの PR を先にマージし、アプリの PR はそのあと | アプリが、まだ無い環境を前提にしない |
| 4 | 接続先などの環境の値はアプリのリポジトリに書かず、AWS 側（Parameter Store など）から読む | 同じ値を 2 か所で持たない |
| 5 | 実装のループがインフラを読む必要があるときは、Actions でインフラのリポジトリを読み取りだけで取り出す | 書き込みはインフラのチームとインフラの担当に限る（§8.9） |

決まり 2 の自動で載せる workflow はリポジトリごとに要り、作れる数は GitHub Free 1・Pro と Team 5・Enterprise Cloud 20 だ（公式ドキュメント。確認事項一覧の AI-08-15）。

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
│   ├── reference/          リファレンス値（Aurora と Glue への反映 §2 の ②）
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
| ブランチ | `{type}/{日付}-{概要}`（インプリメント設計「GitHub」 §2 の形）に揃え、`{type}` にチームを入れる: `req/{日付}-{概要}`・`design/{日付}-{概要}`・`build/{日付}-{feature}`。ループは 1 feature 1 ブランチ |
| Projects | 案件ボード。列は関門に合わせる（要件 → 要件の承認待ち → 設計 → 設計の承認待ち → 実装のループ → 受入待ち → 完了） |
| タグ | `req/vN`（要件の承認）・`spec/vN`（設計の承認と仕様書の凍結）・`vX.Y.Z`（リリース） |

ブランチの `{type}` をチームにするのは、ブランチ名からどのチームの作業か（どの CODEOWNERS とどの hooks が効くか）を読めるようにするためだ。

### 9.4 守る設定と Actions

| 設定 | 中身（案） |
|---|---|
| CODEOWNERS | 文書と仕様のパスごとに、承認する役割を割り当てる（下の表） |
| ルールセット（main の保護） | PR 必須・検査の合格が必須・CODEOWNERS の承認が必須・force push の禁止・**マージ前にブランチを最新にすることを必須**（スキーマのマイグレーションの版がぶつからないように。§5.6） |
| `spec-check` | PR ごと。Gherkin・ID のつながり・単体テスト仕様の網羅などを検査し、生成した HTML のプレビューを付ける（下） |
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

CODEOWNERS の割り当て（案）:

| パス | 承認する人 |
|---|---|
| `docs/01-requirements/` | PM（用語集 `glossary.yaml` は PM と業務の担当。§4.7） |
| `docs/02-design/` | 設計の担当 |
| **`specs/features/`・`specs/design/`** | **PM と業務の担当（受け入れの条件と、その期待値の細部だから）** |
| `specs/unit/` | 設計の担当と業務の担当（期待値） |
| `specs/design/{業務}/entities/`・`db/` | データスチュワード（§5.6） |
| `tests/golden/` | 業務の担当（マイグレ・混在） |
| `tests/steps/` | 開発の担当 |
| インフラのリポジトリの全体 | インフラの担当 |

`spec-check` が見るもの（案）:

- Gherkin の構文・タグ（要件 ID が実在するか）・§5.4 の ID のつながり
- 業務要件のつながり（§4.8 の 4 つの検査）
- 用語の検査（§4.7。止めるか警告にとどめるかは未決。N51）
- 単体テスト仕様の網羅（§5.7）
- 凍結した版から `specs/` が変わっていたら人の承認を要求する
- 変わった YAML から生成した HTML のプレビューを PR に付け、承認する人はそれを見る
- 要件の PR では、RFP の全項目の行き先と、設計に要る項目・曖昧な言葉・未回答の問合せ（§4.6）を見る

**本リポジトリは CODEOWNERS もルールセットも使っていない**（[インプリメント設計「GitHub」](03-github.md) §3）。案件の 2 つのリポジトリでは最初から入れる。

---

## 10. AWS の扱い

### 10.1 直近（検証環境ができてから）

| 使うところ | 中身（案） | いま |
|---|---|---|
| E2E の実行先 | PoC 段階は Vercel のプレビュー（D-12）。AWS の検証環境ができたら、IaC で作った検証環境（ECS・Aurora）に出して E2E を回す | 検証環境は無い（D-12） |
| エビデンスの置き場 | Actions の成果物（artifact）。検証環境ができたら S3 に移す | — |
| 認証 | GitHub OIDC。長期の鍵を置かず、AI に書き込みの鍵を渡さない。環境を変えるロールはインフラのリポジトリだけ、アプリのリポジトリはアプリとスキーマの反映だけ（§9.1） | 本リポジトリでは使っていない |
| 環境のデータ・運用 | [環境のコード化と、運用保守の AI との協業](../architecture/11-env-and-operation.md) §1・§2 のとおり（IaC・AWS Ops Agent は読み取りから） | — |

### 10.2 近い将来 — 仕様書を AWS のカタログで管理する

仕様書を AWS のカタログで管理したい意向があり、直近は GitHub に置く案だ。[データの意味の管理](../architecture/13-data-meaning.md) と同じく、**版と承認は GitHub に残し、Actions が AWS へ同期する**形を案にする。

| 置くもの | AWS の置き場所（案） | 理由・未確認 |
|---|---|---|
| 仕様書のファイル（Gherkin・YAML・設計書の書き出し） | S3 | 文書の置き場所 |
| 仕様の項目（要件・機能・シナリオ・エンティティの対応） | Glue Data Catalog の業務文脈 | Glue Data Catalog はデータのメタデータの置き場所で、**文書そのものを置く所ではない**。項目の対応だけを載せる案。東京で使えるかは未確認（[データの意味の管理](../architecture/13-data-meaning.md) §5.1、確認事項一覧の AI-08-9） |
| エージェントへの渡し方 | AWS Context（MCP）か、Bedrock のナレッジベース | AWS Context は東京で提供されていない（[データの意味の管理](../architecture/13-data-meaning.md) §5.1） |
| エビデンス | S3（保存の期間は契約と監査で決める） | — |

**正本を AWS へ移すかは決めていない**（§11 の N44）。移すなら、承認（CODEOWNERS）と版（タグ）を AWS 側でどう持つかを先に決める必要がある。

### 10.3 ループを回す場所

GitHub が用意する使い捨ての Ubuntu から始め、回数が増えたら AWS 上の自前のランナー（ECS など）に移す案だ（[ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) §2。N32 の候補: オーケストレーターの置き場所）。実行の時間の上限と費用は未確認（確認事項一覧の AI-08-10）。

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

N43〜N54 は[未決事項台帳](../open-questions.md)の起票前の候補だ。**N45 と N49 は決定し、台帳の D-17・D-18 に移した。N50 のうち RFP と取り込みの経路も決定し、D-19 に移した**（上の表の行は経緯として残す）。**作る順（G1 で 1 機能を通す）はインプリメント設計「BDD のループ」 §8 に置く。**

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
- [ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) — ソフトウェアファクトリー
