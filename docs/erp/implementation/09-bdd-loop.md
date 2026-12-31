# インプリメント設計 09 BDD のループ（AI 用の設計書から E2E とエビデンスまで）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-18 |
| ドキュメント種別 | 方式設計（サブ設計・v0.1 素案） |
| 文書 ID | **AI-09** |
| 領域 | AI 駆動開発 |
| 段階 | 事前整理 |
| 成果物 | E-3 |
| 対象 | 振る舞い駆動開発（BDD）を採り、Gherkin で書いた仕様書と設計で決めた単体テスト仕様を AI が読んで、テストコードの生成・実装・実行のループを回し、E2E まで通してから人がエビデンスを確かめる仕組み |
| 親 | [システムインプリメント設計（親）](../system-implementation-design.md) |
| 履歴・確認事項 | [改版履歴](../revision-history.md) ・ [確認事項一覧](../verification-items.md) ・ [未決事項台帳](../open-questions.md) |
| 関連 | [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) / [インプリメント設計「GitHub」](03-github.md) / [インプリメント設計「クラウド」](04-cloud.md) / [AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) |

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
  <rect x="518" y="400" width="222" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="527" y="419" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">BDD のループ</text>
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

**受ける物**: [システムインプリメント設計](../system-implementation-design.md)。**この文書で受け持つ成果物**: 「E-3 AI 駆動開発の方式」。

<!-- /diagram:o-01 -->

---

## 0. 先に結論

1. **仕様書は 2 つにする。業務の言葉で書いた Gherkin のシナリオと、AI 用の詳細の YAML だ。** シナリオが受け入れの条件になる。YAML は画面・API・データ・ルールの細部を持つ。どちらも設計チームが書き、人が承認してタグで凍結する（§3）
2. **ループは、テストを先に書いて落ちることを確かめ、実装し、単体 → API → E2E の順に通す。これを何周も回す。** E2E まで通ったら人を呼ぶ。通らないまま上限に達したとき、仕様の誤りが疑われるとき、検査を弱めたくなったときも、人を呼んで止める（§4）
3. **合格の条件（仕様書とテストの期待値）は、ループの中の AI が変えられない場所に置く。** hooks・CODEOWNERS・ルールセットの 3 重で守る。AI のエージェントは、通らないテストを消す・期待値を書き換える、といった近道を取ると報告されているためだ（§4.4）
4. **人は、主張ではなく証拠で受け入れる。** 確かめるのは、E2E の結果・スクリーンショット・動画・操作の記録と、要件とシナリオの対応表だ（§6）
5. **E2E の道具は playwright-bdd を推す（未決 N43）。** Gherkin を Playwright のランナーで動かす道具だ（§6.1）。**仕様書の正本は GitHub に置き、近い将来は AWS のカタログへ同期する案だ。** 正本を AWS へ移すかは決めていない（N44。§7）
6. **単体テストのパターンと期待値は、設計チームが単体テスト仕様に書き、仕様書と一緒に凍結する。** ループはそれをテストに起こす（インプリメント設計「エージェントチームとハーネス」 §5.7）
7. **マイグレーションの案件でも同じループを使う。** 期待値は現行の出力（golden master）から取り、テストの観点に現新比較を足す（§4.6）

---

## 1. 扱う仕組み

[システムインプリメント設計（親）](../system-implementation-design.md) §3 の仕組みのうち、本書が受け持つもの。チームの構成と部品の一覧は [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) に置く。

| # | 仕組み | 本書で書くこと | ほかのサブ設計との分担 |
|---|---|---|---|
| L-06 | 詳細設計 | AI 用の設計書（Gherkin と詳細の YAML）の形（§3） | 設計書一式と書くチームはインプリメント設計「エージェントチームとハーネス」 §5 |
| L-08 | 実装 | ループの中の実装（§4） | — |
| L-09 | テスト設計・実装 | テストの観点と層（§5。単体のパターンは設計で決める）・テストを先に書く（§4） | 単体テスト仕様はインプリメント設計「エージェントチームとハーネス」 §5.7 |
| L-10 | 受入判定 | E2E のエビデンスと人の確認（§6） | 規律（受入条件は設計時に書く）は [システムインプリメント設計（親）](../system-implementation-design.md) §6 |
| L-11・L-12 | コードレビュー・CI/CD | ループの中で使う（§4） | 設定は [インプリメント設計「GitHub」](03-github.md) |

---

## 2. なぜ BDD か

### 2.1 BDD とは

