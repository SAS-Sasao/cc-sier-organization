# 01 — ビジネスアーキテクチャ（事業の全体・顧客・訴求点と、業務の流れ）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-10 |
| ドキュメント種別 | アーキテクチャ（v0.1 素案） |
| 文書 ID | **AR-01** |
| 領域 | ERP 製品 |
| 段階 | 事前整理 |
| 成果物 | A-2・A-4・A-5・A-9・B-2・B-3 |
| 対象 | GrowthNow の事業の全体（入口の事業と GrowthNow）でどこから収益を取るか、誰に何を訴えるか、業務のどこが減るか |
| 答える問い | 旧 Q-13「既存の 830 社・18 万 Lic は移行対象か、新規開拓か」（D-16 で決定）・**Q-14**「@8,000 円（現状比 20 倍）を正当化する価値は何か」 |
| 数字の出どころ | [プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §1.1（ブループリントの目視書き起こし）。ターゲットと道筋は D-16（2026-12-17 オーナー決定）。DX のレベルは経済産業省・IPA「DX推進指標」のガイダンス（2026 年 8 月） |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [アーキテクチャ全体像](00-overview.md) / [システム構成](02-system.md) / [ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md) / [未決事項台帳](../open-questions.md) |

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
  <rect x="226" y="138" width="284" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="235" y="157" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ビジネスアーキテクチャ</text>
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
  <a href="../basics/60-metadata-hub.html"><title>メタデータハブ入門を開く</title>
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">メタデータハブ入門</text>
  </a>
</svg>

**渡す物**: 要件定義書へ「B-2 業務一覧」「B-3 To-Be 業務フロー」。**この文書で受け持つ成果物**: 「A-2 ターゲット市場・顧客像」「A-4 価格・収益モデルと根拠」「A-5 目標と達成シナリオ」「A-9 マーケティング素案」。

<!-- /diagram:o-01 -->

## 0. 先に結論

| 問い | いま言えること | 言えないこと |
|---|---|---|
| **どこで収益を取るか** | 入口の事業は一回・人月の収益、GrowthNow は月額で積み上がる収益である | 入口の事業の単価・件数と、GrowthNow へ移る割合 |
| **誰に売るか** | **国内の中小企業で、製造・販売が主、DX レベル 3 以下**（D-16） | 条件に合う企業が何社あるか。既存 830 社のうち何社が合うか |
| **何を訴えるか** | **守り**は二重入力と突合を減らすこと、**攻め**は 1 つに持ったデータで決めること（案） | どれも連携層・課金単位・分析基盤の未決に依存する |
| **どこが減るか** | 工程の間の受け渡しを **10 箇所**洗い出した。連携層だけで消せるのは 2 箇所 | **顧客の実業務は 1 社も見ていない。削減時間は 1 件も測っていない** |
| **120 億に届くか** | 一律 @8,000 円なら、既存 18 万ライセンスの **69%（12.5 万）が移れば年 120 億**（ライセンスフィーだけ） | 何割が移るか。120 億が年額か累計か |
| **@8,000 円は見合うか** | 1 社あたり**年 約 1,979 万円**増える（置き換わる他製品の費用は引いていない） | 課金の単位（Q-41） |

- **収益**: 入口の事業は AX コンサルティング・AX マイグレーション・受託開発・SES である。**既存顧客は GrowthNow へ広げ、新規顧客は AX マイグレーション・AX コンサルティングから GrowthNow へつなげる**（D-16）
- **相手**: 年商 20 億円以上が目安である。既存の勤怠・経費・明細の利用企業と、案件で取引のある企業から当たる（最終的なターゲットは図 Y-08）
- **訴求の守り**: 業務を 1 つにして二重入力と突合を減らす。大手 ERP より安い。自社で直せる
- **訴求の攻め**: 受注ごとの人件費込みの利益や資金の見通しを月次を待たずに出し、値決めや人の配置を決められる（案。§3.2）
- **受け渡し**: 10 箇所のうち 9 箇所は人手を想定し、1 箇所は未確認である
- **価格**: 差額を埋めるには、全従業員の工数の 1〜2% の削減か、売上の約 1.0% の利益の改善が要る

**表記**: 決定には決定番号（D-16 等）を付ける。「（案）」と「素案」は執筆者の案でオーナー未確認、「（見立て）」はオーナーの見立てで決定ではない。経緯は[改版履歴](../revision-history.md)、D-16 の原文は[未決事項台帳](../open-questions.md)、確かめていないことは[確認事項一覧](../verification-items.md)にある。

---

## 1. 事業の全体像 — どこで収益を取るか

GrowthNow はアプリケーションだけの事業ではない。**顧客と最初に関係を作る入口の事業**と、**月額で積み上がる GrowthNow** の 2 層で整理する。全体イメージ詳細（図 A-20。[アーキテクチャ全体像](00-overview.md) §1.1）の AX 化・請負・受託・SES の段もここに入る。

**図 Y-06** 事業の全体と、GrowthNow への道筋。左が顧客、右の枠の中が自社の事業。収益の一覧は §1.1、道筋 1〜3 の中身は §1.2 の表

<!-- diagram:y-06 -->

<svg viewBox="0 -28 1084 568" class="fit" data-name="14" role="img" aria-label="事業の全体。左に顧客が 3 つ、右の枠の中に自社の事業。顧客は入口の 4 つの事業か、既存顧客なら直接、GrowthNow へつながる。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aBZ" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bBZ" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="297" y="44" width="786" height="448" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <rect x="756" y="80" width="312" height="330" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <path d="M252 228 L322 228" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M252 349 L322 349" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M322 119 L322 371" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M322 119 L344 119" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M322 203 L344 203" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M322 287 L344 287" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M322 371 L344 371" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M580 119 L756 119" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M580 203 L756 203" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M580 287 L756 287" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aBZ)"/>
  <path d="M18 228 L6 228 L6 22 L912 22 L912 80" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aBZ)"/>
  <path d="M18 124 L6 124" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="310" y="66" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">自社の事業</text>
  <text x="399.6" y="66" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">左の 4 つは一回・人月の収益、右は月額で積み上がる収益</text>
  <text x="18" y="66" text-anchor="start" font-size="14" font-weight="700" fill="var(--info,#4f6fa8)">顧客</text>
  <rect x="18.0" y="80.0" width="234.0" height="88.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M24.0,80.0 V168.0 M246.0,80.0 V168.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <g transform="translate(34.0,114.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><rect x="14.50" y="-3.50" width="10.00" height="10.00" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="19.50" y="5.00" font-size="8.2" font-weight="700" text-anchor="middle" fill="#fff">外</text></g>
  <text x="149" y="102.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存: 勤怠・経費・</text>
  <text x="149" y="120.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">明細の利用企業</text>
  <text x="149" y="137.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">830 社・18 万 Lic と読める</text>
  <text x="149" y="154.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（Q-15）</text>
  <rect x="18.0" y="184.0" width="234.0" height="88.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M24.0,184.0 V272.0 M246.0,184.0 V272.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <g transform="translate(34.0,218.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><rect x="14.50" y="-3.50" width="10.00" height="10.00" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="19.50" y="5.00" font-size="8.2" font-weight="700" text-anchor="middle" fill="#fff">外</text></g>
  <text x="149" y="206.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存: 案件で取引の</text>
  <text x="149" y="224.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ある企業</text>
  <text x="149" y="241.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AX・受託・SES・ERP</text>
  <text x="149" y="258.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">カスタマイズの取引先</text>
  <rect x="18.0" y="288.0" width="234.0" height="122.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M24.0,288.0 V410.0 M246.0,288.0 V410.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <g transform="translate(34.0,339.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><rect x="14.50" y="-3.50" width="10.00" height="10.00" rx="1.5" fill="var(--warn,#b9671a)" stroke="none"/><text x="19.50" y="5.00" font-size="8.2" font-weight="700" text-anchor="middle" fill="#fff">外</text></g>
  <text x="149" y="319" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">新規: DX レベル 3 以下</text>
  <text x="149" y="337" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">の中小企業</text>
  <text x="149" y="354" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製造（生産管理）・販売</text>
  <text x="149" y="371" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">年商 20 億円以上（目安）</text>
  <text x="149" y="388" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">国内（当面）。D-16</text>
  <rect x="344.0" y="88.0" width="236.0" height="62.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="462" y="115" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX コンサルティング</text>
  <text x="462" y="132" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務と AI 活用の支援 / 一回</text>
  <rect x="344.0" y="172.0" width="236.0" height="62.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="462" y="199" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX マイグレーション</text>
  <text x="462" y="216" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">現行レガシーの移行 / 請負</text>
  <rect x="344.0" y="256.0" width="236.0" height="62.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="462" y="274" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受託開発・</text>
  <text x="462" y="292" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ERP カスタマイズ</text>
  <text x="462" y="309" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">他新規開発・AI 受託 / 請負</text>
  <rect x="344.0" y="340.0" width="236.0" height="62.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="462" y="367" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">SES</text>
  <text x="462" y="384" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要員の提供 / 人月</text>
  <text x="770" y="104" text-anchor="start" font-size="16" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="1054" y="103" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">全業務アプリ + 全データ</text>
  <rect x="770" y="118" width="284" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="144" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ライセンスフィー（月額・継続）</text>
  <text x="912" y="161" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">@8,000 円 / 月の想定。単位は Q-41</text>
  <rect x="770" y="190" width="284" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="216" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">初期移行費用（一回）</text>
  <text x="912" y="233" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">既存データの取り込み・名寄せ</text>
  <rect x="770" y="262" width="284" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="288" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受託追加開発・アドオン（一回）</text>
  <text x="912" y="305" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ユーザー固有のアドオン環境</text>
  <rect x="770" y="334" width="284" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="912" y="360" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">導入・活用の AX コンサル（一回）</text>
  <text x="912" y="377" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製品の「コンサル不要」と逆向き §1.3</text>
  <text x="668" y="111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">道筋 2 導入へつなぐ</text>
  <text x="668" y="195" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">道筋 1 移行先に提案</text>
  <text x="668" y="279" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">将来の移行（素案）</text>
  <text x="520" y="17" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">道筋 3 既存顧客は GrowthNow へ広げる（アップセルなど。§1.2）</text>
  <rect x="312" y="430" width="756" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="318.0" y="443.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(321.1,446.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="704" y="450" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発（Claude Code）</text>
  <text x="704" y="467" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自社の開発力。受託・移行・GrowthNow の開発の原価を下げる（置き場所は案）</text>
  <text x="10" y="520" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="506.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,506.0 V526.0 M70.0,506.0 V526.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">社外（顧客）</text>
  <rect x="172.0" y="506.0" width="26.0" height="20.0" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="204" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">入口の事業</text>
  <path d="M282.0 516 L316.0 516" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aBZ)"/>
  <text x="322" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">つながり。道筋 1〜3 は決定（D-16）</text>
  <path d="M551.6800000000001 516 L585.6800000000001 516" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aBZ)"/>
  <text x="591.68" y="520" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">素案</text>
</svg>

<!-- /diagram:y-06 -->

### 1.1 事業ごとの収益の取り方

| 事業 | 何を売るか | 収益の形 | GrowthNow とのつながり |
|---|---|---|---|
| **GrowthNow ライセンス** | 全業務アプリ + 全データの保有 | **月額・継続**（@8,000 円 / 月の想定。Q-41: 課金単位） | 本体 |
| 初期移行費用 | 現行システムからの取り込み・名寄せ | 一回 | 導入のたびに発生。請負の AX マイグレーションからも発生する（表の下） |
| 受託追加開発 | 個社向けのアドオン | 一回 | 導入後の拡張。請負の他新規開発からも発生する（表の下） |
| GrowthNow 導入・活用の AX コンサル | 導入と活用の支援 | 一回 | 導入後。入口の AX コンサルティングとの分け方は §1.3（案） |
| **AX コンサルティング** | 業務と AI 活用の支援 | 一回（コンサルフィー） | **入口**。GrowthNow の導入につなげる（D-16） |
| **AX マイグレーション** | 現行レガシーの移行 | 一回（請負） | **入口**。移行先として GrowthNow を提案する（D-16） |
| 受託開発・ERP カスタマイズ | 他新規開発・AI 受託開発・ERP のカスタマイズ | 一回（請負） | 将来の移行先として GrowthNow（素案） |
| SES | 要員の提供 | 人月 | 業務知識の蓄積（使ってよい範囲は N31: 過去案件の知識を読ませる範囲） |

- 出どころが 2 つある収益は、同じ仕事を、請負の行（AX マイグレーション・受託開発）と収益源の行の両方に足して数えない（[確認事項一覧](../verification-items.md) の AR-01-36。出どころの表は[アーキテクチャ全体像](00-overview.md) §1.3）
  - 初期移行費用は、本体の導入と請負の AX マイグレーションのどちらからも発生する。AX マイグレーションを請負の契約で受けるか、初期移行費用として受けるかは確かめていない
  - 受託追加開発は、導入後のアドオンと請負の他新規開発のどちらからも発生する。他新規開発を請負の契約で受けるか、受託追加開発として受けるかは確かめていない
- 出どころはブループリントと全体イメージ詳細。導入・活用の AX コンサルを入口と導入後に分けたのは執筆者
- AI 駆動開発は収益源ではなく、受託・移行・GrowthNow の開発を安く速くする**原価の側**に置いた（案。外販にするかは未確認）
- **単価・件数・粗利は、どの事業も手元に無い。** ブループリントの数字（6 億・830 社・18 万 Lic）は現状クラウドサービスのもの

### 1.2 GrowthNow へつなげる道筋

道筋は 3 本（D-16）。売り方の言葉は、**アップセル** = いま買っている自社製品の上位・拡張を売る、**置き換え** = 他社製品やレガシーの代わりに入れる、**クロスセル** = 別の製品を合わせて売る、の意味で使う（分け方は案）。

| # | 道筋 | 対象 | 売り方 | 取る収益 |
|---|---|---|---|---|
| 1 | **AX マイグレーション → GrowthNow** | DX レベル 3 以下の企業（§2.5）、案件の取引先 | 移行先として提案する | 移行の請負 → ライセンス + 初期移行費用（移行の受け方は未確認。§1.1） |
| 2 | **AX コンサルティング → GrowthNow** | 同上 | 業務の見直しの結果として導入する | コンサルフィー → ライセンス |
| 3 | **既存顧客 → GrowthNow** | 勤怠・経費・明細の利用企業 | **アップセル**。勤怠・経費・明細 → HCM・会計 → ERP と段階的に広げる（案） | 単価の引き上げ（@400 → @8,000 円）+ 初期移行費用 |
| 3 | 同上 | 案件で取引のある企業 | ERP カスタマイズ・AX の取引先は**置き換え**（案）。SES・ERP と無関係の受託の取引先は**クロスセル**にもなる（見立て） | ライセンス + 初期移行費用 |

- 道筋 1・2 は、**入口の事業で先に売上が立ち、GrowthNow の売上は後から積み上がる**。GrowthNow へ移る割合と時期の実績はまだ無い
- 道筋 3 のうち勤怠・経費・明細の利用企業の分が、§5 の 120 億の計算そのもの。案件の取引先の分は入っていない
- 830 社とはすでに契約があり、勤怠・経費・明細のデータも手元にある。新規より獲得の費用がかからず、データの引き継ぎ（§3.1 の訴求点 2）がそのまま言える。これが道筋 3 の強み（案）
- 830 社の全部が §2.1 の条件に合うわけではない。合う企業には ERP まで、合わない企業には HCM・会計までを提案する分け方が考えられる（案）
- 受託開発・ERP カスタマイズからの移行（図 Y-06 の破線）は、全体イメージ詳細の「将来の移行」の矢印を写した素案

**気をつけること**（案。顧客には確かめていない）

| 売り方 | 気をつけること |
|---|---|
| アップセル | 単価が一度に 20 倍になると移りにくい。段階的に広げるのはこのため。課金をモジュール別にする素案（§6.3）と合う |
| 置き換え | 改修を請けている ERP を置き換えると、その改修の売上は減る |
| クロスセル | SES・受託の窓口は情報システム部門や開発の担当であることが多く、ERP を決める部門とは別。**客先で知った業務やシステムの情報を営業に使うと、契約の守秘義務に触れるおそれがある**（契約は確かめていない。営業での利用は N31: 過去案件の知識を読ませる範囲 の問いに入っておらず、扱いは未決。確認事項一覧の AR-01-39） |

### 1.3 収益の性質と、ぶつかるところ

- **事業の規模（120 億）はライセンスの側で作る**と読める。入口の事業の売上を含むかは未確認（§5）
- 製品の売り文句と収益が逆を向く。「顧客が自分で改修できる」「コンサル不要」を進めるほど、受託追加開発と AX コンサルフィーは減る。どちらを主にするかは経営判断（Q-01: 顧客が改修できる範囲 / Q-06: 「BI 不要」の水準）
- 入口の AX コンサルティング（導入前の業務の見直し）と、製品が目指す「コンサル不要」（導入後の分析・活用）は対象の時期が違う、という読み方はできる（案）

---

## 2. 誰に売るか — 最終的なターゲット

**図 Y-08** 最終的なターゲット。左は条件を入れ子の枠で絞った図で、内側ほど対象が狭い。右は当たり始める 3 つの先で、実線は決定（D-16）の当たり方、破線は売り方が案・見立てで未決であることを示す。どの層も社数は未確認で、実際の振り分けは戦略・体制と IT システムの 2 群の組み合わせで決める（§2.5.4）。

<!-- diagram:y-08 -->

<svg viewBox="0 -28 1084 536" class="fit" data-name="14" role="img" aria-label="最終的なターゲット。左は条件を入れ子の枠で絞った図で、法人 233 万社・企業 163 万社、中小企業・年商 20 億円以上、製造と販売が主、DX レベル 3 以下の順に内側へ。一番内側をレベル 0〜1 と 2〜3 に分ける。右はどこから当たるか。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aY08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bY08" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="0" width="730" height="462" rx="8" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="14" y="40" width="702" height="410" rx="8" fill="var(--bg2)" stroke="var(--muted)"/>
  <rect x="28" y="80" width="674" height="358" rx="8" fill="var(--bg4)" stroke="var(--muted)"/>
  <rect x="42" y="120" width="646" height="306" rx="8" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <path d="M780 96 L716 96" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY08)"/>
  <path d="M780 247 L688 247" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aY08)"/>
  <path d="M780 382 L688 382" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY08)"/>
  <text x="10" y="20" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">法人 233 万社・企業 163 万社</text>
  <text x="718" y="20" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">ブループリントの数字（関係と国内かは未確認）</text>
  <text x="24" y="60" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">中小企業・年商 20 億円以上（目安）</text>
  <text x="704" y="60" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">社数は未確認</text>
  <text x="38" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">製造（生産管理）・販売が主</text>
  <text x="690" y="100" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">社数は未確認</text>
  <text x="54" y="144" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">DX レベル 3 以下 — 狙う顧客（D-16）</text>
  <text x="676" y="144" text-anchor="end" font-size="12" font-weight="400" fill="var(--muted)">レベル 4〜5 は未決（N40）</text>
  <rect x="56" y="160" width="302" height="252" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="207" y="230.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レベル 0〜1</text>
  <text x="207" y="248.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">DX が進んでいない</text>
  <text x="207" y="265.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口: AX コンサルティング・</text>
  <text x="207" y="282.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AX マイグレーション（道筋 1・2）</text>
  <text x="207" y="299.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">訴求: 守り。二重入力と突合を</text>
  <text x="207" y="316.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">減らす（案）</text>
  <text x="207" y="333.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の見直しとシステムの</text>
  <text x="207" y="350.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入れ替えの両方が要る（案）</text>
  <rect x="372" y="160" width="302" height="252" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="523" y="230.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レベル 2〜3</text>
  <text x="523" y="248.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存システムの移行の対象</text>
  <text x="523" y="265.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口: AX マイグレーションか</text>
  <text x="523" y="282.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">直接の導入（どちらかは未確認）</text>
  <text x="523" y="299.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">訴求: 攻め。1 つに持った</text>
  <text x="523" y="316.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データで経営を決める（案）</text>
  <text x="523" y="333.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">部門ごとのシステムの寄せ集めを</text>
  <text x="523" y="350.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 つにまとめる（案）</text>
  <text x="780" y="14" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">どこから当たるか</text>
  <rect x="780.0" y="26.0" width="304.0" height="140.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M786.0,26.0 V166.0 M1078.0,26.0 V166.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="932" y="49" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存: 勤怠・経費・</text>
  <text x="932" y="67" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">明細の利用企業</text>
  <text x="932" y="84" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">830 社・18 万 Lic と読める（Q-15）</text>
  <text x="932" y="101" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アップセル（道筋 3。D-16）</text>
  <text x="932" y="118" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">勤怠・経費・明細 → HCM・会計</text>
  <text x="932" y="135" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ ERP（案）。条件に合わない</text>
  <text x="932" y="152" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企業は HCM・会計まで（案）</text>
  <rect x="780.0" y="178.0" width="304.0" height="138.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M786.0,178.0 V316.0 M1078.0,178.0 V316.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="932" y="208.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存: 案件で取引の</text>
  <text x="932" y="226.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ある企業</text>
  <text x="932" y="243.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ERP カスタマイズ・AX は置き換え（案）</text>
  <text x="932" y="260.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SES・ERP と無関係の受託は</text>
  <text x="932" y="277.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">クロスセルにもなる（見立て）</text>
  <text x="932" y="294.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">数と内訳は未確認</text>
  <rect x="780.0" y="328.0" width="304.0" height="108.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M786.0,328.0 V436.0 M1078.0,328.0 V436.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="932" y="352.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">新規</text>
  <text x="932" y="369.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入口の事業から（道筋 1・2。D-16）</text>
  <text x="932" y="386.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AX マイグレーション・AX コンサル</text>
  <text x="932" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">届け方はマーケティング素案で</text>
  <text x="932" y="420.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決める（A-9）</text>
  <text x="10" y="490" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="476.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,476.0 V496.0 M70.0,476.0 V496.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="490" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">当たり始める先</text>
  <rect x="184.0" y="478" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="216" y="490" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">狙う顧客</text>
  <path d="M282.0 486 L316.0 486" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aY08)"/>
  <text x="322" y="490" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">決定（D-16）の当たり方</text>
  <path d="M475.84000000000003 486 L509.84000000000003 486" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aY08)"/>
  <text x="515.84" y="490" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">売り方が案・見立てで未決</text>
