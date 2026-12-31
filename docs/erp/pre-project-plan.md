# 事前整理の計画 — 2 月の要件定義を始められる状態にする（〜2027-01-29）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-16 |
| ドキュメント種別 | 計画（PJ 開始前の事前整理） |
| 文書 ID | **PM-02** |
| 領域 | PJ 運営 |
| 段階 | 事前整理 |
| 成果物 | F-3 |
| 対象 | GrowthNow の PJ 開始（2 月）までに、オーナーと Claude Code が進める整理 |
| 前提 | **D-10**: 1/31 は「要件定義を始められる状態にする」期限。PJ の具体的なスケジュールは 2 月に決まる |
| 履歴・確認事項 | [改版履歴](revision-history.md) ・ [確認事項一覧](verification-items.md) ・ [未決事項台帳](open-questions.md) |
| 関連 | [成果物一覧](requirements-deliverables.md) / [未決事項台帳](open-questions.md) / [アーキテクチャ 全体像](architecture/00-overview.md) / [データの置き場所と管理](architecture/05-data-future.md) / [システムインプリメント設計](system-implementation-design.md) |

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
  <a href="architecture/00-overview.html"><title>アーキテクチャ全体像を開く</title>
  <rect x="226" y="106" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">アーキテクチャ全体像</text>
  </a>
  <a href="architecture/01-business.html"><title>ビジネスアーキテクチャを開く</title>
  <rect x="226" y="138" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ビジネスアーキテクチャ</text>
  </a>
  <a href="architecture/02-system.html"><title>システム構成を開く</title>
  <rect x="226" y="170" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="189" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システム構成</text>
  </a>
  <a href="architecture/03-infrastructure.html"><title>インフラ構成を開く</title>
  <rect x="518" y="106" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="125" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インフラ構成</text>
  </a>
  <a href="architecture/04-data.html"><title>データモデルを開く</title>
  <rect x="518" y="138" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="157" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データモデル</text>
  </a>
  <a href="architecture/05-data-future.html"><title>データの置き場所と管理を開く</title>
  <rect x="518" y="170" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="189" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">データの置き場所と管理</text>
  </a>
  <text x="228" y="238" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">AI 駆動開発</text>
  <text x="321.182" y="238" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">作り方</text>
  <a href="system-implementation-design.html"><title>システムインプリメント設計を開く</title>
  <rect x="226" y="248" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">システムインプリメント設計</text>
  </a>
  <a href="architecture/06-ai-driven-future.html"><title>AI 駆動開発の将来像を開く</title>
  <rect x="518" y="248" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="267" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の将来像</text>
  </a>
  <text x="228" y="294" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">システムインプリメント設計のサブ 10 本</text>
  <a href="implementation/01-claude-code.html"><title>AI 駆動開発の環境を開く</title>
  <rect x="226" y="304" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="323" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">AI 駆動開発の環境</text>
  </a>
  <a href="implementation/02-knowledge-generation.html"><title>知識からデータモデル・アプリ構成を作るを開く</title>
  <rect x="226" y="336" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="355" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">知識からデータモデル・アプリ構成を作る</text>
  </a>
  <a href="implementation/03-github.html"><title>GitHubを開く</title>
  <rect x="226" y="368" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="387" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GitHub</text>
  </a>
  <a href="implementation/04-cloud.html"><title>クラウドを開く</title>
  <rect x="226" y="400" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="419" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">クラウド</text>
  </a>
  <a href="implementation/05-product-standards.html"><title>プロダクトの標準を開く</title>
  <rect x="226" y="432" width="284" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="235" y="451" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プロダクトの標準</text>
  </a>
  <a href="implementation/06-docs-generation.html"><title>ドキュメント生成を開く</title>
  <rect x="518" y="304" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="323" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ドキュメント生成</text>
  </a>
  <a href="implementation/07-change-intake.html"><title>顧客からの改修受付を開く</title>
  <rect x="518" y="336" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="355" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">顧客からの改修受付</text>
  </a>
  <a href="implementation/08-agent-teams.html"><title>エージェントチームとハーネスを開く</title>
  <rect x="518" y="368" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="387" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">エージェントチームとハーネス</text>
  </a>
  <a href="implementation/09-bdd-loop.html"><title>BDD のループを開く</title>
  <rect x="518" y="400" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="419" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">BDD のループ</text>
  </a>
  <a href="implementation/10-harness-lessons.html"><title>ハーネスの知見集を開く</title>
  <rect x="518" y="432" width="222" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="527" y="451" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ハーネスの知見集</text>
  </a>
  <text x="12" y="163" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">入力と計画</text>
  <rect x="10" y="177" width="150" height="46" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="196" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">GrowthNow</text>
  <text x="19" y="214" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ブループリント</text>
  <rect x="10" y="253" width="150" height="34" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="19" y="275" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">プログラム計画</text>
  <rect x="10" y="317" width="150" height="34" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="19" y="339" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">事前整理の計画</text>
  <text x="808" y="219" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">要件定義から先の文書</text>
  <rect x="806" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="815" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">要件定義書</text>
  <rect x="958" y="241" width="116" height="40" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="967" y="266" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">概要設計書</text>
  <text x="808" y="307" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どちらも 2 月の PJ 開始の後に書く</text>
  <text x="12" y="513" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">PJ 運営</text>
  <text x="12" y="530" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どの段階でも使う</text>
  <a href="diagram-inventory.html"><title>図の棚卸しを開く</title>
  <rect x="150" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">図の棚卸し</text>
  </a>
  <a href="open-questions.html"><title>未決事項台帳を開く</title>
  <rect x="250.1" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="259.1" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">未決事項台帳</text>
  </a>
  <a href="pj-operation-guide.html"><title>PJ 運営ガイドを開く</title>
  <rect x="364.62" y="502" width="117.191" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="373.62" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">PJ 運営ガイド</text>
  </a>
  <a href="requirements-deliverables.html"><title>成果物一覧を開く</title>
  <rect x="489.811" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="498.811" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">成果物一覧</text>
  </a>
  <a href="revision-history.html"><title>改版履歴を開く</title>
  <rect x="589.911" y="502" width="77.68" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="598.911" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">改版履歴</text>
  </a>
  <a href="verification-items.html"><title>確認事項一覧を開く</title>
  <rect x="675.591" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="684.591" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">確認事項一覧</text>
  </a>
  <text x="12" y="597" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">学習</text>
  <text x="12" y="614" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">どの段階でも読む</text>
  <a href="basics/00-curriculum.html"><title>学習ロードマップを開く</title>
  <rect x="150" y="554" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">学習ロードマップ</text>
  </a>
  <a href="basics/01-erp-toha.html"><title>ERP とは何かを開く</title>
  <rect x="293.36" y="554" width="111.134" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="302.36" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">ERP とは何か</text>
  </a>
  <a href="basics/02-kaikei.html"><title>会計の基本を開く</title>
  <rect x="412.494" y="554" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="421.494" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">会計の基本</text>
  </a>
  <a href="basics/03-master-rireki.html"><title>マスタと履歴を開く</title>
  <rect x="512.594" y="554" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="521.594" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">マスタと履歴</text>
  </a>
  <a href="basics/04-invoice-denchoho.html"><title>インボイス制度と電子帳簿保存法を開く</title>
  <rect x="627.114" y="554" width="236.3" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="636.114" y="573" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">インボイス制度と電子帳簿保存法</text>
  </a>
  <a href="basics/05-data-tenant.html"><title>全データ保有とマルチテナントを開く</title>
  <rect x="150" y="586" width="221.88" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">全データ保有とマルチテナント</text>
  </a>
  <a href="basics/06-erp-landscape.html"><title>世の中の ERP と GrowthNow の差別化を開く</title>
  <rect x="379.88" y="586" width="283.598" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="388.88" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">世の中の ERP と GrowthNow の差別化</text>
  </a>
  <a href="basics/30-seisan-gyomu.html"><title>生産管理の業務を開く</title>
  <rect x="671.478" y="586" width="120.94" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="680.478" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務</text>
  </a>
  <a href="basics/31-seisan-kinou.html"><title>生産管理システムに必要な機能を開く</title>
  <rect x="800.418" y="586" width="221.88" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="809.418" y="605" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理システムに必要な機能</text>
  </a>
  <a href="basics/32-seisan-flow.html"><title>生産管理の業務フローを開く</title>
  <rect x="150" y="618" width="164.2" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の業務フロー</text>
  </a>
  <a href="basics/33-seisan-yogo.html"><title>生産管理の用語集を開く</title>
  <rect x="322.2" y="618" width="135.36" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="331.2" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">生産管理の用語集</text>
  </a>
  <a href="basics/60-metadata-hub.html"><title>メタデータハブ入門を開く</title>
  <rect x="465.56" y="618" width="149.78" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="474.56" y="637" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">メタデータハブ入門</text>
  </a>