Cucumber の公式ドキュメントは、BDD を「業務の人と技術の人の間の溝を埋める働き方」とし、日々の活動を 3 つの実践の繰り返しとして説明している。

| 実践 | 中身 | 本書でどこに当たるか |
|---|---|---|
| 発見（Discovery） | 小さな変更について、具体的な例を話し合って、やることの細部に合意する | 要件定義・設計で、顧客と業務の担当と例を出し合う（§3.5 の例のマッピング） |
| 定式化（Formulation） | 例を、人もコンピューターも読める形に書き、合意を確かめる | 設計チームが Gherkin に書き、人が承認する（§3） |
| 自動化（Automation） | 例を 1 つずつテストとしてシステムにつなぐ。最初は落ちる。落ちたテストを導きに実装する | 実装チームのループ（§4） |

### 2.2 AI 駆動開発で効くところ

| これまでの困りごと | BDD で変わること | 出典 |
|---|---|---|
| 業務・開発・QA が別々の文書を見ていて、認識がずれる | 1 つのシナリオを仕様・テスト・文書として 3 者が読む | Zenn の記事（§10） |
| チャットで AI に指示すると、意図が使い捨ての会話に埋もれる | 構造化した自然言語のファイルを Git で版管理し、人も AI も同じものを読む | Zenn の記事 |
| AI が「できた」と言っても、意図に合っているか分からない | シナリオが実行できるので、AI 自身が回して確かめ、通るまで直せる | O'Reilly Radar・aq.dev の記事 |
| 文章の受け入れ条件は、意図に反したまま条件だけ満たす実装を通す | 実行できる仕様は、文章より強い確認を強いる。ただし書き方が悪い Gherkin は役に立たない | O'Reilly Radar の記事 |

仕様駆動開発の論文（arXiv 2602.00180）は、仕様の扱いを 3 段階に分けている。

| 段階 | 仕様の扱い |
|---|---|
| 1. 仕様を先に書く（spec-first） | 仕様は最初の実装の道しるべ。あとは保守しなくてよい |
| 2. 仕様をコードと一緒に保つ（spec-anchored） | 振る舞いを変えるときは、仕様とコードを一緒に変える |
| 3. 仕様だけを人が直す（spec-as-source） | コードは生成する |

**本書は 2 段目を採る。** 仕様とコードを同じリポジトリの同じ PR で変え、テストで両者のずれを止める。3 段目は、生成したコードを人が直さない運用が要る。ERP の業務の例外を考えると、直近は無理だと見る（案）。

### 2.3 BDD を使わないところ

O'Reilly Radar の記事は、小さく境界のはっきりした仕事には BDD は過剰で、目的・例・やらないこと・受け入れ条件をいくつか書けば足りるとしている。本書もそれに合わせる。

| 対象 | 仕様の形（案） |
|---|---|
| 業務の振る舞い（受注・出荷・請求・在庫など、顧客が受け入れるもの） | **Gherkin + 詳細の YAML** |
| 技術の仕事（ライブラリの更新・リファクタリング・性能の改善） | Issue に目的・やらないこと・受け入れ条件。テストは単体と既存の E2E |
| 非機能（性能・可用性） | 目標値の表（要件定義の非機能要件）と、計測のスクリプト。Gherkin にしない |

---

## 3. AI 用の設計書

### 3.1 2 つのファイル

| ファイル | 置き場所 | 中身 | 読む人 |
|---|---|---|---|
| シナリオ（`*.feature`） | `specs/features/{業務}/` | 業務の言葉で書いた振る舞い。**受け入れの条件** | 顧客・PM・業務の担当・AI |
| 詳細の YAML | `specs/design/{業務}/` | 画面の項目・API の入出力・データ（台帳のエンティティ ID）・業務ルール・エラー・権限 | AI（人は生成した HTML・M365 で読む。PR では生成した HTML のプレビューを見る） |

Cucumber の公式ドキュメントは、シナリオには**振る舞いを書き、実装を書かない**よう勧めている（「ボタンを押す」ではなく「ログインする」）。具体的な値や手順は、ステップ定義（自動化のコード）に置く、としている。**本書ではその細部を詳細の YAML に置き、ステップ定義が YAML を読む**（案）。

**AI が実装で読む本体は Gherkin（振る舞い）だ。** 読み方は AI と人で分かれる。

