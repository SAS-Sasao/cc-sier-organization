# 60 — メタデータハブ入門（AWS Glue Data Catalog・re:Invent 2026 ANT313・AWS Context を読む）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-16 |
| ドキュメント種別 | ERP 入門（第 6 部 横断テーマ） |
| 文書 ID | **LB-60** |
| 領域 | 学習 |
| 段階 | 常設 |
| 成果物 | — |
| 対象 | 初学者（業務・エンジニア両方）。データカタログを初めて聞く人 |
| 根拠 | クラスメソッド DevelopersIO のセッションレポート（本文 13,451 字）と AWS ブログ「AWS でエージェントのデータ活用能力を最大化」（2026-12-15、本文 7,481 字・§3.8）を **curl で取得**。AWS の公式ドキュメントと動画は読んでいない |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [学習ロードマップ](00-curriculum.md) / [データの置き場所と管理](../architecture/05-data-future.md) / [インフラ構成](../architecture/03-infrastructure.md) §8 / [データモデル](../architecture/04-data.md) / [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) |

> **この資料は、記事 2 本を初学者向けに読み解いたもの。** 1 本目（§1〜§3.7）は AWS re:Invent 2026 のセッション「ANT313: Architect your metadata hub with AWS Glue Data Catalog」のレポート、2 本目（§3.8）は re:Invent と同じ週の AWS ブログ「AWS でエージェントのデータ活用能力を最大化」。
> 書いてあることは**記事の記述**で、AWS の公式ドキュメントで確かめたものではない。ただし §3.8 の AWS Context の提供リージョン・料金・Glue との関係は、[データの置き場所と管理](../architecture/05-data-future.md) が公式で確かめた結果を引いている。確かめていないことは[確認事項一覧](../verification-items.md)の LB-60-1〜LB-60-16 にある。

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
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">メタデータハブ入門</text>
</svg>

**受ける物・渡す物**: 決まった相手は無い。どの段階でも読む。

<!-- /diagram:o-01 -->

---

## 1. ひとことで

**データの「ありか」「意味」「使い方」を 1 か所に集め、人も AI エージェントも同じ場所から探せるようにする仕組みがメタデータハブだ。** AWS では Glue Data Catalog がその役を担う。

記事の要約（5 行）:

1. 「先四半期の純売上高を地域別に」と頼まれた担当者は、**分析 30 分のために 3 日**を使った。探していたのは**データのありか・権限をくれる人・データの意味**だった
2. 情報がツールごとに散らばると、定義を変えたときに更新が漏れて意味がずれる（**メタデータドリフト**）。AI エージェントは推測で**数秒のうちに誤った数字**を返しかねない
3. Glue Data Catalog は、AWS のサービスから**自動で**技術的な情報を集め（Connect）、業務に詳しい人が**説明・用語・フォーム**を足し（Enrich）、利用者が**業務の言葉で検索**し（Discover）、AI エージェントが**手順書へのリンク**をたどる（Power Agents）
4. デモでは Claude Code が、名前に revenue すら入っていない**財務部門の認定テーブル**を選び、**見本の SQL** で集計し、「マーケットプレイス経由の注文を除いた」という**根拠つき**で答えた
5. 筆者の結び: まず「この数字、どのテーブルから出しましたか？」とよく聞かれる集計を 1 つ選び、**使うテーブル・SQL・除く条件**と、**間違えやすいテーブルの使い道**を書いておくところから小さく試せる

**続報（§3.8）**: re:Invent と同じ週の AWS ブログは、同じ問題（AI エージェントがデータの**意味**を知らない）を **AWS Context**（一般提供）で扱うと発表した。あわせて、Aurora をエージェント向けにする機能（ブランチング・データグループなど）と、DuckDB を使う Athena を出している（多くはプレビュー）。

---

## 2. 業務の視点 — なぜ「探す」のに 3 日かかるのか

### 2.1 30 分の分析に 3 日かかった話

セッションの冒頭に出てくる架空の話。

| 日 | 起きたこと | 本当に探していたもの |
|---|---|---|
| 火 | CEO から「木曜までに先四半期の純売上高を地域別に」と頼まれる。`revenue` で検索すると候補が数百件。財務はデータレイクにも、マーケティングは別のクラウドにも表を持っている | **データのありか** |
| 火〜水 | それらしい表にクエリを投げるとアクセス拒否。Slack で 2 時間かけて担当者を探し、水曜に権限をもらう | **権限をくれる人** |
| 木〜金 | 数字を報告。翌日、財務から「その表にはマーケットプレイス経由の注文が入っていない」と指摘される | **データの意味** |

分析そのものは 30 分。残りの時間は、**データを使う前の「確認」**に消えている。

### 2.2 情報が 3 か所に散らばっている

| 知りたいこと | どこにあるか |
|---|---|
| 表の名前・列・パーティション | クエリエンジンのカタログ |
| 指標の定義・分類・持ち主 | ガバナンスのツール、BI のツール |
| 財務報告で使う表と絞る列 | 社内 Wiki、または**担当者の頭の中** |

同じ表を複数のツールに登録していると、定義を変えるたびに全部を直す必要がある。どこかで漏れると、BI とガバナンスのツールで「売上」の意味がずれていく。これを**メタデータドリフト**と呼んでいた。

**人なら迷ったら担当者に聞きに行く。AI エージェントは聞きに行かず、推測で答えてしまうかもしれない。** これが、人と AI に同じ情報を見せる必要がある理由だ。

### 2.3 3 つの役割

| 役割 | どんな人か | 何をするか |
|---|---|---|
| **管理者** | 基盤の担当（Administrator） | データのある場所をつなぐ。誰が見られて誰が直せるかを決める。全社で入力してほしい項目をひな形（テンプレート）にする |
| **データスチュワード** | 担当業務に詳しい人（Data steward）。社内で「この表を使っていいですか？」とよく聞かれる人 | 表ごとに説明を書き、業務用語をひも付け、定義が変わったら直す |
| **利用者** | 分析担当**と AI エージェント**（Consumer） | どのデータを使えばよいか、そのデータが何を意味するかを知りたい |

---

## 3. エンジニアの視点 — 4 つのステップ

<!-- diagram:b-13 -->

