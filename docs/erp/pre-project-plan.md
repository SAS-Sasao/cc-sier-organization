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
3. **最初の詰まりは未決である。** 2026-12-31 の時点で、期限を過ぎたものが **32 件**ある（🔴 未決のみ）
   - 期限が 12/12 の 7 件: 現状サービスの数字の不整合（Q-15）・ブループリントの位置づけ（Q-16）・社内の既存の標準（Q-24）・体制（Q-25）・年末年始の稼働日（Q-27）・店舗管理の既存アプリと購買・在庫の扱い（Q-31）・会計・勤怠・経費・明細を置く群（Q-39）
   - ほかは、期限が 12/19 の 19 件と、12/26 の 6 件
   - 🟡 確認中の既存アプリの中身（Q-29。12/19 期限）を含めると 33 件
   - **現状サービスの数字が合わないこと（Q-15）** は、企画の柱を止める
   - **MDM にどこまで上げるか（Q-40。12/19）** は、アーキの柱を止める
   - 旧 Q-13（既存 830 社は移行か新規か）は、2026-12-17 に D-16 で決定した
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
| 1-1 | 事業背景・目的 | A-1 | ブループリントの位置づけ（Q-16） | ブループリントの文章化（[プログラム計画](../../.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md) §1 に書き起こし済み） |
| 1-2 | **ターゲット** | A-2 | **現状サービスの数字の不整合（Q-15）**（旧 Q-13 は D-16 で決定） | 233 万社のどこを狙うか。既存 830 社の引き上げか、新規開拓か |
| 1-3 | 競合比較 | A-3 | — | D365 BC / 国産会計クラウド / kintone / 既存クラウドサービス |
| 1-4 | **費用（価格）** | A-4 | **価格の根拠（Q-14）・課金単位（Q-41）** | @8,000 円/月の根拠と課金単位（全従業員か、業務を行う利用者か、モジュール別か） |
| 1-5 | 目標と達成シナリオ | A-5 | 現状サービスの数字の不整合（Q-15） | 120 億 / 5 年の分解（新規・単価向上・移行）。**ブループリントの数字の不整合を先に解く** |
| 1-6 | **費用（開発・運用）** | A-6 | 本番は AWS（D-12）・イベント配信の基盤（Q-34） | 開発費・要員の概算と、**AWS の運用費の試算**（1 テナントあたり。@8,000 円で粗利が出るか） |
| 1-7 | **ブランディング素案** | **新規** | ターゲット（1-2） | 誰に・何を約束する製品か（ポジショニング）、名前の意味づけ、言葉づかい（トーン）、タグラインの候補 |
| 1-8 | **マーケティング素案** | **新規** | ターゲット（1-2）・価格（1-4） | 狙う顧客への入口（チャネル）、伝える価値（メッセージ）、価格の見せ方、最初の顧客の取り方 |
| 1-9 | ロードマップ・MVP | A-7 | ターゲット（1-2）・柱 2 | どの順で出すか。最初に売るものは何か |

> ブランディング素案（1-7）とマーケティング素案（1-8）は、成果物一覧の A-8・A-9 にあたる（§4）。素案は Claude Code が書き、オーナーが方向を決める前提である。社内で誰が持つか（N23）は未決。

### 2.2 柱 2 — アーキテクチャのブループリント

| # | 作るもの | 成果物一覧 | 依存する未決 | 中身 |
|---|---|---|---|---|
| 2-1 | **共通トランザクションの整理とサービス HUB の方式** | E-8・C-4 | **MDM に上げる範囲（Q-40）・配信方式（Q-33）** | 取引を洗い出し、サービス HUB とデータ HUB の分け方を決め、共通化するものと個別のものを分ける |
| 2-2 | 全体図の更新 | E-8 | 2-1 | 2-1 の決定を、システムアーキテクチャ全体図（図 A-01）と全体イメージ詳細（図 A-20）に反映する |
| 2-3 | **MDM・メタデータの追加・修正・削除の入口** | C-4・C-6 | 参照の値と業務の値の境目（N16） | 画面・一括更新・名寄せバッチ・API・初期移行。削除と無効化の扱い |
| 2-4 | アーキの論点の起票 | — | — | 文書に挙げた論点の候補（N1〜N19）を台帳に起票するかを決め、文書の間の食い違いを反映する |
| 2-5 | 技術スタックの前提 | E-2 | 言語の統一（Q-38） | クラウド（D-12 で決定: 本番 AWS・PoC は Vercel）と言語。1-6 の費用試算の前提にもなる |

表の中の補い:

- 2-1: 7W2H は取引テーブルの項目の整理に使う。リアルタイムが要るものを API で扱う構成は、2 案で比べて選ぶ。取引は [データモデル](architecture/04-data.md) §5、HUB は [データの置き場所と管理](architecture/05-data-future.md) §1
- 2-4: 論点の候補は、データモデル・データの置き場所と管理・AI 駆動開発の将来像・インフラ構成 §8 にある
- 2-4: 食い違いは、[データの置き場所と管理](architecture/05-data-future.md) §2.4 で見つけた、システム構成・インフラ構成との 5 点（うち 1 点は解消済み）

**図 A-20** GrowthNow 全体イメージ詳細 — 柱 2 の出発点

全体イメージ詳細は、事業の全体と、使う技術と、そのつながりを 1 枚にした素案である。読み方は [アーキテクチャ全体像](architecture/00-overview.md) §1.1。サービス HUB・データ HUB（D-13〜D-15）は描き込み済みである。

次が決まったら直す。

- HUB の分け方（2-1）と技術スタック（2-5）
- サービス HUB の方式（N21）と、データ HUB の置き場所（N27）

<!-- diagram:a-20 -->