</svg>

<!-- /diagram:y-08 -->

### 2.1 狙う顧客層

条件は D-16。DX の進み具合は §2.5 で判定する。

| 軸 | 条件 | 確かめること |
|---|---|---|
| 地域 | **国内**（当面） | — |
| 規模 | **中小企業**、**年商 20 億円以上**が目安 | 中小企業基本法（第 2 条）の定義は資本金と従業員数で、年商では決まっていない。どちらの物差しで絞るかは未確認 |
| 業種 | **製造（生産管理）・販売**が主 | GrowthNow の ERP 群（販売管理・生産管理・店舗管理。D-09）と合う。製造業の社数と生産の形態は未確認（N36） |
| DX の進み具合 | **DX 推進指標のレベル 3 以下**。0〜1 は DX が進んでいない企業、2〜3 は既存システムの移行の対象 | レベル 4 以上を入れるかと、DX レベルのしきい値は未決（N40） |

### 2.2 既存顧客への当て方

| 既存顧客 | 当て方 | 確かめること |
|---|---|---|
| **勤怠・経費・明細の利用企業**（現状クラウドサービスの 830 社・18 万 Lic と読める） | 道筋 3 のアップセル（§1.2） | 現状クラウドサービスの正体（Q-15）。830 社のうち §2.1 の条件に合う社数。いま販売・生産・会計を何で運用しているか |
| **案件で取引のある企業**（AX・受託・SES・ERP カスタマイズの取引先。数は未確認） | 置き換え・クロスセル（§1.2）。レガシーを抱えていれば道筋 1・2 の入口から入る（案） | 取引先の数と内訳 |