<svg viewBox="0 0 1320 610" role="img" aria-label="メタデータハブの全体像（re:Invent 2026 ANT313 の記事から）。上に 3 つの役割（管理者・データスチュワード・利用者）。左のデータのある場所（AWS のサービスと、Snowflake・Databricks の外部カタログ）から、自動検出と接続による定期同期（デモでは毎日）で AWS Glue Data Catalog に情報が集まる。カタログにはテクニカルメタデータ・ビジネスメタデータ・リネージ・参照リンクが入り、システムテーブルを SQL で点検できる。スチュワードが業務の意味を足し（Enrich）、分析担当は業務の言葉で検索し（Discover）、AI エージェントの Claude Code は参照リンクの見本の SQL をたどる（Power Agents）。カタログに入るのはメタデータだけで、データを読む権限は元のサービス側で管理する。" style="width:100%;height:auto;min-width:min(100%,1082px);max-width:1320px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB130" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arB131" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arB132" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shB13" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">データのありか・意味・使い方を 1 か所に集め、人も AI エージェントも同じカタログから探す</text>
  <rect x="36" y="40" width="308" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shB13)"/><g transform="translate(43,65) scale(1.16667,1.16667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="82" y="68.5" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">管理者（Administrator）</text><text x="82" y="82.8" text-anchor="start" font-size="9.7" fill="var(--muted)">① Connect: データのある場所をつなぐ</text><text x="82" y="97.1" text-anchor="start" font-size="9.7" fill="var(--muted)">閲覧・編集の権限、フォームのひな形</text>
  <rect x="436" y="40" width="438" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shB13)"/><g transform="translate(443,65) scale(1.16667,1.16667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="482" y="68.5" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">データスチュワード（業務に詳しい人）</text><text x="482" y="82.8" text-anchor="start" font-size="9.7" fill="var(--muted)">② Enrich: 説明・用語・フォームを書く</text><text x="482" y="97.1" text-anchor="start" font-size="9.7" fill="var(--muted)">「このテーブル使っていい？」と聞かれる人</text>
  <rect x="966" y="40" width="318" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shB13)"/><g transform="translate(973,65) scale(1.16667,1.16667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="1012" y="68.5" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">利用者（Consumer）</text><text x="1012" y="82.8" text-anchor="start" font-size="9.7" fill="var(--muted)">分析担当も AI エージェントも</text><text x="1012" y="97.1" text-anchor="start" font-size="9.7" fill="var(--muted)">知りたいのは「どれを使うか・何を意味するか」</text>
  <rect x="20" y="140" width="340" height="400" rx="10.2" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="214" y="159.1" text-anchor="start" font-size="11.5" font-weight="700" fill="var(--text)">データのある場所</text>
  <rect x="36" y="176" width="308" height="170" rx="12" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shB13)"/><g transform="translate(175,183) scale(1.25,1.25) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="190" y="228.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AWS のサービス</text><text x="190" y="242.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">Amazon S3・Amazon Redshift</text><text x="190" y="257.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">Amazon MSK（Kafka のトピック）</text><text x="190" y="271.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">Amazon DynamoDB</text><text x="190" y="285.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">Amazon SageMaker AI など</text>
  <rect x="36" y="370" width="308" height="120" rx="12" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shB13)"/><text x="190" y="412.4" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">外部のカタログ</text><text x="190" y="426.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">Snowflake Horizon Catalog</text><text x="190" y="440.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">Databricks Unity Catalog</text><text x="190" y="455.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">読み取り用の認証情報は Secrets Manager</text>
  <rect x="420" y="140" width="470" height="400" rx="12" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <rect x="436" y="150" width="300" height="40" rx="4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><g transform="translate(443,157) scale(0.40625,0.40625) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M26.99 18.043h1v-1.006h-1zm-1.997 1.005v-3.016c0-.555.447-1.005.999-1.005h2.997c.552 0 .998.45.998 1.005v3.016c0 .555-.446 1.005-.998 1.005h-2.997c-.552 0-.999-.45-.999-1.005m7.99-6.032h1v-1.005h-1zm-1.997 1.005v-3.016c0-.555.447-1.005 1-1.005h2.996c.552 0 .999.45.999 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.552 0-.999-.45-.999-1.006m3.996 7.038h.999v-1.006h-1zm-1-3.016h2.997c.553 0 1 .45 1 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.553 0-1-.45-1-1.006v-3.016c0-.555.447-1.005 1-1.005m-10.361 8.436c-.339-.055-.644-.111-.94-.168l8.137 12.286c.11.165.168.36.168.558v2.283c1.047.286 2.024.29 2.997.015v-2.298c0-.199.059-.394.169-.559l8.163-12.286c-.3.057-.61.114-.95.169-2.446.388-5.681.61-8.88.61-3.198 0-6.43-.222-8.864-.61m-4.112-1.33c-.341-.305-.509-.653-.509-1.067 0-1.285 2.112-2.838 12.172-2.948l.021 2.01c-4.632.051-7.763.514-9.3.929 1.763.477 5.517 1.005 10.592 1.005 4.813 0 8.443-.473 10.317-.929-.827-.192-2.056-.413-3.798-.627l.243-1.996c6.245.768 6.753 1.612 6.753 2.556 0 .413-.169.76-.51 1.065L35.98 39.46v2.71c0 .41-.247.78-.626.933a7.4 7.4 0 0 1-2.813.563c-.943 0-1.905-.184-2.9-.553a1.01 1.01 0 0 1-.652-.943V39.46zm18.387 22.656c.158.369.083.796-.19 1.089l-4.494 4.791a1 1 0 0 1-1.455 0l-4.494-4.791a1.01 1.01 0 0 1-.19-1.089 1 1 0 0 1 .917-.607h1.997v-2.01h1.998v3.015c0 .555-.446 1.006-.999 1.006h-.68l2.179 2.322 2.178-2.322h-.68c-.553 0-1-.45-1-1.006v-3.016h1.999v2.01h1.997c.399 0 .76.24.917.608" fill="#fff"/></g><text x="480" y="174.3" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">AWS Glue Data Catalog</text>
  <rect x="436" y="206" width="212" height="110" rx="11" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shB13)"/><text x="542" y="243.4" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">テクニカルメタデータ</text><text x="542" y="257.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">テーブルのスキーマ</text><text x="542" y="271.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">トピックのパーティション数</text><text x="542" y="286.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">自動検出で入る（手で書かない）</text>
  <rect x="662" y="206" width="212" height="110" rx="11" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shB13)"/><text x="768" y="243.4" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">ビジネスメタデータ</text><text x="768" y="257.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">説明・用語集・メタデータフォーム</text><text x="768" y="271.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">例: 純売上高の定義、担当チーム、</text><text x="768" y="286.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">集計から除く注文</text>
  <rect x="436" y="330" width="212" height="110" rx="11" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shB13)"/><text x="542" y="367.4" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">リネージ</text><text x="542" y="381.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">どの列を、どのジョブで加工したか</text><text x="542" y="395.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">Direct（値に使う）/ Indirect（絞り込み）</text><text x="542" y="410.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">OpenLineage で dbt・Airflow も</text>
  <rect x="662" y="330" width="212" height="110" rx="11" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shB13)"/><text x="768" y="374.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">参照リンク</text><text x="768" y="388.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">手順書の場所（Git・Wiki・S3）</text><text x="768" y="403.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">例: 見本の SQL（Golden query）</text>
  <rect x="436" y="454" width="438" height="70" rx="7" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shB13)"/><g transform="translate(443,479) scale(0.3125,0.3125) translate(-0,-0)" fill="#7aa116" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g><text x="470" y="485.6" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">システムテーブル（S3 Tables・読み取り専用の Iceberg）</text><text x="470" y="499.9" text-anchor="start" font-size="9.7" fill="var(--muted)">SQL で点検: 所有者フォームの無いテーブル、PII に書き込んだジョブ</text>
  <rect x="950" y="140" width="350" height="400" rx="10.5" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <rect x="966" y="176" width="318" height="140" rx="12" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shB13)"/><g transform="translate(973,183) scale(1.08333,1.08333) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="1012" y="221.2" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">分析担当（人）</text><text x="1012" y="235.5" text-anchor="start" font-size="9.7" fill="var(--muted)">③ Discover</text><text x="1012" y="249.8" text-anchor="start" font-size="9.7" fill="var(--muted)">業務の言葉でセマンティック検索</text><text x="1012" y="264.1" text-anchor="start" font-size="9.7" fill="var(--muted)">net revenue → 認定済みテーブルと</text><text x="1012" y="278.3" text-anchor="start" font-size="9.7" fill="var(--muted)">参照リンクの 2 件</text>
  <rect x="966" y="340" width="318" height="180" rx="12" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shB13)"/><g transform="translate(973,347) scale(1.08333,1.08333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z" fill="#d97757"/></g><text x="1012" y="398.1" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">AI エージェント（Claude Code）</text><text x="1012" y="412.4" text-anchor="start" font-size="9.7" fill="var(--muted)">④ Power Agents</text><text x="1012" y="426.6" text-anchor="start" font-size="9.7" fill="var(--muted)">スキルでカタログの使い方を読む</text><text x="1012" y="440.9" text-anchor="start" font-size="9.7" fill="var(--muted)">SearchAssets → GetAsset</text><text x="1012" y="455.2" text-anchor="start" font-size="9.7" fill="var(--muted)">→ 参照リンクの見本の SQL</text><text x="1012" y="469.5" text-anchor="start" font-size="9.7" fill="var(--muted)">→ Athena で集計し、根拠を添えて答える</text>
  <text x="348" y="240.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">自動検出</text>
  <text x="348" y="254.2" text-anchor="start" font-size="9" fill="var(--info)">数分で反映</text>
  <text x="348" y="380.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--info)">接続でマウント</text>
  <text x="346" y="394.1" text-anchor="start" font-size="8.5" fill="var(--info)">定期同期（デモは毎日）</text>
  <text x="806" y="164.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">② Enrich</text>
  <text x="878" y="236.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--warn)">③ Discover</text>
  <text x="876" y="390.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--accent2)">④ Power Agents</text>
  <text x="20" y="564.8" text-anchor="start" font-size="10.5" fill="var(--text)">カタログに入るのはメタデータだけ。データそのものを読む権限は、元のサービス（Amazon MSK・AWS Lake Formation）の側で管理する</text>
  <text x="20" y="586.4" text-anchor="start" font-size="9.5" fill="var(--muted)">出典: クラスメソッド DevelopersIO「【レポート】AWS Glue Data Catalog をメタデータハブとして活用する（ANT313）」（2026-12-13）。サービスのアイコンは AWS のロゴで代表させた</text>
  <path d="M344,260 L436,260" fill="none" stroke="var(--info)" stroke-width="2" marker-end="url(#arB131)"/>
  <path d="M344,400 L436,400" fill="none" stroke="var(--info)" stroke-width="2" marker-end="url(#arB131)"/>
  <path d="M120,118 L120,176" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arB132)"/>
  <path d="M800,118 L800,206" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arB132)"/>
  <path d="M874,246 L966,246" fill="none" stroke="var(--warn)" stroke-width="2" marker-end="url(#arB132)"/>
  <path d="M874,400 L966,400" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arB130)"/>
</svg>

<!-- /diagram:b-13 -->

### 3.1 カタログに入る 4 種類の情報

注文データを例にした整理。

| 情報 | 注文データでの例 | 誰が入れるか |
|---|---|---|
| **テクニカルメタデータ** | 表のスキーマ、Kafka のトピックのパーティション数 | サービスから**自動で**入る |
| **ビジネスメタデータ** | 純売上高の定義、担当チーム、集計から除く注文 | スチュワード |
| **リネージ** | どの入力列を、どのジョブで加工して、売上の列を作ったか | ジョブやツールから取り込む |
| **参照リンク** | 財務部門が使う集計 SQL を書いた資料の場所 | スチュワード |

### 3.2 Connect — データのある場所をつなぐ