<svg viewBox="0 -28 1084 2182" role="img" aria-label="GrowthNow の全体。上から、1 ユーザー企業、2 AX 化、3 GrowthNow 本体（入口・業務アプリ・サービス HUB・データ HUB・分析・横断）、4 作り方（データモデルと AI 駆動開発の輪）、5 環境、6 請負・受託の 6 段。本体が AX 化を支え、ユーザー企業へ届く。AI 駆動開発は、人の依頼から Claude Code、GitHub、GitHub Actions の検査、AWS への反映と進み、知識と記録が Claude Code へ戻る。請負・受託・SES の業務の知識もここに入る。右の列は市場・目標・現状・比較・収益源の数字で、収益源には出どころの段の番号を付けた。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aOV" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bOV" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="1" y="0" width="845" height="88" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1" y="120" width="845" height="204" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1" y="360" width="845" height="856" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="132" y="518" width="704" height="214" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <line x1="140" y1="543" x2="376" y2="543" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="392" y1="543" x2="502" y2="543" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="518" y1="543" x2="698" y2="543" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="714" y1="543" x2="828" y2="543" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="132" y="772" width="704" height="118" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="132" y="934" width="356" height="196" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="522" y="934" width="314" height="196" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-dasharray="6 4"/>
  <rect x="1" y="1252" width="845" height="568" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="246" y="1306" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="394" y="1306" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="542" y="1306" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="690" y="1306" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="246" y="1334" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="394" y="1334" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="542" y="1334" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="690" y="1334" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="246" y="1362" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="394" y="1362" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="542" y="1362" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="690" y="1362" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="246" y="1390" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="394" y="1390" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="542" y="1390" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="690" y="1390" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="246" y="1418" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="394" y="1418" width="144" height="24" rx="3" fill="var(--bg2)" stroke="var(--border2)"/>
  <rect x="542" y="1418" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="690" y="1418" width="144" height="24" rx="3" fill="color-mix(in srgb,var(--warn) 14%,var(--bg2))" stroke="var(--border2)"/>
  <rect x="360" y="1606" width="388" height="140" rx="8" fill="none" stroke="color-mix(in srgb,var(--accent) 30%,var(--bg4))" stroke-width="16"/>
  <rect x="1" y="1834" width="845" height="134" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="1" y="1994" width="845" height="104" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="878" y="0" width="206" height="2098" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="882" y="1252" width="198" height="328" rx="4" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.2"/>
  <path d="M264 1044 L284 1044" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M668 1001 L690 1001" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M759 1036 L759 1054" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M668 1089 L690 1089" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M488 1018 L522 1018" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <path d="M346.667 444 L376.667 444" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M591.333 444 L621.333 444" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M728.667 486 L728.667 518" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M250 732 L250 772" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)" marker-start="url(#bOV)"/>
  <path d="M745.75 800 L745.75 752 L447 752 L447 722" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M250 890 L250 934" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M132 664 L114 664 L114 1032 L132 1032" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <path d="M236 1606 L280 1606" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M236 1746 L280 1746" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M184 1564 L184 1540 L550 1540 L550 1564" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M440 1606 L484 1606" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M616 1606 L660 1606" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M748 1648 L748 1704" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M660 1746 L616 1746" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M524 1648 L524 1704" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M360 1704 L360 1648" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 120 L160 88" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 360 L160 324" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M720 324 L720 402" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M160 1252 L160 1216" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M846 2032 L857 2032 L857 1806 L474 1806 L474 1788" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <path d="M846 2060 L868 2060 L868 791 L846 791" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <path d="M868 791 L868 215 L846 215" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <path d="M928 614 L928 566" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aOV)"/>
  <circle cx="18" cy="38" r="9" fill="var(--text)"/>
  <text x="18" y="42.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="34" y="43" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">ユーザー企業</text>
  <text x="34" y="61" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">誰に・テナント</text>
  <rect x="132" y="12" width="109" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(139.0,34.0)"><path d="M3.33 18.67 V2.00 H13.33 V18.67 M13.33 8.33 H17.67 V18.67 M1.33 18.67 H19.00 M6.00 5.67 H7.33 M9.67 5.67 H11.00 M6.00 9.67 H7.33 M9.67 9.67 H11.00 M7.33 18.67 V14.00 H9.67 V18.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="200.5" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">A 社</text>
  <text x="200.5" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社員・現場</text>
  <text x="200.5" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">管理部門</text>
  <rect x="251" y="12" width="109" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(258.0,34.0)"><path d="M3.33 18.67 V2.00 H13.33 V18.67 M13.33 8.33 H17.67 V18.67 M1.33 18.67 H19.00 M6.00 5.67 H7.33 M9.67 5.67 H11.00 M6.00 9.67 H7.33 M9.67 9.67 H11.00 M7.33 18.67 V14.00 H9.67 V18.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="319.5" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">B 社</text>
  <text x="319.5" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社員・現場</text>
  <text x="319.5" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">管理部門</text>
  <rect x="370" y="12" width="109" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(377.0,34.0)"><rect x="1.67" y="1.67" width="16.67" height="16.67" rx="2" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="438.5" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI</text>
  <text x="438.5" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企業の中の</text>
  <text x="438.5" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI も利用者</text>
  <rect x="489" y="12" width="109" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(496.0,34.0)"><path d="M3.33 18.67 V2.00 H13.33 V18.67 M13.33 8.33 H17.67 V18.67 M1.33 18.67 H19.00 M6.00 5.67 H7.33 M9.67 5.67 H11.00 M6.00 9.67 H7.33 M9.67 9.67 H11.00 M7.33 18.67 V14.00 H9.67 V18.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="557.5" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">C 社</text>
  <text x="557.5" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社員・現場</text>
  <text x="557.5" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">管理部門</text>
  <rect x="608" y="12" width="109" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(615.0,34.0)"><path d="M3.33 18.67 V2.00 H13.33 V18.67 M13.33 8.33 H17.67 V18.67 M1.33 18.67 H19.00 M6.00 5.67 H7.33 M9.67 5.67 H11.00 M6.00 9.67 H7.33 M9.67 9.67 H11.00 M7.33 18.67 V14.00 H9.67 V18.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="676.5" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">D 社</text>
  <text x="676.5" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社員・現場</text>
  <text x="676.5" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">管理部門</text>
  <rect x="727" y="12" width="109" height="64" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(734.0,34.0)"><path d="M3.33 18.67 V2.00 H13.33 V18.67 M13.33 8.33 H17.67 V18.67 M1.33 18.67 H19.00 M6.00 5.67 H7.33 M9.67 5.67 H11.00 M6.00 9.67 H7.33 M9.67 9.67 H11.00 M7.33 18.67 V14.00 H9.67 V18.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="795.5" y="31.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">E 社</text>
  <text x="795.5" y="48.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社員・現場</text>
  <text x="795.5" y="65.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">管理部門</text>
  <circle cx="18" cy="216" r="9" fill="var(--text)"/>
  <text x="18" y="220.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="34" y="221" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AX 化</text>
  <text x="34" y="239" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">業務を変える</text>
  <rect x="132" y="132" width="228" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(139.0,167.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="260" y="164.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX コンサルティング</text>
  <text x="260" y="181.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務と AI 活用の支援</text>
  <text x="260" y="198.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ AX コンサルフィー（収益源）</text>
  <rect x="370" y="132" width="228" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS Lambda</title><rect x="376.0" y="166.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(379.1,169.1) scale(0.24688) translate(-0,-0)"><g id="OVi0Icon-Architecture/48/Arch_AWS-Lambda_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi0Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="OVi0Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M22.6794094,52 L13.5740701,52 L23.8376189,30.41 L28.3997494,39.861 L22.6794094,52 Z M24.7269406,27.667 C24.5606285,27.321 24.2120702,27.103 23.8306478,27.103 L23.8276601,27.103 C23.4452418,27.104 23.0966835,27.325 22.9323632,27.672 L11.0973143,52.569 C10.9499239,52.879 10.9708374,53.243 11.1540795,53.534 C11.3353298,53.824 11.6540117,54 11.9955989,54 L23.309802,54 C23.695208,54 24.0447622,53.777 24.2100784,53.428 L30.4044577,40.284 C30.5329264,40.01 30.5319305,39.692 30.3994783,39.42 L24.7269406,27.667 Z M51.0082382,52 L41.985557,52 L26.9547262,19.578 C26.7914017,19.226 26.4388599,19 26.0524581,19 L20.1279625,19 L20.1349337,12 L31.8146251,12 L46.7747483,44.42 C46.9380728,44.774 47.2906147,45 47.6790082,45 L51.0082382,45 L51.0082382,52 Z M52.0041191,43 L48.3143803,43 L33.354257,10.58 C33.1909326,10.226 32.8383907,10 32.450993,10 L19.1400486,10 C18.5913182,10 18.1451636,10.447 18.1441677,10.999 L18.1362006,19.999 C18.1362006,20.265 18.2407681,20.519 18.4269979,20.707 C18.6142235,20.895 18.8671772,21 19.1310857,21 L25.4170861,21 L40.4479168,53.422 C40.6112413,53.774 40.9627873,54 41.350185,54 L52.0041191,54 C52.5548412,54 53,53.552 53,53 L53,44 C53,43.448 52.5548412,43 52.0041191,43 L52.0041191,43 Z" id="OVi0AWS-Lambda_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="498" y="156" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ユーザー固有アドオン環境</text>
  <text x="498" y="173" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客改修機構（Lambda）</text>
  <text x="498" y="190" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客の項目（ext スキーマ）</text>
  <text x="498" y="207" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ノーコード設定。本体の外に置く</text>
  <rect x="523.2" y="120" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="558.6" y="133.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-01</text>
  <rect x="608" y="132" width="228" height="90" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(615.0,167.0)"><circle cx="3.33" cy="4.17" r="2.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="16.67" cy="4.17" r="2.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="16.33" r="2.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 4.17 H14.00 M4.83 6.50 L8.50 14.00 M15.17 6.50 L11.50 14.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="736" y="164.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">公開 API・Webhook</text>
  <text x="736" y="181.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サードパーティが作る入口</text>
  <text x="736" y="198.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">外部向けの入口は未整理</text>
  <rect x="132" y="232" width="228" height="82" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g><title>Claude</title><rect x="138.0" y="262.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(141.1,265.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="260" y="251.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">★ AI エージェント・</text>
  <text x="260" y="269.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI フリー開発</text>
  <text x="260" y="286.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Claude Code で実施</text>
  <text x="260" y="303.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">製品の AI も Claude（D-11）</text>
  <rect x="370" y="232" width="228" height="82" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g transform="translate(377.0,263.0)"><rect x="1.67" y="1.67" width="16.67" height="16.67" rx="2" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="498" y="251.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">★ BI ツール不要・</text>
  <text x="498" y="269.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">コンサル不要</text>
  <text x="498" y="286.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">実体は本体の組み込み BI</text>
  <text x="498" y="303.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">水準は未決（Q-06）</text>
  <rect x="608" y="232" width="228" height="82" rx="4" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <g transform="translate(615.0,263.0)"><rect x="1.00" y="2.00" width="18.00" height="12.67" rx="1.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.67 18.33 H13.33 M10.00 14.67 V18.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="736" y="260.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">★ キントーン化</text>
  <text x="736" y="277.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">顧客がアプリを改修できる</text>
  <text x="736" y="294.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕組み（D-02）。方式は未決</text>
  <circle cx="18" cy="594" r="9" fill="var(--text)"/>
  <text x="18" y="598.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <text x="34" y="599" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">GrowthNow</text>
  <text x="34" y="617" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">本体</text>
  <g><title>AWS</title><rect x="132.0" y="367.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(135.1,370.1) scale(0.395) translate(-0,-0)"><g id="OVi1Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="OVi1Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="OVi1Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="162" y="383" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">目指す構成: 全業務アプリと全データを保有する（★）。本番は AWS。詳細は図 A-01</text>
  <rect x="132" y="402" width="214.667" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>TypeScript</title><rect x="138.0" y="408.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(141.1,411.1) scale(0.65833) translate(-0,-0)"><g fill="#3178C6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g></g></g>
  <g><title>Amazon S3</title><rect x="138.0" y="433.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(141.1,436.1) scale(0.24688) translate(-0,-0)"><g id="OVi2Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi2Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="OVi2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="OVi2Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="OVi2Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <g><title>Amazon CloudFront</title><rect x="138.0" y="458.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(141.1,461.1) scale(0.24688) translate(-0,-0)"><g id="OVi3Icon-Architecture/48/Arch_Amazon-CloudFront_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi3Icon-Architecture-BG/48/Networking-Content-Delivery" fill="#8C4FFF"> <rect id="OVi3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M41.5,43.5 C40.397,43.5 39.5,42.603 39.5,41.5 C39.5,40.397 40.397,39.5 41.5,39.5 C42.603,39.5 43.5,40.397 43.5,41.5 C43.5,42.603 42.603,43.5 41.5,43.5 L41.5,43.5 Z M41.5,37.5 C39.294,37.5 37.5,39.294 37.5,41.5 C37.5,43.706 39.294,45.5 41.5,45.5 C43.706,45.5 45.5,43.706 45.5,41.5 C45.5,39.294 43.706,37.5 41.5,37.5 L41.5,37.5 Z M22.5,32.5 C21.397,32.5 20.5,31.603 20.5,30.5 C20.5,29.397 21.397,28.5 22.5,28.5 C23.603,28.5 24.5,29.397 24.5,30.5 C24.5,31.603 23.603,32.5 22.5,32.5 L22.5,32.5 Z M22.5,26.5 C20.294,26.5 18.5,28.294 18.5,30.5 C18.5,32.706 20.294,34.5 22.5,34.5 C24.706,34.5 26.5,32.706 26.5,30.5 C26.5,28.294 24.706,26.5 22.5,26.5 L22.5,26.5 Z M45.389,47.124 C45.168,46.607 44.936,46.094 44.685,45.591 L42.896,46.486 C43.17,47.035 43.42,47.599 43.656,48.165 C42.82,48.762 41.943,49.288 41.028,49.74 C41.384,48.865 41.694,47.975 41.974,47.012 L40.054,46.454 C39.564,48.134 38.985,49.581 38.184,51.133 C36.357,51.698 34.452,52 32.5,52 C29.465,52 26.567,51.314 23.871,49.976 C22.503,46.615 21.838,43.534 21.838,40.559 C21.838,39.267 22.063,38.196 22.322,36.956 C22.386,36.652 22.45,36.343 22.514,36.024 L20.551,35.638 C20.49,35.949 20.427,36.25 20.365,36.545 C20.094,37.838 19.838,39.06 19.838,40.559 C19.838,43.074 20.274,45.644 21.154,48.354 C16.072,44.724 13,38.854 13,32.5 C13,32.389 13.01,32.273 13.012,32.161 C14.642,31.799 16.123,31.614 17.854,31.571 L17.804,29.572 C16.169,29.612 14.694,29.779 13.163,30.084 C14.081,22.683 19.212,16.394 26.323,14.019 C27.873,14.818 29.02,15.524 30.135,16.37 L31.344,14.776 C30.646,14.248 29.934,13.771 29.146,13.299 C30.244,13.108 31.363,13 32.5,13 C35.032,13 37.532,13.494 39.849,14.439 C39.342,14.593 38.82,14.763 38.243,14.971 L38.923,16.852 C40.316,16.349 41.408,16.04 42.571,15.821 C48.399,19.341 52,25.667 52,32.5 C52,38.156 49.605,43.416 45.389,47.124 L45.389,47.124 Z M43.008,13.749 C39.826,11.95 36.192,11 32.5,11 C30.392,11 28.324,11.301 26.357,11.895 C17.723,14.464 11.568,22.23 11.045,31.196 C11.01,31.625 11,32.062 11,32.5 C11,40.444 15.352,47.707 22.354,51.455 C25.459,53.12 28.968,54 32.5,54 C34.892,54 37.229,53.61 39.437,52.843 C41.684,52.086 43.773,50.963 45.646,49.507 C50.955,45.399 54,39.2 54,32.5 C54,24.732 49.787,17.546 43.008,13.749 L43.008,13.749 Z M38.384,37.411 L37.003,38.858 C34.022,36.015 31.047,34.146 27.637,32.975 L28.287,31.083 C31.979,32.351 35.188,34.362 38.384,37.411 L38.384,37.411 Z M38.444,22.364 C41.282,26.692 42.88,31.444 43.193,36.488 L41.197,36.612 C40.905,31.919 39.417,27.495 36.772,23.46 L38.444,22.364 Z M26.451,26.797 L24.773,25.708 C26.316,23.332 27.639,21.758 29.336,20.278 L30.65,21.786 C29.103,23.135 27.886,24.587 26.451,26.797 L26.451,26.797 Z M34.5,16.5 C35.603,16.5 36.5,17.397 36.5,18.5 C36.5,19.603 35.603,20.5 34.5,20.5 C33.397,20.5 32.5,19.603 32.5,18.5 C32.5,17.397 33.397,16.5 34.5,16.5 L34.5,16.5 Z M34.5,22.5 C36.706,22.5 38.5,20.706 38.5,18.5 C38.5,16.294 36.706,14.5 34.5,14.5 C32.294,14.5 30.5,16.294 30.5,18.5 C30.5,20.706 32.294,22.5 34.5,22.5 L34.5,22.5 Z" id="OVi3Amazon-CloudFront_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="253.333" y="423" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">画面</text>
  <text x="253.333" y="440" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TypeScript</text>
  <text x="253.333" y="457" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（枠組みは未決）</text>
  <text x="253.333" y="474" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">S3 + CloudFront で配る</text>
  <rect x="376.667" y="402" width="214.667" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Cognito</title><rect x="382.7" y="420.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(385.7,423.6) scale(0.24688) translate(-0,-0)"><g id="OVi4Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi4Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="OVi4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="OVi4Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>OpenID Connect</title><rect x="382.7" y="445.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(385.7,448.6) scale(0.65833) translate(-0,-0)"><g fill="#F78C40"><path d="M14.54.889l-3.63 1.773v18.17c-4.15-.52-7.27-2.78-7.27-5.5 0-2.58 2.8-4.75 6.63-5.41v-2.31C4.42 8.322 0 11.502 0 15.332c0 3.96 4.74 7.24 10.91 7.78l3.63-1.71V.888m.64 6.724v2.31c1.43.25 2.71.7 3.76 1.31l-1.97 1.11 7.03 1.53-.5-5.21-1.87 1.06c-1.74-1.06-3.96-1.81-6.45-2.11z"/></g></g></g>
  <text x="498" y="423" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">企業 SSO</text>
  <text x="498" y="440" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Amazon Cognito</text>
  <text x="498" y="457" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SAML / OIDC</text>
  <text x="498" y="474" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自社の ID で入る</text>
  <rect x="621.333" y="402" width="214.667" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(628.3,434.0)"><circle cx="5.83" cy="10.00" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00 10.00 H19.17 M15.83 10.00 V14.17 M19.17 10.00 V13.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="742.667" y="423" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API ゲートウェイ</text>
  <text x="742.667" y="440" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ただ 1 つの入口（自作・仮）</text>
  <text x="742.667" y="457" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証・テナント確定</text>
  <text x="742.667" y="474" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">監査・課金計測</text>
  <rect x="761.2" y="390" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="796.6" y="403.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-03</text>
  <g transform="translate(140.0,525.0)"><rect x="0.93" y="1.75" width="12.13" height="10.50" rx="1.17" fill="none" stroke="var(--muted)" stroke-width="1.28" stroke-linecap="round" stroke-linejoin="round"/><path d="M0.93 4.90 H13.07" fill="none" stroke="var(--muted)" stroke-width="1.28" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="158" y="537" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">ERP（請負の分で増える。解釈）</text>
  <g transform="translate(392.0,525.0)"><path d="M2.33 0.93 H8.87 L12.13 4.20 V13.07 H2.33 Z M8.87 0.93 V4.20 H12.13 M4.43 7.00 H10.03 M4.43 9.80 H10.03" fill="none" stroke="var(--muted)" stroke-width="1.28" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="410" y="537" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">会計</text>
  <g transform="translate(518.0,525.0)"><circle cx="7.00" cy="3.97" r="2.92" fill="none" stroke="var(--muted)" stroke-width="1.28" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.40 13.42 Q1.75 7.70 7.00 7.70 Q12.25 7.70 12.60 13.42" fill="none" stroke="var(--muted)" stroke-width="1.28" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="536" y="537" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">HCM・GW: 単体はほぼ完成</text>
  <g transform="translate(714.0,525.0)"><circle cx="7.00" cy="7.00" r="5.83" fill="none" stroke="var(--muted)" stroke-width="1.28" stroke-linecap="round" stroke-linejoin="round"/><path d="M7.00 3.50 V7.00 L9.92 8.75" fill="none" stroke="var(--muted)" stroke-width="1.28" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="732" y="537" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">勤怠・経費・明細</text>
  <rect x="140" y="560" width="114" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Python</title><rect x="146.0" y="585.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(149.1,588.1) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <text x="211" y="583.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="211" y="600.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ベータ版</text>
  <text x="211" y="617.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Python（仮）</text>
  <rect x="262" y="560" width="114" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Java</title><rect x="268.0" y="585.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(271.08,588.08) scale(0.66) translate(-0,-0)"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z" fill="#000000"/></g></g>
  <text x="333" y="583.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="333" y="600.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC</text>
  <text x="333" y="617.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Java（仮）</text>
  <rect x="301.2" y="548" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="336.6" y="561.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-38</text>
  <rect x="140" y="650" width="114" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(147.0,676.0)"><path d="M1.67 7.33 L3.67 2.00 H16.33 L18.33 7.33 Q16.67 9.67 14.67 7.33 Q12.67 9.67 10.00 7.33 Q7.33 9.67 5.33 7.33 Q3.33 9.67 1.67 7.33 M3.33 9.33 V18.33 H16.67 V9.33 M8.00 18.33 V12.67 H12.00 V18.33" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="211" y="682" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理</text>
  <text x="211" y="699" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="179.2" y="638" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="214.6" y="651.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="262" y="650" width="114" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(269.0,676.0)"><path d="M10.00 1.33 L18.33 5.67 V14.67 L10.00 19.00 L1.67 14.67 V5.67 Z M1.67 5.67 L10.00 10.00 L18.33 5.67 M10.00 10.00 V19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="333" y="682" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">購買</text>
  <text x="333" y="699" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">対象か未決</text>
  <rect x="301.2" y="638" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="336.6" y="651.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="392" y="560" width="110" height="162" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="447" y="603" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="447" y="620" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳の確定</text>
  <text x="447" y="637" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">書けるのは</text>
  <text x="447" y="654" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳ゲートウェイ</text>
  <text x="447" y="671" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">だけ</text>
  <text x="447" y="688" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（状況は未確認）</text>
  <rect x="427.2" y="548" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="462.6" y="561.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="518" y="560" width="86" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="561" y="600.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人事・労務</text>
  <rect x="612" y="560" width="86" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="655" y="600.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">評価制度</text>
  <rect x="518" y="650" width="86" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="561" y="690.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">給与計算</text>
  <rect x="612" y="650" width="86" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="655" y="682" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">タレント</text>
  <text x="655" y="699" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マネジメント</text>
  <rect x="714" y="560" width="114" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="771" y="585.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠管理</text>
  <rect x="753.2" y="548" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="788.6" y="561.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="714" y="620" width="114" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="771" y="645.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">経費管理</text>
  <rect x="714" y="680" width="114" height="42" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="771" y="705.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">明細発行</text>
  <text x="142" y="792" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">サービス HUB: アプリどうしは直接つながず、ここを通す</text>
  <rect x="764.16" y="763" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="796.08" y="776.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N21</text>
  <rect x="140" y="800" width="164.5" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(147.0,832.0)"><circle cx="3.33" cy="4.17" r="2.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="16.67" cy="4.17" r="2.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="16.33" r="2.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 4.17 H14.00 M4.83 6.50 L8.50 14.00 M15.17 6.50 L11.50 14.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="236.25" y="829.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API</text>
  <text x="236.25" y="846.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫の照会・採番</text>
  <text x="236.25" y="863.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">REST + JSON</text>
  <rect x="314.5" y="800" width="164.5" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(321.5,832.0)"><path d="M2.50 4.33 C2.50 0.67 17.50 0.67 17.50 4.33 V15.67 C17.50 19.33 2.50 19.33 2.50 15.67 Z M2.50 4.33 C2.50 8.00 17.50 8.00 17.50 4.33 M2.50 10.00 C2.50 13.67 17.50 13.67 17.50 10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="410.75" y="820.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通</text>
  <text x="410.75" y="838.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">トランザクション</text>
  <text x="410.75" y="855.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫・引当・ロット</text>
  <text x="410.75" y="872.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（案）</text>
  <rect x="489" y="800" width="164.5" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon EventBridge</title><rect x="495.0" y="818.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(498.1,821.6) scale(0.24688) translate(-0,-0)"><g id="OVi5Icon-Architecture/48/Arch_Amazon-EventBridge_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi5Icon-Architecture-BG/48/Application-Integration" fill="#E7157B"> <rect id="OVi5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M43.2617752,52 C41.6961147,52 40.4226302,50.736 40.4226302,49.182 C40.4226302,47.628 41.6961147,46.364 43.2617752,46.364 C44.8274357,46.364 46.1009202,47.628 46.1009202,49.182 C46.1009202,50.736 44.8274357,52 43.2617752,52 L43.2617752,52 Z M36.5437415,39 L28.4000902,39 L24.3277608,32 L28.4000902,25 L36.5437415,25 L40.6160709,32 L36.5437415,39 Z M22.7459802,17.636 C21.1803197,17.636 19.9058277,16.372 19.9058277,14.818 C19.9058277,13.264 21.1803197,12 22.7459802,12 C24.3106333,12 25.5851253,13.264 25.5851253,14.818 C25.5851253,16.372 24.3106333,17.636 22.7459802,17.636 L22.7459802,17.636 Z M43.2617752,44.364 C42.7197383,44.364 42.206919,44.473 41.7192872,44.636 L38.6161763,39.438 L42.6522355,32.5 C42.8315712,32.19 42.8315712,31.81 42.6522355,31.5 L37.9975691,23.5 C37.8182335,23.19 37.4857573,23 37.125071,23 L28.8010766,23 L26.0243968,18.349 C26.9865627,17.468 27.6001324,16.217 27.6001324,14.818 C27.6001324,12.162 25.4229172,10 22.7459802,10 C20.0680358,10 17.8908206,12.162 17.8908206,14.818 C17.8908206,17.475 20.0680358,19.636 22.7459802,19.636 C23.2880172,19.636 23.8008365,19.527 24.2884682,19.364 L26.8535722,23.659 L22.2926036,31.5 C22.1122605,31.81 22.1122605,32.19 22.2926036,32.5 L26.9462626,40.5 C27.1255982,40.81 27.4580744,41 27.8187607,41 L37.125071,41 C37.1512661,41 37.1754462,40.992 37.1996263,40.99 L39.9833586,45.651 C39.0211927,46.532 38.4076231,47.783 38.4076231,49.182 C38.4076231,51.838 40.5848382,54 43.2617752,54 C45.9387122,54 48.1159273,51.838 48.1159273,49.182 C48.1159273,46.525 45.9387122,44.364 43.2617752,44.364 L43.2617752,44.364 Z M47.9335692,25.636 C46.3679087,25.636 45.0934167,24.372 45.0934167,22.818 C45.0934167,21.264 46.3679087,20 47.9335692,20 C49.4982222,20 50.7727142,21.264 50.7727142,22.818 C50.7727142,24.372 49.4982222,25.636 47.9335692,25.636 L47.9335692,25.636 Z M50.9792525,26.539 C52.0734013,25.655 52.7877213,24.325 52.7877213,22.818 C52.7877213,20.162 50.6105062,18 47.9335692,18 C47.2958194,18 46.6903098,18.13 46.1331603,18.353 L43.4048407,14.432 C43.21543,14.162 42.9051189,14 42.5746578,14 L33.5071257,14 L33.5071257,16 L42.0467259,16 L44.4576819,19.466 C43.6083564,20.334 43.0784096,21.515 43.0784096,22.818 C43.0784096,25.475 45.2556247,27.636 47.9335692,27.636 C48.3678032,27.636 48.7818872,27.561 49.1838811,27.454 L51.8295855,32 L47.9809219,38.616 L49.725918,39.616 L53.8647426,32.5 C54.0450858,32.19 54.0450858,31.81 53.8647426,31.5 L50.9792525,26.539 Z M17.7084624,43.636 C16.1428019,43.636 14.8683099,42.372 14.8683099,40.818 C14.8683099,39.264 16.1428019,38 17.7084624,38 C19.2731155,38 20.5476075,39.264 20.5476075,40.818 C20.5476075,42.372 19.2731155,43.636 17.7084624,43.636 L17.7084624,43.636 Z M20.6221627,44.647 C21.7928819,43.767 22.5626146,42.386 22.5626146,40.818 C22.5626146,38.162 20.3853994,36 17.7084624,36 C17.00724,36 16.3443026,36.155 15.742823,36.421 L13.1706664,32 L17.6429747,24.311 L15.8979785,23.311 L11.1345017,31.5 C10.9551661,31.81 10.9551661,32.19 11.1345017,32.5 L14.1086522,37.614 C13.337912,38.468 12.8533028,39.583 12.8533028,40.818 C12.8533028,43.475 15.030518,45.636 17.7084624,45.636 C18.0762012,45.636 18.4308425,45.588 18.7744012,45.511 L21.5954112,49.568 C21.7838143,49.838 22.0931179,50 22.4245866,50 L31.4921186,50 L31.4921186,48 L22.9545335,48 L20.6221627,44.647 Z" id="OVi5AWS-EventBridge_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon SQS</title><rect x="495.0" y="843.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(498.1,846.6) scale(0.24688) translate(-0,-0)"><g id="OVi6Icon-Architecture/48/Arch_Amazon-Simple-Queue-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi6Icon-Architecture-BG/48/Application-Integration" fill="#E7157B"> <rect id="OVi6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M23.8465384,35.5138695 L25.8460385,32.5644909 C26.0709823,32.2326117 26.071982,31.7999835 25.848038,31.4681044 L23.8485379,28.492057 L22.1829543,29.5835048 L23.1427143,31.0127583 L20.0164959,31.0127583 L20.0164959,32.9882295 L23.1517121,32.9882295 L22.1849538,34.4145197 L23.8465384,35.5138695 Z M41.8430392,35.511894 L43.8425394,32.5476994 C44.0664834,32.2158202 44.0664834,31.7841798 43.8425394,31.4523006 L41.8430392,28.4900815 L40.1794551,29.5854803 L41.1432142,31.013746 L38.011997,31.013746 L38.011997,32.9892172 L41.1422144,32.9892172 L40.1794551,34.4164952 L41.8430392,35.511894 Z M28.4943764,32.0004939 C28.4943764,33.4850605 28.2624344,34.895547 27.8265434,36.1539221 C29.1372157,35.7183307 30.575856,35.5000412 32.0154961,35.5000412 C33.4541365,35.5000412 34.8937766,35.7183307 36.2034491,36.1539221 C35.7685579,34.895547 35.5356161,33.4850605 35.5356161,32.0004939 C35.5356161,30.516915 35.7685579,29.1064285 36.2034491,27.8480533 C33.5831042,28.7202239 30.447888,28.7202239 27.8265434,27.8480533 C28.2624344,29.1064285 28.4943764,30.516915 28.4943764,32.0004939 L28.4943764,32.0004939 Z M24.3034241,39.6198864 C24.1084729,39.427278 24.0104974,39.1744176 24.0104974,38.9215573 C24.0104974,38.668697 24.1084729,38.4158367 24.3034241,38.2232282 C25.676081,36.8670672 26.4948763,34.5409499 26.4948763,32.0004939 C26.4948763,29.4610256 25.676081,27.1349082 24.3034241,25.7787472 C24.1084729,25.5861388 24.0104974,25.3332785 24.0104974,25.0804181 C24.0104974,24.8275578 24.1084729,24.5746975 24.3034241,24.3820891 C24.6943264,23.9958844 25.3261685,23.9958844 25.7170707,24.3820891 C28.6593352,27.288995 35.3706573,27.288995 38.3139215,24.3820891 C38.703824,23.9958844 39.3366658,23.9958844 39.7275681,24.3820891 C39.9225194,24.5746975 40.0204949,24.8275578 40.0204949,25.0804181 C40.0204949,25.3332785 39.9225194,25.5861388 39.7275681,25.7787472 C38.3549113,27.1349082 37.5351162,29.4610256 37.5351162,32.0004939 C37.5351162,34.5409499 38.3549113,36.8670672 39.7275681,38.2232282 C39.9225194,38.4158367 40.0204949,38.668697 40.0204949,38.9215573 C40.0204949,39.1744176 39.9225194,39.427278 39.7275681,39.6198864 C39.5316171,39.8134826 39.2766808,39.9092929 39.0207448,39.9092929 C38.7648088,39.9092929 38.5088728,39.8134826 38.3139215,39.6198864 C35.3706573,36.7129805 28.6593352,36.7129805 25.7170707,39.6198864 C25.3261685,40.006091 24.6943264,40.006091 24.3034241,39.6198864 L24.3034241,39.6198864 Z M51.2726818,30.2630669 C50.8017996,29.7968557 50.1749563,29.5410322 49.5091227,29.5410322 C48.8432892,29.5410322 48.2164459,29.7968557 47.7455636,30.2630669 C47.2746813,30.7282904 47.0147463,31.3466129 47.0147463,32.0044448 C47.0147463,32.6632645 47.2746813,33.281587 47.7455636,33.7468104 C48.7183204,34.7078772 50.299925,34.7078772 51.2726818,33.7468104 C52.2444389,32.7867314 52.2444389,31.2231459 51.2726818,30.2630669 L51.2726818,30.2630669 Z M52.6863284,35.1434686 C51.8105474,36.008725 50.6588353,36.4423409 49.5091227,36.4423409 C48.3594101,36.4423409 47.2076981,36.008725 46.331917,35.1434686 C45.4831292,34.3058688 45.0152462,33.1907153 45.0152462,32.0044448 C45.0152462,30.8191621 45.4831292,29.7040086 46.331917,28.865421 C47.1807048,28.0268335 48.3094226,27.565561 49.5091227,27.565561 C50.7088228,27.565561 51.8375406,28.0268335 52.6863284,28.8664088 C54.4378905,30.5959338 54.4378905,33.4129558 52.6863284,35.1434686 L52.6863284,35.1434686 Z M16.2544364,30.2798584 C15.7845539,29.8146349 15.1577106,29.5588114 14.491877,29.5588114 C13.8250437,29.5588114 13.1992002,29.8146349 12.7273182,30.2798584 C11.7555611,31.2409252 11.7555611,32.8035229 12.7273182,33.7645897 C13.6690827,34.6940489 15.3126718,34.6950366 16.2544364,33.7645897 C17.2261935,32.8035229 17.2261935,31.2409252 16.2544364,30.2798584 L16.2544364,30.2798584 Z M17.668083,35.1612478 C16.8202949,35.9998354 15.6915771,36.4611079 14.491877,36.4611079 C13.2901775,36.4611079 12.1624594,35.9998354 11.3136716,35.1612478 C9.56210947,33.430735 9.56210947,30.6147008 11.3136716,28.8832003 C12.1624594,28.0446127 13.2901775,27.5833402 14.491877,27.5833402 C15.6915771,27.5833402 16.8202949,28.0446127 17.668083,28.8832003 C19.4196451,30.6147008 19.4196451,33.430735 17.668083,35.1612478 L17.668083,35.1612478 Z M43.4306423,43.3357478 C37.1022244,49.589102 26.8037991,49.589102 20.4753812,43.3357478 C18.8407898,41.7217878 17.824044,40.0614042 16.9622594,37.603918 L15.0727318,38.2508848 C16.0404899,41.0125936 17.1972007,42.8912668 19.0617346,44.732406 C22.615846,48.2447938 27.2836791,50 31.9525119,50 C36.6213447,50 41.2901775,48.2447938 44.8442889,44.732406 C46.8327918,42.7677998 48.0634841,40.8278871 48.9552612,38.2469339 L47.0637341,37.607869 C46.275931,39.8855873 45.1902024,41.5983208 43.4306423,43.3357478 L43.4306423,43.3357478 Z M16.9612597,26.3990452 L15.0737316,25.7501029 C16.0334916,23.0219771 17.2271932,21.0830521 19.0667333,19.2656186 C26.171957,12.2447938 37.7340665,12.2447938 44.8392902,19.2656186 C46.7818045,21.1847889 48.0504874,23.1849535 48.9532617,25.7501029 L47.0657336,26.3990452 C46.255936,24.0986089 45.1672082,22.3829122 43.4256436,20.6622767 C37.0992252,14.4128735 26.8067983,14.4128735 20.4803799,20.6622767 C18.8467883,22.2762367 17.8270432,23.9385958 16.9612597,26.3990452 L16.9612597,26.3990452 Z" id="OVi6AWS-Simple-Queue-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="585.25" y="821" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベント</text>
  <text x="585.25" y="838" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Outbox から送る</text>
  <text x="585.25" y="855" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">EventBridge・SQS</text>
  <text x="585.25" y="872" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（仮。未決 Q-34）</text>
  <rect x="663.5" y="800" width="164.5" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(670.5,832.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="759.75" y="838" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="759.75" y="855" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳はここ 1 経路</text>
  <text x="142" y="954" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ HUB: 唯一の正式データ</text>
  <rect x="416.16" y="925" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="448.08" y="938.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N27</text>
  <rect x="140" y="974" width="124" height="140" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(147.0,1034.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="216" y="1014" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ハブサービス</text>
  <text x="216" y="1032" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">（MDM）</text>
  <text x="216" y="1049" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ゴールデン 23</text>
  <text x="216" y="1066" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通コード</text>
  <text x="216" y="1083" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マスタを配る</text>
  <rect x="196.16" y="962" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="228.08" y="975.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N26</text>
  <path d="M284.0,975.0 A98.0,7.0 0 0 1 480.0,975.0 V1107.0 A98.0,7.0 0 0 1 284.0,1107.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M284.0,975.0 A98.0,7.0 0 0 0 480.0,975.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon Aurora</title><rect x="290.0" y="1024.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(293.1,1027.1) scale(0.24688) translate(-0,-0)"><g id="OVi7Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi7Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="OVi7Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="OVi7Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="290.0" y="1049.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(293.1,1052.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="396" y="1009" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon Aurora</text>
  <text x="396" y="1027" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PostgreSQL</text>
  <text x="396" y="1044" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">共通マスタ・確定した取引</text>
  <text x="396" y="1061" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">伝票の連結</text>
  <text x="396" y="1078" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1 クラスタと仮置き</text>
  <text x="396" y="1095" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">RLS で会社を分ける（案）</text>
  <text x="532" y="954" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分析・活用（将来）</text>
  <rect x="530" y="966" width="138" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon S3</title><rect x="536.0" y="990.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(539.1,993.1) scale(0.24688) translate(-0,-0)"><g id="OVi8Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi8Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="OVi8Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="OVi8Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="OVi8Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="613" y="988" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">S3</text>
  <text x="613" y="1006" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データレイク</text>
  <text x="613" y="1023" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Iceberg（仮）</text>
  <rect x="690" y="966" width="138" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon Redshift</title><rect x="696.0" y="990.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(699.08,993.08) scale(0.2475) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M40.419 28.025c-.7 0-1.271-.569-1.271-1.269a1.271 1.271 0 0 1 2.542 0c0 .7-.571 1.269-1.271 1.269m-3.784 9.063c-.7 0-1.27-.569-1.27-1.268a1.27 1.27 0 0 1 2.54 0 1.27 1.27 0 0 1-1.27 1.268m-9.081-1.511c-.7 0-1.27-.568-1.27-1.268a1.27 1.27 0 0 1 2.54 0c0 .7-.57 1.268-1.27 1.268m-3.783 8.308a1.27 1.27 0 0 1-1.271-1.267 1.271 1.271 0 0 1 2.541 0 1.27 1.27 0 0 1-1.27 1.267m16.648-20.392a3.27 3.27 0 0 0-3.271 3.263c0 1.04.499 1.957 1.259 2.555l-1.301 3.293c-.155-.023-.31-.047-.471-.047a3.27 3.27 0 0 0-3.022 2.026l-2.826-.642a3.26 3.26 0 0 0-6.503.368c0 .79.293 1.504.762 2.07l-1.273 2.974h-.002a3.27 3.27 0 0 0-3.271 3.265 3.27 3.27 0 0 0 6.541 0c0-1.087-.54-2.045-1.36-2.638l1.075-2.516c.257.064.521.109.798.109 1.222 0 2.278-.68 2.839-1.674l3.076.698a3.27 3.27 0 0 0 3.166 2.487 3.27 3.27 0 0 0 3.27-3.264c0-.917-.383-1.744-.996-2.337l1.373-3.476c.046.002.09.014.137.014a3.27 3.27 0 0 0 3.271-3.265 3.27 3.27 0 0 0-3.271-3.263M32 52.004c-8.055 0-13-2.376-13-4.08V19.354c2.768 1.946 7.991 2.972 13 2.972s10.232-1.026 13-2.972v28.568c0 1.705-4.945 4.081-13 4.081m0-40.008c8.055 0 13 2.428 13 4.168s-4.945 4.167-13 4.167-13-2.427-13-4.167 4.945-4.168 13-4.168m15 4.168C47 12.16 39.272 10 32 10c-7.271 0-15 2.16-15 6.164l.002.02H17v31.74C17 51.87 24.729 54 32 54c7.272 0 15-2.13 15-6.077v-31.74h-.002z" fill="#fff"/></g></g>
  <text x="773" y="988" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Redshift</text>
  <text x="773" y="1006" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Serverless</text>
  <text x="773" y="1023" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">DWH の候補</text>
  <rect x="753.2" y="954" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="788.6" y="967.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-32</text>
  <rect x="530" y="1054" width="138" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>AWS Glue</title><rect x="536.0" y="1078.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(539.1,1081.1) scale(0.24688) translate(-0,-0)"><g id="OVi9Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi9Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="OVi9Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="OVi9AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="613" y="1076" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Glue Data</text>
  <text x="613" y="1094" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Catalog</text>
  <text x="613" y="1111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">意味の目録</text>
  <rect x="607.12" y="1042" width="56.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="635.56" y="1055.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N7</text>
  <rect x="690" y="1054" width="138" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g transform="translate(697.0,1079.0)"><rect x="1.67" y="1.67" width="16.67" height="16.67" rx="2" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="773" y="1085" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">組み込み BI</text>
  <text x="773" y="1102" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">★ BI 不要の実体</text>
  <rect x="132" y="1144" width="228" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon Cognito</title><rect x="138.0" y="1163.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(141.1,1166.1) scale(0.24688) translate(-0,-0)"><g id="OVi10Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi10Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="OVi10Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="OVi10Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="260" y="1161.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">横断 A 認証・テナント</text>
  <text x="260" y="1178.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">利用者 → 入口 → DB（RLS 案）</text>
  <text x="260" y="1195.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">の 3 点で確かめる</text>
  <rect x="370" y="1144" width="228" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon S3</title><rect x="376.0" y="1163.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(379.1,1166.1) scale(0.24688) translate(-0,-0)"><g id="OVi11Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi11Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="OVi11Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="OVi11Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="OVi11Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="498" y="1161.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">横断 B 監査・記録・法令</text>
  <text x="498" y="1178.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">操作と訂正の記録・インボイス</text>
  <text x="498" y="1195.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">電帳法（S3 Object Lock・仮）</text>
  <rect x="608" y="1144" width="228" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Amazon CloudWatch</title><rect x="614.0" y="1150.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(617.1,1153.6) scale(0.24688) translate(-0,-0)"><g id="OVi12Icon-Architecture/48/Arch_Amazon-CloudWatch_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi12Icon-Architecture-BG/48/Management-Governance" fill="#E7157B"> <rect id="OVi12Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M42.184,39.3811216 C42.184,37.1282698 40.347,35.2954581 38.089,35.2954581 C35.831,35.2954581 33.995,37.1282698 33.995,39.3811216 C33.995,41.6339735 35.831,43.4667852 38.089,43.4667852 C40.347,43.4667852 42.184,41.6339735 42.184,39.3811216 L42.184,39.3811216 Z M44.184,39.3811216 C44.184,42.7344587 41.45,45.4622252 38.089,45.4622252 C34.729,45.4622252 31.995,42.7344587 31.995,39.3811216 C31.995,36.0277846 34.729,33.3000181 38.089,33.3000181 C41.45,33.3000181 44.184,36.0277846 44.184,39.3811216 L44.184,39.3811216 Z M50.743,49.6157337 L45.846,45.2157884 C45.524,45.6398194 45.17,46.0379097 44.785,46.4050706 L49.671,50.8030205 C49.997,51.0953525 50.505,51.0714072 50.802,50.744155 C51.096,50.4179006 51.07,49.9110588 50.743,49.6157337 L50.743,49.6157337 Z M38.089,47.091502 C42.351,47.091502 45.818,43.6324067 45.818,39.3811216 C45.818,35.1298366 42.351,31.6707413 38.089,31.6707413 C33.829,31.6707413 30.362,35.1298366 30.362,39.3811216 C30.362,43.6324067 33.829,47.091502 38.089,47.091502 L38.089,47.091502 Z M52.081,48.1341194 C53.227,49.1667597 53.319,50.9357173 52.288,52.0801021 C51.735,52.6897091 50.971,53 50.205,53 C49.538,53 48.868,52.7655358 48.333,52.2866302 L43.172,47.6412457 C41.691,48.5521641 39.954,49.0869421 38.089,49.0869421 C32.725,49.0869421 28.362,44.7328919 28.362,39.3811216 C28.362,34.0293514 32.725,29.6753012 38.089,29.6753012 C43.454,29.6753012 47.818,34.0293514 47.818,39.3811216 C47.818,40.8447769 47.482,42.2286146 46.897,43.4757646 L52.081,48.1341194 Z M17.697,23.5383254 C17.697,23.9394088 17.72,24.3384968 17.767,24.722619 C17.802,25.0059715 17.713,25.2913194 17.524,25.5048315 C17.375,25.6714508 17.177,25.7831954 16.961,25.8241019 C15.084,26.3079961 12,27.7716514 12,32.1566309 C12,35.4800363 13.836,37.3138458 15.377,38.2676661 C16.049,38.6897017 16.64,38.9052092 17.138,38.9101978 L26.127,38.9101978 L26.127,40.9056378 L17.127,40.9056378 C16.243,40.8966584 15.3,40.577388 14.317,39.9588015 C12.708,38.9640747 10,36.6214281 10,32.1566309 C10,26.8876715 13.526,24.8642953 15.71,24.117003 C15.702,23.924443 15.697,23.7308853 15.697,23.5383254 C15.697,19.1603299 18.673,14.6217015 22.621,12.9784566 C27.232,11.0508615 32.119,12.0066773 35.687,15.5336176 C36.734,16.5672555 37.604,17.8084192 38.285,19.2361566 C39.203,18.5507229 40.304,18.1745825 41.459,18.1745825 C43.874,18.1745825 46.587,19.9684831 47.122,23.8895228 C50.58,24.7216213 54,27.27778 54,32.2174919 C54,35.1078868 52.864,37.4565197 50.713,39.0089721 L49.541,37.3926656 C51.173,36.2143583 52,34.4733368 52,32.2174919 C52,27.2388689 47.811,25.9997007 46.01,25.6983892 C45.743,25.6534918 45.505,25.5018384 45.351,25.2793468 C45.208,25.071821 45.15,24.8184001 45.186,24.5709656 C44.931,21.5319104 43.141,20.1700225 41.459,20.1700225 C40.402,20.1700225 39.409,20.6858438 38.734,21.5857873 C38.514,21.8791169 38.156,22.0297727 37.786,21.9748981 C37.422,21.9210212 37.118,21.6715912 36.993,21.3263801 C36.359,19.5743837 35.446,18.1027466 34.281,16.9513777 C32.851,15.5396039 28.933,12.506535 23.391,14.81925 C20.198,16.1492108 17.697,19.9784603 17.697,23.5383254 L17.697,23.5383254 Z" id="OVi12Amazon-CloudWatch_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>GitHub Actions</title><rect x="614.0" y="1175.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(617.1,1178.6) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="736" y="1161.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">横断 C 運用</text>
  <text x="736" y="1178.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ジョブ・監視（CloudWatch）</text>
  <text x="736" y="1195.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">課金計測・リリース（Actions）</text>
  <text x="720.667" y="507" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">認証した要求だけを通す</text>
  <text x="258" y="757" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">すぐに照会・更新</text>
  <text x="737.75" y="766" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳を会計へ</text>
  <text x="258" y="917" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定した結果</text>
  <text x="106" y="916" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">取引を同期</text>
  <circle cx="18" cy="1530" r="9" fill="var(--text)"/>
  <text x="18" y="1534.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <text x="34" y="1535" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">作り方</text>
  <text x="34" y="1553" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">何で作るか</text>
  <text x="132" y="1274" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データモデル（仮。範囲は未決 Q-40）: 縦 5 段 × 横 4 列で、マスタと取引の型をそろえる</text>
  <text x="318" y="1298" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">自社組織</text>
  <text x="466" y="1298" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">取引先</text>
  <text x="614" y="1298" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">品目</text>
  <text x="762" y="1298" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">横断</text>
  <text x="132" y="1323" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">リファレンス</text>
  <text x="318" y="1322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">役職・等級</text>
  <text x="466" y="1322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">取引先の区分</text>
  <text x="614" y="1322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">品目区分</text>
  <text x="762" y="1322.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">通貨・税区分</text>
  <text x="132" y="1351" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">リソース</text>
  <text x="318" y="1350.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">組織・従業員 ●</text>
  <text x="466" y="1350.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">取引先・拠点 ●</text>
  <text x="614" y="1350.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">品目 ●</text>
  <text x="762" y="1350.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">—</text>
  <text x="132" y="1379" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">関係</text>
  <text x="318" y="1378.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">所属 ●</text>
  <text x="466" y="1378.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">取引先の役割 ●</text>
  <text x="614" y="1378.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">品目 × 拠点（仮）●</text>
  <text x="762" y="1378.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">コード対応表 ●</text>
  <text x="132" y="1407" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">ビジネスルール</text>
  <text x="318" y="1406.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">承認経路</text>
  <text x="466" y="1406.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">取引条件 ●</text>
  <text x="614" y="1406.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">単位換算 ●</text>
  <text x="762" y="1406.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">採番の規則</text>
  <text x="132" y="1435" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">取引・残高</text>
  <text x="318" y="1434.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">勤怠・給与</text>
  <text x="466" y="1434.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">受注・請求</text>
  <text x="614" y="1434.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">在庫・残高 ◆</text>
  <text x="762" y="1434.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">伝票の連結 ◆</text>
  <text x="132" y="1464" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">● ゴールデンマスタ（23 件）　◆ 共通トランザクション（4 件）　無印は共通コードか個別。全 63 件の抜粋</text>
  <text x="132" y="1502" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">AI 駆動開発の輪（目指す構成）: 人が決め、Claude Code が作り、GitHub で確かめて AWS に反映する</text>
  <text x="132" y="1522" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">行き来する物: Issue・knowledge/ の YAML・台帳の差分・ER 図・DDL 案・構成案と ADR・検査の記録・Pages の文書</text>
  <rect x="132" y="1564" width="104" height="224" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="184" y="1646.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <text x="184" y="1663.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">依頼と承認</text>
  <text x="184" y="1680.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PM・業務の担当</text>
  <text x="184" y="1697.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">スチュワード</text>
  <text x="184" y="1714.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">アーキ担当</text>
  <g transform="translate(173.0,1594.0)"><circle cx="11.00" cy="6.23" r="4.58" fill="none" stroke="var(--text)" stroke-width="2.02" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.20 21.08 Q2.75 12.10 11.00 12.10 Q19.25 12.10 19.80 21.08" fill="none" stroke="var(--text)" stroke-width="2.02" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="280" y="1564" width="160" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="286.0" y="1595.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(289.1,1598.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="374" y="1585" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="374" y="1602" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">知識を読み、</text>
  <text x="374" y="1619" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">データモデル・構成の</text>
  <text x="374" y="1636" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">案を作る</text>
  <rect x="484" y="1564" width="132" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="490.0" y="1595.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(493.1,1598.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="564" y="1593.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="564" y="1610.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Issue・PR</text>
  <text x="564" y="1627.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">版と承認の記録</text>
  <rect x="660" y="1564" width="176" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub Actions</title><rect x="666.0" y="1595.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(669.1,1598.1) scale(0.65833) translate(-0,-0)"><g fill="#2088FF"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g></g></g>
  <text x="762" y="1593.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub Actions</text>
  <text x="762" y="1610.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">検査 V1〜V8</text>
  <text x="762" y="1627.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">別の AI の講評</text>
  <rect x="660" y="1704" width="176" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <g><title>Amazon ECS</title><rect x="666.0" y="1722.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(669.1,1725.6) scale(0.24688) translate(-0,-0)"><g id="OVi13Icon-Architecture/48/Arch_Amazon-Elastic-Container-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi13Icon-Architecture-BG/48/Compute" fill="#ED7100"> <rect id="OVi13Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M50,36.3822466 L44,33.3822885 L44,25.0004058 C44,24.6374109 43.803,24.3024156 43.485,24.1264181 L35,19.412484 L35,12.7495773 L50,21.5724538 L50,36.3822466 Z M51.507,20.1384739 L34.507,10.1386138 C34.199,9.95761637 33.815,9.95461641 33.504,10.1326139 C33.192,10.3106114 33,10.6416068 33,11.0006018 L33,20.0004758 C33,20.3634707 33.197,20.6984661 33.515,20.8744636 L42,25.5883976 L42,34.0002799 C42,34.3792746 42.214,34.7252697 42.553,34.8952674 L50.553,38.8952114 C50.694,38.9652104 50.847,39.0002099 51,39.0002099 C51.183,39.0002099 51.365,38.9502106 51.525,38.851212 C51.82,38.6682146 52,38.3472191 52,38.0002239 L52,21.0004618 C52,20.6464668 51.812,20.3184714 51.507,20.1384739 L51.507,20.1384739 Z M32,51.8280304 L15,41.4391758 L15,21.5544541 L29,12.8045765 L29,19.4464836 L21.47,24.1524177 C21.178,24.3354152 21,24.6554107 21,25.0004058 L21,38.0002239 C21,38.351219 21.185,38.6772144 21.485,38.8572119 L31.485,44.857128 C31.789,45.0401254 32.167,45.0481253 32.479,44.8781277 L42.988,39.1462079 L48.035,42.0291675 L32,51.8280304 Z M50.496,41.1321801 L43.496,37.1322361 C43.194,36.9592385 42.825,36.9562385 42.521,37.1222362 L32.023,42.8481561 L23,37.4342318 L23,25.5543981 L30.53,20.848464 C30.822,20.6654665 31,20.345471 31,20.0004758 L31,11.0006018 C31,10.6366069 30.803,10.3026115 30.484,10.125614 C30.168,9.9486165 29.778,9.95961634 29.47,10.1526136 L13.47,20.1524737 C13.178,20.3354711 13,20.6554667 13,21.0004618 L13,42.0001679 C13,42.3481631 13.182,42.6711585 13.479,42.854156 L31.479,53.854002 C31.639,53.9510007 31.819,54 32,54 C32.181,54 32.361,53.9510007 32.521,53.854002 L50.521,42.854156 C50.823,42.6691586 51.005,42.3391632 51.0001004,41.9851681 C50.995,41.6321731 50.803,41.3071776 50.496,41.1321801 L50.496,41.1321801 Z" id="OVi13Amazon-Elastic-Container-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon Aurora</title><rect x="666.0" y="1747.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(669.1,1750.6) scale(0.24688) translate(-0,-0)"><g id="OVi14Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi14Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="OVi14Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="OVi14Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="762" y="1733.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS へ反映</text>
  <text x="762" y="1750.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ECS の 1 回実行で</text>
  <text x="762" y="1767.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Aurora に DDL を反映</text>
  <rect x="280" y="1704" width="336" height="84" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="286.0" y="1722.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(289.1,1725.6) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <g><title>AWS Glue</title><rect x="286.0" y="1747.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(289.1,1750.6) scale(0.24688) translate(-0,-0)"><g id="OVi15Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="OVi15Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="OVi15Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="OVi15AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="462" y="1733.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">知識と記録</text>
  <text x="462" y="1750.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">knowledge/ とタグ（GitHub）・task-log・Memory</text>
  <text x="462" y="1767.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">将来は AWS Glue Data Catalog にも同期する</text>
  <rect x="555.12" y="1692" width="56.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="583.56" y="1705.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N7</text>
  <text x="258" y="1592" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">依頼</text>
  <text x="258" y="1732" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">直す</text>
  <text x="360" y="1556" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認（main に入れるのは人）</text>
  <text x="462" y="1592" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">PR</text>
  <text x="638" y="1592" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">起動</text>
  <text x="734" y="1680" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">合格と承認の後</text>
  <text x="638" y="1732" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">記録</text>
  <text x="638" y="1717" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">反映の</text>
  <text x="532" y="1680" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認した差分</text>
  <text x="346" y="1680" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">知識が戻る</text>
  <circle cx="18" cy="1895" r="9" fill="var(--text)"/>
  <text x="18" y="1899.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <text x="34" y="1900" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">環境</text>
  <text x="34" y="1918" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">開発・本番</text>
  <rect x="132" y="1846" width="152" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>AWS</title><rect x="138.0" y="1860.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(141.1,1863.1) scale(0.395) translate(-0,-0)"><g id="OVi16Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="OVi16Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="OVi16Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <text x="222" y="1867" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AWS</text>
  <text x="222" y="1884" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">本番（東京を想定）</text>
  <rect x="294" y="1846" width="148" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Vercel</title><rect x="300.0" y="1860.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(303.1,1863.1) scale(0.65833) translate(-0,-0)"><g fill="#000000"><path d="m12 1.608 12 20.784H0Z"/></g></g></g>
  <text x="382" y="1867" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Vercel</text>
  <text x="382" y="1884" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC 段階</text>
  <rect x="452" y="1846" width="120" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>GitHub</title><rect x="458.0" y="1860.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(461.1,1863.1) scale(0.65833) translate(-0,-0)"><g fill="#181717"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></g></g></g>
  <text x="526" y="1867" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <text x="526" y="1884" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">版の管理・公開</text>
  <rect x="582" y="1846" width="116" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Docker</title><rect x="588.0" y="1860.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(591.1,1863.1) scale(0.65833) translate(-0,-0)"><g fill="#6172FF"><path d="M20.5 5A2.5 2.5 0 0 0 18 7.5 2.5 2.5 0 0 0 15.5 5H12v2a3 3 0 0 0 3 3h1.5v1.5H15A4.5 4.5 0 0 1 10.5 7V5H4a4 4 0 0 0-4 4v6a4 4 0 0 0 4 4h11a4 4 0 0 0 4-4v-5h2a3 3 0 0 0 3-3V5Z"/></g></g></g>
  <text x="654" y="1867" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Docker</text>
  <text x="654" y="1884" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発環境</text>
  <rect x="708" y="1846" width="128" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Ubuntu</title><rect x="714.0" y="1860.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(717.1,1863.1) scale(0.65833) translate(-0,-0)"><g fill="#E95420"><path d="M17.61.455a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zM12.92.8C8.923.777 5.137 2.941 3.148 6.451a4.5 4.5 0 0 1 .26-.007 4.92 4.92 0 0 1 2.585.737A8.316 8.316 0 0 1 12.688 3.6 4.944 4.944 0 0 1 13.723.834 11.008 11.008 0 0 0 12.92.8zm9.226 4.994a4.915 4.915 0 0 1-1.918 2.246 8.36 8.36 0 0 1-.273 8.303 4.89 4.89 0 0 1 1.632 2.54 11.156 11.156 0 0 0 .559-13.089zM3.41 7.932A3.41 3.41 0 0 0 0 11.342a3.41 3.41 0 0 0 3.41 3.409 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zm2.027 7.866a4.908 4.908 0 0 1-2.915.358 11.1 11.1 0 0 0 7.991 6.698 11.234 11.234 0 0 0 2.422.249 4.879 4.879 0 0 1-.999-2.85 8.484 8.484 0 0 1-.836-.136 8.304 8.304 0 0 1-5.663-4.32zm11.405.928a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41z"/></g></g></g>
  <text x="786" y="1867" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Ubuntu</text>
  <text x="786" y="1884" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">開発。本番は仮</text>
  <rect x="132" y="1908" width="152" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="138.0" y="1922.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(141.1,1925.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="222" y="1929" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Claude Code</text>
  <text x="222" y="1946" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI 駆動開発の作業場</text>
  <rect x="294" y="1908" width="148" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>PostgreSQL</title><rect x="300.0" y="1922.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(303.1,1925.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <text x="382" y="1929" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PostgreSQL</text>
  <text x="382" y="1946" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">本体の DB（想定）</text>
  <rect x="452" y="1908" width="120" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Python</title><rect x="458.0" y="1922.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(461.1,1925.1) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <text x="526" y="1929" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Python</text>
  <text x="526" y="1946" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">販売・新規(仮)</text>
  <rect x="582" y="1908" width="116" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Java</title><rect x="588.0" y="1922.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border2)" stroke-width="1"/><g transform="translate(591.08,1925.08) scale(0.66) translate(-0,-0)"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z" fill="#000000"/></g></g>
  <text x="654" y="1929" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Java</text>
  <text x="654" y="1946" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">生産（仮）</text>
  <rect x="708" y="1908" width="128" height="50" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>TypeScript</title><rect x="714.0" y="1922.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(717.1,1925.1) scale(0.65833) translate(-0,-0)"><g fill="#3178C6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g></g></g>
  <text x="786" y="1929" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">TypeScript</text>
  <text x="786" y="1946" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面</text>
  <circle cx="18" cy="2040" r="9" fill="var(--text)"/>
  <text x="18" y="2044.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <text x="34" y="2045" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">請負・受託</text>
  <text x="34" y="2063" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">SES を含む</text>
  <rect x="132" y="2006" width="132.8" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(139.0,2036.0)"><circle cx="10.00" cy="10.00" r="5.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10.00" cy="10.00" r="2.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M16.00,10.00 L19.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M4.00,10.00 L1.00,10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,16.00 L10.00,19.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M10.00,4.00 L10.00,1.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,14.24 L16.36,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,14.24 L3.64,16.36" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M14.24,5.76 L16.36,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M5.76,5.76 L3.64,3.64" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="212.4" y="2024.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ERP</text>
  <text x="212.4" y="2042.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">カスタマイズ</text>
  <text x="212.4" y="2059.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ アドオン環境</text>
  <text x="212.4" y="2076.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（案）</text>
  <rect x="274.8" y="2006" width="132.8" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(281.8,2036.0)"><path d="M2.50 4.33 C2.50 0.67 17.50 0.67 17.50 4.33 V15.67 C17.50 19.33 2.50 19.33 2.50 15.67 Z M2.50 4.33 C2.50 8.00 17.50 8.00 17.50 4.33 M2.50 10.00 C2.50 13.67 17.50 13.67 17.50 10.00" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="355.2" y="2024.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">現行レガシーの</text>
  <text x="355.2" y="2042.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX 移行</text>
  <text x="355.2" y="2059.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ 初期移行費用</text>
  <text x="355.2" y="2076.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（収益源）</text>
  <rect x="417.6" y="2006" width="132.8" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(424.6,2036.0)"><rect x="1.33" y="2.50" width="17.33" height="15.00" rx="1.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.33 7.00 H18.67" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="498" y="2033.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">他新規開発</text>
  <text x="498" y="2050.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ 受託追加開発</text>
  <text x="498" y="2067.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（収益源）</text>
  <rect x="560.4" y="2006" width="132.8" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(567.4,2036.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="640.8" y="2042" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">SES</text>
  <text x="640.8" y="2059" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ 業務の知識</text>
  <rect x="703.2" y="2006" width="132.8" height="80" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(710.2,2036.0)"><rect x="1.67" y="1.67" width="16.67" height="16.67" rx="2" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="783.6" y="2033.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI 受託開発</text>
  <text x="783.6" y="2050.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">→ ERP に加わる</text>
  <text x="783.6" y="2067.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（解釈）</text>
  <path transform="translate(377,34)" d="M10 1.7 V-1.6 M7 8.4 V10.4 M13 8.4 V10.4 M7 14 H13" fill="none" stroke="var(--text)" stroke-width="1.8" stroke-linecap="round"/>
  <path transform="translate(710.2,2036)" d="M10 1.7 V-1.6 M7 8.4 V10.4 M13 8.4 V10.4 M7 14 H13" fill="none" stroke="var(--text)" stroke-width="1.8" stroke-linecap="round"/>
  <path transform="translate(377,263)" d="M6 14.6 V10.6 M10 14.6 V5.6 M14 14.6 V8.4" fill="none" stroke="var(--text)" stroke-width="1.8" stroke-linecap="round"/>
  <path transform="translate(697,1079)" d="M6 14.6 V10.6 M10 14.6 V5.6 M14 14.6 V8.4" fill="none" stroke="var(--text)" stroke-width="1.8" stroke-linecap="round"/>
  <text x="170" y="109" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">すべてのユーザー企業における様々な成長を GrowthNow と AX 化でフルサポート</text>
  <text x="170" y="347" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">製品の上で AI が業務を回す</text>
  <text x="712" y="347" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">アドオンも外部も入口を通る</text>
  <text x="170" y="1239" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">作って反映する</text>
  <text x="488" y="1802" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">請負・受託・SES の業務の知識（使える範囲は未決 N31）</text>
  <text x="840" y="1239" text-anchor="end" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">将来の移行（中身は未決）</text>
  <text x="981" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--muted)">事業の数字</text>
  <rect x="888" y="34" width="186" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="59" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">市場</text>
  <text x="981" y="76" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">法人 233 万社</text>
  <text x="981" y="93" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企業 163 万社</text>
  <text x="981" y="110" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">労働者 7,000 万人</text>
  <rect x="888" y="222" width="186" height="128" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="248" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">比較</text>
  <text x="981" y="265" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">D365 BC</text>
  <text x="981" y="282" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">@20,000 円/月</text>
  <text x="981" y="299" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SAS 初期 7,000 万円</text>
  <text x="981" y="316" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ランニング 1,000 万円</text>
  <text x="981" y="333" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（@16,000 円/月）</text>
  <rect x="888" y="474" width="186" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="499" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">目標</text>
  <text x="981" y="516" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">120 億 / 5 年以内</text>
  <text x="981" y="533" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">@8,000 円（20 倍）</text>
  <text x="981" y="550" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">社数・ライセンスは同じ</text>
  <rect x="888" y="614" width="186" height="110" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="639.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">現状クラウドサービス</text>
  <text x="981" y="656.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">6 億（@400 円/月）</text>
  <text x="981" y="673.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">830 社・18 万ライセンス</text>
  <text x="981" y="690.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">勤怠・経費・明細の利用</text>
  <text x="981" y="707.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">年額かは未確認</text>
  <circle cx="894" cy="610" r="9" fill="var(--text)"/>
  <text x="894" y="614.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="999.2" y="602" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1034.6" y="615.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-15</text>
  <text x="936" y="588" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">単価を 20 倍に</text>
  <text x="981" y="1274" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">収益源</text>
  <text x="981" y="1292" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">番号は、出どころの段</text>
  <rect x="888" y="1304" width="186" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="1324" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ライセンスフィー</text>
  <text x="981" y="1341" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">月額（単位は未決）</text>
  <circle cx="902" cy="1328" r="9" fill="var(--text)"/>
  <text x="902" y="1332.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="888" y="1362" width="186" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="1384.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">初期移行費用</text>
  <text x="981" y="1401.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">導入のとき</text>
  <text x="981" y="1418.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">レガシーの AX 移行</text>
  <circle cx="902" cy="1394" r="9" fill="var(--text)"/>
  <text x="902" y="1398.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <circle cx="902" cy="1415" r="9" fill="var(--text)"/>
  <text x="902" y="1419.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="888" y="1442" width="186" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="1464.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">受託追加開発</text>
  <text x="981" y="1481.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">導入後のアドオン</text>
  <text x="981" y="1498.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">他新規開発</text>
  <circle cx="902" cy="1474" r="9" fill="var(--text)"/>
  <text x="902" y="1478.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <circle cx="902" cy="1495" r="9" fill="var(--text)"/>
  <text x="902" y="1499.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <rect x="888" y="1522" width="186" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="981" y="1542" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AX コンサルフィー</text>
  <text x="981" y="1559" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AX コンサルティング</text>
  <circle cx="902" cy="1546" r="9" fill="var(--text)"/>
  <text x="902" y="1550.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <text x="10" y="2124" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <path d="M50.0,2114.0 A13.0,4.0 0 0 1 76.0,2114.0 V2126.0 A13.0,4.0 0 0 1 50.0,2126.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M50.0,2114.0 A13.0,4.0 0 0 0 76.0,2114.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="82" y="2124" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <circle cx="122.92" cy="2120" r="9.5" fill="var(--text)"/><text x="122.92" y="2124.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="137.92" y="2124" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">段の番号</text>
  <rect x="203.92000000000002" y="2112" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.4"/>
  <text x="235.92" y="2124" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">★ ブループリントの黄色の網掛け（1 月の主な対象）</text>
  <rect x="550.8" y="2112" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="582.8" y="2124" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来作る</text>
  <rect x="648.8" y="2111" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="666.8" y="2124.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="690.8" y="2124" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決。番号は台帳の番号</text>
  <rect x="858.8" y="2111" width="22" height="18" rx="3" fill="none" stroke="var(--muted)" stroke-width="1.2"/><path d="M840.8 2120 L858.8 2120" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aOV)"/>
  <text x="886.8" y="2124" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠の中の全部が相手</text>
  <path d="M50 2144 L84 2144" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aOV)"/>
  <text x="90" y="2148" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">支える・渡す</text>
  <path d="M180.0 2144 L214.0 2144" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aOV)"/>
  <text x="220" y="2148" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">後から写す・移す</text>
  <text x="352" y="2148" text-anchor="start" font-size="12" font-weight="700" fill="var(--text)">この図は目指す構成。2 つの HUB・アプリどうしの連携・AI 駆動開発の輪は、まだ作っていない</text>
</svg>

<!-- /diagram:a-20 -->

### 2.3 柱 3 — インプリメント設計の素案

| # | 作るもの | 成果物一覧 | 依存する未決 | 中身 |
|---|---|---|---|---|
| 3-1 | **文書の位置づけ** | E-3・E-5 | 社内の既存の標準（Q-24） | インプリメント設計の文書を、**要件定義の成果物に入れるか、社内の作り方の文書として分けるか**を決める |
| 3-2 | サブ設計の穴の明示 | E-5〜E-7 | 文書の位置づけ（3-1） | ツールと内容のサブ設計 9 本（知見集を除く）のうち、2 月に決めることと素案のまま持ち込むことを分ける |
| 3-3 | 小さな試行（任意） | — | 定義の原本の置き場所（N7）・知識の形式（N10） | AI 駆動開発の将来像の生成の段階 G1（台帳を YAML にして検査を 1 つ動かす）を試すか |

文書の位置づけ（3-1）の補い:

- 対象は、親（[システムインプリメント設計](system-implementation-design.md)）、サブ設計 10 本（ツールと内容の設計 9 本と知見集 1 本）、[AI 駆動開発の将来像](architecture/06-ai-driven-future.md)
- 社内に既存の標準があるか（Q-24）で、分け方が変わる

---

## 3. 週ごとの計画

1/31 までに「2 月に要件定義を始められる状態」にする（D-10）ための週ごとの段取りの図で、アーキを先に、費用は年明け、ブランディング・マーケティングは後半に置く。
左から右へ週が進み、横の矢印は帯の中の流れ、帯をまたぐ矢印は柱の間の依存か、オーナーの判断が効く先を指す。右端の 2 月の PJ 開始に、3 本の柱が集まる。

<!-- diagram:n-01 -->

<svg viewBox="0 -28 1084 580" role="img" aria-label="事前整理の週次計画（12/16〜1/29）。週は矢羽で、P1 12/16〜18、P2 12/21〜25、年末年始は休み（仮定）、P3 1/5〜8、P4 1/12〜15、P5 1/18〜22、P6 1/25〜29、右端が 2 月の PJ 開始。横の帯は上から柱 1 企画、オーナーの判断、柱 2 アーキ、柱 3 インプリ。横の矢印は帯の中の流れで、各帯の通し読みと 2 月の入口から 2 月へ進む。帯をまたぐ矢印は、共通トランザクションとサービス HUB 2 案から比較の観点と重みの判断へ、費用の試算から HUB の方式の判断へ、その判断から食い違いの反映へ、ターゲットの判断から目標シナリオ・ブランディングへ、価格の判断からマーケティングへ、MVP の範囲の判断から素案の確定へ、スタックの前提から穴の明示へ。実働はカレンダー上 27 日で、オーナーが使える時間は未確認。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aN01" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bN01" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M108 0 H231 L240 24 L231 48 H108 L117 24 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M244 0 H385 L394 24 L385 48 H244 L253 24 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M450 0 H579 L588 24 L579 48 H450 L459 24 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M592 0 H725 L734 24 L725 48 H592 L601 24 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M738 0 H869 L878 24 L869 48 H738 L747 24 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M882 0 H989 L998 24 L989 48 H882 L891 24 Z" fill="color-mix(in srgb,var(--accent) 9%,var(--bg3))" stroke="var(--accent)"/>
  <path d="M1004 0 H1075 L1084 24 L1075 48 H1004 L1013 24 Z" fill="color-mix(in srgb,var(--accent) 18%,var(--bg3))" stroke="var(--accent)"/>
  <rect x="0" y="54" width="1000" height="92" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="54" width="104" height="92" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="150" width="1000" height="124" fill="var(--bg3)" stroke="var(--border)"/>
  <rect x="0" y="150" width="104" height="124" fill="var(--bg4)" stroke="var(--border)"/>
  <g transform="translate(8.0,166.0)"><circle cx="9.00" cy="5.10" r="3.75" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/><path d="M1.80 17.25 Q2.25 9.90 9.00 9.90 Q15.75 9.90 16.20 17.25" fill="none" stroke="var(--text)" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="0" y="278" width="1000" height="102" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="278" width="104" height="102" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="0" y="384" width="1000" height="108" fill="var(--bg2)" stroke="var(--border)"/>
  <rect x="0" y="384" width="104" height="108" fill="var(--bg4)" stroke="var(--border)"/>
  <rect x="396" y="0" width="50" height="492" fill="var(--bg4)" stroke="var(--border2)"/>
  <path d="M232 89.5 L248 89.5" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M388 89.5 L456 89.5" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M576 89.5 L598 89.5" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M722 89.5 L744 89.5" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M866 89.5 L886 89.5" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M232 317 L248 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M388 317 L456 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M576 317 L598 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M722 317 L744 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M866 317 L886 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M388 438 L456 438" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M576 438 L598 438" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M722 438 L744 438" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M866 438 L886 438" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M990 89.5 L1010 89.5" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M990 204 L1010 204" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M990 317 L1010 317" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M990 438 L1010 438" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M172 287 L172 250" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M516 118 L516 158" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M318 158 L318 138 L630 138 L630 118" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M692 158 L692 138 L784 138 L784 118" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M516 250 L516 266 L660 266 L660 287" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M516 347 L516 399" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <path d="M866 204 L876 204 L876 372 L805 372 L805 399" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aN01)"/>
  <text x="176" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">P1</text>
  <text x="176" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">12/16〜18</text>
  <text x="321" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">P2</text>
  <text x="321" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">12/21〜25</text>
  <text x="521" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">P3</text>
  <text x="521" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1/5〜8</text>
  <text x="665" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">P4</text>
  <text x="665" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1/12〜15</text>
  <text x="810" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">P5</text>
  <text x="810" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1/18〜22</text>
  <text x="942" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">P6</text>
  <text x="942" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">1/25〜29</text>
  <text x="1046" y="22" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">2 月</text>
  <text x="1046" y="38" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PJ 開始</text>
  <text x="6" y="79.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">柱 1 企画</text>
  <text x="6" y="97.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">費用・</text>
  <text x="6" y="114.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ターゲット・</text>
  <text x="6" y="131.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ブランド・マーケ</text>
  <text x="6" y="202" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">オーナー</text>
  <text x="6" y="220" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">の判断</text>
  <text x="6" y="238" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">その週に</text>
  <text x="6" y="255" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">決めていただく</text>
  <text x="6" y="325.5" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">柱 2 アーキ</text>
  <text x="6" y="343.5" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">ブループリント</text>
  <text x="6" y="426" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">柱 3 インプリ</text>
  <text x="6" y="444" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">インプリメント</text>
  <text x="6" y="461" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">設計の素案</text>
  <text x="421" y="15" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">年末</text>
  <text x="421" y="31" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">年始</text>
  <text x="421" y="48" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">休み</text>
  <text x="421" y="64" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（仮定）</text>
  <rect x="112" y="61" width="120" height="57" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="172" y="77" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未決の確認</text>
  <text x="172" y="94" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">期限が 12/12 の</text>
  <text x="172" y="111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未決 7 件</text>
  <rect x="248" y="61" width="140" height="57" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="318" y="85.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">背景・競合</text>
  <text x="318" y="102.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ターゲットの素案</text>
  <rect x="456" y="61" width="120" height="57" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="516" y="85.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">費用の試算</text>
  <text x="516" y="102.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">価格・開発・運用費</text>
  <rect x="598" y="61" width="124" height="57" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="660" y="85.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">目標シナリオ</text>
  <text x="660" y="102.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ブランディング</text>
  <rect x="744" y="61" width="122" height="57" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="805" y="85.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">マーケティング</text>
  <text x="805" y="102.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ロードマップ・MVP</text>
  <rect x="886" y="61" width="104" height="57" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="938" y="85.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">通し読み</text>
  <text x="938" y="102.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">企画素案 1 冊</text>
  <rect x="112" y="158" width="120" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="172" y="182.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">比較の観点</text>
  <text x="172" y="200.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">と重み</text>
  <text x="172" y="217.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">リアルタイムの線</text>
  <text x="172" y="234.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">N20</text>
  <rect x="248" y="158" width="140" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="318" y="174.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ターゲット</text>
  <text x="318" y="191.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">D-16 で決定</text>
  <text x="318" y="208.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">MDM の削除の扱い</text>
  <text x="318" y="225.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">与信・操作の記録</text>
  <text x="318" y="242.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">の共通化 N22</text>
  <rect x="456" y="158" width="120" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="516" y="174" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">課金単位・</text>
  <text x="516" y="192" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">クラウド</text>
  <text x="516" y="209" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス HUB の</text>
  <text x="516" y="226" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">方式 N21</text>
  <text x="516" y="243" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">停止時の受注 N25</text>
  <rect x="598" y="158" width="124" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="660" y="208.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">価格 Q-14</text>
  <rect x="744" y="158" width="122" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="805" y="208.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">MVP の範囲</text>
  <rect x="886" y="158" width="104" height="92" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="938" y="200" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">2 月の入口</text>
  <text x="938" y="217" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">入場条件 8 つ</text>
  <rect x="112" y="287" width="120" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="172" y="304" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通</text>
  <text x="172" y="322" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">トランザクション</text>
  <text x="172" y="339" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">サービス HUB 2 案</text>
  <rect x="248" y="287" width="140" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="318" y="313" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">全体図の更新</text>
  <text x="318" y="330" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">MDM の入口</text>
  <rect x="456" y="287" width="120" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="516" y="313" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">スタックの前提</text>
  <text x="516" y="330" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">論点の起票</text>
  <rect x="598" y="287" width="124" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="660" y="304.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">食い違いの反映</text>
  <text x="660" y="321.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">システム構成・</text>
  <text x="660" y="338.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">インフラ構成の 6 点</text>
  <rect x="744" y="287" width="122" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="805" y="321.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">整合の確認</text>
  <rect x="886" y="287" width="104" height="60" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="938" y="313" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">通し読み</text>
  <text x="938" y="330" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ブループリント</text>
  <rect x="248" y="399" width="140" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="318" y="417" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">位置づけの案</text>
  <text x="318" y="434" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">システムインプリメント</text>
  <text x="318" y="451" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">設計・サブ設計 7 本・</text>
  <text x="318" y="468" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI 駆動開発の将来像</text>
  <rect x="456" y="399" width="120" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="516" y="434" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">穴の明示</text>
  <text x="516" y="451" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 月に決めること</text>
  <rect x="598" y="399" width="124" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="660" y="434" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">小さな試行</text>
  <text x="660" y="451" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（任意）</text>
  <rect x="744" y="399" width="122" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="805" y="442.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">素案の確定</text>
  <rect x="886" y="399" width="104" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="938" y="434" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">通し読み</text>
  <text x="938" y="451" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">インプリ素案</text>
  <rect x="1010" y="61" width="74" height="416" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1047" y="231" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">2 月</text>
  <text x="1047" y="248" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PJ 開始</text>
  <text x="1047" y="265" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要件定義へ</text>
  <text x="1047" y="282" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">日程は</text>
  <text x="1047" y="299" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">2 月に</text>
  <text x="1047" y="316" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">決まる</text>
  <text x="10" y="511" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">実働はカレンダー上 27 日（12/29〜1/4 と 1/11 を休みと仮定）。オーナーが使える時間は未確認</text>
  <text x="10" y="540" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="528" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="82" y="540" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">任意</text>
  <path d="M124.0 536 L158.0 536" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aN01)"/>
  <text x="164" y="540" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">流れと依存（帯をまたぐ線は、依存か判断の効き先）</text>