### 2.3 新規顧客の獲得

- 入口は道筋 1・2。DX レベル 0〜1 の企業には、いきなり ERP を入れ替えるのではなく、レガシーの移行や業務の見直しを先に請けて関係を作る（案）
- 届け方（直販・販売パートナー・展示会・Web など）は、企画の成果物「マーケティング素案」（A-9）で決める
- 市場の大きさはブループリントの法人 233 万社・企業 163 万社まで。**§2.1 の条件で絞った社数は無い**

### 2.4 まだ数字が無いもの

| 要るもの | 何に使うか | 取り方 |
|---|---|---|
| §2.1 の条件に合う国内の企業数 | 市場の大きさ（企画の成果物「ターゲット市場・顧客像」） | 公的統計（経済センサス等）や企業データベース。**どれを使えるかは未確認** |
| 既存 830 社の業種・規模の内訳 | 道筋 3 の対象の数 | 現状クラウドサービスの契約データ（§2.1 の製造業の内訳と同じ。N36） |
| 案件の取引先の数と内訳 | 道筋 1・2、置き換え・クロスセルの対象の数 | 社内の案件の記録 |
| 入口の事業の単価・件数と、GrowthNow へ移る割合 | 120 億の道筋を入口の側から組む（企画の成果物「目標と達成シナリオ」） | 過去の案件の実績、または仮置き |
| 顧客ごとの DX レベル | 入口の振り分け（§2.5） | ヒアリング。既存顧客は案件の担当から聞く（案） |

### 2.5 DX レベルの判定 — DX 推進指標で測る