</svg>

**受ける物**: プログラム計画。**渡す物**: [アーキテクチャ全体像](architecture/00-overview.md)、[システムインプリメント設計](system-implementation-design.md)。**この文書で受け持つ成果物**: 「F-3 WBS・体制図」。

<!-- /diagram:o-01 -->

本書は「計画」の段にあたり、1/29 までの事前整理を段取りする。

---

## 0. 先に結論

1. **1/31 は「2 月の PJ 開始時に要件定義を始められる状態にする期限」**（D-10）。PJ のスケジュールは 2 月に決まる
2. **事前整理は 3 本の柱。** ① 企画の素案（費用・ターゲット・ブランディング・マーケティング）、② アーキテクチャのブループリント、③ インプリメント設計の素案。**どれも「完成」ではなく、判断が要る箇所が明示された素案**を目標にする
3. **最初の詰まりは未決だ。** 2026-12-31 の時点で、期限を過ぎたものが **32 件**ある（12/12 期限が 7 件: Q-15・Q-16・Q-24・Q-25・Q-27・Q-31・Q-39、12/19 期限が 19 件、12/26 期限が 6 件。🔴 未決のみ。🟡 確認中の Q-29（既存アプリの中身。12/19 期限）を含めると 33 件）。期限を過ぎたもののうち **Q-15（現状サービスの数字が合わない）** は企画の柱が止まる。**旧 Q-13（既存 830 社は移行か新規か）は 2026-12-17 に D-16 で決定**。**Q-40（MDM にどこまで上げるか。12/19）** はアーキの柱を止める
4. **実働は約 27 日**（12/29〜1/4 と 1/11 を休みと仮定。オーナーがこの整理に使える時間は**未確認**）
5. **2 月の入口で揃っていてほしいもの**（入場条件）は §5。そこから逆算して週の計画（§3）を組んでいる