</svg>

<!-- /diagram:n-01 -->

| 週 | 期間 | 実働 | 柱 1 企画 | 柱 2 アーキ | 柱 3 インプリ | オーナーが決めること |
|---|---|---|---|---|---|---|
| **P1** | 12/16〜12/18 | 3 日 | 期限が 12/12 の未決 7 件の確認（Q-15・Q-16 ほか） | **2-1 共通トランザクションと 2 案の比較** | — | **比較の観点と重み**（サービス HUB の方式 N21 の前段）、**リアルタイムの線**（N20） |
| **P2** | 12/21〜12/25 | 5 日 | 1-1 背景・1-3 競合・1-2 ターゲットの素案 | 2-2 全体図の更新、**2-3 MDM の入口** | 3-1 位置づけの案 | ターゲット（D-16 で決定）、MDM の削除の扱い、与信・操作の記録を共通にするか（N22） |
| — | 12/28 | 1 日 | 予備 | 予備 | — | — |
| — | 12/29〜1/4 | 休み（仮定） | — | — | — | — |
| **P3** | 1/5〜1/8 | 4 日 | **1-4 価格・1-6 開発・運用費の試算**（サービス HUB の 2 案の費用を含む） | 2-5 スタックの前提、2-4 論点の起票 | 3-2 穴の明示 | 課金単位（Q-41）、**サービス HUB の方式（N21）**、ハブが止まったときの受注（N25）、データ HUB とサービス HUB の分け方（N26・N27） |
| **P4** | 1/12〜1/15 | 4 日 | 1-5 目標シナリオ、**1-7 ブランディング** | 2-4 食い違いの反映 | 3-3 試行（任意） | 価格（Q-14） |
| **P5** | 1/18〜1/22 | 5 日 | **1-8 マーケティング**、1-9 ロードマップ | 全体の整合確認 | 素案の確定 | MVP の範囲 |
| **P6** | 1/25〜1/29 | 5 日 | 企画素案の通し読み | ブループリントの通し読み | インプリ素案の通し読み | **2 月の入口の確認**（§5） |