物差しは、経済産業省と情報処理推進機構（IPA）の「DX 推進指標」（2026 年 2 月改訂）。**顧客の成熟度レベルをヒアリングで聞き取り、そのレベルで判定する。** 出典は [「DX推進指標」のガイダンス](https://www.meti.go.jp/policy/it_policy/investment/dx-suishin-guidance.pdf)（2026 年 8 月、84 ページ。以下「ガイダンス」）。本節のページ番号は PDF のページ番号（下端に印刷されたページ番号より 1 大きい）。

**図 Y-07** DX レベルの判定と入口への振り分け（案）。上の段が成熟度レベル 0〜5 で、レベル 3 以下が狙う範囲である。下の流れは、戦略・体制と IT システムの 2 群のレベルで 4 つの入口に分ける。データと人材の設問の使い方は §2.5.3 の表にある。

<!-- diagram:y-07 -->

<svg viewBox="0 -28 1084 654" class="fit" data-name="14" role="img" aria-label="DX レベルの判定と入口への振り分けの案。上は成熟度レベル 0〜5 の段で、レベル 3 以下が狙う範囲、4 と 5 を入れるかは未決。下は判断の流れで、戦略・体制と IT システムの 2 群のレベルで 4 つの入口に分ける。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aY07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bY07" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="140" width="354.4" height="26" rx="4" fill="color-mix(in srgb,var(--warn) 16%,var(--bg3))" stroke="var(--muted)"/>
  <rect x="364.8" y="140" width="354.4" height="26" rx="4" fill="color-mix(in srgb,var(--ok,#3b7d56) 16%,var(--bg3))" stroke="var(--muted)"/>
  <rect x="729.6" y="140" width="354.4" height="26" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <path d="M18 373 L34 373" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M210 373 L233 373" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M383 373 L430 373" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M308 404 L308 462" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aY07)"/>
  <path d="M490 345 L490 290 L564 290" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M490 401 L490 456 L564 456" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M684 290 L698 290 L698 253 L748 253" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M684 290 L698 290 L698 327 L748 327" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M684 456 L698 456 L698 419 L748 419" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <path d="M684 456 L698 456 L698 493 L748 493" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aY07)"/>
  <text x="0" y="16" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">成熟度レベル（全設問に共通の考え方）と、狙う範囲</text>
  <rect x="0" y="84" width="172" height="50" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="86" y="105" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レベル 0</text>
  <text x="86" y="122" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未着手</text>
  <rect x="182.4" y="74" width="172" height="60" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="268.4" y="100" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レベル 1</text>
  <text x="268.4" y="117" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">一部の部門で散発的</text>
  <rect x="364.8" y="64" width="172" height="70" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="450.8" y="95" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レベル 2</text>
  <text x="450.8" y="112" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社戦略・一部の部門</text>
  <rect x="547.2" y="54" width="172" height="80" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="633.2" y="90" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レベル 3</text>
  <text x="633.2" y="107" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社戦略・各部門</text>
  <rect x="729.6" y="44" width="172" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="815.6" y="85" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レベル 4</text>
  <text x="815.6" y="102" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">不断の見直し・部門横断</text>
  <rect x="912" y="34" width="172" height="100" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="998" y="80" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レベル 5</text>
  <text x="998" y="97" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社会価値を創出</text>
  <text x="177.2" y="158" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">DX が進んでいない</text>
  <text x="542" y="158" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存システムの移行の対象（オーナー決定 12/18）</text>
  <text x="906.8" y="158" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">狙う範囲に入れるかは未決（N40）</text>
  <text x="0" y="204" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">2 群のレベルで、入口へ振り分ける（群への当て方と振り分けは案）</text>
  <rect x="748" y="222" width="336" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="916" y="240.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX コンサル → AX マイグレーション</text>
  <text x="916" y="257.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">経営の DX が未着手で、システムも足かせ</text>
  <text x="916" y="274.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の見直しから入る</text>
  <rect x="748" y="296" width="336" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="916" y="314.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX マイグレーション（道筋 1）</text>
  <text x="916" y="331.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社戦略はあるが、システムが足かせ</text>
  <text x="916" y="348.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">移行先として GrowthNow</text>
  <rect x="748" y="388" width="336" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="916" y="406.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX コンサルティング（道筋 2）</text>
  <text x="916" y="423.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IT の方針はあるが、DX 戦略が不明確</text>
  <text x="916" y="440.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の見直しから GrowthNow へ</text>
  <rect x="748" y="462" width="336" height="62" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="916" y="480.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">既存システムの移行</text>
  <text x="916" y="497.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">戦略もシステムもあるが部門ごとの寄せ集め</text>
  <text x="916" y="514.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">GrowthNow へ移す（オーナー決定 12/18）</text>
  <circle cx="10" cy="373" r="8" fill="var(--text)"/>
  <rect x="34" y="333" width="176" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="122" y="351.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">2 群のレベルを</text>
  <text x="122" y="369.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">聞き取る</text>
  <text x="122" y="386.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">戦略・体制: 4・10・17</text>
  <text x="122" y="403.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">IT: 23・24・25</text>
  <path d="M308 342 L383 373 L308 404 L233 373 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="308" y="377.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">2 群とも 3 以下</text>
  <path d="M490 345 L550 373 L490 401 L430 373 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="490" y="377.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">IT が 0〜1</text>
  <path d="M624 262 L684 290 L624 318 L564 290 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="624" y="294.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">戦略が 0〜1</text>
  <path d="M624 428 L684 456 L624 484 L564 456 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="624" y="460.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">戦略が 0〜1</text>
  <rect x="208" y="462" width="200" height="62" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="308" y="480" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">狙う範囲に</text>
  <text x="308" y="498" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入れるかは未決</text>
  <text x="308" y="515" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">どちらかが 4 以上。N40</text>
  <text x="406.5" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="316" y="437" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="498" y="283" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="498" y="449" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="706" y="246" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="706" y="343" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="706" y="412" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">はい</text>
  <text x="706" y="509" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">いいえ</text>
  <text x="10" y="558" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="554" r="8" fill="var(--text)"/>
  <text x="74" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <path d="M142.0 545 L156.0 554 L142.0 563 L128.0 554 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="162" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">分かれ道</text>
  <rect x="228.0" y="546" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="260" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">狙う範囲（レベル 3 以下。D-16）</text>
  <rect x="470.72" y="546" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="502.72" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">入れるかは未決</text>
  <path d="M604.72 554 L638.72 554" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aY07)"/>
  <text x="644.72" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">振り分けの流れ（案）</text>
  <path d="M782.72 554 L816.72 554" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aY07)"/>
  <text x="822.72" y="558" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決の側</text>
  <text x="0" y="596" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">レベルの定義は「DX推進指標」のガイダンス（経済産業省・IPA、2026 年 8 月）PDF の p.18。</text>
  <text x="0" y="614" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">設問の絞り込み・群の分け方・振り分けは案で、オーナー未確認。群のレベルを決めるしきい値は未決（N40）。</text>
</svg>

<!-- /diagram:y-07 -->

#### 2.5.1 DX 推進指標の作り

経営者と社内の関係者が DX の現状と課題を共有するための**自己診断の指標**で、規模・業種を問わず全事業者が対象（p.4・p.6・p.9）。デジタルガバナンス・コード 3.0 の 5 つの柱ごとに設問があり、「望ましい方向性」に基づく **35 問**（設問 1〜35）を**成熟度レベル 0〜5 で答える**（p.13・p.17。35 問は p.24〜p.79 で数えた）。

<details>
<summary>指標の構成・提出の利点の詳細</summary>

| 項目 | 中身（ガイダンスの記載） |
|---|---|
| 5 つの柱 | 1 経営ビジョン・ビジネスモデル / 2 DX 戦略 / 3 DX 戦略の推進（3-1 組織づくり・3-2 デジタル人材・3-3 IT システム・サイバーセキュリティ）/ 4 成果指標と見直し / 5 ステークホルダーとの対話（p.13） |
| 設問の種類 | 定性指標が 2 種類。「認定基準」に基づく設問（している／していない。DX 認定を取っていない事業者は回答必須）と、「望ましい方向性」に基づく設問（レベル 0〜5）。ほかに定量指標（任意）（p.13・p.16・p.17・p.19） |
| 提出すると | IPA に提出すると、全国や業界内での位置づけが分かるベンチマークレポートを受け取れる。提出した中小企業者は、設備投資等の資金について日本政策金融公庫から基準利率より 0.2% 低い利率で融資を受けられる（p.8・p.9） |

</details>

#### 2.5.2 成熟度レベル

全設問に共通の考え方（p.18）を、全社戦略の有無と広がりで 3 段にまとめる（**まとめ方は案**。段の文言は p.18 から取った）。

| レベル | 考え方（p.18） | GrowthNow から見た読み（案） |
|---|---|---|
| 0 未着手 / 1 一部の部門での散発的実施 | 全社戦略が無いか明確でない（段のまとめは案） | **DX が進んでいない**。業務の見直しとシステムの入れ替えの両方が要る |
| 2 全社戦略に基づく一部の部門での戦略的実施 / 3 全社戦略に基づく各部門での実施 | 全社戦略はあるが、各部門の取組をまとめたもの | 部門ごとのシステムの寄せ集めが残りやすく、**既存システムを GrowthNow へ移す**余地がある（訴求点 1 の「1 つにまとめる」が効く） |
| 4 全社戦略に基づく不断の見直し・部門横断的な実施 / 5 個社の取組を超え、社会価値を創出している | 全社戦略が浸透し、不断に見直し、部門横断で実施。5 は個社を超えた取組 | 全社最適がすでに進んでいる |

回答の決まり（p.20・p.21）: 要件を**全て**満たすレベルを選ぶ。部門が無い中堅・中小企業は「部門」を役割・チームに読み替えてよい。

#### 2.5.3 ヒアリングで聞く設問（案）

35 問を全部聞くのは商談の場では多いため、GrowthNow と道筋の判断に効く 9 問に絞る（**絞り込みは案**）。設問の文はガイダンス p.24〜p.79 の要旨。

| 群 | 設問 | 要旨 | 何に使うか |
|---|---|---|---|
| 戦略・体制 | 4 / 10 / 17 | 経営者自らが DX 戦略を構築しているか / 全社を巻き込む推進体制があるか / 推進の責任者が組織上に位置づけられ任命されているか | 道筋 2（AX コンサルティング）の要否。商談で誰と話すか |
| IT システム | 23 / 24 / 25 | 情報資産の現状を分析・評価しているか / 技術的負債を生まない全社戦略と対策があるか / 既存の IT システムとデータが新しい技術と短期間に連携できているか | 道筋 1（AX マイグレーション）の要否。GrowthNow の連携・AI の訴求 |
| データ | 5 / 6 | データマネジメントの全社戦略があるか / 経営陣がデータを資産と認識し活用しているか | §3 の訴求点の選び方（守りか攻めか） |
| 人材 | 22 | DX を推進する人材のスキルと量が明確で、確保しているか | 伴走（§3.1 の訴求点 7）の重み |

定量指標（任意）のうち、データ鮮度・決算処理スピード・業務プロセスのデジタル化率は、§4 の削減と §3 の訴求点の根拠に使える（p.19）。

<details>
<summary>採らなかった設問と理由（案）</summary>