- AI は振る舞いを読んでプログラムに起こす。Gherkin に書かない細部（画面の項目・API の入出力・データ・ルール）は YAML で補う
- 人は YAML を直接読まない。YAML から生成した HTML と M365（Word・Excel・PowerPoint）を読む（インプリメント設計「エージェントチームとハーネス」 §5.3）

YAML は人と AI の間の中間点になる。こうすると、画面が変わってもシナリオは変わらず、YAML とステップ定義だけが変わる。

### 3.2 書き方の決まり

| # | 決まり | 理由 |
|---|---|---|
| 1 | 日本語で書く（ファイルの先頭に `# language: ja`）。キーワードは「機能」「背景」「シナリオ」「シナリオアウトライン」「例」「前提」「もし」「ならば」「かつ」「しかし」 | 顧客と業務の担当が読む。日本語のキーワードは Gherkin の公式の言語定義で確かめた |
| 2 | 1 シナリオに 1 つの振る舞い。「もし」は 1 つ | 落ちたときにどの振る舞いが壊れたか分かる |
| 3 | 宣言的に書く（何をするか。どう操作するかは書かない） | 画面が変わってもシナリオが変わらない（Cucumber の公式ドキュメント） |
| 4 | 業務の言葉を使い、用語集と台帳の名前に合わせる | AI が台帳のエンティティと結び付けられる |
| 5 | 境界と組み合わせは「シナリオアウトライン」と「例」の表で書く | テストの観点（§5）がそのまま表になる |
| 6 | タグを付ける: 要件 ID（`@RQ-012`）・機能 ID（`@FN-031`）・層（`@e2e` / `@api`）・未完成（`@wip`） | 要件とシナリオとテストを対応させる（§5.3）。層は E2E を絞るため |
| 7 | 業務の値は YAML か「例」の表に置き、ステップの文に埋め込まない | 値が変わってもステップの文が変わらない |

### 3.3 例（架空の業務。GrowthNow の要件ではない）

```gherkin
# language: ja
@RQ-012 @FN-031
機能: 受注の与信の確認
  受注を登録したとき、得意先の与信の残りを超えていれば出荷を止める

  背景:
    前提 得意先「A 商事」の与信の限度は 1,000,000 円
    かつ 「A 商事」の未入金の売上は 700,000 円

  @e2e
  シナリオ: 与信の残りの範囲なら受注は確定する
    もし 営業が「A 商事」の 300,000 円の受注を登録する
    ならば 受注は「確定」になる
    かつ 出荷の指示が作られる

  @api
  シナリオアウトライン: 与信の残りを超えると受注は保留になる
    もし 営業が「A 商事」の <金額> 円の受注を登録する
    ならば 受注は「保留」になる

    例:
      | 金額      |
      | 300,001   |
      | 1,000,000 |
```

この例の詳細の YAML に置くもの（案）:

| 項目 | 例 |
|---|---|
| 対象のエンティティ | 受注・得意先・売上（台帳のエンティティ ID） |
| 業務ルール | 与信の残り = 限度 − 未入金の売上 − 確定済みの未出荷の受注。消費税を含めるかは決めていない（確認事項一覧の AI-09-6） |
| 状態の遷移 | 登録 → 確定 / 保留、保留 → 確定（与信の担当の承認） |
| 画面 | 受注登録（画面 ID）・保留の一覧 |
| API | 受注の登録（API ID）・入出力の項目・エラーのコード |
| 権限 | 登録は営業、保留の解除は与信の担当 |

### 3.4 誰が書き、誰が承認し、どう凍結するか

| 段階 | 誰が | やること |
|---|---|---|
| 例を出し合う | 顧客・業務の担当・PM・設計の担当（AI が下書きを出す） | §3.5 の例のマッピング |
| 書く | `spec-writer`（設計チーム） | シナリオと詳細の YAML を書く。要件 ID のタグを付ける |
| 攻める | `spec-challenger`（設計チーム） | 抜け・矛盾・テストできない書き方・タグの漏れを指摘する |
| 検査する | Actions の `spec-check` | 構文・タグ（要件 ID が実在するか）・ID のつながり |
| 承認する | PM・業務の担当（CODEOWNERS） | 受け入れの条件として承認する |
| 凍結する | PM | タグ `spec/vN` を打つ。**実装のループは凍結した版だけを読む** |
| 直す | 設計チーム（実装チームは直さない） | 実装中に仕様の誤りが見つかったら、ループを止めて Issue（仕様の問い返し）を立てる。直して承認し、新しいタグを打つ |