P3 の「オーナーが決めること」の補い:

- サービス HUB の方式（N21）は、費用の試算の後に決める
- ハブが止まったときの受注（N25）は、各アプリにマスタの写しを持たせるか（データモデルの N6）と一緒に決める
- 2 つの HUB の分け方のうち、両方で持つデータの正（旧 N28）と取引の正本（旧 N29）は、D-13・D-14 で決定した（[データの置き場所と管理](architecture/05-data-future.md) §1.0）

**順番の考え方**

- **アーキを先に進める。** 共通トランザクションとサービス HUB の方式は、価格（運用費）にも MVP の範囲にも効くためである
- **ただしサービス HUB の方式（N21）は、費用の試算（P3）の後に決めてもらう**。規模・費用・保守性などで比べてから決める、というオーナー方針による。P1 では比べる観点と重みだけを合わせ、P2 の全体図の更新は**両案を並べた形**で進める
- **費用は年明けの最初の週に置く。** 価格は課金単位（Q-41）が決まらないと根拠が書けず（ターゲットは D-16 で決定）、運用費はクラウドとサービス HUB の方式で変わる
- **ブランディング・マーケティングは後半。** ターゲットと価格が決まらないと、約束する価値が書けないためである
- **価格の根拠（Q-14）・課金単位（Q-41）・言語（Q-38）は、台帳の期限 12/26 より後（P3・P4）に決める計画である。** 費用の試算とクラウドの前提が先に要るためである。台帳の期限の引き直しは保留で、期限は変えていない（N24）