| 設問 | 中身 | 採らなかった理由 |
|---|---|---|
| 1〜3・8・9 | 企業間連携、社会課題、ビジネスモデルの変革 | 経営ビジョン・事業の変革の設問で、入口の振り分けに直接は効かない |
| 7 | サプライチェーン内の取引先とのデータ連携 | ERP に効くが、法令・ガイドラインに基づく方針の有無を問う設問。入れるかは N40 で決める |
| 11〜16・18・19 | 外部リソース、役割と権限、投資・予算、マインドセット等 | 体制は 10・17 で代表させた。15（DX の予算を IT の保守予算と別に管理しているか）は投資の余力に効く可能性があり、入れるかは N40 で決める |
| 20・21 | スキルの明確化、リテラシー教育 | 人材は 22 で代表させた |
| 26〜29 | サイバーセキュリティ | 入口の振り分けには使わない |
| 30・31 | 成果指標の設定と評価、取締役会のモニタリング | 導入後の評価に効く。31 は取締役会設置会社が前提 |
| 32〜35 | 対外発信・開示 | 中小企業の商談では聞きにくいと考える（未確認） |

</details>

#### 2.5.4 判定と、入口への振り分け

**レベル 3 以下を狙う範囲とし、レベル 2〜3 も既存システムの移行の対象とする**（D-16）。群に当てはめ、**戦略・体制と IT システムの 2 つの群がどちらもレベル 3 以下の企業を狙う範囲とする**（群への当て方と振り分けは案）。

| 戦略・体制（4・10・17） | IT システム（23・24・25） | 読み | 入口 |
|---|---|---|---|
| 0〜1 | 0〜1 | 経営の DX が始まっておらず、システムも足かせ | AX コンサルティング → AX マイグレーション |
| 2〜3 | 0〜1 | 全社戦略はあるが、システムが足かせ | AX マイグレーション（道筋 1） |
| 0〜1 | 2〜3 | IT の方針はあるが、DX 戦略・推進体制が明確でない | AX コンサルティング（道筋 2） |
| 2〜3 | 2〜3 | 戦略もシステムもあるが、部門ごとの寄せ集め | **既存システムの移行**で GrowthNow へ（D-16）。道筋 1 に含めて請けるか、直接の導入として受けるかは未確認 |
| どちらかが 4 以上 | — | 少なくとも片方の群で全社最適が進んでいる | 狙う範囲に入れるかは未決（N40） |

- 既存顧客にも同じヒアリングを当て、売り方の順と入口の事業を挟むかの判断に使う（案）
- 聞くのは**顧客の自己申告**で、IPA への提出とは別。提出済みなら結果とベンチマークレポートを見せてもらう（案）
- AX コンサルティングの中で自己診断と提出を支援すれば、顧客はベンチマークと融資の金利の優遇を受けられる可能性がある。訴求に使える（案。融資の条件は公庫の側で確かめていない）
- **しきい値（群の何問がそのレベルなら群のレベルとするか）、群の分け方、レベル 4 以上の扱い、ヒアリングの担い手は未決**（N40）

---

## 3. 何を訴えるか — アプリケーションの訴求点

§2 の顧客（DX レベル 3 以下の、製造・販売の中小企業）に向けた訴求点の素案。**どれも裏付けの途中**で、表の右の列が埋まるまでは言い切れない。訴求点は守りと攻めに分ける。

| | 守り — 減らす | 攻め — データで決める |
|---|---|---|
| 言うこと | 二重入力・突合・費用が減る | 経営と現場の判断が、数字に基づいて早くできる |
| 効く顧客（案） | DX レベル 0〜1。まず手作業を減らしたい企業 | DX レベル 2〜3。部門ごとの数字をつないで使いたい企業（設問 6: データ活用） |
| 測り方 | 削減時間・削減費用（§4・§6） | 判断の速さと利益の改善（金額に直していない） |

### 3.1 守り — 減らす

| # | 訴求点 | 誰に効くか | 裏付け（いまの状態） |
|---|---|---|---|
| 1 | **販売・生産から勤怠・給与・会計までを 1 つにする**。二重入力と突合が減る | 業務ごとに別のシステムや表計算を使う企業 | §4 の 10 箇所のうち 7 箇所が連携層を前提にし、連携層は未実装。会計を中に持つかは Q-39 |
| 2 | **いまの勤怠・経費・明細のデータをそのまま引き継げる** | 既存の利用企業 | 移行機能の設計が無い。範囲は未決 |
| 3 | **大手の ERP より安い**（@8,000 円 / 月。ブループリントは D365 BC を @20,000 円と記載） | ERP の費用で導入をあきらめていた企業 | 課金単位が未決（Q-41）で、比べる単位が揃っていない（§6.3。[ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md)） |
| 4 | **自社で画面や項目を直せる**（キントーン化。D-02） | 業務の変化が速い企業 | 直せる範囲が未決（Q-01） |
| 5 | **BI ツールやコンサルなしで経営の数字が見える** | 月次の集計を手でまとめている企業 | 指標定義を誰が持つか（Q-06）、分析基盤（Q-32）が未決 |
| 6 | **AI を業務の中で使える**（製品の中の AI は Claude Code と Claude に寄せる。D-11） | 人手が足りない企業 | 呼ぶ経路とカスタマイズの形は未決 |
| 7 | **移行から導入・定着まで同じ会社が伴走する** | DX の担当者がいない企業 | 体制と提供できる件数は未確認 |

### 3.2 攻め — データで経営を決める

「データドリブン」を言葉で言うのではなく、**販売・生産と勤怠・給与・会計を 1 つに持つから決められること**を挙げる（どれも案）。

| # | 決められること | 使うデータ | 前提（未決・未確認） |
|---|---|---|---|
| A1 | **受注・製品・顧客ごとの、人件費まで含めた利益** → 値決め、採算の悪い受注の見直し | 受注・出荷、製造指図・実績、作業時間（勤怠）、賃率（給与） | 勤怠の打刻を受注・製造指図の単位で取れるかは未確認。原価計算の方式は未決 |
| A2 | **受注見込みから先の人員・残業・外注** → 人の配置、外注や採用の前倒し | 受注残・見込み、生産計画、勤怠の稼働と残業 | 見込みの入力を営業が続けるかは未確認 |
| A3 | **資金の見通し** → 仕入れの時期、資金の手当て | 売掛・買掛、給与・賞与の支払、経費 | 会計を中に持つか（Q-39） |
| A4 | **月次を待たずに損益の見込み** → 月の途中で手を打つ | 上の全部を日次で集計 | 分析基盤（Q-32）、指標定義（Q-06） |
| A5 | **AI による気づきと試算** → 粗利率の急な低下に早く気づく、「単価を上げたら」の試算 | 上の全部 | 製品の中の AI の呼び方とカスタマイズの形は未決 |

- **A1 が一番 GrowthNow らしい**（案）。販売・生産の ERP と勤怠・給与が別の製品だと、人件費は部門ごとの按分になりやすく、受注ごとには出しにくい
- 金額に直すなら利益の改善で見る。§6.1 の差額（1 社あたり年 約 1,979 万円）を攻めだけで埋めるには、年商 20 億円の企業で**利益を売上の約 1.0% 改善する必要がある**
- この 1.0% は損益分岐の目安で、効果の見込みではない。217 Lic（ブループリントの 1 社平均）と年商 20 億円を同じ 1 社に当てた仮定である
- データが 1 つに揃う（守り）までは攻めは出せない。AX コンサルティングで攻めの姿を先に描き、守りの移行の範囲を決める当て方が考えられる（案）

### 3.3 競合に対して言える条件

**「全データ保有」「データドリブン」という言葉だけでは、競合も同じことを言っているため訴求にならない。** 言える条件は次の 3 つ（ERP 入門「世の中の ERP と GrowthNow の差別化」§4.6 の提案で、決定ではない）。

| # | 条件 | 売上のどこに効くか |
|---|---|---|
| 1 | 既存 830 社に届くこと（すでに取引がある） | §5 の移行率そのもの |
| 2 | 安く届けられること（運用費が単価に収まることが前提。イベント配信基盤の運用費は未決。Q-34） | 新規獲得 |
| 3 | 販売・生産から日本の勤怠・給与まで 1 つで持つこと。攻めの A1 の根拠にもなる | §4 の箇所 8（給与 → 仕訳）が繋がって初めて言える |

---

## 4. 業務の流れと、人手が挟まっていると想定した箇所

**3 本の流れを追い、工程の間で人が繋いでいると想定した箇所に番号を打った。** 3 本は、モノとカネ（受注から月次締めまで）、ヒト（入社から人件費の計上まで）、経営（締めから判断まで）。経営の流れは、モノとカネの流れの終わりの月次締めから始まる。

**図 Y-05** 業務の流れと、人が受け渡す 10 箇所が GrowthNow でどう変わるか。上が業務の流れ、下が人手の型ごとの「いま」と「入れた後」。消すのに要る決定は §4.1 の表

<!-- diagram:y-05 -->