---

## 1. 事前整理で出すもの

| 項目 | 事前整理での扱い |
|---|---|
| 1/31 までに出すもの | **要件定義を始めるための素案**（企画・ブループリント・インプリメント設計） |
| PJ の体制・日程 | **2 月に決まる** |
| 成果物一覧の「1 月必須（◎）」 | **事前整理で素案にするもの**と **2 月以降に書くもの**に振り分ける（§4） |

**要件定義そのものを 1 月に書き切らない理由**: 体制と日程が決まらないまま要件を書くと、2 月に決まる体制（誰が業務要件を決めるか）で書き直しになる。1 月は、**誰が何を決めればよいかが分かる状態**まで持っていく。

---

## 2. 3 本の柱

### 2.1 柱 1 — 企画の素案

| # | 作るもの | 成果物一覧 | 依存する未決 | 中身 |
|---|---|---|---|---|
| 1-1 | 事業背景・目的 | A-1 | Q-16 | ブループリントの文章化（[プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §1 に書き起こし済み） |
| 1-2 | **ターゲット** | A-2 | **Q-15**（旧 Q-13 は D-16 で決定） | 233 万社のどこを狙うか。既存 830 社の引き上げか、新規開拓か |
| 1-3 | 競合比較 | A-3 | — | D365 BC / 国産会計クラウド / kintone / 既存クラウドサービス |
| 1-4 | **費用（価格）** | A-4 | **Q-14・Q-41** | @8,000 円/月の根拠と課金単位（全従業員か、業務を行う利用者か、モジュール別か） |
| 1-5 | 目標と達成シナリオ | A-5 | Q-15 | 120 億 / 5 年の分解（新規・単価向上・移行）。**ブループリントの数字の不整合を先に解く** |
| 1-6 | **費用（開発・運用）** | A-6 | D-12（本番 AWS）・Q-34 | 開発費・要員の概算と、**AWS の運用費の試算**（1 テナントあたり。@8,000 円で粗利が出るか） |
| 1-7 | **ブランディング素案** | **新規** | 1-2 | 誰に・何を約束する製品か（ポジショニング）、名前の意味づけ、言葉づかい（トーン）、タグラインの候補 |
| 1-8 | **マーケティング素案** | **新規** | 1-2・1-4 | 狙う顧客への入口（チャネル）、伝える価値（メッセージ）、価格の見せ方、最初の顧客の取り方 |
| 1-9 | ロードマップ・MVP | A-7 | 1-2・柱 2 | どの順で出すか。最初に売るものは何か |

> 1-7・1-8 は成果物一覧の A-8・A-9 だ（§4）。素案は Claude Code が書き、オーナーが方向を決める前提だ（社内の持ち手は N23 で未決）。

### 2.2 柱 2 — アーキテクチャのブループリント

| # | 作るもの | 成果物一覧 | 依存する未決 | 中身 |
|---|---|---|---|---|
| 2-1 | **共通トランザクションの整理とサービス HUB の方式** | E-8・C-4 | **Q-40・Q-33** | 取引を洗い出し（7W2H は取引テーブルの項目の整理に使う）、サービス HUB とデータ HUB の分け方を決め、共通化するもの・個別のものを分ける。リアルタイムが要るものを API で扱う構成を 2 案で比べて選ぶ（取引は [データモデル](architecture/04-data.md) §5、HUB は [データの置き場所と管理](architecture/05-data-future.md) §1） |
| 2-2 | 全体図の更新 | E-8 | 2-1 | 2-1 の決定をシステムアーキテクチャ全体図（図 A-01）・全体イメージ詳細（図 A-20）に反映する。全体イメージ詳細（[アーキテクチャ全体像](architecture/00-overview.md) §1.1）は素案で、サービス HUB・データ HUB（D-13〜D-15）を描き込み済み。サービス HUB の方式（N21）とデータ HUB の置き場所（N27）が決まったら描き直す |
| 2-3 | **MDM・メタデータの追加・修正・削除の入口** | C-4・C-6 | N16 | 画面・一括更新・名寄せバッチ・API・初期移行。削除と無効化の扱い |
| 2-4 | アーキの論点の起票 | — | — | データモデル・データの置き場所と管理・AI 駆動開発の将来像・インフラ構成 §8 の候補 N1〜N19 を台帳に起票するか。[データの置き場所と管理](architecture/05-data-future.md) §2.4 で見つけた、システム構成・インフラ構成との食い違い 5 点（うち 1 点は解消済み）の反映 |
| 2-5 | 技術スタックの前提 | E-2 | Q-38 | クラウド（D-12 で決定: 本番 AWS・PoC は Vercel）と言語。1-6 の費用試算の前提にもなる |

**図 A-20** GrowthNow 全体イメージ詳細 — 柱 2 の出発点

全体イメージ詳細は、ブループリントの配置のまま、ERP・HCM・AI 駆動開発・データモデルの整理を 1 枚にした素案だ。読み方は [アーキテクチャ全体像](architecture/00-overview.md) §1.1。2-1（HUB の分け方）と 2-5（技術スタック）が決まったら直す。

<!-- diagram:a-20 -->

<svg viewBox="0 -28 1084 908" role="img" aria-label="GrowthNow の全体。上から、ユーザー企業・AX 化・本体・作り方・環境・請負と受託の 6 段。本体が AX 化を支え、ユーザー企業へ届く。右の列は事業の数字。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aOV" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bOV" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="1" y="0" width="845" height="72" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1" y="104" width="845" height="132" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1" y="268" width="845" height="296" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1" y="596" width="845" height="70" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1" y="680" width="845" height="70" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1" y="776" width="845" height="70" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="878" y="0" width="206" height="846" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M216.25 350 L216.25 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M394.75 350 L394.75 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M573.25 350 L573.25 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M751.75 350 L751.75 384" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M367 430 L367 462" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M806 350 L806 446 L487 446 L487 462" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M602 485 L642 485" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 104 L160 72" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 268 L160 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 596 L160 564" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M846 802 L856 802 L856 631 L846 631" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M846 820 L868 820 L868 407 L846 407" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <path d="M868 407 L868 170 L846 170" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <circle cx="18" cy="30" r="9" fill="var(--text)"/>
  <text x="18" y="34.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="34" y="35" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ユーザー企業</text>
  <text x="34" y="53" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">企業ごとに分離</text>
  <rect x="132" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="186.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">A 社</text>
  <rect x="251" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="305.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">B 社</text>
  <rect x="370" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="424.5" y="32" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI</text>
  <text x="424.5" y="49" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者に数える</text>
  <rect x="489" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="543.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">C 社</text>
  <rect x="608" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="662.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">D 社</text>
  <rect x="727" y="12" width="109" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="781.5" y="40.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">E 社</text>
  <circle cx="18" cy="164" r="9" fill="var(--text)"/>
  <text x="18" y="168.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="34" y="169" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AX 化</text>
  <text x="34" y="187" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">業務を変える</text>
  <rect x="132" y="116" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="246" y="145.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX コンサルティング</text>
  <rect x="370" y="116" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="137" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ユーザー固有アドオン環境</text>
  <text x="484" y="154" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客ごとの改修を本体の外に置く</text>
  <rect x="608" y="116" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="722" y="137" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">公開 API・Webhook</text>
  <text x="722" y="154" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外部の開発者の入口</text>
  <rect x="132" y="176" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="246" y="196.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">★ AI エージェント・AI フリー開発</text>
  <text x="246" y="212.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code で実施</text>
  <rect x="370" y="176" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="484" y="196.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">★ BI ツール不要・コンサル不要</text>
  <text x="484" y="212.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">実体は組み込み BI</text>
  <rect x="608" y="176" width="228" height="50" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="722" y="196.5" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">★ キントーン化</text>
  <text x="722" y="212.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客がアプリを改修できる</text>
  <circle cx="18" cy="410" r="9" fill="var(--text)"/>
  <text x="18" y="414.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <text x="34" y="415" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="34" y="433" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">本体</text>
  <text x="132" y="288" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全業務アプリと全データを保有する（★）。中の構成は図 A-01</text>
  <rect x="132" y="300" width="168.5" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="216.25" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ERP</text>
  <text x="216.25" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">販売・生産・店舗・購買</text>
  <rect x="310.5" y="300" width="168.5" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="394.75" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="394.75" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳の確定</text>
  <rect x="489" y="300" width="168.5" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="573.25" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">HCM・GW</text>
  <text x="573.25" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人事・給与・評価</text>
  <rect x="667.5" y="300" width="168.5" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="751.75" y="321" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="751.75" y="338" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">群の分け方は仮</text>
  <rect x="132" y="384" width="644" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="454" y="403" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">サービス HUB</text>
  <text x="454" y="420" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">複数のアプリがすぐに使う共通の処理。アプリどうしは直接つながない</text>
  <rect x="132" y="462" width="470" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="367" y="481" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データ HUB</text>
  <text x="367" y="498" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">全社で唯一の正式なデータ</text>
  <rect x="642" y="462" width="194" height="46" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="739" y="481" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">分析・活用</text>
  <text x="739" y="498" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データレイク・組み込み BI</text>
  <rect x="132" y="520" width="704" height="34" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="541.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">横断: 認証・テナント ／ 監査・記録・法令 ／ 運用</text>
  <text x="375" y="450" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定した結果</text>
  <text x="495" y="459" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">各アプリの確定した取引</text>
  <circle cx="18" cy="631" r="9" fill="var(--text)"/>
  <text x="18" y="635.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <text x="34" y="636" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">作り方</text>
  <rect x="132" y="606" width="347" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="305.5" y="627" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データモデル</text>
  <text x="305.5" y="644" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マスタと取引の型をそろえる</text>
  <rect x="489" y="606" width="347" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="662.5" y="627" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発</text>
  <text x="662.5" y="644" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">人が決め、Claude Code が作り、GitHub で確かめる</text>
  <circle cx="18" cy="709" r="9" fill="var(--text)"/>
  <text x="18" y="713.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <text x="34" y="714" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">環境</text>
  <text x="34" y="732" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">開発・本番</text>
  <rect x="132" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="198.4" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS</text>
  <text x="198.4" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">本番</text>
  <rect x="274.8" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="341.2" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Vercel</text>
  <text x="341.2" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC 段階</text>
  <rect x="417.6" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="484" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本</text>
  <rect x="560.4" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="626.8" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Docker</text>
  <text x="626.8" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発環境</text>
  <rect x="703.2" y="690" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="769.6" y="711" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="769.6" y="728" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI の作業場</text>
  <circle cx="18" cy="805" r="9" fill="var(--text)"/>
  <text x="18" y="809.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <text x="34" y="810" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">請負・受託</text>
  <text x="34" y="828" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">SES を含む</text>
  <rect x="132" y="786" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="198.4" y="806.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ERP</text>
  <text x="198.4" y="824.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">カスタマイズ</text>
  <rect x="274.8" y="786" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="341.2" y="806.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">現行レガシーの</text>
  <text x="341.2" y="824.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX 移行</text>
  <rect x="417.6" y="786" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="484" y="815.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">他新規開発</text>
  <rect x="560.4" y="786" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="626.8" y="815.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">SES</text>
  <rect x="703.2" y="786" width="132.8" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="769.6" y="815.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI 受託開発</text>
  <text x="170" y="93" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">すべてのユーザー企業における様々な成長を GrowthNow と AX 化でフルサポート</text>
  <text x="170" y="257" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">製品の上で AI が業務を回す</text>
  <text x="170" y="585" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">作って反映する</text>
  <text x="840" y="767" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">業務の知識を渡す</text>
  <text x="840" y="585" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">将来の移行（中身は未決）</text>
  <text x="981" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">事業の数字</text>
  <rect x="888" y="34" width="186" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="59" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">市場</text>
  <text x="981" y="76" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">法人 233 万社</text>
  <text x="981" y="93" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企業 163 万社</text>
  <text x="981" y="110" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">労働者 7,000 万人</text>
  <rect x="888" y="170" width="186" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="195" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">目標</text>
  <text x="981" y="212" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">120 億 / 5 年以内</text>
  <text x="981" y="229" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">@8,000 円（20 倍）</text>
  <text x="981" y="246" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社数・ライセンスは同じ</text>
  <rect x="888" y="306" width="186" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="331" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">現状クラウドサービス</text>
  <text x="981" y="348" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">6 億（@400 円/月）</text>
  <text x="981" y="365" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">830 社・18 万ライセンス</text>
  <text x="981" y="382" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">年額かは未確認</text>
  <rect x="888" y="442" width="186" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="468" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">比較</text>
  <text x="981" y="485" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">D365 BC</text>
  <text x="981" y="502" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">@20,000 円/月</text>
  <text x="981" y="519" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SAS 初期 7,000 万円</text>
  <text x="981" y="536" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ランニング 1,000 万円</text>
  <text x="981" y="553" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（@16,000 円/月）</text>
  <rect x="888" y="614" width="186" height="110" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="639.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">収益源</text>
  <text x="981" y="656.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ライセンスフィー</text>
  <text x="981" y="673.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">初期移行費用</text>
  <text x="981" y="690.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受託追加開発</text>
  <text x="981" y="707.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AX コンサルフィー</text>
  <text x="10" y="868" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="856" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="82" y="868" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">★ ブループリントの黄色の網掛け（1 月の主な対象）</text>
  <rect x="396.88" y="856" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="428.88" y="868" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来作る</text>
  <rect x="512.88" y="855" width="22" height="18" rx="3" fill="none" stroke="var(--muted)" stroke-width="1.2"/><path d="M494.88 864 L512.88 864" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aOV)"/>
  <text x="540.88" y="868" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠の中の全部が相手</text>
  <path d="M666.88 864 L700.88 864" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aOV)"/>
  <text x="706.88" y="868" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">支える・渡す</text>
  <path d="M796.88 864 L830.88 864" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <text x="836.88" y="868" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来の移行</text>