- **自動検出**（Auto-discovery）をアカウント × リージョンごとに有効にすると、対象の AWS サービスからリソースの情報がカタログに届く。登壇者によると、多くのリソースは作成・変更が**数分以内**に反映され、リソースを消すとカタログの情報も消える。**クローラを定期的に動かす必要はない**
- **リソースとアセットは別物だ。** たとえば Amazon MSK のトピック `orders-events` がリソースで、それをカタログ上で説明するレコードがアセットだ。アセットの ID はトピックの ARN で、パーティション数 12・レプリケーション係数 3・保持 7 日といった値は MSK が知っている情報で、人が入力したものではない
- **カタログで見つけられても、データを読めるとは限らない。** イベントを読む権限は MSK 側で管理する
- **外部のカタログも取り込める。** Snowflake と Databricks のカタログを Glue の接続でマウントし、同期の間隔（デモでは 1 日）を決める。接続先の読み取り用の認証情報は Secrets Manager に置き、**同期できる範囲はその認証情報で見える範囲**で決まる。同期するのはメタデータで、データを読むときは AWS Lake Formation が出す一時的な認証情報を使う
- 外部カタログを作ると、アセット用とリネージ用の**システム管理のクローラ**が 2 つ増える。実行履歴は見られるが、利用者が編集・削除することはできない

### 3.3 Enrich — 業務の意味を足す

スチュワードがアセットに意味を足す方法は 3 つある。

| 方法 | 何を登録するか | スライドに出た API |
|---|---|---|
| 説明を付ける | そのアセットの業務上の名前と説明 | `UpdateAsset` |
| **用語集**（Glossary） | 複数のアセットで共有する用語（「個人識別情報（PII）」「アクティブユーザー」など） | `AssociateGlossaryTerms` |
| **メタデータフォーム** | 持ち主・利用上の注意など、アセットごとに値が変わる項目 | `PutFormType`、`PutAttachment` |

フォームは「ひな形を定義する操作」と「個々のアセットに値を入れる操作」に分かれる。項目の型は文字列・数値・日付・真偽値・用語集の用語など。**これらの API をパイプラインから呼べば、データの変更に合わせて説明も更新できる**と紹介されていた。

**間違えて使いそうなデータにも説明を書く。** 注文イベントのトピックには、次のように書いていた。

| 項目 | 書いた内容 |
|---|---|
| 説明 | チェックアウト時に発生する注文イベント。注文ごとに 1 件 |
| 担当チーム | Checkout |
| 対象範囲 | マーケットプレイス経由の注文を除く |
| 売上集計に使う場合 | 認定済みの純売上高テーブルを参照する |

売上を調べている人が先にこのトピックを見つけても、注意書きを読めば別の表を探すべきだと分かる。

### 3.4 Discover — 業務の言葉で探す

- **セマンティック検索**: 物理名を知らなくても、業務の言葉で候補を探せる。`customer orders with net revenue` で検索すると、MSK のトピック・Glue のテーブル・Snowflake のテーブルが同じ結果に並んだ。絞り込んだら `GetAsset` で持ち主・用語・フォームを確かめる
- **リネージ**: EMR や Glue のジョブ、SageMaker AI のモデル、外部カタログの表が 1 つのグラフにつながる。OpenLineage 形式で Spark・dbt・Airflow からも取り込める。たとえば表 `customer_features` に `GetLineageNode` を呼ぶと、上流に書き込んだ EMR のジョブ `build-features`、下流に読み込んだ SageMaker AI のジョブ `train-churn` が返る。列の単位では、**Direct**（金額・返品・値引きのように値が計算に使われる）と **Indirect**（WHERE 句の絞り込みのように、値は出力に入らないが結果に影響する）を分けて見せる。「どの注文を除いたか」は計算式だけ見ても分からないので、Indirect が効く
- **SQL で点検する**: カタログの中身を S3 Tables に出すと、読み取り専用の Iceberg テーブルとして Athena などから引ける。例は 2 つで、「**持ち主のフォームが付いていない表**」（そのままスチュワードの作業リストになる）と、「過去 30 日に PII を含む表へ書き込んだジョブ」だった

### 3.5 Power Agents — 集計の手順を AI に渡す

正しい表が見つかっても、**どのキーで結合し、どの行を除くか**までは分からない。そこで**参照リンク**を使う。手順書（Markdown など）の場所を指すアセットを作り（`PutAsset`）、対象の表に結び付ける（`PutAttachment`）。**カタログが持つのはリンクだけ**で、手順書の本体は Git リポジトリや社内 Wiki に置ける。

### 3.6 デモ — Claude Code が純売上高に答えるまで

<!-- diagram:b-14 -->

<svg viewBox="0 0 1300 440" role="img" aria-label="デモ: Claude Code が先四半期の純売上高を地域別に答えるまで。① 質問、② カタログの使い方を書いたスキルを読む、③ SearchAssets で検索、④ GetAsset で財務部門が認定した prod_txn_fact_v2 の詳細を取る、⑤ 参照リンクから見本の SQL を読む、⑥ Athena で集計、⑦ 根拠を添えて回答。候補の revenue_final・mktg_revenue_attribution・revenue_do_not_use は理由つきで見送った。数字はデモ用。" style="width:100%;height:auto;min-width:min(100%,1066px);max-width:1300px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB140" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arB141" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <filter id="shB14" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="18.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">テーブルを名前で選ばず、カタログの「認定」と「参照リンクの見本の SQL」で選び、根拠を添えて答える</text>
  <rect x="20" y="46" width="190" height="118" rx="11.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shB14)"/><g transform="translate(102,53) scale(1.08333,1.08333) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="115" y="94.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">① 質問</text><text x="115" y="108.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">CEO から Priya さんへ</text><text x="115" y="123.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">「先四半期の純売上高を</text><text x="115" y="137.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">地域別に」</text>
  <rect x="232" y="46" width="190" height="118" rx="11.8" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shB14)"/><g transform="translate(314,53) scale(1.08333,1.08333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="327" y="94.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">② スキルを読む</text><text x="327" y="108.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">Data Catalog の</text><text x="327" y="123.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">使い方を書いたスキル</text>
  <rect x="444" y="46" width="190" height="118" rx="11.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shB14)"/><g transform="translate(526,53) scale(1.08333,1.08333) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="539" y="94.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">③ SearchAssets</text><text x="539" y="108.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">AWS CLI で検索</text><text x="539" y="123.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">net revenue by region</text>
  <rect x="656" y="46" width="190" height="118" rx="11.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shB14)"/><g transform="translate(738,53) scale(1.08333,1.08333) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="751" y="94.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">④ GetAsset</text><text x="751" y="108.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">prod_txn_fact_v2 の詳細</text><text x="751" y="123.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">フォーム: 財務部門が認定・</text><text x="751" y="137.3" text-anchor="middle" font-size="9.7" fill="var(--muted)">所有者 Sam さん・定義・注意</text>
  <rect x="868" y="46" width="190" height="118" rx="11.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shB14)"/><g transform="translate(950,53) scale(1.08333,1.08333) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="963" y="94.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">⑤ 参照リンクを読む</text><text x="963" y="108.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">リンク先は Amazon S3</text><text x="963" y="123.1" text-anchor="middle" font-size="9.7" fill="var(--muted)">見本の SQL（Golden query）</text>
  <rect x="1080" y="46" width="190" height="118" rx="11.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shB14)"/><g transform="translate(1162,53) scale(0.40625,0.40625) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M30.692 23.156c2.963 0 4.842.59 5.422.996-.58.405-2.459.995-5.422.995s-4.842-.59-5.422-.995c.58-.406 2.459-.996 5.422-.996m-.73 5.511c0-.346.286-.627.635-.627.103 0 .196.03.282.072l-.562 1.11a.62.62 0 0 1-.355-.555m4.807 6.557c-.364.272-1.533.874-3.573.874-2.457 0-4.109-.48-4.568-.778l-1.177-8.903c1.474.51 3.434.721 5.24.721 1.808 0 3.768-.212 5.242-.72l-.436 3.3a51 51 0 0 1-3.613-1.543 1.38 1.38 0 0 0-1.287-.873c-.763 0-1.382.613-1.382 1.365 0 .753.62 1.364 1.382 1.364.14 0 .275-.027.402-.066 1.787.856 3.177 1.438 4.227 1.8zM23.134 24.28l1.506 11.403c.133 2.338 5.894 2.406 6.556 2.406 3.151 0 5.383-1.219 5.54-2.36l.456-3.452c.202.027.386.045.541.045.81 0 1.035-.34 1.21-.603.174-.264.226-.587.145-.91-.147-.593-.882-1.31-1.464-1.798l.626-4.73-.006-.002c.003-.043.015-.083.015-.127 0-2.204-4.076-2.987-7.567-2.987s-7.567.783-7.567 2.987c0 .044.012.084.015.127zm7.333-7.201c6.954 0 12.612 5.581 12.612 12.443S37.42 41.966 30.467 41.966s-12.612-5.583-12.612-12.444S23.513 17.08 30.467 17.08M12.027 33.11v1.991h4.95c2.217 5.197 7.428 8.855 13.49 8.855 8.066 0 14.63-6.475 14.63-14.435s-6.564-14.434-14.63-14.434c-6.52 0-12.055 4.232-13.937 10.06h-4.503v1.99h4.027c-.11.651-.178 1.314-.196 1.991H9v1.991h6.932c.077.681.213 1.342.383 1.991zM52.342 51.38c-.82.81-2.241.815-3.06.007l-7.339-7.24a18.7 18.7 0 0 0 3.125-3.009l7.284 7.221a2.1 2.1 0 0 1 .63 1.51 2.1 2.1 0 0 1-.64 1.51m1.438-4.427-7.52-7.457c1.876-2.883 2.979-6.3 2.979-9.973C49.239 19.31 40.818 11 30.467 11c-7.312 0-14.009 4.238-17.064 10.796l1.833.832c2.726-5.855 8.705-9.637 15.23-9.637 9.24 0 16.755 7.416 16.755 16.531s-7.515 16.53-16.754 16.53c-6.053 0-11.654-3.238-14.62-8.452l-1.76.975c3.322 5.84 9.599 9.469 16.38 9.469 3.59 0 6.934-1.017 9.789-2.748l7.6 7.498A4.17 4.17 0 0 0 50.805 54a4.19 4.19 0 0 0 2.961-1.212A4.07 4.07 0 0 0 55 49.871a4.07 4.07 0 0 0-1.22-2.92" fill="#fff"/></g><text x="1175" y="94.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">⑥ Athena で集計</text><text x="1175" y="108.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">見本の SQL を実行</text>
  <rect x="232" y="198" width="420" height="150" rx="4.5" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <text x="244" y="217.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">候補のテーブルと判断（Claude Code が表示）</text>
  <text x="244" y="239.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">revenue_final</text>
  <text x="414" y="239.4" text-anchor="start" font-size="9.5" fill="var(--muted)">廃止済み。返品などの処理が欠けている</text>
  <text x="610" y="239.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">見送り</text>
  <text x="244" y="267.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">mktg_revenue_attribution</text>
  <text x="414" y="267.4" text-anchor="start" font-size="9.5" fill="var(--muted)">施策への売上の帰属。財務に使うと二重計上</text>
  <text x="610" y="267.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">見送り</text>
  <text x="244" y="295.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">revenue_do_not_use</text>
  <text x="414" y="295.4" text-anchor="start" font-size="9.5" fill="var(--muted)">使われなくなったテスト用の抽出</text>
  <text x="610" y="295.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--muted)">見送り</text>
  <text x="244" y="323.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">prod_txn_fact_v2</text>
  <text x="414" y="323.4" text-anchor="start" font-size="9.5" fill="var(--muted)">財務部門が認定している</text>
  <text x="610" y="323.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--ok)">採用</text>
  <rect x="760" y="198" width="510" height="130" rx="12" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shB14)"/><g transform="translate(767,205) scale(1.08333,1.08333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="806" y="238.2" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">⑦ 回答と根拠（数字はデモ用）</text><text x="806" y="252.5" text-anchor="start" font-size="9.7" fill="var(--muted)">北米 940 万・欧州 670 万・アジア太平洋 380 万・中南米 190 万ドル</text><text x="806" y="266.8" text-anchor="start" font-size="9.7" fill="var(--muted)">合計 2,180 万ドル（2026 年 第 3 四半期）</text><text x="806" y="281.1" text-anchor="start" font-size="9.7" fill="var(--muted)">根拠: マーケットプレイス経由の注文を除いた、</text><text x="806" y="295.3" text-anchor="start" font-size="9.7" fill="var(--muted)">参照したテーブル、認定した部門、所有者</text>
  <text x="20" y="384.8" text-anchor="start" font-size="10.5" fill="var(--text)">スキルが教えるのは「カタログの使い方」、参照リンクが教えるのは「この会社での純売上高の計算方法」。直す場所が分かれる</text>
  <text x="20" y="406.8" text-anchor="start" font-size="10.5" fill="var(--text)">名前で選ぶと revenue_final が有力に見えるが、認定されていたのは名前に revenue すら入っていない prod_txn_fact_v2 だった</text>
  <text x="20" y="427.4" text-anchor="start" font-size="9.5" fill="var(--muted)">出典: クラスメソッド DevelopersIO の ANT313 レポート（2026-12-13）のデモ 1</text>
  <path d="M210,126 L232,126" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arB140)"/>
  <path d="M422,126 L444,126" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arB140)"/>
  <path d="M634,126 L656,126" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arB140)"/>
  <path d="M846,126 L868,126" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arB140)"/>
  <path d="M1058,126 L1080,126" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arB140)"/>
  <path d="M539,164 L539,204" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arB141)"/>
  <path d="M1175,164 L1175,198" fill="none" stroke="var(--accent2)" stroke-width="2" marker-end="url(#arB140)"/>