---

## 4. 成果物一覧の振り分け

[成果物一覧](requirements-deliverables.md)の成果物を、事前整理で素案にするものと、2 月以降に書くものに分ける。成果物一覧の表（§1 要件定義まで / §2 要件定義から）も同じ分け方で、下の表はその要約だ。

| 区分 | 事前整理（〜1/29）で素案にする | 2 月以降に書く |
|---|---|---|
| A 企画 | A-1〜A-7、**A-8 ブランディング（新規）**、**A-9 マーケティング（新規）** | — |
| B 業務要件 | B-1 スコープ（対象・対象外の線だけ） | B-2〜B-6（業務一覧・To-Be フロー・法令要件・帳票・用語集） |
| C 機能要件 | C-4 概念データモデル（[データモデル](architecture/04-data.md) で叩き台あり）、C-5 外部 IF 一覧（済） | C-1〜C-3（機能一覧・ユースケース・権限）、C-6・C-7（アプリ改修機構・組み込み分析） |
| D 非機能 | D-2 マルチテナント（方式の候補だけ） | D-1・D-3〜D-6（非機能要求一覧・セキュリティ・性能・移行・運用） |
| E 方式・前提 | E-1 アーキテクチャ方針・E-2 技術スタック・E-8 全体図（ブループリント）、E-3・E-5（インプリ素案）、E-4 ドキュメント運用ルール | E-6・E-7（GitHub 運用標準・クラウド標準） |
| F 管理 | F-1 未決事項台帳（期限の引き直しは保留。N24）、F-2 前提・制約一覧（素案） | F-3 WBS・体制図、F-4 変更管理ルール（2 月の PJ の計画で作る） |