</svg>

<!-- /diagram:a-20 -->

### 2.3 柱 3 — インプリメント設計の素案

| # | 作るもの | 成果物一覧 | 依存する未決 | 中身 |
|---|---|---|---|---|
| 3-1 | **文書の位置づけ** | E-3・E-5 | Q-24 | 親（[システムインプリメント設計](system-implementation-design.md)）とサブ設計 10 本（ツールと内容の設計 9 本と知見集 1 本）、[AI 駆動開発の将来像](architecture/06-ai-driven-future.md) を、**要件定義の成果物に入れるか、社内の作り方の文書として分けるか**。社内に既存の標準があるか（Q-24）で変わる |
| 3-2 | サブ設計の穴の明示 | E-5〜E-7 | 3-1 | ツールと内容のサブ設計 9 本（知見集を除く）のうち、2 月に決めることと素案のまま持ち込むことを分ける |
| 3-3 | 小さな試行（任意） | — | N7・N10 | AI 駆動開発の将来像の生成の段階 G1（台帳を YAML にして検査を 1 つ動かす）を試すか |

---

## 3. 週ごとの計画

週は矢羽で、左から右へ進む。矢印は依存で、灰 = 柱の中の流れ、青 = 柱をまたぐ依存、橙 = オーナーの判断が効く先、緑 = 2 月へ。

