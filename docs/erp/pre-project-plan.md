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

全体イメージ詳細は、ブループリントの配置のまま、ERP・HCM・AI 駆動開発・データモデルの整理を 1 枚にした素案である。読み方は [アーキテクチャ全体像](architecture/00-overview.md) §1.1。サービス HUB・データ HUB（D-13〜D-15）は描き込み済みである。

次が決まったら直す。

- HUB の分け方（2-1）と技術スタック（2-5）
- サービス HUB の方式（N21）と、データ HUB の置き場所（N27）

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