<svg viewBox="0 -28 1084 906" class="fit" data-name="14" data-min="8.2" role="img" aria-label="業務の流れと、工程の間の 10 箇所の人手が GrowthNow でどう変わるか。上は業務の流れで、線の番号が受け渡しの箇所。下は人手の型ごとに、いまと、GrowthNow を入れた後と、変わること。いまは想定で、7 番は未確認。連携はまだ作っていない。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aHO" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bHO" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="22" y="0" width="1062" height="46" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="22" y="0" width="80" height="46" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="46" width="1062" height="50" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="46" width="80" height="50" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="96" width="1062" height="50" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="22" y="96" width="80" height="50" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="146" width="1062" height="50" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="146" width="80" height="50" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="196" width="1062" height="96" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="22" y="196" width="80" height="96" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="292" width="1062" height="50" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="292" width="80" height="50" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="342" width="1062" height="46" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="22" y="342" width="80" height="46" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="388" width="1062" height="46" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="22" y="388" width="80" height="46" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="0" width="22" height="96" fill="color-mix(in srgb,var(--text) 16%,var(--bg3))" stroke="var(--border)"/>
  <rect x="0" y="96" width="22" height="196" fill="color-mix(in srgb,var(--text) 16%,var(--bg3))" stroke="var(--border)"/>
  <rect x="0" y="292" width="22" height="142" fill="color-mix(in srgb,var(--text) 16%,var(--bg3))" stroke="var(--border)"/>
  <rect x="226" y="474" width="296" height="26" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="548" y="474" width="536" height="26" rx="4" fill="color-mix(in srgb,var(--accent) 16%,var(--bg3))" stroke="none"/>
  <rect x="0" y="506" width="522" height="120" rx="4" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="548" y="506" width="536" height="120" rx="4" fill="color-mix(in srgb,var(--accent) 7%,var(--bg2))" stroke="var(--accent)"/>
  <rect x="0" y="506" width="5" height="120" rx="4" fill="var(--ng)" stroke="none"/>
  <rect x="0" y="632" width="522" height="64" rx="4" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="548" y="632" width="536" height="64" rx="4" fill="color-mix(in srgb,var(--accent) 7%,var(--bg2))" stroke="var(--accent)"/>
  <rect x="0" y="632" width="5" height="64" rx="4" fill="var(--warn)" stroke="none"/>
  <rect x="0" y="702" width="522" height="64" rx="4" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="548" y="702" width="536" height="64" rx="4" fill="color-mix(in srgb,var(--accent) 7%,var(--bg2))" stroke="var(--accent)"/>
  <rect x="0" y="702" width="5" height="64" rx="4" fill="var(--accent2)" stroke="none"/>
  <rect x="0" y="772" width="522" height="46" rx="4" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="548" y="772" width="536" height="46" rx="4" fill="color-mix(in srgb,var(--accent) 7%,var(--bg2))" stroke="var(--accent)"/>
  <rect x="0" y="772" width="5" height="46" rx="4" fill="var(--accent)" stroke="none"/>
  <rect x="0" y="824" width="522" height="46" rx="4" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="548" y="824" width="536" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <rect x="0" y="824" width="5" height="46" rx="4" fill="var(--muted)" stroke="none"/>
  <path d="M228 121 L240 121 L240 171 L256 171" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M346 171 L358 171 L358 121 L374 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M464 121 L492 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M582 121 L594 121 L594 220 L610 220" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M700 220 L728 220" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M346 411 L358 411 L358 365 L374 365" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M464 365 L476 365 L476 317 L492 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M582 317 L594 317 L594 268 L610 268" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M818 220 L830 220 L830 71 L846 71" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M936 71 L948 71 L948 23 L964 23" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M126 121 L138 121" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M242 411 L256 411" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M1054 23 L1063 23" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M700 268 L717 268" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M522 566 L548 566" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M522 664 L548 664" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M522 734 L548 734" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <path d="M522 795 L548 795" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aHO)"/>
  <text x="31" y="28" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">経営</text>
  <text x="31" y="76" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">経営企画</text>
  <text x="31" y="126" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="31" y="176" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="31" y="249" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="31" y="322" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">給与管理</text>
  <text x="31" y="370" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">労務管理</text>
  <text x="31" y="416" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人事</text>
  <text x="11" y="45" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">経</text>
  <text x="11" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">営</text>
  <text x="11" y="168.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">モ</text>
  <text x="11" y="183.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ノ</text>
  <text x="11" y="198.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">と</text>
  <text x="11" y="213.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">カ</text>
  <text x="11" y="228.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ネ</text>
  <text x="11" y="360" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ヒ</text>
  <text x="11" y="375" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">ト</text>
  <rect x="138" y="101" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="183" y="125.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">見積・受注</text>
  <rect x="256" y="151" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="301" y="166.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">製造指示・</text>
  <text x="301" y="184.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">在庫引当</text>
  <rect x="374" y="101" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="419" y="125.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">出荷</text>
  <rect x="492" y="101" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="537" y="116.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">請求・</text>
  <text x="537" y="134.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入金消込</text>
  <rect x="610" y="200" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="655" y="224.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳計上</text>
  <rect x="728" y="200" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="773" y="224.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">月次締め</text>
  <rect x="846" y="51" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="891" y="66.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">経営レポート</text>
  <text x="891" y="84.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">作成</text>
  <rect x="964" y="3" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1009" y="27.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">意思決定</text>
  <rect x="256" y="391" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="301" y="415.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">入社・異動</text>
  <rect x="374" y="345" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="419" y="369.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠</text>
  <rect x="492" y="297" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="537" y="321.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">給与計算</text>
  <rect x="610" y="248" width="90" height="40" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="655" y="263.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳計上</text>
  <text x="655" y="281.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">（人件費）</text>
  <circle cx="240" cy="146" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="240" y="150.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">1</text>
  <circle cx="358" cy="146" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="358" y="150.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">2</text>
  <circle cx="477" cy="105" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="477" y="109.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">3</text>
  <circle cx="594" cy="170.5" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="594" y="174.8" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">4</text>
  <circle cx="713" cy="204" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="713" y="208.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">5</text>
  <circle cx="358" cy="388" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="358" y="392.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">6</text>
  <circle cx="476" cy="341" r="11" fill="var(--bg2)" stroke="var(--muted)" stroke-width="2.6"/>
  <text x="476" y="345.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">7</text>
  <circle cx="594" cy="292.5" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="594" y="296.8" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">8</text>
  <circle cx="830" cy="145.5" r="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="830" y="149.8" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">9</text>
  <circle cx="948" cy="47" r="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="948" y="51.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">10</text>
  <circle cx="118" cy="121" r="8" fill="var(--text)"/>
  <circle cx="234" cy="411" r="8" fill="var(--text)"/>
  <circle cx="1072" cy="23" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="1072" cy="23" r="5" fill="var(--text)"/>
  <circle cx="726" cy="268" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="726" cy="268" r="5" fill="var(--text)"/>
  <text x="10" y="456" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="452" r="8" fill="var(--text)"/>
  <text x="74" y="456" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">始まり</text>
  <circle cx="137.0" cy="452" r="9" fill="var(--bg2)" stroke="var(--text)" stroke-width="1.6"/><circle cx="137.0" cy="452" r="5" fill="var(--text)"/>
  <text x="152" y="456" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">終わり</text>
  <text x="210" y="456" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">番号は人の手でつないでいると想定した箇所（7 は未確認）。下の帯の番号と対になる</text>
  <text x="10" y="492" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">人手の型</text>
  <text x="236" y="492" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">いま（想定）</text>
  <text x="558" y="492" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">GrowthNow を入れた後（連携は未実装）</text>
  <text x="870" y="492" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">変わること</text>
  <text x="14" y="563" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">二重入力</text>
  <text x="14" y="580" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">同じ内容を別のシステムへ打ち直す</text>
  <circle cx="238" cy="524" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="238" y="528.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">1</text>
  <text x="256" y="528.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">受注の内容を生産側へ打ち直す</text>
  <text x="562" y="528.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">受注の確定で、製造指示へ自動で連携</text>
  <circle cx="238" cy="552" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="238" y="556.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">3</text>
  <text x="256" y="556.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">出荷の実績を請求へ転記。分納は手で按分</text>
  <text x="562" y="556.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">出荷明細の ID で、請求へそのまま連結</text>
  <circle cx="238" cy="580" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="238" y="584.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">4</text>
  <text x="256" y="584.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">売上・入金を会計へ CSV 取込か手入力</text>
  <text x="562" y="584.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">仕訳ゲートウェイが自動で起票</text>
  <circle cx="238" cy="608" r="11" fill="var(--bg2)" stroke="var(--ng)" stroke-width="2.6"/>
  <text x="238" y="612.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">8</text>
  <text x="256" y="612.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">給与の結果を部門別に集計して会計へ入力</text>
  <text x="562" y="612.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">人件費の仕訳を自動で起票（最初の連携候補）</text>
  <text x="870" y="562" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent)">打ち直しと転記が、</text>
  <text x="870" y="580" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent)">自動の連携に変わる</text>
  <text x="14" y="661" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">突合・確認</text>
  <text x="14" y="678" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">システムの間で数字や状況を合わせる</text>
  <circle cx="238" cy="650" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="238" y="654.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">2</text>
  <text x="256" y="654.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">在庫と製造の進みを電話・Excel で確認</text>
  <text x="562" y="654.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">在庫を共通基盤に 1 つ持ち、販売からも直接見る</text>
  <circle cx="238" cy="678" r="11" fill="var(--bg2)" stroke="var(--warn)" stroke-width="2.6"/>
  <text x="238" y="682.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">5</text>
  <text x="256" y="682.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">販売と会計の数字を月末に突き合わせる</text>
  <text x="562" y="682.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">仕訳から元の伝票まで ID でたどれる</text>
  <text x="870" y="660" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent)">電話や突き合わせでなく、</text>
  <text x="870" y="678" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent)">データを直接見て確かめる</text>
  <text x="14" y="731" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">集計・待ち</text>
  <text x="14" y="748" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">集めて揃えるまで見えない</text>
  <circle cx="238" cy="720" r="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="238" y="724.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">9</text>
  <text x="256" y="724.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">各システムから抽出し、Excel で集計</text>
  <text x="562" y="724.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">データが 1 箇所に揃い、組み込みの分析で出る</text>
  <circle cx="238" cy="748" r="11" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="238" y="752.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">10</text>
  <text x="256" y="752.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">指標の定義が人で違い、数字の説明に時間</text>
  <text x="562" y="752.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">指標の定義を製品が持つ（水準は未決。Q-06）</text>
  <text x="870" y="730" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent)">集めて待つのでなく、</text>
  <text x="870" y="748" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent)">揃ったデータから見る</text>
  <text x="14" y="792" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">マスタ個別保守</text>
  <text x="14" y="809" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">同じマスタを複数の箇所で持つ</text>
  <circle cx="238" cy="795" r="11" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="238" y="799.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">6</text>
  <text x="256" y="799.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">社員・所属をシステムごとに登録</text>
  <text x="562" y="799.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">組織・従業員マスタをハブが全体へ配信</text>
  <text x="870" y="791" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent)">システムごとの登録が、</text>
  <text x="870" y="809" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent)">ハブからの配信に変わる</text>
  <text x="14" y="844" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">未確認</text>
  <text x="14" y="861" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">いまの姿を確認できていない</text>
  <circle cx="238" cy="847" r="11" fill="var(--bg2)" stroke="var(--muted)" stroke-width="2.6"/>
  <text x="238" y="851.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">7</text>
  <text x="256" y="851.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--text)">勤怠から給与への連携の実装状況が未確認</text>
  <text x="562" y="851.5" text-anchor="start" font-size="13" font-weight="400" fill="var(--muted)">確認してから書く</text>
  <text x="870" y="852" text-anchor="start" font-size="13" font-weight="700" fill="var(--muted)">未確認</text>