<!-- diagram:n-01 -->

<svg viewBox="0 0 1430 534" role="img" aria-label="事前整理の週次計画（12/16〜1/29）。週は矢羽で、P1 12/16〜18、P2 12/21〜25、年末年始 12/28〜1/4（休みと仮定）、P3 1/5〜8、P4 1/12〜15、P5 1/18〜22、P6 1/25〜29、右端が 2 月の PJ 開始。行は柱 1 企画（期限が 12/12 の未決 7 件の確認、背景・競合・ターゲット、価格と開発・運用費の試算、目標シナリオとブランディング、マーケティングとロードマップ、通し読み）、柱 2 アーキ（共通トランザクションとサービス HUB 2 案、全体図の更新と MDM の入口、スタックの前提と論点の起票、食い違いの反映、整合の確認、通し読み）、柱 3 インプリ（位置づけの案、穴の明示、小さな試行は任意、素案の確定、通し読み）、オーナーの判断（比較の観点と重みとリアルタイムの線 N20、ターゲット（D-16 で決定）と削除の扱い N22、課金単位とクラウドと HUB の方式 N21・N25、価格 Q-14、MVP の範囲、2 月の入口）。灰の矢印は柱の中の流れ。青は柱をまたぐ依存で、HUB 2 案の比較から観点と重みの判断へ、スタックの前提から穴の明示へ。橙はオーナーの判断が効く先で、費用の試算から HUB の方式の判断へ、その判断から食い違いの反映へ、ターゲットから目標シナリオ・ブランディングへ、価格からマーケティングへ、MVP の範囲から素案の確定へ。緑は各行の通し読みから 2 月へ。" style="width:100%;height:auto;min-width:min(100%,1172px);max-width:1430px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arN010" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arN011" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arN012" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arN013" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shN01" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="20.5" text-anchor="start" font-size="12.5" font-weight="700" fill="var(--accent2)">1/31 までに「2 月に要件定義を始められる状態」にする（D-10）。アーキを先に、費用は年明け、ブランド・マーケは後半</text>
  <polygon points="174,38 320,38 334,61 320,84 174,84" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="254" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P1</text><text x="254" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">12/16〜18</text>
  <polygon points="338,38 494,38 508,61 494,84 338,84 352,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="423" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P2</text><text x="423" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">12/21〜25</text>
  <polygon points="512,38 582,38 596,61 582,84 512,84 526,61" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4"/><text x="554" y="57.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">年末年始</text><text x="554" y="71.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">休み（仮定）</text>
  <polygon points="600,38 756,38 770,61 756,84 600,84 614,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="685" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P3</text><text x="685" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">1/5〜8</text>
  <polygon points="774,38 930,38 944,61 930,84 774,84 788,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="859" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P4</text><text x="859" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">1/12〜15</text>
  <polygon points="948,38 1104,38 1118,61 1104,84 948,84 962,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="1033" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P5</text><text x="1033" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">1/18〜22</text>
  <polygon points="1122,38 1278,38 1292,61 1278,84 1122,84 1136,61" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6"/><text x="1207" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">P6</text><text x="1207" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">1/25〜29</text>
  <polygon points="1296,38 1396,38 1410,61 1396,84 1296,84 1310,61" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2"/><text x="1353" y="57.5" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">2 月</text><text x="1353" y="72.4" text-anchor="middle" font-size="10.2" fill="var(--muted)">PJ 開始</text>
  <rect x="20" y="104" width="140" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--warn)" stroke-width="2"/><g transform="translate(79,111) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="90" y="138.8" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">柱 1 企画</text><text x="90" y="153.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">費用・ターゲット・</text><text x="90" y="168.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">ブランド・マーケ</text>
  <rect x="188" y="114" width="132" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="254" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">未決の確認</text><text x="254" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">12/12 期限の 7 件</text>
  <rect x="352" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="423" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">背景・競合</text><text x="423" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ターゲットの素案</text>
  <rect x="614" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="685" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">費用の試算</text><text x="685" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">価格・開発・運用費</text>
  <rect x="788" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="859" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">目標シナリオ</text><text x="859" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ブランディング</text>
  <rect x="962" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="1033" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">マーケティング</text><text x="1033" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ロードマップ・MVP</text>
  <rect x="1136" y="114" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shN01)"/><text x="1207" y="137.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">通し読み</text><text x="1207" y="151.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">企画素案 1 冊</text>
  <rect x="20" y="208" width="140" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--info)" stroke-width="2"/><g transform="translate(79,215) scale(0.916667,0.916667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="90" y="257.7" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">柱 2 アーキ</text><text x="90" y="272.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">ブループリント</text>
  <rect x="188" y="218" width="132" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="254" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">共通トランザクション</text><text x="254" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">サービス HUB 2 案</text>
  <rect x="352" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="423" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">全体図の更新</text><text x="423" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">MDM の入口</text>
  <rect x="614" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="685" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">スタックの前提</text><text x="685" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">論点の起票</text>
  <rect x="788" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="859" y="235.0" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">食い違いの反映</text><text x="859" y="248.6" text-anchor="middle" font-size="9.2" fill="var(--muted)">システム構成・</text><text x="859" y="262.2" text-anchor="middle" font-size="9.2" fill="var(--text)">インフラ構成の 6 点</text>
  <rect x="962" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="1033" y="248.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">整合の確認</text>
  <rect x="1136" y="218" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shN01)"/><text x="1207" y="241.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">通し読み</text><text x="1207" y="255.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ブループリント</text>
  <rect x="20" y="312" width="140" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--accent2)" stroke-width="2"/><g transform="translate(79,319) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="90" y="346.8" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">柱 3 インプリ</text><text x="90" y="361.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">インプリメント設計</text><text x="90" y="376.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">の素案</text>
  <rect x="352" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shN01)"/><text x="423" y="332.2" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">位置づけの案</text><text x="423" y="345.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">システムインプリメント設計・</text><text x="423" y="359.4" text-anchor="middle" font-size="9.2" fill="var(--text)">インプリメント設計 7 本・</text><text x="423" y="373.0" text-anchor="middle" font-size="9.2" fill="var(--text)">AI 駆動開発の将来像</text>
  <rect x="614" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shN01)"/><text x="685" y="345.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">穴の明示</text><text x="685" y="359.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">2 月に決めること</text>
  <rect x="788" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shN01)"/><text x="859" y="345.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">小さな試行</text><text x="859" y="359.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">（任意）</text>
  <rect x="962" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shN01)"/><text x="1033" y="352.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">素案の確定</text>
  <rect x="1136" y="322" width="142" height="54" rx="5.4" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shN01)"/><text x="1207" y="345.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">通し読み</text><text x="1207" y="359.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">インプリ素案</text>
  <rect x="20" y="416" width="140" height="74" rx="7.4" fill="var(--bg3)" stroke="var(--warn)" stroke-width="2"/><g transform="translate(79,423) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="90" y="450.8" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">オーナーの判断</text><text x="90" y="465.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">その週に</text><text x="90" y="480.7" text-anchor="middle" font-size="10.2" fill="var(--muted)">決めていただく</text>
  <rect x="188" y="426" width="132" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="254" y="449.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">比較の観点と重み</text><text x="254" y="463.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">リアルタイムの線 N20</text>
  <rect x="352" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="423" y="449.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ターゲット D-16</text><text x="423" y="463.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">削除の扱い・N22</text>
  <rect x="614" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="685" y="449.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">課金単位・クラウド</text><text x="685" y="463.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">HUB の方式 N21・N25</text>
  <rect x="788" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="859" y="456.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">価格 Q-14</text>
  <rect x="962" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="1033" y="456.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">MVP の範囲</text>
  <rect x="1136" y="426" width="142" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.8" filter="url(#shN01)"/><text x="1207" y="449.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">2 月の入口</text><text x="1207" y="463.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">入場条件 8 つ</text>
  <rect x="1306" y="104" width="104" height="386" rx="10.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="2"/><text x="1358" y="265.1" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">2 月</text><text x="1358" y="279.4" text-anchor="middle" font-size="9.7" fill="var(--muted)">PJ 開始</text><text x="1358" y="293.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">要件定義へ</text><text x="1358" y="307.9" text-anchor="middle" font-size="9.7" fill="var(--muted)"></text><text x="1358" y="322.2" text-anchor="middle" font-size="9.7" fill="var(--muted)">日程は</text><text x="1358" y="336.5" text-anchor="middle" font-size="9.7" fill="var(--muted)">2 月に決まる</text>
  <text x="20" y="516.6" text-anchor="start" font-size="10" fill="var(--muted)">灰の矢印 = 柱の中の流れ　青 = 柱をまたぐ依存　橙 = オーナーの判断が効く先　緑 = 2 月へ　｜　実働はカレンダー上 27 日（12/29〜1/4 と 1/11 を休みと仮定）。オーナーが使える時間は未確認</text>
  <path d="M320,141 L352,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M494,141 L614,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M756,141 L788,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M930,141 L962,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M1104,141 L1136,141" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M320,245 L352,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M494,245 L614,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M756,245 L788,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M930,245 L962,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M1104,245 L1136,245" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M494,349 L614,349" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M756,349 L788,349" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M930,349 L962,349" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M1104,349 L1136,349" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arN011)"/>
  <path d="M1278,141 L1306,141" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arN012)"/>
  <path d="M1278,245 L1306,245" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arN012)"/>
  <path d="M1278,349 L1306,349" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arN012)"/>
  <path d="M1278,453 L1306,453" fill="none" stroke="var(--ok)" stroke-width="1.8" marker-end="url(#arN012)"/>
  <path d="M254,272 L254,426" fill="none" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arN010)"/>
  <path d="M638,168 L638,193 L594,193 L594,401 L638,401 L638,426" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
  <path d="M756,453 L776,453 L776,301 L906,301 L906,272" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
  <path d="M494,453 L506,453 L506,199 L812,199 L812,168" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
  <path d="M930,461 L942,461 L942,189 L986,189 L986,168" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
  <path d="M715,272 L715,322" fill="none" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arN010)"/>
  <path d="M1033,426 L1033,376" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arN013)"/>