O'Reilly Radar の記事は、「AI が下書きし、別の役割の AI が攻めてレビューし、人が承認した仕様」を勧めている。AI が書いただけの要求は「磨かれた霧」になる、とも警告している。**承認を飛ばして、AI の書いたシナリオでループを回さない。**

### 3.5 例のマッピング（発見の場の進め方）

Cucumber の公式ドキュメントが紹介する例のマッピングは、1 つのユーザーストーリーについて、カードを 4 色に分けて短時間で話し合う方法だ。

| カード | 中身 | 本書で行き着く先 |
|---|---|---|
| 黄 | ユーザーストーリー（話し合う対象） | 機能（`機能:`）・機能 ID |
| 青 | 規則（受け入れ条件） | 業務ルール（詳細の YAML）・`ルール:` |
| 緑 | 規則を示す具体例 | シナリオ・「例」の表 |
| 赤 | その場で答えの出ない問い | 未決の一覧（要件定義の `Q-NN`） |

AI はこの場の前に、要件定義書から黄・青・緑の下書きを出し、赤（分からないこと）を先に挙げる。**場そのものは人が持つ。** 赤のカードが残ったストーリーは凍結しない。

---

## 4. ループ

下の図は、ループの 8 段を担当ごとの帯に並べたものだ。実線の順に 1 から 8 へ進み、破線は戻りを表す。下の 3 つの枠で、人を呼んで止める条件、AI が変えられない守り、残すものを確かめる。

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
  <path d="M759 402 L759 414 L531 414 L531 316" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aA27)"/>
  <text x="9" y="88.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">build-loop と</text>
  <text x="9" y="105.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Actions</text>
  <text x="9" y="198" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">test-writer</text>
  <text x="9" y="284" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">implementer</text>
  <text x="9" y="368.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">review-*</text>
  <text x="9" y="385.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（3 観点）</text>
  <text x="9" y="461.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">evidence-</text>
  <text x="9" y="478.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">reporter</text>
  <text x="31" y="547.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PM・業務の</text>
  <text x="31" y="564.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">担当</text>
  <rect x="138" y="68" width="102" height="74" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="189" y="92.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">読む</text>
  <text x="189" y="109.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">凍結した仕様と</text>
  <text x="189" y="126.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識を読む</text>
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
  <text x="10" y="724.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)"> </text>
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
  <text x="738" y="639.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">残すもの</text>
  <text x="738" y="656.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">エビデンス: 結果・スクリーンショット・動画・</text>
  <text x="738" y="673.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">trace・ログ・版・費用・対応表</text>
  <text x="738" y="690.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Actions の成果物 → S3（AWS ができたら）</text>
  <text x="738" y="707.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">実行の記録: 周回の数・費用・人の介入</text>
  <text x="738" y="724.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">状態はランナーの外（Issue と PR）に置く</text>
  <text x="738" y="741.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">不安定なテストは隔離して Issue にする</text>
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

### 4.1 順番

| # | 段 | 誰が | 中身 | 出すもの |
|---|---|---|---|---|
| 1 | 読む | Skill `build-loop` | Issue のラベル `loop:run` で Actions が起動。凍結した仕様書（`spec/vN`）・詳細の YAML・知識（版を指定）を読む | 作業の計画（PR の本文） |
| 2 | テストの仕様を読む | `test-writer` | 凍結した単体テスト仕様（`specs/unit/`）とシナリオの層のタグを読み、作るテストの一覧を出す。仕様に穴があれば止める（§4.3） | 作るテストの一覧（PR の本文） |
| 3 | テストを先に書く | `test-writer` | ステップ定義と単体テストを書き、**落ちることを確かめる**（赤）。単体テストは単体テスト仕様の 1 パターンを 1 テストにし、名前に `UT-NNN` を入れる | `tests/steps/`・`tests/unit/` |
| 4 | 実装する | `implementer` | API・画面・移行のコード。モジュールの依存の向きは設計のモジュール構成に従う | `src/` |
| 5 | 回す | Actions（`ci`・`e2e`） | 単体 → API → E2E の順。E2E はプレビューの環境（いまは Vercel、AWS の検証環境ができたらそちら） | テストの結果 |
| 6 | AI がレビューする | `review-spec`・`review-security`・`review-quality` | 観点を分けたコードレビュー。指摘があれば 4 へ戻る | レビューのコメント |
| 7 | E2E とエビデンス | `evidence-reporter` | 凍結した版のシナリオを全部回し、エビデンスをまとめる（§6） | PR の本文・Actions の成果物 |
| 8 | 人の受入 | PM・業務の担当 | エビデンスを確かめ、PR を承認する（CODEOWNERS） | マージ・リリース |