</svg>

<!-- /diagram:y-05 -->

> **「いま」の欄は想定。** モジュール間の連携は未実装（D-08: 各モジュールの完成度）なので、受け渡しは人が行っていると推論した。顧客が販売・生産・会計を何で運用しているかは未確認（Q-15）で、他社の統合 ERP を使っていれば二重入力は元から無い可能性がある。

### 4.1 10 箇所の内訳

| # | どこからどこへ | 型 | いま（想定） | GrowthNow での扱い | 消すのに要る決定 |
|---|---|---|---|---|---|
| 1 | 受注 → 製造指示 | 二重入力 | 受注内容を生産側へ打ち直す | 受注確定イベントで製造指示へ自動連携 | 連携の方式（Q-33 / Q-34） |
| 2 | 製造・在庫 → 出荷 | 突合・確認 | 在庫と製造の進みを電話・Excel で確認する | 在庫を共通基盤に 1 つ持ち、販売からも直接見る | 連携層 + Q-40（MDM にどこまで上げるか） |
| 3 | 出荷 → 請求 | 二重入力 | 出荷実績を請求へ転記する。分納は手で按分する | 出荷明細の ID で請求へ連結 | 連携の方式（Q-33 / Q-34） |
| 4 | 請求・入金 → 仕訳 | 二重入力 | 売上・入金を会計へ CSV で取り込むか、手で入力する | 仕訳ゲートウェイが自動起票 | 連携層 + Q-39（会計などの置き場所） |
| 5 | 仕訳 → 月次締め | 突合・確認 | 販売と会計の数字を月末に突き合わせる | 仕訳から元伝票まで ID で辿れる | 連携層 + Q-39 |
| 6 | 入社・異動 → 各システム | マスタ個別保守 | 社員・所属をシステムごとに登録する | 組織・従業員マスタをハブが配信 | 連携層 + Q-37（既存アプリの組み込み方） |
| 7 | 勤怠 → 給与 | **未確認** | HCM の中の受け渡し。連携の実装状況が未確認 | — | HCM の中の連携が実装済みかを確認していない |
| 8 | 給与 → 仕訳 | 二重入力 | 給与結果を部門別に集計して会計へ入力する | 人件費の仕訳を自動起票。**最初の連携候補** | 連携層 + Q-39 |
| 9 | 月次締め → 経営レポート | 集計・待ち | 各システムから抽出し、Excel で集計する | データが 1 箇所に揃い、組み込みの分析で出す | Q-32（分析基盤） |
| 10 | 経営レポート → 意思決定 | 集計・待ち | 指標の定義が人で違い、数字の説明に時間がかかる | 指標の定義を製品が持つ（水準は Q-06 で未決） | Q-06（指標定義を誰が持つか） |

支える構造（非同期イベント・伝票の連結・仕訳は 1 経路のみ・共通マスタの正本はハブ）は[システム構成](02-system.md) §1・§2、最初の連携候補は[アーキテクチャ全体像](00-overview.md) §2.1。

### 4.2 消すのに要る決定で分けると

| 区分 | 箇所 | 数 | 消すのに要る決定 |
|---|---|---|---|
| 連携層だけで消せる | 1 / 3 | **2** | 連携の方式（Q-33: 配信方式 / Q-34: イベント配信基盤） |
| 業務側の未決も要る | 2 / 4 / 5 / 6 / 8 | **5** | 連携層 + Q-37 / Q-39 / Q-40 |
| 分析側の未決が要る | 9 / 10 | 2 | Q-32（DWH）/ Q-06（指標定義） |
| 現状が未確認 | 7 | 1 | — |

**10 箇所のうち 7 箇所が連携層を前提にしている**（箇所の数で、削減量の割合ではない）。連携層を後回しにすると売り文句の中身が出ない。

### 4.3 減らないもの、増えるもの

**減る話だけを並べると見積もりを誤る。**

| | 中身 | 理由 |
|---|---|---|
| **増える** | マスタの申請・承認 | 所有権をハブへ寄せると、各部門が自由に登録できなくなる |
| **増える** | 移行時の名寄せ・コード対応づけ | 別々だった取引先・品目を 1 つにする。**1 回きりだが重い** |
| 減らない | 業務上の判断（与信・値引き・例外処理）、締めてよいかの確認 | 連携で消えるのは転記と突合であって、判断ではない |
| 提供側で減る | 個社カスタムの保守 | 拡張を本体の外に置けた場合（Q-01）。**いまの保守量は確認していない** |

---

## 5. 売上の計算 — 目標 120 億への道筋

**図 Y-01** 既存の 18 万ライセンスの何割が移れば、年 120 億か。横の棒はライセンス数 × 月額 × 12 か月で出した収入（ライセンス収入だけを数えている）で、縦の線が目標の 120 億である。69% が移った棒で線に届く。

<!-- diagram:y-01 -->