</svg>

<!-- /diagram:n-01 -->

| 週 | 期間 | 実働 | 柱 1 企画 | 柱 2 アーキ | 柱 3 インプリ | オーナーが決めること |
|---|---|---|---|---|---|---|
| **P1** | 12/16〜12/18 | 3 日 | 期限が 12/12 の未決 7 件の確認（Q-15・Q-16 ほか） | **2-1 共通トランザクションと 2 案の比較** | — | **比較の観点と重み**（N21 の前段）、**リアルタイムの線**（N20） |
| **P2** | 12/21〜12/25 | 5 日 | 1-1 背景・1-3 競合・1-2 ターゲットの素案 | 2-2 全体図の更新、**2-3 MDM の入口** | 3-1 位置づけの案 | ターゲット（D-16 で決定）、MDM の削除の扱い、与信・操作の記録を共通にするか（N22） |
| — | 12/28 | 1 日 | 予備 | 予備 | — | — |
| — | 12/29〜1/4 | 休み（仮定） | — | — | — | — |
| **P3** | 1/5〜1/8 | 4 日 | **1-4 価格・1-6 開発・運用費の試算**（サービス HUB の 2 案の費用を含む） | 2-5 スタックの前提、2-4 論点の起票 | 3-2 穴の明示 | 課金単位（Q-41）、**サービス HUB の方式（N21。費用の試算の後）**、ハブが止まったときの受注（N25。データモデルの N6 と一緒に）、データ HUB とサービス HUB の分け方（N26・N27。N28・N29 は D-13・D-14 で決定。[データの置き場所と管理](architecture/05-data-future.md) §1.0） |
| **P4** | 1/12〜1/15 | 4 日 | 1-5 目標シナリオ、**1-7 ブランディング** | 2-4 食い違いの反映 | 3-3 試行（任意） | 価格（Q-14） |
| **P5** | 1/18〜1/22 | 5 日 | **1-8 マーケティング**、1-9 ロードマップ | 全体の整合確認 | 素案の確定 | MVP の範囲 |
| **P6** | 1/25〜1/29 | 5 日 | 企画素案の通し読み | ブループリントの通し読み | インプリ素案の通し読み | **2 月の入口の確認**（§5） |