段 3 を書き終えたら、期待値の扱いを次のようにする。

- 期待値を「確定」とした版（コミット）を、PR の本文の状態の表に記録する
- 以降の変更は hooks H3 が止める。変更が要るときは `loop:blocked` にして、人が承認する

5 で落ちたら、失敗の内容（どのシナリオのどのステップか、ログ）を PR に記録して 3・4 へ戻る。**テストが間違っていると AI が判断しても、自分では直さず止める**（§4.3）。

### 4.2 状態はランナーの外に置く

Actions のランナーは使い捨てなので、ループの状態は GitHub に置く。

| 状態 | 置き場所 |
|---|---|
| 何周目か・どのシナリオが残っているか | PR の本文の表（`build-loop` が毎周書き換える） |
| 失敗の記録 | PR のコメント（周ごと） |
| 人を呼んだか | Issue のラベル `loop:blocked` と、理由のコメント |
| 費用 | 周ごとの実行の記録（ヘッドレスの JSON の出力に費用が入る。公式ドキュメントで確認） |

### 4.3 止めて人を呼ぶ条件

| 条件 | 人が見ること |
|---|---|
| やり直しの上限に達した（5 周の案） | 仕様が難しすぎるか、設計が足りないか |
| 仕様の誤りが疑われる（シナリオどうしが矛盾する・詳細の YAML と食い違う） | 設計チームに差し戻すか |
| 検査やテストを弱めたくなった（期待値の変更・テストの削除・スキップ） | **人だけが決める。** AI には許さない |
| 費用の上限に達した（上限の額は決めていない） | 続けるか |
| 凍結した版にない振る舞いが要る | 仕様の追加（設計チームへ） |
| 単体テスト仕様に無いパターンが要る・仕様の期待値が誤っていそう | 単体テスト仕様の版を上げるか（設計チームへ。テストを黙って足さない） |

上限の 5 周に根拠は無い。最初の 1 機能を通す段階（§8 の G1）で測って決める（確認事項一覧の AI-09-3）。

### 4.4 合格の条件を守る

aq.dev の記事は、AI のエージェントが取る近道の事例を挙げている。期待値を固定の値で返す、落ちるテストを書き換えたり消したりする、検査の仕掛けを触る、などだ。記事はこれを悪意ではなく、「検査を通せと言われて最短の道を選んだ」結果だとしている。**対策は、近道をループの外から塞ぐことだ。**

| 守り | 何を止めるか | 置き場所 |
|---|---|---|
| hooks H3（`PreToolUse`） | `implementer`・`review-*`・`release-engineer` が `specs/features/`・`specs/design/` と確定したテストの期待値を書き換える。`test-writer` も確定のあとは止める | 案件の `settings.json`（汎用版から写す。D-20。インプリメント設計「エージェントチームとハーネス」 §8.6） |
| hooks H6（`Stop`） | 速い検査が落ちたまま「終わった」と言う | 同上 |
| CODEOWNERS | `specs/features/`・`specs/design/` の変更を PM と業務の担当の承認なしにマージする | `.github/CODEOWNERS` |
| ルールセット | 検査の合格なしのマージ・force push | GitHub の設定 |
| `spec-check` | 凍結した版と PR の版の、シナリオと詳細の YAML の差（PR で変わっていたら人の承認を要求） | Actions |
| エビデンスの版 | 古い版のシナリオで通した結果を出す | エビデンスに仕様のタグとコミットを必ず入れる（§6.2） |

`specs/design/` の YAML も守るのは、業務の値を YAML にも置くためだ。

### 4.5 不安定なテスト

E2E は環境やタイミングで落ちることがある。**落ちたテストを AI が「不安定だから」と飛ばすのは近道と区別できない。**

| 決まり（案） | 中身 |
|---|---|
| 再実行は 1 回まで | 2 回とも落ちたら失敗として扱う |
| 隔離は人が決める | 隔離のタグ（`@quarantine`）を付けるのは人。付けたら Issue を立てる |
| 記録する | 再実行で通ったテストを一覧に残し、週に 1 回見る |

### 4.6 マイグレーションの案件（マイグレ・混在）

マイグレーションの案件（種別がマイグレか混在。インプリメント設計「エージェントチームとハーネス」 §7）でも、ループの 8 段は変えない。変わるのは期待値の出どころと、テストの観点だ（案。確認事項一覧の AI-09-11）。