</svg>

<!-- /diagram:b-14 -->

- Claude Code はまず**カタログの使い方を書いたスキル**（Claude Code に作業の手順を教える指示書）を読み、AWS CLI で `SearchAssets` を実行した
- 候補 4 つのうち 3 つを理由つきで見送り、**財務部門が認定した `prod_txn_fact_v2`** を採った
- `GetAsset` で詳細を取り、ひも付いた**参照リンク**（リンク先は S3）から**見本の SQL**（Golden query）を読み、Athena で実行した
- 回答には、地域別の数字（デモ用）に加えて、**マーケットプレイス経由の注文を除いたこと・参照した表・認定した部門・持ち主**が並んだ。手元の数字と違ったら、まず集計の条件を比べ、それでも違えば誰に聞けばよいかまで分かる

**スキルと参照リンクの役割は別だ。** スキルが教えるのは「カタログの操作のしかた」、参照リンクが教えるのは「この会社での純売上高の計算のしかた」。集計方法を変えたら直すのは参照リンクの先だ。

### 3.7 デモ — 登録する側の手順

| 手順 | 何をしたか |
|---|---|
| 1 | 自動検出をオンにすると、カタログの一覧に S3・MSK・DynamoDB・SageMaker AI などのサービス名が並ぶ |
| 2 | Snowflake への接続を選び、メタデータとリネージの同期間隔を「毎日」にしてカタログを作る |
| 3 | 財務のスチュワードがフォーム「Finance Certification」を作る。項目ごとに型・必須か・検索の対象にするかを決める |
| 4 | `prod_txn_fact_v2` にフォームを付け、Status（財務部門が認定済み）・Owner（Sam さん）・Metric Definition（総額 − 値引き − 返金。自社チャネルのみ）・Caveats（マーケットプレイス経由を除く）を入れる |
| 5 | 用語集「Finance」に Net revenue を登録し（計算式と、自社チャネル = Web・モバイルアプリ・店舗）、表にひも付ける |
| 6 | `revenue` で検索すると 9 件（廃止済みの表も出る）。`net revenue` で検索すると、**認定済みの表と参照リンクの 2 件**になる。検索は関連を 1 段先までたどる（登壇者の説明） |

**表が持つ注文の範囲と、純売上高に含める注文の範囲は違う。** 表の説明には「マーケットプレイスを含む各チャネルの注文」とあり、だから認定済みの表を選んだあとも集計の条件（見本の SQL）が要る。

### 3.8 続報 — エージェントのためのデータ基盤（AWS ブログ 2026-12-15）