**順番の考え方**

- **アーキを先に進める。** 共通トランザクションとサービス HUB の方式は、価格（運用費）にも MVP の範囲にも効くためだ
- **ただしサービス HUB の方式（N21）は、費用の試算（P3）の後に決めてもらう**（規模・費用・保守性などで比べてから決める、というオーナー方針）。P1 では比べる観点と重みだけを合わせ、P2 の全体図の更新は**両案を並べた形**で進める
- **費用は年明けの最初の週に置く。** 価格は課金単位（Q-41）が決まらないと根拠が書けず（ターゲットは D-16 で決定）、運用費はクラウドとサービス HUB の方式で変わる
- **ブランディング・マーケティングは後半。** ターゲットと価格が決まらないと、約束する価値が書けないためだ
- **Q-14（価格）・Q-41（課金単位）・Q-38（言語）は、台帳の期限 12/26 より後（P3・P4）に決める計画だ。** 費用の試算とクラウドの前提が先に要るためで、台帳の期限は N24（期限の引き直し）で引き直す

---

## 4. 成果物一覧の振り分け

[成果物一覧](requirements-deliverables.md)の成果物を、事前整理で素案にするものと、2 月以降に書くものに分ける。成果物一覧の表（§1 要件定義まで / §2 要件定義から）も同じ分け方で、下の表はその要約だ。