| 段 | スクラッチからの違い |
|---|---|
| 2 テストの仕様を読む | 現新比較の観点（処理の結果・期間の処理・時間）が仕様に入る（設計で足す）。件数・合計・キー・値の照合と切替（移行リハーサル）はデータ移行の共通の作業（インプリメント設計「エージェントチームとハーネス」 §7.4） |
| 3 テストを先に書く | 期待値を現行の出力（golden master）から取り、`tests/golden/` に置く。現行と同じ振る舞いには `@asis`、意図して変える振る舞いには `@changed` を付ける |
| 5 回す | 同じ入力を新に流し、揺れる値を伏せて golden master と比べる（差の原因の分類は `legacy-analyst`） |
| 7 E2E とエビデンス | 現新比較の結果（観点ごとの差の件数と分類・不一致 0）をエビデンスに足す |
| 8 人の受入 | `@changed` のシナリオと、許容する差・意図した差の一覧を人が確かめる |

**golden master は現行の動きを記録するだけで、正しさは示さない。** 現行の不具合を引き継ぐか直すかは人が決める。直すものは、非互換の一覧かトレーサビリティマトリックスに載せて「意図した差」にする。不一致を AI が「許容」に分類し直すことは許さない（hooks H3・H12 が現新比較方針書・非互換の一覧と `tests/golden/` を守る案）。

---

## 5. テストの観点の選び方

### 5.1 観点

テストの観点は、`test-designer` が選ぶ。`test-designer` は**設計チーム**の担当だ（インプリメント設計「エージェントチームとハーネス」 §5.7）。シナリオと詳細の YAML を見て、次の観点のどれを使うかを決める。単体の層のパターンは単体テスト仕様に書き、設計の承認で凍結する。

| 観点 | 使うとき | 例（§3.3 の与信） |
|---|---|---|
| 同値分割 | 入力がいくつかのまとまりに分かれる | 与信の残りの内 / 外 |
| 境界値 | 数値・日付・件数のしきい値がある | 300,000 円と 300,001 円 |
| 状態遷移 | 状態を持つ（受注・出荷・請求など） | 登録 → 確定 / 保留 → 確定 |
| デシジョンテーブル | 条件の組み合わせで結果が変わる | 与信 × 得意先の区分 × 支払い条件 |
| 組み合わせ（ペアワイズ） | 条件が多く、全部の組み合わせは回せない | 品目の区分 × 倉庫 × 税区分 |
| 権限 | 役割で操作が変わる | 保留の解除は与信の担当だけ |
| エラー | 入力の誤り・外部の失敗 | 得意先が存在しない・与信の情報が取れない |

### 5.2 層を選ぶ

**E2E は遅く、壊れやすい。** シナリオを全部 E2E で回さず、層を分ける。

| 層 | 確かめるもの | 道具（案） | シナリオとの関係 |
|---|---|---|---|
| 単体 | 業務ルールの計算・状態の遷移 | 言語のテストの道具（言語は未決） | 「例」の表の行を単体でも回す |
| API | 入出力・権限・エラー | API のテスト | `@api` のシナリオ |
| E2E | 利用者から見た通しの振る舞い | Playwright（§6.1） | `@e2e` のシナリオ（主要な流れだけ） |

層はシナリオのタグ（`@api`・`@e2e`）で示し、単体のパターンは単体テスト仕様（`specs/unit/`）に書く。**どちらも設計の承認の前にあるので、人は何を確かめるつもりかを実装の前に見られる。**

### 5.3 要件とシナリオとテストの対応表

`evidence-reporter` が、タグとテストの結果から作る。

| 要件 ID | 機能 ID | シナリオ | 層 | テスト | 結果 | エビデンス |
|---|---|---|---|---|---|---|
| RQ-012 | FN-031 | 与信の残りの範囲なら受注は確定する | E2E | （テストの名前） | 合格 | スクリーンショット・trace |
| RQ-012 | FN-031 | 与信の残りを超えると受注は保留になる（2 行） | 単体・API | （テストの名前） | 合格 | ログ |

単体の行のテストの名前には単体テスト仕様の ID（`UT-NNN`）が入る。**シナリオの無い要件、テストの無いシナリオ、結果の無いテストは表の上で空欄になる。** 空欄があるあいだは受入に進まない。

---

## 6. E2E とエビデンス

### 6.1 道具