> **法令要件（B-4）を 2 月以降に回すのは、リスクがある。** 電子帳簿保存法・インボイスは「後から足せない」ためである（成果物一覧の旧必須度は ◎）。
> 事前整理では**対応水準の論点（Q-04）を台帳に残すところまで**とする。中身は 2 月の業務要件で書く想定。

---

## 5. 2 月の入口で揃っていてほしいもの（入場条件）

| # | 条件 | 確かめ方 |
|---|---|---|
| 1 | 企画の素案が 1 冊にまとまっていて、**決めた箇所と決めていない箇所が分かる** | A-1〜A-9 に「決定 / 仮置き / 未決（Q-NN）」が付いている |
| 2 | **ターゲットと価格の仮置き**がある | 価格の根拠（Q-14）と課金単位（Q-41）が決定か、仮置きの理由つき（ターゲットは D-16 で決定） |
| 3 | **開発・運用費の試算**がある（1 テナントあたりの AWS 費用を含む） | 試算の前提と、確かめていない前提が書いてある |
| 4 | **ブループリントの方式が決まっている**（サービス HUB の方式、共通トランザクションの範囲） | MDM に上げる範囲（Q-40）と配信方式（Q-33）が決定 |
| 5 | MDM の入口が整理されている | 画面・一括・名寄せ・API・移行 × 追加・修正・削除の表がある |
| 6 | インプリメント設計の**位置づけが決まっている** | 文書の位置づけ（3-1）が決定 |
| 7 | **2 月以降に誰が何を決めるか**が分かる | 体制（Q-25）が決まり、未決台帳の「決める人」が埋まっている |
| 8 | 未決台帳の期限が引き直されている（引き直しは保留中。N24） | 期限を過ぎた未決が 0 件か、新しい期限が付いている |