| 区分 | 事前整理（〜1/29）で素案にする | 2 月以降に書く |
|---|---|---|
| A 企画 | A-1〜A-7、**A-8 ブランディング（新規）**、**A-9 マーケティング（新規）** | — |
| B 業務要件 | B-1 スコープ（対象・対象外の線だけ） | B-2〜B-6（業務一覧・To-Be フロー・法令要件・帳票・用語集） |
| C 機能要件 | C-4 概念データモデル（[データモデル](architecture/04-data.md) で叩き台あり）、C-5 外部 IF 一覧（済） | C-1〜C-3、C-6・C-7 |
| D 非機能 | D-2 マルチテナント（方式の候補だけ） | D-1・D-3〜D-6 |
| E 方式・前提 | E-1・E-2・E-8（ブループリント）、E-3・E-5（インプリ素案）、E-4 | E-6・E-7 |
| F 管理 | F-1 未決事項台帳（期限の引き直し）、F-2 前提・制約一覧（素案） | F-3 WBS・体制図、F-4 変更管理ルール（2 月の PJ の計画で作る） |

> **B-4 法令要件を 2 月以降に回すのは、リスクがある。** 電子帳簿保存法・インボイスは「後から足せない」ためだ（成果物一覧の旧必須度は ◎）。事前整理では**対応水準の論点（Q-04）を台帳に残すところまで**とし、中身は 2 月の業務要件で書く想定。

---

## 5. 2 月の入口で揃っていてほしいもの（入場条件）

| # | 条件 | 確かめ方 |
|---|---|---|
| 1 | 企画の素案が 1 冊にまとまっていて、**決めた箇所と決めていない箇所が分かる** | A-1〜A-9 に「決定 / 仮置き / 未決（Q-NN）」が付いている |
| 2 | **ターゲットと価格の仮置き**がある | Q-14・Q-41 が決定か、仮置きの理由つき（ターゲットは D-16 で決定） |
| 3 | **開発・運用費の試算**がある（1 テナントあたりの AWS 費用を含む） | 試算の前提と、確かめていない前提が書いてある |
| 4 | **ブループリントの方式が決まっている**（サービス HUB の方式、共通トランザクションの範囲） | Q-40・Q-33 が決定 |
| 5 | MDM の入口が整理されている | 画面・一括・名寄せ・API・移行 × 追加・修正・削除の表がある |
| 6 | インプリメント設計の**位置づけが決まっている** | 3-1 が決定 |
| 7 | **2 月以降に誰が何を決めるか**が分かる | Q-25（体制）が決まり、未決台帳の「決める人」が埋まっている |
| 8 | 未決台帳の期限が引き直されている | 期限を過ぎた未決が 0 件か、新しい期限が付いている |