<svg viewBox="0 -28 1084 368" class="fit" data-name="14" role="img" aria-label="目標 120 億への道筋。現状はブループリントの記載で 6 億、18 万ライセンス × 400 円 × 12 か月の計算では 8.64 億。月額 8,000 円で既存 18 万ライセンスの 30% が移行すると 51.8 億、50% で 86.4 億、69%（12.5 万ライセンス）で 120 億、全数で 172.8 億。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aY01" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bY01" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="28" width="1084" height="44" fill="var(--bg4)"/>
  <rect x="320" y="37" width="21.6" height="26" rx="3" fill="color-mix(in srgb,var(--muted) 34%,var(--bg2))" stroke="var(--muted)" stroke-width="1.4"/>
  <rect x="320" y="81" width="31.1" height="26" rx="3" fill="color-mix(in srgb,var(--muted) 34%,var(--bg2))" stroke="var(--muted)" stroke-width="1.4"/>
  <rect x="0" y="116" width="1084" height="44" fill="var(--bg4)"/>
  <rect x="320" y="125" width="186.6" height="26" rx="3" fill="color-mix(in srgb,var(--accent) 34%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="320" y="169" width="311.0" height="26" rx="3" fill="color-mix(in srgb,var(--accent) 34%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <rect x="0" y="204" width="1084" height="44" fill="var(--bg4)"/>
  <rect x="320" y="213" width="432.0" height="26" rx="3" fill="color-mix(in srgb,var(--ok,#3b7d56) 60%,var(--bg2))" stroke="var(--ok,#3b7d56)" stroke-width="1.4"/>
  <rect x="320" y="257" width="622.1" height="26" rx="3" fill="color-mix(in srgb,var(--accent) 34%,var(--bg2))" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="10" y="55" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">現状（ブループリントの記載）</text>
  <text x="349.6" y="55" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">6 億</text>
  <text x="10" y="99" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">現状（18 万 Lic × @400 円 × 12 か月）</text>
  <text x="359.104" y="99" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">8.64 億</text>
  <text x="437.104" y="99" text-anchor="start" font-size="12" font-weight="700" fill="var(--warn)">記載と 1.44 倍ずれる（Q-15）</text>
  <text x="10" y="143" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">@8,000 円で 30% が移行（5.4 万 Lic）</text>
  <text x="514.624" y="143" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">51.8 億</text>
  <text x="10" y="187" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">@8,000 円で 50% が移行（9 万 Lic）</text>
  <text x="639.04" y="187" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">86.4 億</text>
  <text x="10" y="231" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">@8,000 円で 69% が移行（12.5 万 Lic）</text>
  <text x="760" y="231" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">120 億</text>
  <text x="826" y="231" text-anchor="start" font-size="12" font-weight="700" fill="var(--ok,#3b7d56)">ここで目標に届く</text>
  <text x="10" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">@8,000 円で全数が移行（18 万 Lic）</text>
  <text x="950.08" y="275" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">172.8 億</text>
  <path d="M752 22 V292" fill="none" stroke="var(--text)" stroke-width="2.4"/>
  <text x="752" y="16" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">目標 120 億</text>
  <text x="10" y="314" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ライセンス数 × 月額 × 12 か月。含めていないもの: 新規顧客の獲得・初期移行費用・受託追加開発・AX コンサルフィー</text>
  <text x="10" y="332" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">確認できていないこと: 120 億が年額か 5 年累計か ／ 18 万 Lic が何を数えた数字か（Q-15）</text>
</svg>

<!-- /diagram:y-01 -->

**ブループリントの「6 億 × 20 倍 = 120 億」は、土台の 6 億をどう読むかで意味が変わる。**

| 読み方 | 現状 | @8,000 円で 120 億に届く条件 |
|---|---|---|
| ブループリントの記載どおり | 6 億 | **全数が移行**（6 億 × 20） |
| ライセンス数 × 単価で計算 | 8.64 億 | **69% が移行**（12.5 万 Lic）。全数なら 172.8 億 |

- **どちらの読み方でも、要るのは 12.5 万ライセンス**（120 億 ÷ @8,000 円 ÷ 12 か月）。違うのは、それが全数か 18 万の 69% かだけである。どちらかは、現状サービスの正体（Q-15）が決まるまで分からない
- **この計算はライセンスフィーだけ。** 入口の事業の売上と、初期移行費用・受託追加開発は入っていない。ブループリントの 120 億がこれらを含むかは未確認

---

## 6. @8,000 円は見合うか — 1 社あたりで見る

@8,000 円を正当化する価値（Q-14）に答えるための枠組みである。**数字はブループリントの平均値を割っただけ**で、実在の顧客のものではない。

### 6.1 負担の増え方

| | 計算 | 年額 |
|---|---|---|
| 平均ライセンス数 | 18 万 Lic ÷ 830 社 | **217 Lic / 社** |
| 現状 | 217 × @400 円 × 12 か月 | 約 104 万円 |
| GrowthNow | 217 × @8,000 円 × 12 か月 | 約 2,083 万円 |
| **差額** | | **約 1,979 万円** |

**自社のライセンス料だけの差**で、置き換わる他製品の費用は引いていない（顧客がいま何を使っているか分からないため）。ブループリントは比較対象に D365 BC（@20,000 円/月）と SAS 導入（初期 7,000 万円 / ランニング 1,000 万円）を挙げている。

### 6.2 何が見合えばよいか

差額はライセンスあたり月 7,600 円。業務の削減だけで埋めるなら次の水準になる。

| 見方 | 仮定 | 必要な削減 |
|---|---|---|
| 1 ライセンスあたり | 人件費 時給 3,000 円 | **月 2.5 時間** |
| 1 社あたり（217 Lic） | 人件費 年 600 万円 / 人 | **3.3 人分** |
| 割合 | 同上 | **全員の人件費の約 1.5%** |

時給と年収は仮定（時給 2,500 円なら月 3.0 時間、4,000 円なら月 1.9 時間）。見るべきは **「全従業員の 1〜2% の工数」という桁**。攻め（§3.2）の利益の改善で埋めるなら、売上の約 1.0%。

### 6.3 ここで前提が割れる

上の計算は **「ライセンス＝全従業員」** と置いている（1 社 217 ライセンスが、打刻や給与明細の閲覧のように全員に配るものを数えているように見えるため）。

| 課金の単位 | 何が起きるか |
|---|---|
| **全従業員** | 打刻しかしない人にも @8,000 円がかかる。§4 の削減は一部の人の作業なので、3.3 人分を少人数で出す必要がある |
| **業務を行う利用者だけ** | ライセンス数が大きく減り、**§5 の 120 億の計算が成り立たなくなる** |
| モジュール別 | HCM は全員・低単価、ERP は利用者・高単価。計算は作り直し |

- **素案は「モジュール別」**。全従業員一律では打刻だけの人の分を削減で埋められず、利用者だけでは §5 が崩れるため（根拠は上の表の消去法だけ）
- D365 BC の公式価格は業務を行う利用者ごとのプラン別（ERP 入門「世の中の ERP と GrowthNow の差別化」§4.2）。ブループリントの @20,000 円が何を指すかは未確認（確認事項一覧の AR-01-14・LB-06-2）で、数え方が揃わないと「@20,000 円より安い」という比較自体が成立しない
- → 課金の単位（Q-41）は、現状サービスの正体（Q-15）と組で決まる

### 6.4 削減を金額に直すために要るもの

§4 の 10 箇所を金額にするには次の 3 つが要る。**いずれも手元にない。**

| # | 要るもの | 取り方 |
|---|---|---|
| 1 | 箇所ごとの**月あたり件数**（受注・出荷・仕訳など） | 既存アプリのデータから数える（既存 DB の 6 項目〈Q-35〉を調べるのと同じ接続で取れる） |
| 2 | 箇所ごとの **1 件あたり作業時間** | 既存顧客 2〜3 社への聞き取り |
| 3 | その作業をしている**人数** | 同上 |

---

## 7. 企画フェーズの成果物へ渡すもの

本書の整理は、成果物一覧の企画（A 群）へ渡す。成果物一覧で本書を材料に挙げているのは A-2・A-4・A-5・A-9 で、ほかの行は参考である。

| 成果物 | 本書から渡すもの | まだ要る入力 | 関わる未決 |
|---|---|---|---|
| A-1 事業背景・目的 | （参考）§1 事業の全体像 | ブループリントの意図 | — |
| A-2 ターゲット市場・顧客像 | §2 最終的なターゲット（図 Y-08）、§2.5 DX レベルの判定 | §2.4 の社数、顧客ごとの DX レベル | 製造業の内訳（N36）、DX レベルのしきい値（N40）。前提は D-16 |
| A-3 競合比較表 | （参考）§3 訴求点と競合に対して言える条件 | 国産クラウド ERP の価格と機能 | — |
| A-4 価格・収益モデルと根拠 | §1.1 収益の取り方、§6 @8,000 円の見合い | 課金単位、入口の事業の単価 | 価格を正当化する価値（Q-14）、課金の単位（Q-41） |
| A-5 目標と達成シナリオ | §1.2 道筋、§5 売上の計算 | 入口の事業の件数と移る割合、120 億が年額か累計か | 現状サービスの正体（Q-15）。前提は D-16 |
| A-7 プロダクトロードマップ | （参考）§1.2 勤怠・経費・明細から広げる順 | 最初に出す範囲（MVP） | 会計・勤怠・経費・明細の置き場所と、対象に入れるか（Q-39） |
| A-8 ブランディング素案 | （参考）§3 訴求点（守りと攻め） | 名前・トーン、訴求点の顧客への確認 | — |
| A-9 マーケティング素案 | §2 誰に・§3 何を、§2.5.3 ヒアリングで聞く設問（ヒアリングシートの素案） | 届け方、道筋の各段の数字 | DX レベルのしきい値（N40） |

A-6（開発費・要員・期間の概算）は本書の範囲外。

---

## 8. ビジネスからアーキテクチャへの要求

| ビジネス上の狙い | 必要な構造 | 書いてある場所 | 状態 |
|---|---|---|---|
| 二重入力をなくす | イベント連携と仕訳ゲートウェイ | [システム構成](02-system.md) §2 | 方式案はあるが未実装（配信方式 Q-33、配信基盤 Q-34、会計などの置き場所 Q-39） |
| 突合をなくす | 共通 ID と、明細どうしの連結 | [システム構成](02-system.md) §1・§2 | 方式案あり（会計などの置き場所 Q-39、ハブに上げる範囲 Q-40） |
| マスタを 1 つにする | ハブが正本を持つ | [システム構成](02-system.md) §1・§5 | 既存アプリの組み込み方が未決（Q-37） |
| 月次を待たずに見える | 分析基盤 | [システム構成](02-system.md) §3 | **分析基盤が未決（Q-32）** |
| 受注・製品ごとの人件費込みの利益（攻め A1） | 勤怠の作業時間を受注・製造指図に結ぶ ID と、原価の計算 | — | **文書なし**。打刻の粒度は未確認、原価計算の方式は未決 |
| 説明の手間をなくす | 指標定義を製品に載せる | — | **指標定義の持ち主が未決（Q-06）。文書なし** |
| 既存 830 社と AX マイグレーションの顧客を移す | 移行機能・取込 IF・名寄せ | — | **文書なし**。既存顧客を移すことは D-16 で決定、移行機能の範囲は未決 |
| @8,000 円で利益を出す | 運用対象を増やさない構成 | [システム構成](02-system.md) §3 / [インフラ構成](03-infrastructure.md) | **未試算** |
| 個社対応を本体に入れない | 拡張機構を本体の外に置く | [システム構成](02-system.md) §6 | 顧客が改修できる範囲が未決（Q-01） |

**「文書なし」の 3 行（原価・指標定義・移行）は、売上と削減の両方に直結するのに、設計がまだ無い。**

---

## 関連

- [アーキテクチャ全体像](00-overview.md)
- [システム構成](02-system.md)
- [インフラ構成](03-infrastructure.md)
- [ERP 入門「世の中の ERP と GrowthNow の差別化」](../basics/06-erp-landscape.md)
- [未決事項台帳](../open-questions.md)
- [プログラム計画](../../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md)