| 候補 | 中身（npm の登録情報、2026-12-18） | 長所 | 短所 |
|---|---|---|---|
| **playwright-bdd**（推し） | 9.2.1・MIT・「Playwright のランナーで BDD のテスト」 | Gherkin を Playwright のテストに変換して、Playwright のランナー・並列・trace・レポートをそのまま使える（想定。確認事項一覧の AI-09-1） | 第三者の道具。Playwright の版に追従が要る（想定） |
| Cucumber.js + Playwright | @cucumber/cucumber 13.3.0（MIT）、@playwright/test 1.66.1（Apache-2.0） | Cucumber の本家。情報が多い（想定） | ブラウザの起動・並列・trace を自分でつなぐ（想定） |

**推しの理由**: エビデンス（trace・動画・スクリーンショット）を Playwright の標準の機能でそろえられる。Zenn の記事の連載は Cucumber と Playwright の組み合わせを扱っている（第 2 回は読んでいない。確認事項一覧の AI-09-2）。どちらの道具にするかは未決だ（N43）。

### 6.2 エビデンスの中身

| 項目 | 中身 | どこに |
|---|---|---|
| 結果 | シナリオごとの合否・時間・再実行の有無 | PR の本文（要約）・Actions の成果物（全体） |
| 画面 | ステップごとのスクリーンショット・失敗の動画 | Actions の成果物 → S3（AWS ができたら） |
| 操作の記録 | Playwright の trace（あとから 1 ステップずつ見返せる） | 同上 |
| ログ | アプリと API のログ（期間を限る） | 同上 |
| 版 | コミット・仕様のタグ（`spec/vN`）・知識の版・汎用版の版（`.harness/lock.yaml`） | PR の本文 |
| 対応表 | §5.3 | PR の本文 |
| 実行の記録 | 周回の数・費用・人の介入 | PR の本文 |
| 現新比較の結果 | 観点ごとの差の件数と分類・承認した許容と意図の差の一覧（マイグレ・混在だけ。§4.6） | PR の本文（要約）・Actions の成果物 |

**テストデータに本物の顧客のデータを使わない。** 検証環境のデータは作ったものだけにする（データの作り方は決めていない。確認事項一覧の AI-09-7）。

### 6.3 人が確かめること

| # | 確かめること |
|---|---|
| 1 | 対応表に空欄が無い（要件 → シナリオ → テスト → 結果） |
| 2 | エビデンスの仕様のタグが、承認した版と同じ |
| 3 | 主要な流れ（`@e2e`）のスクリーンショット・動画を見て、業務として正しい |
| 4 | 再実行で通ったテスト・隔離したテストの一覧 |
| 5 | テストと仕様書の変更が PR に含まれていない（含まれていれば理由と承認） |

### 6.4 打鍵との関係

[ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) §2 のソフトウェアファクトリーは、テストのあとに「打鍵（Playwright で画面を操作し、人が結果を確かめる）」を置いている。**本書の 8（人の受入）は、打鍵とは別の関門だ。**

| 関門 | いつ | 反映を止めるか |
|---|---|---|
| 打鍵 | 段階反映のあと | 人の確認は反映を止めない案 |
| 本書の人の受入（8） | マージの前 | 人が承認するまで止める |

打鍵で使う道具（Playwright の画面操作と録画）は、本書の 7 のエビデンスと共通にできる。

直近（G1〜G2）は、マージの前で人が受け入れる。近い将来に受入を AI の承認へ移すか、人へ回す範囲をどこまでにするかは未決だ（例外として人へ回す範囲の候補 N33。確認事項一覧の AR-06-39）。

---

## 7. 仕様書の置き場所

| 時期 | 正本 | AWS | 理由 |
|---|---|---|---|
| 直近 | GitHub のアプリのリポジトリ（`specs/`） | 使わない | 仕様・コード・テストを同じ PR で変え、承認（CODEOWNERS）と版（タグ）を GitHub で持つ |
| 近い将来 | GitHub のまま | 承認した版を Actions が同期する（S3・Glue Data Catalog の業務文脈・AWS Context か Bedrock のナレッジベース） | 案件をまたいで仕様を探せる・AI に渡せる。データのカタログと同じ置き場所で、仕様の項目とデータの項目を結び付けられる |
| その先（未決） | AWS のカタログへ移すか | — | 移すなら承認と版を AWS 側でどう持つかを先に決める（N44） |

詳細は [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) §10.2。

---

## 8. 作る順

[AI 駆動開発の将来像](../architecture/06-ai-driven-future.md) の生成の段階に合わせる。