re:Invent 2026 の週に、AWS のブログに「[AWS でエージェントのデータ活用能力を最大化](https://aws.amazon.com/jp/blogs/news/aws-helps-agents-do-more-with-your-data/)」（Matt Wood、2026-12-15）が出た。**メタデータハブ（§1〜§3.7）より広く、データベース・分析・ビジネスの文脈の 3 分野で、AI エージェントが使いやすいデータ基盤にする**という発表だ。

**図 B-15** エージェントのためのデータ基盤（3 つの分野と、GrowthNow で当たる場所）

<!-- diagram:b-15 -->

<svg viewBox="0 0 1418 672" role="img" aria-label="エージェントのためのデータ基盤（AWS ブログ 2026-12-15、re:Invent 2026）。上に記事の問題意識: エージェントは人と違い、マシンの速さで DB を作りスキーマを変え、1 つの質問が数百のクエリになり得て、データの意味を知る必要がある。3 つの分野。データベース: Aurora PostgreSQL のブランチング、データグループ、データベースクラスターグループ、S3 Tables との統合（いずれもプレビュー）。分析: DuckDB を搭載した Athena と DuckDB Scales（プレビュー）、EMR と Redshift への組み込み（予定）。ビジネスの文脈: AWS Context（一般提供。東京には無い。使うほど賢くなる、IAM の継承と根拠の追跡）、オントロジーと他社カタログと自動検出（プレビュー）、Context for Code（予定）。下段は GrowthNow で当たる場所（筆者の考え）: テナント分離と AI 駆動開発とデータ HUB の抽出、分析基盤の比較、知識を Markdown とスキルで持つ今の形。" style="width:100%;height:auto;min-width:min(100%,1162px);max-width:1418px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arB150" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arB151" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arB152" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <filter id="shB15" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">B-15 エージェントのためのデータ基盤（AWS ブログ 2026-12-15・re:Invent 2026）— 3 つの分野と、GrowthNow で当たる場所</text>
  <rect x="20" y="34" width="1378" height="50" rx="5" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3"/><g transform="translate(27,48) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="60" y="55.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">記事の問題意識</text><text x="60" y="69.4" text-anchor="start" font-size="9.2" fill="var(--muted)">エージェントは人と違う使い方をする: マシンの速さで DB を作りスキーマを変える・1 つの質問が数百のクエリになり得る・データの「意味」を知る必要がある</text>
  <rect x="150" y="104" width="400" height="50" rx="5" fill="var(--bg)" stroke="var(--info)" stroke-width="2.2" filter="url(#shB15)"/><g transform="translate(157,117) scale(1,1) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g><text x="190" y="125.5" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">データベース</text><text x="190" y="140.4" text-anchor="start" font-size="10.2" fill="var(--muted)">Aurora をエージェント対応に</text>
  <rect x="574" y="104" width="400" height="50" rx="5" fill="var(--bg)" stroke="var(--ok)" stroke-width="2.2" filter="url(#shB15)"/><g transform="translate(581,117) scale(1,1) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="614" y="125.5" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">分析</text><text x="614" y="140.4" text-anchor="start" font-size="10.2" fill="var(--muted)">DuckDB で速く・安く</text>
  <rect x="998" y="104" width="400" height="50" rx="5" fill="var(--bg)" stroke="var(--accent2)" stroke-width="2.2" filter="url(#shB15)"/><g transform="translate(1005,117) scale(1,1) translate(-0,-0)" fill="var(--accent2)"><path d="M4 2.5h13.5a2 2 0 0 1 2 2V19H6.2A2.2 2.2 0 0 1 4 16.8z"/><path d="M6 20h14v1.8H6z"/></g><text x="1038" y="125.5" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">ビジネスの文脈</text><text x="1038" y="140.4" text-anchor="start" font-size="10.2" fill="var(--muted)">AWS Context で意味を共有</text>
  <rect x="150" y="168" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><text x="162" y="187.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">データベースのブランチング（プレビュー）</text><text x="162" y="200.4" text-anchor="start" font-size="8.7" fill="var(--muted)">本番の分離されたコピーを開発者と AI に渡す</text><text x="162" y="213.3" text-anchor="start" font-size="8.7" fill="var(--muted)">アクセス制御・マスキングを引き継ぐ（PostgreSQL）</text>
  <rect x="150" y="234" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><text x="162" y="253.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">データグループ（プレビュー）</text><text x="162" y="266.4" text-anchor="start" font-size="8.7" fill="var(--muted)">1 クラスタに千個超。グループごとに暗号鍵</text><text x="162" y="279.3" text-anchor="start" font-size="8.7" fill="var(--muted)">個別に復元・別クラスタへ移動（PostgreSQL）</text>
  <rect x="150" y="300" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><text x="162" y="319.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">データベースクラスターグループ（プレビュー）</text><text x="162" y="332.4" text-anchor="start" font-size="8.7" fill="var(--muted)">多数のクラスタを 1 つとして運用</text><text x="162" y="345.3" text-anchor="start" font-size="8.7" fill="var(--muted)">MySQL でプレビュー、PostgreSQL は近日</text>
  <rect x="150" y="366" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><g transform="translate(157,385) scale(0.3125,0.3125) translate(-0,-0)" fill="#7aa116" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g><text x="184" y="385.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">S3 Tables との統合（プレビュー）</text><text x="184" y="398.4" text-anchor="start" font-size="8.7" fill="var(--muted)">運用データを数分で Iceberg に継続複製</text><text x="184" y="411.3" text-anchor="start" font-size="8.7" fill="var(--muted)">Glue データカタログで見つかる（ETL 不要）</text>
  <rect x="574" y="168" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><g transform="translate(581,187) scale(0.3125,0.3125) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M30.692 23.156c2.963 0 4.842.59 5.422.996-.58.405-2.459.995-5.422.995s-4.842-.59-5.422-.995c.58-.406 2.459-.996 5.422-.996m-.73 5.511c0-.346.286-.627.635-.627.103 0 .196.03.282.072l-.562 1.11a.62.62 0 0 1-.355-.555m4.807 6.557c-.364.272-1.533.874-3.573.874-2.457 0-4.109-.48-4.568-.778l-1.177-8.903c1.474.51 3.434.721 5.24.721 1.808 0 3.768-.212 5.242-.72l-.436 3.3a51 51 0 0 1-3.613-1.543 1.38 1.38 0 0 0-1.287-.873c-.763 0-1.382.613-1.382 1.365 0 .753.62 1.364 1.382 1.364.14 0 .275-.027.402-.066 1.787.856 3.177 1.438 4.227 1.8zM23.134 24.28l1.506 11.403c.133 2.338 5.894 2.406 6.556 2.406 3.151 0 5.383-1.219 5.54-2.36l.456-3.452c.202.027.386.045.541.045.81 0 1.035-.34 1.21-.603.174-.264.226-.587.145-.91-.147-.593-.882-1.31-1.464-1.798l.626-4.73-.006-.002c.003-.043.015-.083.015-.127 0-2.204-4.076-2.987-7.567-2.987s-7.567.783-7.567 2.987c0 .044.012.084.015.127zm7.333-7.201c6.954 0 12.612 5.581 12.612 12.443S37.42 41.966 30.467 41.966s-12.612-5.583-12.612-12.444S23.513 17.08 30.467 17.08M12.027 33.11v1.991h4.95c2.217 5.197 7.428 8.855 13.49 8.855 8.066 0 14.63-6.475 14.63-14.435s-6.564-14.434-14.63-14.434c-6.52 0-12.055 4.232-13.937 10.06h-4.503v1.99h4.027c-.11.651-.178 1.314-.196 1.991H9v1.991h6.932c.077.681.213 1.342.383 1.991zM52.342 51.38c-.82.81-2.241.815-3.06.007l-7.339-7.24a18.7 18.7 0 0 0 3.125-3.009l7.284 7.221a2.1 2.1 0 0 1 .63 1.51 2.1 2.1 0 0 1-.64 1.51m1.438-4.427-7.52-7.457c1.876-2.883 2.979-6.3 2.979-9.973C49.239 19.31 40.818 11 30.467 11c-7.312 0-14.009 4.238-17.064 10.796l1.833.832c2.726-5.855 8.705-9.637 15.23-9.637 9.24 0 16.755 7.416 16.755 16.531s-7.515 16.53-16.754 16.53c-6.053 0-11.654-3.238-14.62-8.452l-1.76.975c3.322 5.84 9.599 9.469 16.38 9.469 3.59 0 6.934-1.017 9.789-2.748l7.6 7.498A4.17 4.17 0 0 0 50.805 54a4.19 4.19 0 0 0 2.961-1.212A4.07 4.07 0 0 0 55 49.871a4.07 4.07 0 0 0-1.22-2.92" fill="#fff"/></g><text x="608" y="187.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">DuckDB を搭載した Athena（プレビュー）</text><text x="608" y="200.4" text-anchor="start" font-size="8.7" fill="var(--muted)">Athena エンジン v3 比で最大 2 倍速い</text><text x="608" y="213.3" text-anchor="start" font-size="8.7" fill="var(--muted)">大規模データの費用は最大 50% 減（記事の値）</text>
  <rect x="574" y="234" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><g transform="translate(581,253) scale(0.833333,0.833333) translate(-0,-0)" fill="#fff000"><path d="M12 0C5.363 0 0 5.363 0 12s5.363 12 12 12 12-5.363 12-12S18.637 0 12 0zM9.502 7.03a4.974 4.974 0 0 1 4.97 4.97 4.974 4.974 0 0 1-4.97 4.97A4.974 4.974 0 0 1 4.532 12a4.974 4.974 0 0 1 4.97-4.97zm6.563 3.183h2.351c.98 0 1.787.782 1.787 1.762s-.807 1.789-1.787 1.789h-2.351v-3.551z" fill="#fff000"/></g><text x="608" y="253.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">DuckDB Scales（プレビュー）</text><text x="608" y="266.4" text-anchor="start" font-size="8.7" fill="var(--muted)">1 つのクエリを複数サーバーへ分散</text><text x="608" y="279.3" text-anchor="start" font-size="8.7" fill="var(--muted)">2027 年にオープンソース化の予定</text>
  <rect x="574" y="300" width="400" height="58" rx="5.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><g transform="translate(581,319) scale(0.3125,0.3125) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M40.419 28.025c-.7 0-1.271-.569-1.271-1.269a1.271 1.271 0 0 1 2.542 0c0 .7-.571 1.269-1.271 1.269m-3.784 9.063c-.7 0-1.27-.569-1.27-1.268a1.27 1.27 0 0 1 2.54 0 1.27 1.27 0 0 1-1.27 1.268m-9.081-1.511c-.7 0-1.27-.568-1.27-1.268a1.27 1.27 0 0 1 2.54 0c0 .7-.57 1.268-1.27 1.268m-3.783 8.308a1.27 1.27 0 0 1-1.271-1.267 1.271 1.271 0 0 1 2.541 0 1.27 1.27 0 0 1-1.27 1.267m16.648-20.392a3.27 3.27 0 0 0-3.271 3.263c0 1.04.499 1.957 1.259 2.555l-1.301 3.293c-.155-.023-.31-.047-.471-.047a3.27 3.27 0 0 0-3.022 2.026l-2.826-.642a3.26 3.26 0 0 0-6.503.368c0 .79.293 1.504.762 2.07l-1.273 2.974h-.002a3.27 3.27 0 0 0-3.271 3.265 3.27 3.27 0 0 0 6.541 0c0-1.087-.54-2.045-1.36-2.638l1.075-2.516c.257.064.521.109.798.109 1.222 0 2.278-.68 2.839-1.674l3.076.698a3.27 3.27 0 0 0 3.166 2.487 3.27 3.27 0 0 0 3.27-3.264c0-.917-.383-1.744-.996-2.337l1.373-3.476c.046.002.09.014.137.014a3.27 3.27 0 0 0 3.271-3.265 3.27 3.27 0 0 0-3.271-3.263M32 52.004c-8.055 0-13-2.376-13-4.08V19.354c2.768 1.946 7.991 2.972 13 2.972s10.232-1.026 13-2.972v28.568c0 1.705-4.945 4.081-13 4.081m0-40.008c8.055 0 13 2.428 13 4.168s-4.945 4.167-13 4.167-13-2.427-13-4.167 4.945-4.168 13-4.168m15 4.168C47 12.16 39.272 10 32 10c-7.271 0-15 2.16-15 6.164l.002.02H17v31.74C17 51.87 24.729 54 32 54c7.272 0 15-2.13 15-6.077v-31.74h-.002z" fill="#fff"/></g><text x="608" y="319.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">EMR・Redshift への組み込み（予定）</text><text x="608" y="332.4" text-anchor="start" font-size="8.7" fill="var(--muted)">DuckDB の SQL を AWS 分析の共通言語に</text><text x="608" y="345.3" text-anchor="start" font-size="8.7" fill="var(--muted)">2027 年を通して広げる</text>
  <rect x="998" y="168" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2" filter="url(#shB15)"/><text x="1010" y="187.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">AWS Context（一般提供）</text><text x="1010" y="200.4" text-anchor="start" font-size="8.7" fill="var(--muted)">用語・ルール・ポリシーの「生きた地図」</text><text x="1010" y="213.3" text-anchor="start" font-size="8.7" fill="var(--muted)">東京に無い（us-east-1 など 3 つ）</text>
  <rect x="998" y="234" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2" filter="url(#shB15)"/><text x="1010" y="253.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">使うほど賢くなる（一般提供）</text><text x="1010" y="266.4" text-anchor="start" font-size="8.7" fill="var(--muted)">正しい答えにつながった情報源を追跡</text><text x="1010" y="279.3" text-anchor="start" font-size="8.7" fill="var(--muted)">専門家の修正を全エージェントで共有</text>
  <rect x="998" y="300" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2" filter="url(#shB15)"/><text x="1010" y="319.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">IAM の継承・根拠の追跡（一般提供）</text><text x="1010" y="332.4" text-anchor="start" font-size="8.7" fill="var(--muted)">利用者が見られるデータだけ見せる</text><text x="1010" y="345.3" text-anchor="start" font-size="8.7" fill="var(--muted)">結果を情報源まで辿れる（監査）</text>
  <rect x="998" y="366" width="400" height="58" rx="5.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><text x="1010" y="385.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">オントロジー・他社カタログ・自動検出（プレビュー）</text><text x="1010" y="398.4" text-anchor="start" font-size="8.7" fill="var(--muted)">Snowflake・Databricks のカタログ</text><text x="1010" y="411.3" text-anchor="start" font-size="8.7" fill="var(--muted)">メタデータ・リネージの自動検出</text>
  <rect x="998" y="432" width="400" height="58" rx="5.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shB15)"/><text x="1010" y="451.5" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Context for Code（予定）</text><text x="1010" y="464.4" text-anchor="start" font-size="8.7" fill="var(--muted)">来年初め。開発エージェントが</text><text x="1010" y="477.3" text-anchor="start" font-size="8.7" fill="var(--muted)">アプリの作りと動き方を理解する</text>
  <rect x="20" y="512" width="116" height="120" rx="11.6" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="1.8"/><text x="78" y="562.0" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">GrowthNow</text><text x="78" y="575.6" text-anchor="middle" font-size="9.2" fill="var(--muted)">で当たる場所</text><text x="78" y="589.2" text-anchor="middle" font-size="9.2" fill="var(--muted)">（筆者の考え）</text>
  <rect x="150" y="512" width="400" height="120" rx="12" fill="var(--bg)" stroke="var(--info)" stroke-width="1.3" filter="url(#shB15)"/><text x="160" y="527.0" text-anchor="start" font-size="9" font-weight="700" fill="var(--text)">データベース</text><text x="160" y="539.2" text-anchor="start" font-size="8.2" fill="var(--muted)">・テナント分離（Q-36）: 今は 1 DB + 行レベルセキュリティ</text><text x="160" y="551.5" text-anchor="start" font-size="8.2" fill="var(--muted)">　→ データグループが「グループ = テナント」の候補か</text><text x="160" y="563.7" text-anchor="start" font-size="8.2" fill="var(--muted)">・AI 駆動開発の将来像: Claude Code に本番の</text><text x="160" y="576.0" text-anchor="start" font-size="8.2" fill="var(--muted)">　分離コピーを渡す手段（ブランチング）</text><text x="160" y="588.2" text-anchor="start" font-size="8.2" fill="var(--muted)">・データ HUB と分析（データの置き場所と管理 §1.0 の N27・インフラ構成の線 13）:</text><text x="160" y="600.4" text-anchor="start" font-size="8.2" fill="var(--muted)">　Aurora → Iceberg の抽出方式の候補（S3 Tables 統合）</text>
  <rect x="574" y="512" width="400" height="120" rx="12" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.3" filter="url(#shB15)"/><text x="584" y="527.0" text-anchor="start" font-size="9" font-weight="700" fill="var(--text)">分析</text><text x="584" y="539.2" text-anchor="start" font-size="8.2" fill="var(--muted)">・分析基盤（Q-32）: 今の仮置きは</text><text x="584" y="551.5" text-anchor="start" font-size="8.2" fill="var(--muted)">　S3（Iceberg）+ Redshift Serverless（インフラ構成）</text><text x="584" y="563.7" text-anchor="start" font-size="8.2" fill="var(--muted)">・DuckDB の Athena は、その比較に足す候補</text><text x="584" y="576.0" text-anchor="start" font-size="8.2" fill="var(--muted)">・製品の中の AI が多数のクエリを投げる場合の</text><text x="584" y="588.2" text-anchor="start" font-size="8.2" fill="var(--muted)">　費用の比較の候補（記事の最大 50% 減のみ・試算なし）</text>
  <rect x="998" y="512" width="400" height="120" rx="12" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shB15)"/><text x="1008" y="527.0" text-anchor="start" font-size="9" font-weight="700" fill="var(--text)">ビジネスの文脈</text><text x="1008" y="539.2" text-anchor="start" font-size="8.2" fill="var(--muted)">・東京に無い。国外で扱ってよいか（データの置き場所と管理の N9）が先</text><text x="1008" y="551.5" text-anchor="start" font-size="8.2" fill="var(--muted)">・Glue のテーブルは情報源の 1 つ（データの置き場所と管理で確認）</text><text x="1008" y="563.7" text-anchor="start" font-size="8.2" fill="var(--muted)">・知識 K1〜K8 を Markdown とスキルで持つ今の形</text><text x="1008" y="576.0" text-anchor="start" font-size="8.2" fill="var(--muted)">　（AI 駆動開発の将来像）は、記事が「手で書く」と呼ぶもの</text><text x="1008" y="588.2" text-anchor="start" font-size="8.2" fill="var(--muted)">・顧客ごとの用語は製品の中に持つ（マルチテナント）</text>
  <text x="20" y="656.6" text-anchor="start" font-size="10" fill="var(--muted)">緑の実線 = 一般提供　橙の点線 = プレビュー　白の点線 = 予定（記事の記述。2026-12-15 時点）　｜　AWS Context は東京に無い（データの置き場所と管理で確認）。ほかの機能の東京での提供・料金は未確認。数値は記事の値</text>
  <path d="M350,84 L350,104" fill="none" stroke="var(--info)" stroke-width="1.6" marker-end="url(#arB151)"/>
  <path d="M774,84 L774,104" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arB152)"/>
  <path d="M1198,84 L1198,104" fill="none" stroke="var(--accent2)" stroke-width="1.6" marker-end="url(#arB150)"/>
</svg>

<!-- /diagram:b-15 -->

#### 記事の問題意識 — エージェントは人と違う使い方をする

| 観点 | 人 | エージェント（記事の説明） |
|---|---|---|
| 問い方 | 質問して答えを見て、次に何を聞くかを決める | **一度に何十ものクエリを送り、それぞれを追いかける。1 つの質問が数百のクエリになることもある** |
| DB の変更 | DB を作る・スキーマを変えるのは時々 | **コードをプッシュする（git push する）のと同じ速さで DB を作り、スキーマを変える** |
| データの意味 | 同僚に聞ける | 一般的な意味は知っていても、その会社での意味は知らないかもしれない。例: 「アクティブな顧客」が、ある銀行では「過去 90 日に入金があった顧客」を指すことは知らないかもしれない |

「人」の列は 1 行目だけが記事の記述で、2・3 行目は筆者の対比。記事は、今のシステムの多くは**人のために設計されている**ので、エージェントを使うほどデータ基盤がボトルネックになる、と書いている。

#### 3 つの分野

| 分野 | 機能 | 状態（記事の記述） | ひとことで |
|---|---|---|---|
| **データベース** | Aurora PostgreSQL のデータベースブランチング | プレビュー | 本番 DB の**分離されたコピー**を開発者と AI コーディングエージェントに渡す。セキュリティ設定・アクセス制御・動的なデータマスキングのポリシーを親から引き継ぐ |
| | Aurora PostgreSQL のデータグループ | プレビュー | 1 つのクラスタに**千個を超えるデータグループ**を置ける。グループごとに**暗号鍵**を持ち、**個別に復元・別のクラスタへ移動**できる。記事はマルチテナントの用途を挙げている |
| | データベースクラスターグループ | プレビュー（Aurora MySQL。PostgreSQL は近日） | 多数のクラスタに分けたデータを 1 つのグループとして運用し、動かしたままテーブルをクラスタ間で移す |
| | Aurora PostgreSQL と S3 Tables の統合 | プレビュー | 運用データを**数分以内に Apache Iceberg のテーブルへ継続して複製**する。スキーマの変更も扱い、Glue データカタログで見つかる。ETL のパイプラインも、本番 DB への分析の負荷も要らない |
| **分析** | DuckDB を搭載した Amazon Athena | プレビュー | 1 台のサーバーを使い切る設計の DuckDB で S3 のデータを引く。**Athena エンジン v3 比で最大 2 倍速く、大規模データの費用は最大 50% 減**（記事の値） |
| | DuckDB Scales | プレビュー（2027 年にオープンソース化の予定） | 大きなクエリだけ自動で複数のサーバーに分ける |
| | EMR・Redshift への組み込み | 予定（EMR・Redshift の時期は書かれていない。2027 年を通してほかのサービスにも広げる） | DuckDB の SQL を AWS の分析の共通の言葉にする |
| **ビジネスの文脈** | **AWS Context** | **一般提供** | データとドキュメントを置き場所のままつなぎ、**業務用語・ルール・ポリシー**を「生きた地図」（コンテキストグラフ）にする。エージェントはグラフに聞く |
| | オントロジー・Snowflake と Databricks のカタログ・メタデータとリネージの自動検出 | プレビュー | 専門家がドメイン知識を直接グラフに足す、など |
| | Context for Code | 来年初め | 開発のエージェントが、アプリの作り方と動き方を理解する |

#### AWS Context をもう少し

- **いまのやり方への指摘**: 企業はマークダウンのファイル・ステアリングファイル・プロンプト・エージェントのスキルで文脈を渡しているが、**どれも 1 つのエージェント向けに手で書かれ**、業務が変わるたびに手で直す。エージェントはそれぞれゼロから始め、同じ間違いを繰り返す
- **使うほど賢くなる**: どの情報源・ルール・関係が正しい答えにつながったかを追跡し、組織全体で共有する。専門家が間違いを直すと、他のエージェントは最初から正しい答えを得る
- **権限と監査**: エージェントは利用者の IAM の権限を引き継ぎ、利用者が見られないデータは見えない。結果は情報源まで辿れる
- **費用**: Aurora・RDS・DynamoDB・Athena・Redshift・S3 Tables で、**コンテキストグラフの作成と保存を無償**にした（記事の記述）。問い合わせなど他の費用は記事に書かれていない
- **提供リージョンと料金（[データの置き場所と管理](../architecture/05-data-future.md) §9.1・§9.3 で公式から確認済み）**: 一般提供は 2026-12-01、提供は **us-east-1 / us-west-2 / eu-west-1 だけで東京は無い**（2026-12-01 の発表時点）。料金は **1 agent-unit あたり 0.04 USD**（AWS のデータから作るグラフの作成・保存は無料、最初の 30 日に無料枠あり）
- **実績として挙げた数字**（どれも記事の値）: Amazon の社内版は 1 年以上運用し、900 万超のノード・100 万超のダッシュボードとデータセット、1 日数百万件の問い合わせ。社内テストで適切なダッシュボードを見つける頻度が 40% 向上。BBVA のローン審査の試験では、生データだけのとき正答率 54% が、導入初期で 89%、修正後に最大 97%

**§1〜§3.7 の Glue Data Catalog との関係は、この記事には書かれていない。** ただし [データの置き場所と管理](../architecture/05-data-future.md) が出典に挙げた公式文書（AWS Glue tables and S3 tables - AWS Context）では、**Glue のテーブルが AWS Context の情報源の 1 つ**になっている。また、AWS Context のプレビュー機能（Snowflake・Databricks のカタログ、メタデータとリネージの自動検出）は、§3.2 の Glue Data Catalog の機能（一般提供）と名前が重なる。AWS Context が Glue の上に乗る形なのか、機能が重なる別のものなのか、全体像は確かめていない（[確認事項一覧](../verification-items.md) の LB-60-10）。文書（Markdown など）は Bedrock ナレッジベース（S3）を経由して取り込む形だ（データの置き場所と管理 §6.1）。

---

## 4. データドリブンな ERP を作る立場からの論点

GrowthNow のアーキテクチャ文書（インフラ構成・データモデル・データの置き場所と管理・AI 駆動開発の将来像）と照らし合わせる。**ここに書く当てはめは筆者の考えで、試していない。**

| # | 記事のポイント | GrowthNow ではどこに当たるか | 論点 |
|---|---|---|---|
| 1 | フォームで項目を揃える（Finance Certification） | [データモデル](../architecture/04-data.md) §3.3 の列（置き場所・区分・決める人・履歴・範囲）を、そのままフォームの項目にする案（[データの置き場所と管理](../architecture/05-data-future.md) §7・「データモデルの 1 行がカタログでどう見えるか」（図 A-08）） | フォームの項目名と値の一覧を決めるのは誰か（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) の N14「スチュワードを誰にするか」と同じ論点） |
| 2 | 参照リンクで手順書を指す。本体は Git に置ける | 定義の原本を GitHub に置く案（データの置き場所と管理 §8.1 の未決 N7: 定義の原本を GitHub に置くか）。Glue へは Actions で同期（[インフラ構成](../architecture/03-infrastructure.md) §8.3） | 記事の形と同じ。N7 が決まれば揃う |
| 3 | 見本の SQL（Golden query） | データモデルの「照会の規則」（基準日を付けて読む等）を、見本の SQL にして参照リンクで渡す | 基準日を強制する方法がまだ無い（データの置き場所と管理 §2.2） |
| 4 | **間違えやすいデータにも注意書き** | 各アプリにマスタのローカルコピーを持たせる場合（データの置き場所と管理 §2.4 の N6、**未決**）や、配信方式の段階 2（[システム構成](../architecture/02-system.md) §3）で別の DB に写す場合は、データ HUB と各アプリに似た名前の表ができる。その場合は**写しの側に「正式な値はデータ HUB」と書く**想定 | どの写しに注意書きを付けるかの一覧が無い |
| 5 | 自動検出（数分で反映、クローラ不要） | Aurora の取り込みは**プレビュー**（東京は対象）。インフラ構成 §8.3 にクローラ案があり、一般提供を待つかクローラで始めるか（N19）はインフラ構成 §8 の未決として保留 | 記事の「数分」は登壇者の説明で、Aurora で同じかは不明 |
| 6 | システムテーブルで「フォームの無い表」を抜く | インフラ構成 §8.4 の ⑤ 点検（スキーマ変更を反映する順番。図 A-14）と同じ使い方 | 記事の SQL の例で、そのまま始められそう |
| 7 | AI の回答に根拠を添える | AI 駆動開発の将来像の「読んだ知識の版と未検証事項を残す」と同じ考え | GrowthNow の製品の中の AI にも同じ形を求めるか |
| 8 | 3 つの役割 | 管理者 = アーキテクチャ担当・運用、スチュワード = **未決（AI 駆動開発の将来像の N14: スチュワードを誰にするか）**、利用者 = 開発者と Claude Code | スチュワードが決まらないと Enrich が回らない |
| 9 | カタログはアカウント × リージョン単位 | GrowthNow は 1 つの DB を多数のテナントで共有する。**顧客ごとの用語・指標は製品の中に別に持つ**想定（データの置き場所と管理 §0 の 10） | 記事は「社内の分析」の話で、マルチテナントの製品の話ではない |
| 10 | **AWS Context**（§3.8）: マークダウン・スキルを手で書く代わりに、文脈をグラフにして全エージェントで共有 | GrowthNow の AI 駆動開発は、知識 K1〜K8 を Git の Markdown・YAML とスキルで持つ形（AI 駆動開発の将来像）。記事が「1 つのエージェント向けに手で書く」と呼ぶやり方に近い。ただし K1〜K8 は Git で全エージェントが共有し、Actions で検査する点で、記事の言う 1 エージェント向けの手書きとは違う | **東京リージョンでは提供されていない**（2026-12-01 の発表時点。データの置き場所と管理 §9.1）。メタデータや照会を東京の外で扱ってよいか（同書の **N9**）が決まるまで、GrowthNow では使えない。文書は同書 §6.1 では S3 → Bedrock ナレッジベース経由で取り込む形で、**Git から直接つなげるかは未確認**。原本を Git に置く N7（同書）と両立するか |
| 11 | Aurora のデータグループ（§3.8・プレビュー） | GrowthNow は 1 つの DB を多数のテナントで共有し、**行レベルセキュリティで分ける**仮置き（インフラ構成、Q-36: 顧客 A だけ昨日の状態に戻すか） | 「データグループ = テナント」にすれば、テナントごとの暗号鍵・復元・移動ができる候補になる。**個別に復元できるなら、Q-36（顧客 A だけ昨日の状態に戻す）に応える手段の候補**（ただしプレビュー）。記事は 1 クラスタに千個を超えて置けるとだけ書いており、上限は書いていない。想定のテナント数との比較、スキーマを分ける今の設計（データ HUB・販売など）との組み合わせは確かめていない |
| 12 | Aurora のデータベースブランチング（§3.8・プレビュー） | AI 駆動開発で、Claude Code に動いている DB の形（知識 K8「実物の形」）を見せる場面（AI 駆動開発の将来像） | マスキングを引き継いだ分離コピーなら、顧客のデータを見せずに試せる候補。顧客のデータを開発に使ってよいかは契約の論点 |
| 13 | Aurora と S3 Tables の統合（§3.8・プレビュー） | Aurora から分析基盤への抽出（インフラ構成の線 13、**方式は未決**）。データ HUB の同期（データの置き場所と管理 §1.0 の N27: データ HUB の置き場所と同期の間隔）とは別物で、関わるのは分析用の写しだけ | 分析用の写しを作る方式の候補になる。分析のための複製なので、**データ HUB（唯一の正式データ）そのものを置き換えるものではないと筆者は見ている** |
| 14 | DuckDB を搭載した Athena（§3.8・プレビュー） | 分析基盤の仮置きは S3（Iceberg）+ Redshift Serverless（インフラ構成、Q-32: DWH / クエリ基盤を何にするか） | 製品の中の AI が 1 つの質問で多数のクエリを投げる前提なら、比較の候補に足す。費用は記事の「最大 50% 減」しか無い |

**一番効きそうなのは、記事の結びの「小さく試す」だ。** GrowthNow なら、「品目の正式名称はどの表から引くか」のように**いつも聞かれる問い**を 1 つ選び、答え（使う表・SQL・除く条件）と、間違えやすい表の注意書きを書くところから始められる。

---

## 5. 用語（業務用語 ↔ 技術用語）

| 業務の言い方 | 技術用語 | 意味 |
|---|---|---|
| データの説明書き | メタデータ | データそのものではなく、データについての情報 |
| 表の形 | テクニカルメタデータ | スキーマ・列・パーティション数など。システムが知っている |
| 業務上の意味 | ビジネスメタデータ | 定義・担当・使い方の注意。人が書く |
| どこから来たか | リネージ | どの入力を、どの処理で加工したかのつながり |
| 計算の列 / 絞り込みの列 | Direct / Indirect | 値が出力に入る関係 / 値は入らないが結果に効く関係 |
| 手順書へのリンク | 参照リンク（Reference link） | カタログに置くのはリンクだけ。本体は Git・Wiki・S3 |
| 実物 / カタログ上の記録 | リソース / アセット | MSK のトピックがリソース、それを説明するレコードがアセット |
| 自動で集める | 自動検出（Auto-discovery） | アカウント × リージョンで有効にする。クローラ不要 |
| 他社のカタログを取り込む | 外部カタログ（フェデレーション） | Snowflake・Databricks を接続でマウントし、定期同期 |
| 用語集 | Glossary | 複数のアセットで共有する言葉 |
| 記入フォーム | メタデータフォーム | ひな形（フォームの型）と、アセットごとの値 |
| 言葉で探す | セマンティック検索 | 物理名でなく業務の言葉で探す |
| カタログを SQL で見る | システムテーブル | S3 Tables に出した読み取り専用の Iceberg テーブル |
| その業務に詳しい人 | データスチュワード | 説明を書き、定義の変更を反映する役割 |
| 意味のずれ | メタデータドリフト | ツールごとに説明が更新されず、同じ言葉の意味がずれること |
| 見本の SQL | Golden query | 決まった定義どおりに集計するための SQL |
| AWS の住所 | ARN（Amazon Resource Name） | AWS のリソースを一意に指す名前 |
| SQL で集計するサービス | Amazon Athena | S3 などに置いたデータに、サーバーを用意せず SQL を投げるサービス |
| 分析用の表の形式・置き場所 | Apache Iceberg / S3 Tables | 表としてデータを置くための形式と、それを置く S3 の機能 |
| イベントの通り道・分割 | Kafka のトピック / パーティション | イベントを流す名前つきの通り道と、それを並行して処理するための分割 |
| リネージの共通形式 | OpenLineage | ジョブやツールの間でリネージを受け渡すための共通の形式 |
| AI への手順書 | スキル（Skill） | Claude Code に作業の手順を教える指示書。デモではカタログの使い方を書いた |
| 業務の意味の地図 | コンテキストグラフ（AWS Context） | 用語・ルール・ポリシー・データのつながりをグラフにしたもの。エージェントが問い合わせる |
| 分野の言葉の決まり | オントロジー | 用語とその関係を形式的に定めたもの。AWS Context では専門家が直接足す（プレビュー） |
| 本番の試し用コピー | データベースブランチング | 本番の DB から分けた複製。セキュリティ設定・アクセス制御・マスキングのポリシーを引き継ぐ |
| DB の中の区画 | データグループ（Aurora） | 1 つのクラスタの中で、暗号鍵・復元・移動を別にできる単位 |
| 1 台で速く集計する DB | DuckDB | 1 台のサーバーを使い切るように作られたオープンソースの分析エンジン |
| 試してよい段階 / 正式に提供 | プレビュー / 一般提供（GA） | プレビューは仕様が変わり得る段階 |

---

## 6. 出典

| 内容 | 出典 | 取得 |
|---|---|---|
| §1〜§3.7 | [【レポート】AWS Glue Data Catalog をメタデータハブとして活用する 〜データの自動検出から AI エージェントの活用まで〜（ANT313）](https://dev.classmethod.jp/articles/reinvent-2026-ant313-aws-glue-data-catalog-metadata-hub/)（クラスメソッド DevelopersIO、2026-12-13） | 2026-12-16 / **curl** / 本文 13,451 字を抽出して全文を読んだ |
| セッションの動画 | [AWS Events の公式動画](https://www.youtube.com/watch?v=7963gOK0xAg) | **見ていない** |
| 記事が挙げた公式ドキュメント | [自動検出](https://docs.aws.amazon.com/glue/latest/dg/catalog-auto-discovery.html) / [業務文脈](https://docs.aws.amazon.com/glue/latest/dg/catalog-business-context.html) / [セマンティック検索](https://docs.aws.amazon.com/glue/latest/dg/catalog-semantic-search.html) / [システムテーブル](https://docs.aws.amazon.com/glue/latest/dg/catalog-system-tables.html) / [参照リンク](https://docs.aws.amazon.com/glue/latest/dg/catalog-reference-links.html) | **今回は取得していない**（リンクの記載のみ） |
| 一般提供の発表 | [自動取り込み・注釈・セマンティック検索](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-semantic-search/) / [Snowflake・Databricks との連携](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-glue-data-catalog-third-party-catalog-integrations/) | **今回は取得していない** |
| §3.8（記事） | 提供リージョン・料金・Glue との関係を除く記述: [AWS でエージェントのデータ活用能力を最大化](https://aws.amazon.com/jp/blogs/news/aws-helps-agents-do-more-with-your-data/)（AWS ブログ、Matt Wood、2026-12-15） | 2026-12-16 / **curl** / 本文 7,481 字を抽出して全文を読んだ |
| §3.8（公式） | 提供リージョン・料金・Glue が情報源であること・Bedrock 経由: [データの置き場所と管理](../architecture/05-data-future.md) の出典（[AWS Context is now generally available](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-context-is-now-generally-available/)（2026-12-01）・[AWS Context pricing](https://aws.amazon.com/data/context/pricing/)・[AWS Glue tables and S3 tables - AWS Context](https://docs.aws.amazon.com/context/latest/userguide/glue-data-catalog-source.html)） | 本資料では読み直していない（データの置き場所と管理の確認結果を引用） |
| §3.8 の英語の原文 | 記事末尾の「原文」リンク（[aws.amazon.com/jp/blogs/aws/…](https://aws.amazon.com/jp/blogs/aws/aws-helps-agents-do-more-with-your-data/)） | **取得していない**。訳の確認はしていない |
| §3.8 が挙げた製品ページ | [AWS Context](https://aws.amazon.com/data/context) / [Amazon Athena](https://aws.amazon.com/athena/) / [Agent Toolkit for AWS](https://aws.amazon.com/products/developer-tools/agent-toolkit-for-aws/) / [re:Invent News Brief](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates) | **取得していない**（リンクの記載のみ）。Aurora の新機能には記事内のリンクが無い |
| 図のアイコン | AWS・GitHub・Claude のロゴは [Simple Icons](https://simpleicons.org/)（v16.41.0、CC0-1.0）のパスを使用。人のアイコンは自作 | 2026-12-16 |
