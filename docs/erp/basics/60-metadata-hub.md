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
> 書いてあることは**記事の記述**で、AWS の公式ドキュメントで確かめたものではない。ただし §3.8 の AWS Context の提供リージョン・料金・Glue との関係は、[データの置き場所と管理](../architecture/05-data-future.md) が公式で確かめた結果を引いている。確かめていないことは[確認事項一覧](../verification-items.md)にまとめた（LB-60-1〜LB-60-16）。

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

下の図は、カタログを中央に置き、上にデータのある場所、下に使う側を並べた。番号の ①〜④ は §3.2〜§3.5 の 4 つのステップだ。

<!-- diagram:b-13 -->

<svg viewBox="0 -28 1084 548" role="img" aria-label="メタデータハブの全体像。管理者がデータのある場所（AWS のサービスと Snowflake・Databricks の外部カタログ）をつなぎ、自動検出と定期同期で AWS Glue Data Catalog に情報が集まる。データスチュワードが業務の意味を足し、人の分析担当と AI エージェントが同じカタログから探す。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aB13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bB13" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="1084" height="90" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="396" width="1084" height="90" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="268" y="134" width="814" height="222" rx="4" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M218 45 L300 45" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M218 216 L280 216" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M575.5 78 L575.5 182" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M774.5 78 L774.5 182" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M346.5 250 L346.5 408" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <path d="M973.5 250 L973.5 408" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB13)"/>
  <rect x="10" y="12" width="208" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(17.0,35.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="128" y="32.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">管理者</text>
  <text x="128" y="49.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">場所をつなぐ</text>
  <text x="128" y="66.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">権限とひな形を決める</text>
  <rect x="300" y="12" width="366" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="306.0" y="34.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(309.1,37.1) scale(0.395) translate(-0,-0)"><g id="B13i0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="B13i0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="B13i0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="497" y="32.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS のサービス</text>
  <text x="497" y="49.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">S3・Redshift・MSK（Kafka）</text>
  <text x="497" y="66.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DynamoDB・SageMaker AI など</text>
  <rect x="694" y="12" width="386" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="887" y="32.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部のカタログ</text>
  <text x="887" y="49.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Snowflake Horizon Catalog</text>
  <text x="887" y="66.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Databricks Unity Catalog</text>
  <rect x="10" y="176" width="208" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(17.0,206.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="128" y="194.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データ</text>
  <text x="128" y="212.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">スチュワード</text>
  <text x="128" y="229.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務に詳しい人</text>
  <text x="128" y="246.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">説明・用語を書く</text>
  <rect x="280" y="182" width="193" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="376.5" y="203.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ビジネスメタデータ</text>
  <text x="376.5" y="220.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">説明・用語集・フォーム</text>
  <text x="376.5" y="237.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">例: 純売上高の定義</text>
  <rect x="479" y="182" width="193" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="575.5" y="203.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">テクニカルメタデータ</text>
  <text x="575.5" y="220.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スキーマ・パーティション数</text>
  <text x="575.5" y="237.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自動で入る（手で書かない）</text>
  <rect x="678" y="182" width="193" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="774.5" y="203.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">リネージ</text>
  <text x="774.5" y="220.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どの列を、どのジョブで</text>
  <text x="774.5" y="237.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">加工したか</text>
  <rect x="877" y="182" width="193" height="68" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="973.5" y="203.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">参照リンク</text>
  <text x="973.5" y="220.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">手順書の場所を指す</text>
  <text x="973.5" y="237.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL（Golden query）</text>
  <rect x="479" y="268" width="392" height="76" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon S3</title><rect x="485.0" y="295.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(488.1,298.1) scale(0.24688) translate(-0,-0)"><g id="B13i1Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B13i1Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="B13i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="B13i1Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="B13i1Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="689" y="293.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">システムテーブル（SQL で点検する）</text>
  <text x="689" y="310.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">S3 Tables の読み取り専用の Iceberg</text>
  <text x="689" y="327.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">例: 持ち主フォームの無い表、PII に書いたジョブ</text>
  <text x="314" y="160" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AWS Glue Data Catalog</text>
  <g><title>AWS Glue</title><rect x="282.0" y="143.0" width="24.0" height="24.0" rx="4.8" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(285.4,146.4) scale(0.27031) translate(-0,-0)"><g id="B13i2Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B13i2Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="B13i2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="B13i2AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <rect x="10" y="408" width="208" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(17.0,431.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="128" y="428.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <text x="128" y="445.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人も AI エージェントも</text>
  <text x="128" y="462.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">同じカタログから探す</text>
  <rect x="300" y="408" width="366" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(307.0,431.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="497" y="428.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分析担当（人）</text>
  <text x="497" y="445.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の言葉で探す（net revenue）</text>
  <text x="497" y="462.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認定済みの表と参照リンクの 2 件</text>
  <rect x="694" y="408" width="386" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="700.0" y="430.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(703.1,433.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="901" y="428.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI エージェント（Claude Code）</text>
  <text x="901" y="445.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL で集計し、</text>
  <text x="901" y="462.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">根拠を添えて答える</text>
  <text x="256" y="37" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">① Connect</text>
  <text x="244" y="190" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">②</text>
  <text x="244" y="208" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">Enrich</text>
  <text x="583.5" y="116" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">自動検出（数分で反映）</text>
  <text x="782.5" y="116" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">接続して定期同期（デモは毎日）</text>
  <text x="354.5" y="382" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">③ Discover</text>
  <text x="965.5" y="382" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">④ Power Agents</text>
  <text x="542" y="508" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">カタログに入るのはメタデータだけ。データを読む権限は、元のサービス（Amazon MSK・AWS Lake Formation）の側で管理する</text>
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

下の図は、担当ごとの横の帯にデモの流れを番号順で並べた。太い枠は、認定で表を選ぶところと、根拠を添えて答えるところだ。

<!-- diagram:b-14 -->

<svg viewBox="0 -28 1084 452" role="img" aria-label="デモ: Claude Code が先四半期の純売上高を地域別に答えるまで。質問を受け、カタログの使い方を書いたスキルを読み、検索して候補 4 つから財務部門が認定した表を選び、詳細と参照リンクの見本の SQL を読み、Athena で集計して、根拠を添えて答える。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aB14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bB14" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="2" width="1084" height="100" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="2" width="130" height="100" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(6.0,43.0)"><circle cx="8.50" cy="4.82" r="3.54" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.70 16.29 Q2.12 9.35 8.50 9.35 Q14.88 9.35 15.30 16.29" fill="none" stroke="var(--text)" stroke-width="1.56" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="102" width="1084" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="102" width="130" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="194" width="1084" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="194" width="130" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="286" width="1084" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="286" width="130" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <path d="M154 52 L166 52" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M200 81 L200 148 L263 148" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M369 148 L433 148 L433 211" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M486 240 L550 240 L550 177" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M603 148 L667 148 L667 211" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M720 240 L784 240 L784 303" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M837 332 L848 332" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M901 303 L901 91" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <path d="M1030 53 L1051 53" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB14)"/>
  <text x="31" y="57" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分析担当</text>
  <text x="9" y="144.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="9" y="161.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（AI）</text>
  <text x="9" y="245" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Data Catalog</text>
  <text x="9" y="337" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">S3 と Athena</text>
  <rect x="166" y="23" width="260" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="296" y="48" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">CEO からの質問</text>
  <text x="296" y="65" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">「先四半期の純売上高を地域別に」</text>
  <circle cx="172" cy="19" r="9" fill="var(--text)"/>
  <text x="172" y="23.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="263" y="119" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="316" y="135.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">スキルを読む</text>
  <text x="316" y="152.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">カタログの</text>
  <text x="316" y="169.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">使い方</text>
  <circle cx="269" cy="115" r="9" fill="var(--text)"/>
  <text x="269" y="119.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="380" y="211" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="433" y="227.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">候補を探す</text>
  <text x="433" y="244.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SearchAssets</text>
  <text x="433" y="261.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">net revenue</text>
  <circle cx="386" cy="207" r="9" fill="var(--text)"/>
  <text x="386" y="211.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="497" y="119" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="550" y="135.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">候補を選ぶ</text>
  <text x="550" y="152.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">4 つのうち</text>
  <text x="550" y="169.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">3 つを見送り</text>
  <rect x="614" y="211" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="667" y="227.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">詳細を見る</text>
  <text x="667" y="244.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GetAsset</text>
  <text x="667" y="261.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認定・持ち主</text>
  <circle cx="620" cy="207" r="9" fill="var(--text)"/>
  <text x="620" y="211.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="731" y="303" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="784" y="319.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">参照リンク</text>
  <text x="784" y="336.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL を</text>
  <text x="784" y="353.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">読む（S3）</text>
  <circle cx="737" cy="299" r="9" fill="var(--text)"/>
  <text x="737" y="303.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="848" y="303" width="106" height="58" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="901" y="319.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">集計する</text>
  <text x="901" y="336.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Athena で</text>
  <text x="901" y="353.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">見本の SQL</text>
  <circle cx="854" cy="299" r="9" fill="var(--text)"/>
  <text x="854" y="303.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="496" y="15" width="534" height="76" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="763" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">根拠を添えた回答（マーケットプレイス経由の注文を除く）</text>
  <text x="763" y="57.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">北米 940 万・欧州 670 万・アジア太平洋 380 万・中南米 190 万ドル</text>
  <text x="763" y="74.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">合計 2,180 万ドル（2026 年第 3 四半期。数字はデモ用）</text>
  <circle cx="502" cy="11" r="9" fill="var(--text)"/>
  <text x="502" y="15.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">7</text>
  <circle cx="146" cy="52" r="8" fill="var(--text)"/>
  <circle cx="1060" cy="53" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1060" cy="53" r="5" fill="var(--text)"/>
  <text x="681" y="134" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">採用: prod_txn_fact_v2</text>
  <text x="681" y="152" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">財務部門が認定した表</text>
  <text x="681" y="170" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">名前に revenue は無い</text>
  <text x="10" y="406" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="402" r="9.5" fill="var(--text)"/><text x="59" y="406.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">デモの順番</text>
  <circle cx="161.0" cy="402" r="8" fill="var(--text)"/>
  <text x="176" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="239.0" cy="402" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="239.0" cy="402" r="5" fill="var(--text)"/>
  <text x="254" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <rect x="308.0" y="394" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="340" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">この図の要（認定で選ぶ・根拠を添える）</text>
  <path d="M586.0 402 L620.0 402" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aB14)"/>
  <text x="626" y="406" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">次の手順</text>
</svg>

<!-- /diagram:b-14 -->

検索で出た候補と判断は次のとおりだ（Claude Code が表示した内容）。

| 候補の表 | 理由 | 判断 |
|---|---|---|
| `revenue_final` | 廃止済み。返品などの処理が欠けている | 見送り |
| `mktg_revenue_attribution` | 施策への売上の帰属。財務に使うと二重計上 | 見送り |
| `revenue_do_not_use` | 使われなくなったテスト用の抽出 | 見送り |
| `prod_txn_fact_v2` | 財務部門が認定している | **採用** |

名前で選ぶと `revenue_final` が有力に見える。認定されていたのは、名前に revenue すら入っていない `prod_txn_fact_v2` だった。

- Claude Code はまず**カタログの使い方を書いたスキル**（Claude Code に作業の手順を教える指示書）を読み、AWS CLI で `SearchAssets` を実行した（検索語は `net revenue by region`）
- 候補 4 つのうち 3 つを理由つきで見送り、**財務部門が認定した表**を採った
- `GetAsset` で詳細を取り、ひも付いた**参照リンク**（リンク先は S3）から**見本の SQL**（Golden query）を読み、Athena で実行した
- 回答には、地域別の数字（デモ用）に加えて、**マーケットプレイス経由の注文を除いたこと・参照した表・認定した部門・持ち主**が並んだ。手元の数字と違ったら、まず集計の条件を比べ、それでも違えば誰に聞けばよいかまで分かる

**スキルと参照リンクの役割は別だ。** スキルが教えるのは「カタログの操作のしかた」、参照リンクが教えるのは「この会社での純売上高の計算のしかた」。集計方法を変えたら直すのは参照リンクの先だ。

### 3.7 デモ — 登録する側の手順

| 手順 | 何をしたか |
|---|---|
| 1 | 自動検出をオンにすると、カタログの一覧に S3・MSK・DynamoDB・SageMaker AI などのサービス名が並ぶ |
| 2 | Snowflake への接続を選び、メタデータとリネージの同期間隔を「毎日」にしてカタログを作る |
| 3 | 財務のスチュワードがフォーム「Finance Certification」を作る。項目ごとに型・必須か・検索の対象にするかを決める |
| 4 | `prod_txn_fact_v2` にフォームを付け、4 つの項目を入れる（中身は表の下） |
| 5 | 用語集「Finance」に Net revenue を登録し（計算式と、自社チャネル = Web・モバイルアプリ・店舗）、表にひも付ける |
| 6 | `revenue` で検索すると 9 件（廃止済みの表も出る）。`net revenue` で検索すると、**認定済みの表と参照リンクの 2 件**になる。検索は関連を 1 段先までたどる（登壇者の説明） |

手順 4 で入れた項目は次のとおりだ。

- Status（状態）: 財務部門が認定済み
- Owner（持ち主）: 担当者の名前
- Metric Definition（指標の定義）: 総額 − 値引き − 返金（自社チャネルのみ）
- Caveats（注意）: マーケットプレイス経由を除く

**表が持つ注文の範囲と、純売上高に含める注文の範囲は違う。** 表の説明には「マーケットプレイスを含む各チャネルの注文」とあり、だから認定済みの表を選んだあとも集計の条件（見本の SQL）が要る。

### 3.8 続報 — エージェントのためのデータ基盤（AWS ブログ 2026-12-15）

re:Invent 2026 の週に、AWS のブログに「[AWS でエージェントのデータ活用能力を最大化](https://aws.amazon.com/jp/blogs/news/aws-helps-agents-do-more-with-your-data/)」（Matt Wood、2026-12-15）が出た。**メタデータハブ（§1〜§3.7）より広く、データベース・分析・ビジネスの文脈の 3 分野で、AI エージェントが使いやすいデータ基盤にする**という発表だ。

**図 B-15** エージェントのためのデータ基盤（3 つの分野と、GrowthNow で当たる場所）

図は 3 つの分野を列に並べた。太い枠は一般提供、細い枠はプレビュー、破線は予定だ。下の段は、GrowthNow で当たる場所（筆者の考え）で、詳しくは下の表と §4 にある。

<!-- diagram:b-15 -->

<svg viewBox="0 -28 1084 572" role="img" aria-label="エージェントのためのデータ基盤（AWS ブログ 2026-12-15）。データベース、分析、ビジネスの文脈の 3 分野の機能と状態（一般提供・プレビュー・予定）と、GrowthNow で当たる場所（筆者の考え）。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aB15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bB15" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="394" width="1084" height="90" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M307 54 L307 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB15)"/>
  <path d="M617 54 L617 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB15)"/>
  <path d="M927 54 L927 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aB15)"/>
  <rect x="156" y="2" width="922" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="617" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">記事の問題意識: エージェントは人と違う使い方をする</text>
  <text x="617" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マシンの速さで DB を作りスキーマを変える・1 つの質問が数百のクエリになり得る・データの意味を知る必要がある</text>
  <rect x="156" y="80" width="302" height="52" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Aurora</title><rect x="162.0" y="95.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(165.1,98.1) scale(0.24688) translate(-0,-0)"><g id="B15i0Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B15i0Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="B15i0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="B15i0Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="321" y="102" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データベース</text>
  <text x="321" y="119" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Aurora をエージェント対応に</text>
  <rect x="156" y="144" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="307" y="162" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データベースのブランチング</text>
  <text x="307" y="179" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー</text>
  <rect x="156" y="194" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="307" y="212" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データグループ</text>
  <text x="307" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー</text>
  <rect x="156" y="244" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="307" y="262" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データベースクラスターグループ</text>
  <text x="307" y="279" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー（Aurora MySQL）</text>
  <rect x="156" y="294" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="307" y="312" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3 Tables との統合</text>
  <text x="307" y="329" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー</text>
  <rect x="466" y="80" width="302" height="52" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Athena</title><rect x="472.0" y="95.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(475.1,98.1) scale(0.24688) translate(-0,-0)"><g id="B15i1Icon-Architecture/48/Arch_Amazon-Athena_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="B15i1Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="B15i1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M30.6919231,23.1561559 C33.6551407,23.1561559 35.5337621,23.7464926 36.1138949,24.1516646 C35.5337621,24.5568366 33.6551407,25.1471732 30.6919231,25.1471732 C27.7287055,25.1471732 25.8500841,24.5568366 25.2699512,24.1516646 C25.8500841,23.7464926 27.7287055,23.1561559 30.6919231,23.1561559 L30.6919231,23.1561559 Z M29.9624691,28.6672918 C29.9624691,28.3208547 30.2479954,28.0401213 30.597084,28.0401213 C30.6999945,28.0401213 30.7928158,28.0699866 30.8785745,28.1117979 L30.3166024,29.2217901 C30.1097724,29.1182572 29.9624691,28.9111914 29.9624691,28.6672918 L29.9624691,28.6672918 Z M34.7689957,35.2237116 C34.4047732,35.496481 33.2364361,36.0977682 31.1963864,36.0977682 C28.7386411,36.0977682 27.0870281,35.617933 26.6279665,35.320276 L25.4505491,26.4174422 C26.924591,26.9261472 28.8849354,27.1381905 30.6919231,27.1381905 C32.4989107,27.1381905 34.4592552,26.9261472 35.9332971,26.4174422 L35.4974407,29.7185489 C34.4199071,29.3143724 33.1304988,28.7608696 31.8844744,28.174515 C31.6816801,27.6648146 31.1832704,27.3024494 30.597084,27.3024494 C29.8343354,27.3024494 29.2148545,27.9146872 29.2148545,28.6672918 C29.2148545,29.4198963 29.8343354,30.0311386 30.597084,30.0311386 C30.7373248,30.0311386 30.871512,30.0042599 30.9986368,29.965435 C32.7864548,30.8205769 34.1757468,31.4029495 35.2260395,31.7643191 L34.7689957,35.2237116 Z M23.1340535,24.2800852 L24.640381,35.6826411 C24.7725504,38.0210909 30.5335216,38.0887855 31.1963864,38.0887855 C34.3472644,38.0887855 36.5790101,36.8702829 36.7364027,35.7284345 L37.1924375,32.2770061 C37.3942229,32.3038848 37.5778475,32.321804 37.7332222,32.321804 C38.5433903,32.321804 38.768381,31.9823355 38.9429253,31.7185257 C39.1174696,31.4547159 39.1689248,31.1321711 39.0882107,30.8086308 C38.9409074,30.2163032 38.2064088,29.499537 37.6242581,29.0107422 L38.2497927,24.2800852 L38.2437391,24.2790897 C38.2467659,24.2362828 38.258873,24.1964625 38.258873,24.1516646 C38.258873,21.9476085 34.1828093,21.1651387 30.6919231,21.1651387 C27.2010369,21.1651387 23.1249732,21.9476085 23.1249732,24.1516646 C23.1249732,24.1964625 23.1370803,24.2362828 23.1401071,24.2790897 L23.1340535,24.2800852 Z M30.4669324,17.0785757 C37.4214639,17.0785757 43.0785156,22.6603926 43.0785156,29.5224337 C43.0785156,36.3834792 37.4214639,41.9662916 30.4669324,41.9662916 C23.5134099,41.9662916 17.8553493,36.3834792 17.8553493,29.5224337 C17.8553493,22.6603926 23.5134099,17.0785757 30.4669324,17.0785757 L30.4669324,17.0785757 Z M12.02678,33.1112423 L12.02678,35.1022596 L16.9765741,35.1022596 C19.1941949,40.2988147 24.4053011,43.9573089 30.4669324,43.9573089 C38.5333011,43.9573089 45.0963689,37.4815252 45.0963689,29.5224337 C45.0963689,21.5623466 38.5333011,15.0875585 30.4669324,15.0875585 C23.9462395,15.0875585 18.4122768,19.3204612 16.5296196,25.1471732 L12.02678,25.1471732 L12.02678,27.1381905 L16.0544152,27.1381905 C15.9444422,27.7892531 15.8758352,28.4522619 15.8576745,29.1292078 L9,29.1292078 L9,31.120225 L15.932335,31.120225 C16.0090135,31.8011529 16.1452186,32.4621707 16.3147183,33.1112423 L12.02678,33.1112423 Z M52.3424802,51.3788258 C51.5222228,52.1881743 50.1006452,52.1941473 49.2813967,51.3857943 L41.9434731,44.14546 C43.0986942,43.2624439 44.1510047,42.2569801 45.068119,41.1370329 L52.3515605,48.3584526 C52.7591669,48.7606381 52.9831486,49.2972172 52.9821431,49.8676437 C52.9811308,50.4390656 52.7541223,50.9746493 52.3424802,51.3788258 L52.3424802,51.3788258 Z M53.7802007,46.9517989 L46.2606703,39.4954392 C48.136265,36.6124462 49.2390218,33.194865 49.2390218,29.5224337 C49.2390218,19.3085151 40.817511,11 30.4669324,11 C23.155241,11 16.4579858,15.2378803 13.4029559,21.7962912 L15.2361757,22.6275409 C17.9622955,16.7729546 23.9411948,12.9910173 30.4669324,12.9910173 C39.7056738,12.9910173 47.2211685,20.4065611 47.2211685,29.5224337 C47.2211685,38.6373107 39.7056738,46.0528546 30.4669324,46.0528546 C24.4143814,46.0528546 18.8128206,42.814465 15.8465763,37.5999907 L14.0870082,38.5745937 C17.4094037,44.4152429 23.6859364,48.0438718 30.4669324,48.0438718 C34.0566935,48.0438718 37.4012853,47.0274575 40.2555389,45.296268 L47.8557833,52.794439 C48.6437551,53.5719313 49.6910209,54 50.804876,54 C51.9237756,54 52.977095,53.5689448 53.7660757,52.788466 C54.559092,52.0119693 54.9979751,50.9756448 55,49.8706302 C55.0020108,48.7676066 54.5681724,47.7302866 53.7802007,46.9517989 L53.7802007,46.9517989 Z" id="B15i1Amazon-Athena_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="631" y="102" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分析</text>
  <text x="631" y="119" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DuckDB で速く・安く</text>
  <rect x="466" y="144" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="617" y="162" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">DuckDB を搭載した Athena</text>
  <text x="617" y="179" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー</text>
  <rect x="466" y="194" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="617" y="212" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">DuckDB Scales</text>
  <text x="617" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー</text>
  <rect x="466" y="244" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="617" y="262" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">EMR・Redshift への組み込み</text>
  <text x="617" y="279" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">予定</text>
  <rect x="776" y="80" width="302" height="52" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="782.0" y="95.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(785.1,98.1) scale(0.395) translate(-0,-0)"><g id="B15i2Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="B15i2Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="B15i2Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="941" y="102" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ビジネスの文脈</text>
  <text x="941" y="119" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS Context で意味を共有</text>
  <rect x="776" y="144" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="927" y="162" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS Context</text>
  <text x="927" y="179" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">一般提供（東京には無い）</text>
  <rect x="776" y="194" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="927" y="212" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">使うほど賢くなる</text>
  <text x="927" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">一般提供</text>
  <rect x="776" y="244" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="927" y="262" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">IAM の継承・根拠の追跡</text>
  <text x="927" y="279" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">一般提供</text>
  <rect x="776" y="294" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="927" y="312" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">オントロジー・他社カタログ・自動検出</text>
  <text x="927" y="329" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">プレビュー</text>
  <rect x="776" y="344" width="302" height="44" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="927" y="362" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Context for Code</text>
  <text x="927" y="379" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">予定</text>
  <text x="8" y="162" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">機能と状態</text>
  <text x="8" y="420" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GrowthNow で</text>
  <text x="8" y="440" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">当たる場所</text>
  <text x="8" y="460" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">（筆者の考え）</text>
  <rect x="156" y="406" width="302" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="307" y="426.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">テナントの分け方の候補</text>
  <text x="307" y="443.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI 開発に本番の分離コピーを渡す</text>
  <text x="307" y="460.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">分析基盤へ抽出する方式の候補</text>
  <rect x="466" y="406" width="302" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="617" y="426.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分析基盤の比較の候補</text>
  <text x="617" y="443.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">今の仮置きは S3 + Redshift</text>
  <text x="617" y="460.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">多数のクエリの費用は試算なし</text>
  <rect x="776" y="406" width="302" height="66" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="927" y="426.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">東京に無いことが先の課題</text>
  <text x="927" y="443.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識は Git の Markdown で持つ今の形</text>
  <text x="927" y="460.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客ごとの用語は製品の中に持つ</text>
  <text x="10" y="516" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="504" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="516" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">一般提供</text>
  <rect x="148.0" y="504" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="180" y="516" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">予定</text>
  <path d="M222.0 512 L256.0 512" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aB15)"/>
  <text x="262" y="516" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">問題意識に対する分野</text>
  <rect x="420" y="504" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="452" y="516" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">プレビュー（仕様が変わり得る）</text>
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

AWS Context を除く機能は、東京リージョンでの提供と料金を確かめていない（未確認）。表の数値は記事の値だ。

#### AWS Context をもう少し

- **いまのやり方への指摘**: 企業はマークダウンのファイル・ステアリングファイル・プロンプト・エージェントのスキルで文脈を渡しているが、**どれも 1 つのエージェント向けに手で書かれ**、業務が変わるたびに手で直す。エージェントはそれぞれゼロから始め、同じ間違いを繰り返す
- **使うほど賢くなる**: どの情報源・ルール・関係が正しい答えにつながったかを追跡し、組織全体で共有する。専門家が間違いを直すと、他のエージェントは最初から正しい答えを得る
- **権限と監査**: エージェントは利用者の IAM の権限を引き継ぎ、利用者が見られないデータは見えない。結果は情報源まで辿れる
- **費用**: Aurora・RDS・DynamoDB・Athena・Redshift・S3 Tables で、**コンテキストグラフの作成と保存を無償**にした（記事の記述）。問い合わせなど他の費用は記事に書かれていない
- **提供リージョンと料金（[データの置き場所と管理](../architecture/05-data-future.md) §9.1・§9.3 で公式から確認済み）**: 一般提供は 2026-12-01、提供は **us-east-1 / us-west-2 / eu-west-1 だけで東京は無い**（2026-12-01 の発表時点）。料金は **1 agent-unit あたり 0.04 USD**（AWS のデータから作るグラフの作成・保存は無料、最初の 30 日に無料枠あり）
- **実績として挙げた数字**（どれも記事の値）: Amazon の社内版は 1 年以上運用し、900 万超のノード・100 万超のダッシュボードとデータセット、1 日数百万件の問い合わせ。社内テストで適切なダッシュボードを見つける頻度が 40% 向上。BBVA のローン審査の試験では、生データだけのとき正答率 54% が、導入初期で 89%、修正後に最大 97%

**§1〜§3.7 の Glue Data Catalog との関係は、この記事には書かれていない。** ただし [データの置き場所と管理](../architecture/05-data-future.md) が出典に挙げた公式文書（AWS Glue tables and S3 tables - AWS Context）では、**Glue のテーブルが AWS Context の情報源の 1 つ**になっている。
また、AWS Context のプレビュー機能（Snowflake・Databricks のカタログ、メタデータとリネージの自動検出）は、§3.2 の Glue Data Catalog の機能（一般提供）と名前が重なる。AWS Context が Glue の上に乗る形なのか、機能が重なる別のものなのか、全体像は確かめていない（[確認事項一覧](../verification-items.md) の LB-60-10）。文書（Markdown など）は Bedrock ナレッジベース（S3）を経由して取り込む形だ（データの置き場所と管理 §6.1）。

---

## 4. データドリブンな ERP を作る立場からの論点

GrowthNow のアーキテクチャ文書（インフラ構成・データモデル・データの置き場所と管理・AI 駆動開発の将来像）と照らし合わせる。**ここに書く当てはめは筆者の考えで、試していない。**

| # | 記事のポイント | GrowthNow ではどこに当たるか | 論点 |
|---|---|---|---|
| 1 | フォームで項目を揃える（Finance Certification） | [データモデル](../architecture/04-data.md) §3.3 の列を、そのままフォームの項目にする案（列と案の中身は表の下） | フォームの項目名と値の一覧を誰が決めるか。スチュワードを誰にするか（[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) の N14）と同じ論点 |
| 2 | 参照リンクで手順書を指す。本体は Git に置ける | 定義の原本を GitHub に置く案。Glue へは Actions で同期（[インフラ構成](../architecture/03-infrastructure.md) §8.3） | 原本を GitHub に置くかは未決（データの置き場所と管理 §8.1 の N7）。決まれば記事の形と揃う |
| 3 | 見本の SQL（Golden query） | データモデルの「照会の規則」（基準日を付けて読む等）を、見本の SQL にして参照リンクで渡す | 基準日を強制する方法がまだ無い（データの置き場所と管理 §2.2） |
| 4 | **間違えやすいデータにも注意書き** | データ HUB と各アプリに似た名前の表ができる場合は、**写しの側に「正式な値はデータ HUB」と書く**想定 | どの写しに注意書きを付けるかの一覧が無い |
| 5 | 自動検出（数分で反映、クローラ不要） | Aurora の取り込みは**プレビュー**（東京は対象） | 一般提供を待つか、インフラ構成 §8.3 のクローラ案で始めるかは保留（N19）。記事の「数分」は登壇者の説明で、Aurora で同じかは不明 |
| 6 | システムテーブルで「フォームの無い表」を抜く | インフラ構成 §8.4 の点検の段（スキーマ変更を反映する順番。図 A-14）と同じ使い方 | 記事の SQL の例で、そのまま始められそう |
| 7 | AI の回答に根拠を添える | AI 駆動開発の将来像の「読んだ知識の版と未検証事項を残す」と同じ考え | GrowthNow の製品の中の AI にも同じ形を求めるか |
| 8 | 3 つの役割 | 管理者 = アーキテクチャ担当・運用、利用者 = 開発者と Claude Code。スチュワードは**未決**（AI 駆動開発の将来像の N14） | スチュワードが決まらないと Enrich が回らない |
| 9 | カタログはアカウント × リージョン単位 | GrowthNow は 1 つの DB を多数のテナントで共有する。**顧客ごとの用語・指標は製品の中に別に持つ**想定（データの置き場所と管理 §0 の 10） | 記事は「社内の分析」の話で、マルチテナントの製品の話ではない |
| 10 | **AWS Context**（§3.8）: マークダウン・スキルを手で書く代わりに、文脈をグラフにして全エージェントで共有 | 知識（K1〜K8）を Git の Markdown・YAML とスキルで持つ今の形（AI 駆動開発の将来像） | **東京リージョンでは提供されていない**（2026-12-01 の発表時点）。東京の外で扱ってよいかが決まるまで使えない（N9） |
| 11 | Aurora のデータグループ（§3.8・プレビュー） | 1 つの DB を多数のテナントで共有し、**行レベルセキュリティで分ける**仮置き（インフラ構成） | 「データグループ = テナント」の候補になるか。顧客 A だけ昨日の状態に戻す（Q-36）手段の候補にもなる（プレビュー） |
| 12 | Aurora のデータベースブランチング（§3.8・プレビュー） | AI 駆動開発で、Claude Code に動いている DB の形（知識 K8「実物の形」）を見せる場面（AI 駆動開発の将来像） | マスキングを引き継いだ分離コピーなら、顧客のデータを見せずに試せる候補。顧客のデータを開発に使ってよいかは契約の論点 |
| 13 | Aurora と S3 Tables の統合（§3.8・プレビュー） | Aurora から分析基盤への抽出（インフラ構成の線 13、**方式は未決**） | 分析用の写しを作る方式の候補。**データ HUB（唯一の正式データ）を置き換えるものではないと筆者は見ている** |
| 14 | DuckDB を搭載した Athena（§3.8・プレビュー） | 分析基盤の仮置きは S3（Iceberg）+ Redshift Serverless（インフラ構成。DWH・クエリ基盤を何にするかは Q-32） | 製品の中の AI が 1 つの質問で多数のクエリを投げる前提なら、比較の候補に足す。費用は記事の「最大 50% 減」しか無い |

表に入りきらない理由と未確認の点は次のとおりだ。

- **フォームの項目（1）**: 列は置き場所・区分・決める人・履歴・範囲だ。案は [データの置き場所と管理](../architecture/05-data-future.md) §7 の図 A-08（データモデルの 1 行がカタログでどう見えるか）
- **注意書き（4）**: 似た名前の表ができるのは、次の 2 つの場合だ。各アプリにマスタのローカルコピーを持たせる場合（データの置き場所と管理 §2.4 の N6、**未決**）。配信方式の段階 2（[システム構成](../architecture/02-system.md) §3）で別の DB に写す場合
- **AWS Context（10）**: 今の形は、記事が「1 つのエージェント向けに手で書く」と呼ぶやり方に近い。ただし知識は Git で全エージェントが共有し、Actions で検査する。この点は記事の言う手書きと違う
- **東京の外で扱うか（10）**: メタデータや照会を東京の外で扱ってよいかは、まだ決まっていない（N9）。提供リージョンは [データの置き場所と管理](../architecture/05-data-future.md) §9.1
- **文書の取り込み（10）**: [データの置き場所と管理](../architecture/05-data-future.md) §6.1 では S3 → Bedrock ナレッジベース経由で取り込む形だ。**Git から直接つなげるかは未確認**。原本を Git に置く案（N7）と両立するかも確かめる
- **データグループ（11）**: テナントごとの暗号鍵・復元・移動ができる候補になる。顧客 A だけ戻す要求に応えられるのは、個別に復元できる場合だ
- **データグループの未確認（11）**: 記事は 1 クラスタに千個を超えて置けるとだけ書き、上限は書いていない。想定のテナント数との比較と、スキーマを分ける今の設計（データ HUB・販売など）との組み合わせは確かめていない
- **S3 Tables との統合（13）**: データ HUB の置き場所と同期の間隔（データの置き場所と管理 §1.0 の N27）とは別の話で、関わるのは分析用の写しだけだ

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
| 図のアイコン | AWS のアイコンは [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)（2026-07-31 の版）。Claude のロゴは [Simple Icons](https://simpleicons.org/)（v16.41.0、CC0-1.0）。人は自作 | 2026-12-19 |