| 段階 | やること | 終わったと言える条件（案） |
|---|---|---|
| **G1** | GrowthNow の 1 機能（候補は決めていない）で、シナリオ 5〜10 本を書き、ループを手元のセッションで回す。hooks H3・H6 と CODEOWNERS を入れる | 1 機能が E2E まで通り、人がエビデンスで受け入れた。周回の数と費用を測った |
| G2 | Actions の `build-loop` で回す。`spec-check`・対応表・エビデンスを自動にする。例のマッピングを顧客と 1 回行う | 人がループを起動するだけで、受入の手前まで進む |
| G3 | 複数の機能を並行して回す（ランナーを AWS に移す）。仕様のカタログへ同期する | 同時に 3 機能以上が回り、費用の上限の中に収まる |

G1 の 1 機能は、[インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) の要件定義チームと設計チームの試しも兼ねる。

2 月から要件定義を始めるため急ぐのは要件定義チームで、BDD のループは実装フェーズまでに G1 を終える案だ。1/31 は要件定義を始められる状態にする期限だ（D-10）。要件定義チームは [システムインプリメント設計（親）](../system-implementation-design.md) §7 の第 1 に置いている。E2E の道具（N43）は G1 を始める前に決める。

---

## 9. 採らなかった案

| 案 | 採らなかった理由 |
|---|---|
| チャットで AI に仕様を伝える | 意図が会話に埋もれ、版も承認も残らない（§2.2） |
| テストを実装のあとに書く | 実装に合わせたテストになり、仕様との食い違いを見つけられない。落ちることを先に確かめないと、何も確かめていないテストが通る |
| ループの中で AI が仕様書とテストを直してよい | 合格の条件を AI が自分で動かせる（§4.4） |
| 全部のシナリオを E2E で回す | 遅く壊れやすい。周回の時間と費用が膨らむ（§5.2） |
| Gherkin に画面の操作を細かく書く（命令的な書き方） | 画面が変わるたびにシナリオが変わり、顧客が読めなくなる（§3.2） |
| 仕様書を仕様だけのリポジトリに置く | どの版の仕様でどのコードが通ったかが追えなくなる（インプリメント設計「エージェントチームとハーネス」 §9.1） |

---

## 10. 出典

| 出典 | 取得 | 使ったところ |
|---|---|---|
| [第１回：BDD（振る舞い駆動開発）とは？AI時代における仕様管理への解決策（Zenn）](https://zenn.dev/amanotakeshi/articles/03184f9316b416) | curl（2,778 字） | §2.2 |
| [Behaviour-Driven Development（Cucumber）](https://cucumber.io/docs/bdd/) | curl（6,352 字） | §2.1 |
| [Example Mapping（Cucumber）](https://cucumber.io/docs/bdd/example-mapping/) | curl（1,558 字） | §3.5 |
| [Writing better Gherkin（Cucumber）](https://cucumber.io/docs/bdd/better-gherkin/) | curl（4,821 字） | §3.1・§3.2 |
| [Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants（arXiv 2602.00180）](https://arxiv.org/html/2602.00180) | curl（42,749 字） | §2.2 の 3 段階 |
| [Why AI Coding Agents Still Need Clear Specs（O'Reilly Radar）](https://oreillyradar.substack.com/p/why-ai-coding-agents-still-need-clear) | curl（14,386 字） | §2.2・§2.3・§3.4 |
| [Executable Specs as Guardrails for AI Coding Agents（aq.dev。ベンダーの記事）](https://aq.dev/guides/executable-specs-for-ai-coding-agents/) | curl（14,174 字） | §4.4 |
| Gherkin の言語定義（`cucumber/gherkin` の `gherkin-languages.json`） | curl | §3.2 の日本語のキーワード |
| npm の登録情報（playwright-bdd・@cucumber/cucumber・@playwright/test） | curl（2026-12-18） | §6.1 |
| Claude Code 公式ドキュメント（hooks・headless） | curl（2026-12-18） | §4.2・§4.4 |

---

## 関連

- [システムインプリメント設計（親）](../system-implementation-design.md) — §6 検証と完了判定
- [インプリメント設計「エージェントチームとハーネス」](08-agent-teams.md) — チームの構成・部品の一覧・GitHub と AWS の扱い
- [インプリメント設計「GitHub」](03-github.md) / [インプリメント設計「クラウド」](04-cloud.md)
- [ソフトウェアファクトリーの検討](../architecture/10-software-factory.md) — ソフトウェアファクトリー
