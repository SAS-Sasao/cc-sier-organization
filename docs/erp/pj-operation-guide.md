# PJ 運営ガイド（AI 駆動開発前提）

| 項目 | 内容 |
|---|---|
| 作成日 | 2026-12-07 |
| ドキュメント種別 | 運営ガイド（v0.1 素案） |
| 文書 ID | **PM-01** |
| 領域 | PJ 運営 |
| 段階 | 常設 |
| 成果物 | E-4・F-3 |
| 対象 | GrowthNow 開発、および今後の AI 駆動開発案件 |
| 前提 | Claude Code × GitHub（`gh` コマンド操作） / 本番は AWS、PoC 段階は Vercel（D-12） / 開発環境は Ubuntu と Docker（D-21） |
| 履歴・確認事項 | [改版履歴](revision-history.md) ・ [確認事項一覧](verification-items.md) ・ [未決事項台帳](open-questions.md) |
| 関連 | [アーキテクチャ全体像](architecture/00-overview.md) / [システムインプリメント設計](system-implementation-design.md) / [未決事項台帳](open-questions.md) |

---

## 0. このガイドの立ち位置

**案件が決まっていない段階のガイド。** 特定案件の運営手順ではなく、**案件が来たときにそのまま持ち込める運営の型**を定める。

従来の PJ 運営ガイドと決定的に違うのは、**作業者の多くが AI になる**ことだ。**本ガイドは人が読む運営ガイドだが、中身は AI 駆動開発の形に合わせて PJ を進めるための決めごとである。** 開発の形は[AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §2 が直近と近い将来の 2 段で置き、[システムインプリメント設計](system-implementation-design.md)がそれを作る仕組みに割り当てている（本ガイドでは §2.3 に要約）。本ガイドはその 2 段に合わせて運営を決める。

| | 直近 — AI 駆動開発のブループリント（G1〜G2） | 近い将来 — GrowthNow のソフトウェアファクトリー（G3 以降。素案） |
|---|---|---|
| AI がやる範囲 | データモデルと構成の**案**までとする | 設計からリリース・運用までを AI のループで回す案 |
| 人が見るところ | すべての PR | ループが止めて呼んだ例外、打鍵の結果、仕様、ラインを直す改善案の PR など（§2.3） |

**どちらの段もまだ作っていない**（AI 駆動開発の将来像 §2）。表は目指す形で、いまの運営は表の直近より手前にある。

この形に合わせるため、従来のガイドから次の 3 つが変わる。

1. **人と AI の分担が段で変わる** — 誰が決め、誰が作り、誰が確かめるかを、直近と近い将来のそれぞれで決める（§2.2・§2.3）
2. **「完了」を証拠で判定する** — AI の「できました」は主張であって事実ではない。何を証拠とし、どの変更を人が見るかを決める（§12）
3. **開発の形が進めば運営も改める** — インプリメント設計が直近から近い将来へ進むとき、本ガイドも合わせて改める。一度には移らず、自動の検査で足りると分かった種類から人の確認を外す（§2.3）

§2 以降は管理の領域ごとの章だ。**枠だけの章（§5.2・§7〜§10・§13・§15・§17）は、2/1 以降に中身を書く。** 体制図（§2.1）も役割の箱だけの仮置きだ。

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
  <a href="pre-project-plan.html"><title>事前整理の計画を開く</title>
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
  <a href="diagram-inventory.html"><title>図の棚卸しを開く</title>
  <rect x="150" y="502" width="92.1" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="159" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">図の棚卸し</text>
  </a>
  <a href="open-questions.html"><title>未決事項台帳を開く</title>
  <rect x="250.1" y="502" width="106.52" height="28" rx="3" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1"/>
  <text x="259.1" y="521" text-anchor="start" font-size="14" font-weight="400" fill="var(--text)">未決事項台帳</text>
  </a>
  <rect x="364.62" y="502" width="117.191" height="28" rx="3" fill="color-mix(in srgb,var(--accent) 16%,var(--bg2))" stroke="var(--accent)" stroke-width="2.6"/>
  <text x="373.62" y="521" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">PJ 運営ガイド</text>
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

**この文書で受け持つ成果物**: 「E-4 ドキュメント運用ルール」「F-3 WBS・体制図」。

<!-- /diagram:o-01 -->


本書は左の「どう進めるか」にあたる。図の一覧は[図の棚卸し](diagram-inventory.md)にある。

---

## 1. アーキテクチャ全体図（ブループリント）

GrowthNow の全体像を 2 枚の図で示す。**§1.1 の全体イメージ詳細（図 A-20）が一番大きな概要**、**§1.2 のシステムアーキテクチャ全体図（図 A-01）が「何をどこに置き、どこが何の正本になるか」**の構成図だ。以降の体制・ゲート・未決管理は、すべて「これを作る」前提だ。

### 1.1 GrowthNow 全体イメージ詳細（図 A-20）— 一番大きな概要

全体イメージ詳細は、ブループリント（オーナー提供の PDF）の配置のまま、AX 化・GrowthNow 本体・データモデル・AI 駆動開発・開発 / インフラ・請負・受託・SES と、右列の数字（現状・目標・収益源）を 1 枚にした**素案**だ。読み方は [アーキテクチャ全体像](architecture/00-overview.md) §1.1。

**図 A-20** GrowthNow 全体イメージ詳細

<!-- diagram:a-20 -->

<svg viewBox="0 0 1740 1646" role="img" aria-label="GrowthNow 全体イメージ詳細。ブループリントの並びで、上からユーザー企業（A〜E 社と AI、市場は法人 233 万社・企業 163 万社・労働者 7,000 万人）、標語の帯「すべてのユーザー企業における様々な成長を GrowthNow と AX 化にてフルサポート」、AX 化の段（AX コンサルティング、黄色の AI エージェント・AI フリー開発は Claude Code で実施し知識は AWS 側に持つ（AI 駆動開発の将来像では原本は GitHub）、製品内の AI エージェントも Claude Code・Claude に寄せる（D-11。経路は未決）、BI ツール不要・コンサル不要、キントーン化（顧客がアプリを改修できる仕組み）、ユーザー固有アドオン環境、公開 API、D365 と SAS の比較）、GrowthNow 本体（全業務アプリと全データを保有。本番は AWS（D-12）。入口は画面・企業 SSO・テナント方式・ツールと API ゲートウェイ。業務アプリは ERP の販売管理 Python・生産管理 Java（OpenJDK のアイコン）と仮置き・店舗・購買、会計、HCM・GW の人事労務・評価・給与・タレントマネジメント、勤怠・経費・明細。サービス HUB（SoE・リアルタイムの中継点。方式は N21）は同期 API・共通トランザクション・イベント・仕訳ゲートウェイで、アプリどうしは直接つながずここを通す。データ HUB（SoR・唯一の正式データ）は業務ロジックの結果だけを残し（D-15）、両方で持つデータは完全な正本（D-13）、取引の正本はアプリで結果を同期する（D-14。間隔は N27）。マスタも置くのは データの置き場所と管理 §1.0 からの解釈（登録の場所は N26）。ハブサービス（MDM）と Aurora PostgreSQL（置き場所は N27）。分析・活用（将来）は S3 データレイク、Redshift、組み込み BI、Glue Data Catalog、S3 Object Lock。横断 3 帯）、データモデル（縦 5 段 × 横 4 列。ゴールデンマスタと共通トランザクションに印）、AI 駆動開発（人 → Claude Code → GitHub → GitHub Actions → AWS（G3 で定義の同期先）と、行き来する札 8 種、還流。過去の受託・SES の業務知識を Claude Code が読む（請負・受託・SES の段から紫の点線））、開発 / インフラ環境（AWS は本番（D-12）、OS・ミドルは Ubuntu（Linux）と仮置き、開発環境で Docker、GitHub、Claude Code、Vercel は PoC 段階、PostgreSQL、Python、Java（OpenJDK のアイコン））、請負・受託・SES（ERP カスタマイズ、AX マイグレーション、他新規開発、SES、AI 受託開発。将来の移行として GrowthNow 本体と AX コンサルティングへ緑の点線）。右の列は現状クラウドサービス 6 億（@400 円/月。年額かは未確認）・830 社・18 万 Lic（勤怠・経費・明細から矢印）、目標 120 億 / 5 年以内、収益源 4 つ。" style="width:100%;height:auto;min-width:min(100%,1426px);max-width:1740px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arA200" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#c9a800"/></marker>
  <marker id="arA201" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9534f"/></marker>
  <marker id="arA202" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arA203" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--info)"/></marker>
  <marker id="arA204" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arA205" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ok)"/></marker>
  <marker id="arA206" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <filter id="shA20" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.16"/></filter>
  </defs>
  <text x="20" y="21.7" text-anchor="start" font-size="13" font-weight="700" fill="var(--accent2)">A-20 GrowthNow 全体イメージ詳細— ブループリントの配置に、アーキテクチャシリーズとシステムインプリメント設計で整理した中身を書き込んだもの</text>
  <rect x="20" y="38" width="1432" height="92" rx="2.76" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.6"/>
  <rect x="28" y="46" width="124" height="76" rx="7.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.6"/><g transform="translate(79,53) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="90" y="99.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">ユーザー企業</text><text x="90" y="113.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">テナント</text>
  <rect x="176" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(225,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="236" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">A 社</text><text x="236" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="318" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(367,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="378" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">B 社</text><text x="378" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="460" y="50" width="120" height="66" rx="6.6" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(509,57) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="520" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">AI</text><text x="520" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">企業の中の AI も利用者</text>
  <rect x="602" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(651,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="662" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">C 社</text><text x="662" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="744" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(793,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="804" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">D 社</text><text x="804" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="886" y="50" width="120" height="66" rx="6.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(935,57) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="946" y="94.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">E 社</text><text x="946" y="108.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">社員・現場・管理部門</text>
  <rect x="1036" y="50" width="406" height="66" rx="6.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1043,71) scale(1,1) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="1074" y="73.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">市場</text><text x="1074" y="86.6" text-anchor="start" font-size="9.2" fill="var(--muted)">法人 233 万社・企業 163 万社</text><text x="1074" y="100.2" text-anchor="start" font-size="9.2" fill="var(--muted)">労働者 7,000 万人</text>
  <rect x="20" y="142" width="1432" height="34" rx="3.4" fill="color-mix(in srgb,#7d8a5a 16%,var(--bg2))" stroke="#8c9a66" stroke-width="1.6"/><text x="736" y="163.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">すべてのユーザー企業における様々な成長を【GrowthNow】&amp; AX 化にてフルサポート！</text>
  <rect x="20" y="190" width="1432" height="150" rx="4.5" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6"/>
  <rect x="28" y="198" width="124" height="134" rx="12" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.6"/><g transform="translate(79,205) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="90" y="295.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">AX 化</text><text x="90" y="309.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">AI で業務を変える</text><text x="90" y="323.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">（★ = 黄色網掛け）</text>
  <rect x="760" y="204" width="150" height="60" rx="6" fill="color-mix(in srgb,var(--ok) 24%,var(--bg2))" stroke="var(--ok)" stroke-width="2" filter="url(#shA20)"/><g transform="translate(767,224) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="794" y="223.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">AX 化</text><text x="794" y="238.0" text-anchor="start" font-size="10.2" fill="var(--muted)">製品の上で AI が</text><text x="794" y="252.9" text-anchor="start" font-size="10.2" fill="var(--muted)">業務を回す</text>
  <rect x="940" y="204" width="220" height="60" rx="6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(947,224) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="974" y="230.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">AX コンサルティング</text><text x="974" y="244.4" text-anchor="start" font-size="9.2" fill="var(--muted)">AX コンサルフィー（収益源）</text>
  <rect x="816" y="274" width="236" height="58" rx="5.8" fill="color-mix(in srgb,#e0b800 24%,var(--bg2))" stroke="#c9a800" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(823,293) scale(0.833333,0.833333) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g><text x="850" y="286.2" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">★ AI エージェント・AI フリー開発</text><text x="850" y="299.8" text-anchor="start" font-size="9.2" fill="var(--muted)">Claude Code で実施</text><text x="850" y="313.4" text-anchor="start" font-size="9.2" fill="var(--muted)">知識は AWS 側（06 は原本 GitHub）</text><text x="850" y="327.0" text-anchor="start" font-size="9.2" fill="var(--muted)">製品内も Claude Code・Claude（D-11）</text>
  <rect x="1066" y="276" width="206" height="54" rx="5.4" fill="color-mix(in srgb,#e0b800 24%,var(--bg2))" stroke="#c9a800" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1073,293) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1100" y="299.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">★ BI ツール不要・コンサル不要</text><text x="1100" y="313.4" text-anchor="start" font-size="9.2" fill="var(--muted)">実体は組み込み BI（データ段）</text>
  <rect x="1286" y="276" width="156" height="54" rx="5.4" fill="color-mix(in srgb,#e0b800 24%,var(--bg2))" stroke="#c9a800" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1293,293) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="1320" y="293.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">★ キントーン化</text><text x="1320" y="306.6" text-anchor="start" font-size="9.2" fill="var(--muted)">顧客がアプリを改修できる</text><text x="1320" y="320.2" text-anchor="start" font-size="9.2" fill="var(--muted)">仕組み（D-02）</text>
  <rect x="176" y="204" width="330" height="70" rx="7" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,228) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="212" y="229.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ユーザー固有アドオン環境（サードパーティ化）</text><text x="212" y="242.6" text-anchor="start" font-size="9.2" fill="var(--muted)">顧客改修機構 Lambda・顧客の項目 ext スキーマ</text><text x="212" y="256.2" text-anchor="start" font-size="9.2" fill="var(--muted)">ノーコード設定。本体の外側に置く（02 L2・Q-01）</text>
  <rect x="176" y="282" width="330" height="50" rx="5" fill="var(--bg)" stroke="var(--accent2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,297) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="210" y="297.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">公開 API・Webhook</text><text x="210" y="310.6" text-anchor="start" font-size="9.2" fill="var(--muted)">サードパーティが作るための入口</text><text x="210" y="324.2" text-anchor="start" font-size="9.2" fill="var(--muted)">外部向けの入口は未整理</text>
  <rect x="526" y="204" width="230" height="80" rx="8" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(533,235) scale(0.75,0.75) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="558" y="228.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">比較（ブループリント）</text><text x="558" y="241.0" text-anchor="start" font-size="8.7" fill="var(--muted)">D365 BC @20,000 円/月</text><text x="558" y="253.9" text-anchor="start" font-size="8.7" fill="var(--muted)">SAS 導入時 初期 7,000 万円</text><text x="558" y="266.8" text-anchor="start" font-size="8.7" fill="var(--muted)">ランニング 1,000 万円（@16,000 円/月）</text>
  <rect x="20" y="354" width="1432" height="694" rx="12" fill="var(--bg2)" stroke="#5b6ea8" stroke-width="1.6"/>
  <rect x="176" y="362" width="1180" height="36" rx="3.6" fill="color-mix(in srgb,#5b6ea8 18%,var(--bg2))" stroke="#5b6ea8" stroke-width="2"/><text x="766" y="375.8" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">Growth Now</text><text x="766" y="393.5" text-anchor="middle" font-size="12.2" fill="var(--muted)">全業務アプリ ＋ 全データを保有（★）。本番は AWS（D-12）・テナント方式</text>
  <rect x="28" y="410" width="124" height="104" rx="10.4" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.6"/><g transform="translate(79,417) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="90" y="477.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">入口</text><text x="90" y="491.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">テナント方式</text><text x="90" y="505.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">ツール</text>
  <rect x="176" y="410" width="250" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,424) scale(0.833333,0.833333) translate(-0,-0)" fill="#3178c6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z" fill="#3178c6"/></g><text x="210" y="424.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">画面</text><text x="210" y="437.6" text-anchor="start" font-size="9.2" fill="var(--muted)">TypeScript（枠組みは未決）</text><text x="210" y="451.2" text-anchor="start" font-size="9.2" fill="var(--muted)">S3 + CloudFront</text>
  <rect x="440" y="410" width="220" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(447,424) scale(0.3125,0.3125) translate(-0,-0)" fill="#dd344c" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#dd344c"/><path d="M48.385 21.006v-5.303c0-.922-.618-1.702-1.35-1.702H13.37c-.733 0-1.35.78-1.35 1.702v5.303h15.151v-4.002c0-.553.452-1.001 1.01-1.001h17.173c.558 0 1.01.448 1.01 1v4.003zm-4.04-3.002H29.193v12.384a8.6 8.6 0 0 1 4.533-3.985 4.42 4.42 0 0 1-.954-2.737c0-2.467 2.039-4.474 4.546-4.474 2.506 0 4.546 2.007 4.546 4.474a4.42 4.42 0 0 1-1.08 2.88 8.7 8.7 0 0 1 3.56 2.845zm-4.502 5.662c0-1.364-1.132-2.472-2.525-2.472s-2.525 1.108-2.525 2.472c0 .897.498 1.723 1.3 2.158a2.59 2.59 0 0 0 2.445-.001 2.46 2.46 0 0 0 1.305-2.157m8.543 9.349V23.008h-2.021v7.005h-1.713l-1.646.985a6.7 6.7 0 0 0-3.755-2.894 5.42 5.42 0 0 1-4.336 0 6.58 6.58 0 0 0-4.68 5.912h6.029v2.001h-8.082c-.558 0-1.01-.448-1.01-1v-12.01H12.02v14.31c0 .923.618 1.702 1.35 1.702h19.863v2.002H13.371c-1.859 0-3.371-1.662-3.371-3.703V15.703C10 13.66 11.512 12 13.37 12h33.665c1.858 0 3.37 1.661 3.37 3.703v17.312zm-5.08 13.979 5.626-5.574-1.429-1.415-4.912 4.866-2.115-2.095-1.429 1.415 2.83 2.803a1.014 1.014 0 0 0 1.428 0m2.011-11.031a7.58 7.58 0 0 1 5.833 4.057c.69 1.34.957 2.843.773 4.344a7.5 7.5 0 0 1-1.765 3.997 7.65 7.65 0 0 1-2.526 1.918 7.56 7.56 0 0 1-4.143.665 7.6 7.6 0 0 1-3.78-1.567 7.48 7.48 0 0 1-2.825-6.834 7.55 7.55 0 0 1 4.064-5.806 7.55 7.55 0 0 1 4.37-.774m3.181 16.124a9.7 9.7 0 0 0 3.196-2.426 9.5 9.5 0 0 0 2.235-5.056 9.46 9.46 0 0 0-.98-5.495 9.6 9.6 0 0 0-7.387-5.133 9.57 9.57 0 0 0-5.542.983 9.55 9.55 0 0 0-5.142 7.341c-.406 3.329.93 6.56 3.574 8.643A9.6 9.6 0 0 0 44.41 53c1.413 0 2.807-.31 4.088-.913M21.111 33.015h3.03v-2.002h-3.03zm-7.07 0h6.06v-2.002h-6.06zm0-5.004h9.09V26.01h-9.09z" fill="#fff"/></g><text x="474" y="430.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">企業 SSO</text><text x="474" y="444.4" text-anchor="start" font-size="9.2" fill="var(--muted)">Cognito（SAML / OIDC）</text>
  <rect x="674" y="410" width="250" height="48" rx="4.8" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(681,424) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="708" y="430.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">テナント方式</text><text x="708" y="444.4" text-anchor="start" font-size="9.2" fill="var(--muted)">プール型・RLS で分離（Q-03 未決）</text>
  <rect x="938" y="410" width="268" height="48" rx="4.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(945,424) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="972" y="430.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ツール</text><text x="972" y="444.4" text-anchor="start" font-size="9.2" fill="var(--muted)">中身は未確認（D365 の比較が指す箱）</text>
  <rect x="176" y="470" width="1180" height="34" rx="3.4" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="2" filter="url(#shA20)"/><g transform="translate(183,477) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="212" y="491.0" text-anchor="start" font-size="11" font-weight="700" fill="var(--text)">API ゲートウェイ — 同期の単一入口（認証・テナント確定・監査・課金計測）</text>
  <rect x="28" y="522" width="124" height="144" rx="12" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.6"/><g transform="translate(79,529) scale(0.916667,0.916667) translate(-0,-0)" fill="#3776ab"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088" fill="#3776ab"/></g><text x="90" y="643.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">業務アプリ</text><text x="90" y="657.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">Python / Java</text>
  <rect x="176" y="522" width="380" height="144" rx="4.32" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="184" y="538.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">ERP（自社サービス＋請負で増加）</text>
  <rect x="568" y="522" width="150" height="144" rx="4.32" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="576" y="538.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">会計（Q-39）</text>
  <rect x="730" y="522" width="300" height="144" rx="4.32" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="738" y="538.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">HCM・GW（既存・ほぼ完成）</text>
  <rect x="1042" y="522" width="164" height="144" rx="4.32" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <text x="1050" y="538.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">勤怠・経費・明細</text>
  <rect x="184" y="550" width="178" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(191,564) scale(0.833333,0.833333) translate(-0,-0)" fill="#3776ab"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088" fill="#3776ab"/></g><text x="218" y="570.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">販売管理</text><text x="218" y="584.4" text-anchor="start" font-size="9.2" fill="var(--muted)">既存ベータ・Python</text>
  <rect x="370" y="550" width="178" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(377,564) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--text)"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z" fill="var(--text)"/></g><text x="404" y="570.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">生産管理</text><text x="404" y="584.4" text-anchor="start" font-size="9.2" fill="var(--muted)">既存 PoC・Java と仮置き</text>
  <rect x="184" y="606" width="178" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(191,620) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--muted)"><path d="M3 22V2.5h12V22z"/><path d="M16.5 8.5H21V22h-4.5z"/></g><text x="218" y="626.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">店舗管理</text><text x="218" y="640.4" text-anchor="start" font-size="9.2" fill="var(--muted)">未確認（Q-31）</text>
  <rect x="370" y="606" width="178" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(377,620) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="404" y="626.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">購買</text><text x="404" y="640.4" text-anchor="start" font-size="9.2" fill="var(--muted)">対象か未決（Q-31）</text>
  <rect x="576" y="550" width="134" height="104" rx="10.4" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(633,557) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="643" y="618.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">会計</text><text x="643" y="632.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">仕訳の確定</text><text x="643" y="646.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">書けるのは仕訳 GW だけ</text>
  <rect x="738" y="550" width="136" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(745,564) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="772" y="577.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">人事・労務</text>
  <rect x="882" y="550" width="136" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(889,564) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="916" y="577.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">評価制度</text>
  <rect x="738" y="606" width="136" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(745,620) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="772" y="633.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">給与計算</text>
  <rect x="882" y="606" width="136" height="48" rx="4.8" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(889,620) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="916" y="626.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">タレント</text><text x="916" y="640.4" text-anchor="start" font-size="9.2" fill="var(--muted)">マネジメント</text>
  <rect x="1050" y="550" width="148" height="32" rx="3.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1057,558) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="1080" y="569.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">勤怠管理</text>
  <rect x="1050" y="588" width="148" height="32" rx="3.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1057,596) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="1080" y="607.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">経費管理</text>
  <rect x="1050" y="626" width="148" height="32" rx="3.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1057,634) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="1080" y="645.6" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">明細発行</text>
  <rect x="28" y="680" width="124" height="78" rx="7.8" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.6"/><g transform="translate(79,687) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="90" y="721.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">サービス HUB</text><text x="90" y="735.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">SoE・リアルタイム</text><text x="90" y="749.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">方式は N21</text>
  <rect x="176" y="680" width="250" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,709) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M12 2l8.7 5v10L12 22l-8.7-5V7z"/></g><text x="210" y="709.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">同期 API</text><text x="210" y="722.6" text-anchor="start" font-size="9.2" fill="var(--muted)">在庫の照会・引当・与信・採番</text><text x="210" y="736.2" text-anchor="start" font-size="9.2" fill="var(--muted)">REST + JSON（データの置き場所と管理 §1.6）</text>
  <rect x="438" y="680" width="250" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(445,709) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="472" y="709.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">共通トランザクション</text><text x="472" y="722.6" text-anchor="start" font-size="9.2" fill="var(--muted)">在庫の移動・引当・ロット</text><text x="472" y="736.2" text-anchor="start" font-size="9.2" fill="var(--muted)">伝票の連結（データモデル §5.5）</text>
  <rect x="700" y="680" width="220" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(707,709) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M2 6h4v12H2z"/><path d="M7.5 6h4v12h-4z"/><path d="M13 6h4v12h-4z"/><path d="M18 8l4.5 4-4.5 4z"/></g><text x="734" y="709.0" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">イベント</text><text x="734" y="722.6" text-anchor="start" font-size="9.2" fill="var(--muted)">Outbox → EventBridge・SQS</text><text x="734" y="736.2" text-anchor="start" font-size="9.2" fill="var(--muted)">（段階制）</text>
  <rect x="932" y="680" width="250" height="78" rx="7.8" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(939,709) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="966" y="715.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text><text x="966" y="729.4" text-anchor="start" font-size="9.2" fill="var(--muted)">仕訳はここ 1 経路（規則 1）</text>
  <text x="1194" y="722.2" text-anchor="start" font-size="9" fill="var(--muted)">アプリどうしは直接つながず、ここを通す</text>
  <rect x="28" y="772" width="124" height="182" rx="12" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.6"/><g transform="translate(79,779) scale(0.916667,0.916667) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g><text x="90" y="917.3" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">データ HUB</text><text x="90" y="931.6" text-anchor="middle" font-size="9.7" fill="var(--muted)">SoR・唯一の</text><text x="90" y="945.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">正式データ</text>
  <rect x="176" y="772" width="540" height="182" rx="5.46" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="186" y="788.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--info)">データ HUB — 業務ロジックの結果だけを残す（D-15）</text>
  <text x="186" y="806.2" text-anchor="start" font-size="9" fill="var(--muted)">「両方」のデータは完全な正本（D-13）。取引の正本はアプリで結果を同期（D-14。間隔 N27）。マスタは N26</text>
  <rect x="186" y="818" width="160" height="112" rx="11.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(256,825) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--info)"><path d="M3 3.5h18v4.5H3z"/><path d="M3 9.5h18v3H3z"/><path d="M3 14h18v3H3z"/><path d="M3 18.5h18v2.5H3z"/></g><text x="266" y="881.2" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">ハブサービス（MDM）</text><text x="266" y="894.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">ゴールデン 23</text><text x="266" y="908.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">共通コード 14</text><text x="266" y="922.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">マスタ配信</text>
  <path d="M358,828 A174,12 0 0 1 706,828 V920 A174,12 0 0 1 358,920 Z" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.8" filter="url(#shA20)"/><path d="M358,828 A174,12 0 0 0 706,828" fill="none" stroke="var(--info)" stroke-width="1.8"/><text x="532" y="856.0" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text><text x="532" y="869.6" text-anchor="middle" font-size="9.2" fill="var(--muted)">1 クラスタ・RLS でテナント分離</text><text x="532" y="883.2" text-anchor="middle" font-size="9.2" fill="var(--muted)">hub: ゴールデン・伝票の連結・確定取引の結果</text><text x="532" y="896.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">各アプリのスキーマも同じクラスタ（インフラ構成の仮置き）</text><text x="532" y="910.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">置き場所（同じ DB か別か）は N27</text>
  <text x="726" y="788.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--ok)">分析・活用（将来）</text>
  <rect x="726" y="798" width="170" height="54" rx="5.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(733,815) scale(0.3125,0.3125) translate(-0,-0)" fill="#7aa116" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g><text x="760" y="821.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">S3 データレイク</text><text x="760" y="835.4" text-anchor="start" font-size="9.2" fill="var(--muted)">Iceberg</text>
  <rect x="916" y="798" width="170" height="54" rx="5.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(923,815) scale(0.3125,0.3125) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M40.419 28.025c-.7 0-1.271-.569-1.271-1.269a1.271 1.271 0 0 1 2.542 0c0 .7-.571 1.269-1.271 1.269m-3.784 9.063c-.7 0-1.27-.569-1.27-1.268a1.27 1.27 0 0 1 2.54 0 1.27 1.27 0 0 1-1.27 1.268m-9.081-1.511c-.7 0-1.27-.568-1.27-1.268a1.27 1.27 0 0 1 2.54 0c0 .7-.57 1.268-1.27 1.268m-3.783 8.308a1.27 1.27 0 0 1-1.271-1.267 1.271 1.271 0 0 1 2.541 0 1.27 1.27 0 0 1-1.27 1.267m16.648-20.392a3.27 3.27 0 0 0-3.271 3.263c0 1.04.499 1.957 1.259 2.555l-1.301 3.293c-.155-.023-.31-.047-.471-.047a3.27 3.27 0 0 0-3.022 2.026l-2.826-.642a3.26 3.26 0 0 0-6.503.368c0 .79.293 1.504.762 2.07l-1.273 2.974h-.002a3.27 3.27 0 0 0-3.271 3.265 3.27 3.27 0 0 0 6.541 0c0-1.087-.54-2.045-1.36-2.638l1.075-2.516c.257.064.521.109.798.109 1.222 0 2.278-.68 2.839-1.674l3.076.698a3.27 3.27 0 0 0 3.166 2.487 3.27 3.27 0 0 0 3.27-3.264c0-.917-.383-1.744-.996-2.337l1.373-3.476c.046.002.09.014.137.014a3.27 3.27 0 0 0 3.271-3.265 3.27 3.27 0 0 0-3.271-3.263M32 52.004c-8.055 0-13-2.376-13-4.08V19.354c2.768 1.946 7.991 2.972 13 2.972s10.232-1.026 13-2.972v28.568c0 1.705-4.945 4.081-13 4.081m0-40.008c8.055 0 13 2.428 13 4.168s-4.945 4.167-13 4.167-13-2.427-13-4.167 4.945-4.168 13-4.168m15 4.168C47 12.16 39.272 10 32 10c-7.271 0-15 2.16-15 6.164l.002.02H17v31.74C17 51.87 24.729 54 32 54c7.272 0 15-2.13 15-6.077v-31.74h-.002z" fill="#fff"/></g><text x="950" y="821.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">Redshift Serverless</text><text x="950" y="835.4" text-anchor="start" font-size="9.2" fill="var(--muted)">DWH（Q-32 未決）</text>
  <rect x="1106" y="798" width="100" height="54" rx="5.4" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><text x="1156" y="822.0" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">組み込み BI</text><text x="1156" y="834.9" text-anchor="middle" font-size="8.7" fill="var(--muted)">★ BI ツール不要の実体</text>
  <rect x="726" y="872" width="300" height="58" rx="5.8" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(733,891) scale(0.3125,0.3125) translate(-0,-0)" fill="#8c4fff" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M26.99 18.043h1v-1.006h-1zm-1.997 1.005v-3.016c0-.555.447-1.005.999-1.005h2.997c.552 0 .998.45.998 1.005v3.016c0 .555-.446 1.005-.998 1.005h-2.997c-.552 0-.999-.45-.999-1.005m7.99-6.032h1v-1.005h-1zm-1.997 1.005v-3.016c0-.555.447-1.005 1-1.005h2.996c.552 0 .999.45.999 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.552 0-.999-.45-.999-1.006m3.996 7.038h.999v-1.006h-1zm-1-3.016h2.997c.553 0 1 .45 1 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.553 0-1-.45-1-1.006v-3.016c0-.555.447-1.005 1-1.005m-10.361 8.436c-.339-.055-.644-.111-.94-.168l8.137 12.286c.11.165.168.36.168.558v2.283c1.047.286 2.024.29 2.997.015v-2.298c0-.199.059-.394.169-.559l8.163-12.286c-.3.057-.61.114-.95.169-2.446.388-5.681.61-8.88.61-3.198 0-6.43-.222-8.864-.61m-4.112-1.33c-.341-.305-.509-.653-.509-1.067 0-1.285 2.112-2.838 12.172-2.948l.021 2.01c-4.632.051-7.763.514-9.3.929 1.763.477 5.517 1.005 10.592 1.005 4.813 0 8.443-.473 10.317-.929-.827-.192-2.056-.413-3.798-.627l.243-1.996c6.245.768 6.753 1.612 6.753 2.556 0 .413-.169.76-.51 1.065L35.98 39.46v2.71c0 .41-.247.78-.626.933a7.4 7.4 0 0 1-2.813.563c-.943 0-1.905-.184-2.9-.553a1.01 1.01 0 0 1-.652-.943V39.46zm18.387 22.656c.158.369.083.796-.19 1.089l-4.494 4.791a1 1 0 0 1-1.455 0l-4.494-4.791a1.01 1.01 0 0 1-.19-1.089 1 1 0 0 1 .917-.607h1.997v-2.01h1.998v3.015c0 .555-.446 1.006-.999 1.006h-.68l2.179 2.322 2.178-2.322h-.68c-.553 0-1-.45-1-1.006v-3.016h1.999v2.01h1.997c.399 0 .76.24.917.608" fill="#fff"/></g><text x="760" y="897.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">Glue Data Catalog — 意味の正本</text><text x="760" y="911.4" text-anchor="start" font-size="9.2" fill="var(--muted)">原本は GitHub（N7）・データ管理の段階 2 から</text>
  <rect x="1040" y="872" width="166" height="58" rx="5.8" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1047,891) scale(0.3125,0.3125) translate(-0,-0)" fill="#7aa116" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g><text x="1074" y="897.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">S3 Object Lock</text><text x="1074" y="911.4" text-anchor="start" font-size="9.2" fill="var(--muted)">電帳法の保存</text>
  <rect x="28" y="968" width="124" height="62" rx="6.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.6"/><g transform="translate(79,975) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="90" y="1007.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">横断 3 帯</text><text x="90" y="1021.9" text-anchor="middle" font-size="9.7" fill="var(--muted)">層ではない</text>
  <rect x="176" y="972" width="385.333" height="54" rx="5.4" fill="var(--bg)" stroke="var(--warn)" stroke-width="1.6" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(183,988) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="212" y="995.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text><text x="212" y="1009.4" text-anchor="start" font-size="9.2" fill="var(--muted)">L1 で識別 → 入口で確定 → データ段で RLS（3 点）</text>
  <rect x="573.333" y="972" width="385.333" height="54" rx="5.4" fill="var(--bg)" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(580.333,988) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M12 2l8.5 3.2v6.2c0 5.1-3.6 9.4-8.5 10.9-4.9-1.5-8.5-5.8-8.5-10.9V5.2z"/></g><text x="609.333" y="995.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">B 監査・記録・法令</text><text x="609.333" y="1009.4" text-anchor="start" font-size="9.2" fill="var(--muted)">操作の記録・訂正削除の履歴・電帳法・インボイス</text>
  <rect x="970.667" y="972" width="385.333" height="54" rx="5.4" fill="var(--bg)" stroke="var(--info)" stroke-width="1.6" stroke-dasharray="5 4" filter="url(#shA20)"/><g transform="translate(977.667,988) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z"/></g><text x="1006.67" y="995.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">C 運用</text><text x="1006.67" y="1009.4" text-anchor="start" font-size="9.2" fill="var(--muted)">ジョブ・監視 CloudWatch・課金計測・リリース Actions</text>
  <rect x="20" y="1062" width="600" height="292" rx="8.76" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.6"/>
  <text x="30" y="1080.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">データモデル— 縦 5 段 × 横 4 列 ＋ テナントの軸</text>
  <rect x="124" y="1092" width="118" height="22" rx="2.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="183" y="1106.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">自社組織</text>
  <rect x="246" y="1092" width="118" height="22" rx="2.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="305" y="1106.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">取引先</text>
  <rect x="368" y="1092" width="118" height="22" rx="2.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="427" y="1106.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">品目</text>
  <rect x="490" y="1092" width="118" height="22" rx="2.2" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="549" y="1106.6" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">横断</text>
  <rect x="30" y="1118" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1139.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">リファレンス</text>
  <rect x="124" y="1118" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="183" y="1133.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O1 役職・等級</text><text x="183" y="1145.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">共通コード</text>
  <rect x="246" y="1118" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="305" y="1133.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P1 取引先の区分</text><text x="305" y="1145.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">共通コード</text>
  <rect x="368" y="1118" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="427" y="1133.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I1 品目区分</text><text x="427" y="1145.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">共通コード</text>
  <rect x="490" y="1118" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="549" y="1133.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">X1 通貨・X4 税区分</text><text x="549" y="1145.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">製品共通</text>
  <rect x="30" y="1158" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1179.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">リソース</text>
  <rect x="124" y="1158" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="183" y="1173.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O6 組織 ●</text><text x="183" y="1185.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">O7 従業員 ●</text>
  <rect x="246" y="1158" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="305" y="1173.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P3 取引先 ●</text><text x="305" y="1185.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">P4 取引先の拠点 ●</text>
  <rect x="368" y="1158" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="427" y="1173.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I3 品目 ●</text><text x="427" y="1185.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">全社品目 ID</text>
  <rect x="490" y="1158" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="549" y="1179.2" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">—</text>
  <rect x="30" y="1198" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1219.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">関係</text>
  <rect x="124" y="1198" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="183" y="1213.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O13 所属 ●</text><text x="183" y="1225.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">従業員×組織×役職</text>
  <rect x="246" y="1198" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="305" y="1213.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P7 取引先の役割 ●</text><text x="305" y="1225.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">得意先・仕入先</text>
  <rect x="368" y="1198" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="427" y="1213.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I5 品目×拠点 ●</text><text x="427" y="1225.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">（仮）</text>
  <rect x="490" y="1198" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="549" y="1213.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">X7 コード対応表 ●</text><text x="549" y="1225.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">アプリ ↔ 全社 ID</text>
  <rect x="30" y="1238" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1259.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">ビジネスルール</text>
  <rect x="124" y="1238" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="183" y="1253.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O15 承認経路</text><text x="183" y="1265.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">個別・要判断</text>
  <rect x="246" y="1238" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="305" y="1253.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P11 取引条件 ●</text><text x="305" y="1265.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">P12 与信は個別</text>
  <rect x="368" y="1238" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--info) 22%,var(--bg2))" stroke="var(--info)" stroke-width="1.3"/><text x="427" y="1253.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I8 単位換算 ●</text><text x="427" y="1265.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">I11 部品表は個別</text>
  <rect x="490" y="1238" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="549" y="1253.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">X9 採番の規則</text><text x="549" y="1265.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">X11 仕訳の決め方</text>
  <rect x="30" y="1278" width="90" height="36" rx="3.6" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.3"/><text x="75" y="1299.4" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">取引・残高</text>
  <rect x="124" y="1278" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="183" y="1293.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">O18 勤怠・給与</text><text x="183" y="1305.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">個別（HCM）</text>
  <rect x="246" y="1278" width="118" height="36" rx="3.6" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3"/><text x="305" y="1293.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">P15 受注・請求</text><text x="305" y="1305.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">個別（販売）</text>
  <rect x="368" y="1278" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3"/><text x="427" y="1293.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">I13 在庫・残高 ◆</text><text x="427" y="1305.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">I4 ロット ◆（仮）</text>
  <rect x="490" y="1278" width="118" height="36" rx="3.6" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.3"/><text x="549" y="1293.1" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text)">X8 伝票の連結 ◆</text><text x="549" y="1305.4" text-anchor="middle" font-size="8.2" fill="var(--muted)">X12 仕訳は会計</text>
  <text x="30" y="1342.2" text-anchor="start" font-size="9" fill="var(--muted)">● ゴールデン（hub）◆ 共通トランザクション 無印 = 共通コードか個別。番号はデータモデル §3.3（63 件の抜粋）</text>
  <rect x="634" y="1062" width="818" height="292" rx="8.76" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.6"/>
  <text x="644" y="1080.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">AI 駆動開発（AI 駆動開発の将来像・システムインプリメント設計）— 人が決め、Claude Code が作り、GitHub で確かめて AWS に反映する</text>
  <rect x="648" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--warn) 11%,var(--bg2))" stroke="var(--warn)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(707,1103) scale(1,1) translate(-0,-0)" fill="var(--warn)"><path d="M12 2.2a4.6 4.6 0 1 1 0 9.2a4.6 4.6 0 1 1 0-9.2z"/><path d="M2.8 22.4c0-5.3 4.1-8.9 9.2-8.9s9.2 3.6 9.2 8.9z"/></g><text x="719" y="1146.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">人（PM・オーナー）</text><text x="719" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">依頼と承認</text>
  <rect x="812" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(871,1103) scale(1,1) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z" fill="#d97757"/></g><text x="883" y="1146.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">Claude Code</text><text x="883" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">Skill・Subagent</text>
  <rect x="976" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1035,1103) scale(1,1) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" fill="var(--text)"/></g><text x="1047" y="1146.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">GitHub</text><text x="1047" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">Issue・PR・CODEOWNERS</text>
  <rect x="1140" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--ok) 11%,var(--bg2))" stroke="var(--ok)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1199,1103) scale(1,1) translate(-0,-0)" fill="#2088ff"><path d="M10.984 13.836a.5.5 0 0 1-.353-.146l-.745-.743a.5.5 0 1 1 .706-.708l.392.391 1.181-1.18a.5.5 0 0 1 .708.707l-1.535 1.533a.504.504 0 0 1-.354.146zm9.353-.147l1.534-1.532a.5.5 0 0 0-.707-.707l-1.181 1.18-.392-.391a.5.5 0 1 0-.706.708l.746.743a.497.497 0 0 0 .706-.001zM4.527 7.452l2.557-1.585A1 1 0 0 0 7.09 4.17L4.533 2.56A1 1 0 0 0 3 3.406v3.196a1.001 1.001 0 0 0 1.527.85zm2.03-2.436L4 6.602V3.406l2.557 1.61zM24 12.5c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3h-2.08a3.503 3.503 0 0 1-3.46 3 3.502 3.502 0 0 1-3.46-3h-.558c-.972 0-1.85-.399-2.482-1.042V17c0 1.654 1.346 3 3 3h.04c.244-1.693 1.7-3 3.46-3 1.93 0 3.5 1.57 3.5 3.5S13.43 24 11.5 24a3.502 3.502 0 0 1-3.46-3H8c-2.206 0-4-1.794-4-4V9.899A5.008 5.008 0 0 1 0 5c0-2.757 2.243-5 5-5s5 2.243 5 5a5.005 5.005 0 0 1-4.952 4.998A2.482 2.482 0 0 0 7.482 12h.558c.244-1.693 1.7-3 3.46-3a3.502 3.502 0 0 1 3.46 3h2.08a3.503 3.503 0 0 1 3.46-3c1.93 0 3.5 1.57 3.5 3.5zm-15 8c0 1.378 1.122 2.5 2.5 2.5s2.5-1.122 2.5-2.5-1.122-2.5-2.5-2.5S9 19.122 9 20.5zM5 9c2.206 0 4-1.794 4-4S7.206 1 5 1 1 2.794 1 5s1.794 4 4 4zm9 3.5c0-1.378-1.122-2.5-2.5-2.5S9 11.122 9 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm9 0c0-1.378-1.122-2.5-2.5-2.5S18 11.122 18 12.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5zm-13 8a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm2 0a.5.5 0 1 0 1 0 .5.5 0 0 0-1 0zm12 0c0 1.93-1.57 3.5-3.5 3.5a3.503 3.503 0 0 1-3.46-3.002c-.007.001-.013.005-.021.005l-.506.017h-.017a.5.5 0 0 1-.016-.999l.506-.017c.018-.002.035.006.052.007A3.503 3.503 0 0 1 20.5 17c1.93 0 3.5 1.57 3.5 3.5zm-1 0c0-1.378-1.122-2.5-2.5-2.5S18 19.122 18 20.5s1.122 2.5 2.5 2.5 2.5-1.122 2.5-2.5z" fill="#2088ff"/></g><text x="1211" y="1146.4" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">GitHub Actions</text><text x="1211" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">検証 V1〜V8・deploy-db</text>
  <rect x="1304" y="1096" width="142" height="72" rx="7.2" fill="color-mix(in srgb,var(--info) 11%,var(--bg2))" stroke="var(--info)" stroke-width="1.6" filter="url(#shA20)"/><g transform="translate(1363,1103) scale(1,1) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="1375" y="1132.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">AWS</text><text x="1375" y="1146.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ECS 1 回実行 → Aurora</text><text x="1375" y="1160.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">定義の同期先（G3）</text>
  <rect x="648" y="1218" width="200" height="82" rx="8.2" fill="color-mix(in srgb,var(--accent2) 11%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.8" filter="url(#shA20)"/><g transform="translate(655,1250) scale(0.75,0.75) translate(-0,-0)" fill="var(--accent2)"><path d="M4 2.5h13.5a2 2 0 0 1 2 2V19H6.2A2.2 2.2 0 0 1 4 16.8z"/><path d="M6 20h14v1.8H6z"/></g><text x="680" y="1243.0" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">過去の受託・SES の業務知識</text><text x="680" y="1256.0" text-anchor="start" font-size="8.7" fill="var(--muted)">請負・受託・SES の現場から</text><text x="680" y="1268.9" text-anchor="start" font-size="8.7" fill="var(--muted)">Claude Code が読む</text><text x="680" y="1281.8" text-anchor="start" font-size="8.7" fill="var(--muted)">置き場所・機密の扱いは未決</text>
  <rect x="860" y="1218" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(867,1226) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="890" y="1237.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">knowledge/ の YAML</text>
  <rect x="1055.33" y="1218" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1062.33,1226) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M5 2h9l5 5v15H5z"/><path d="M8 11h8v1.6H8z"/><path d="M8 14.5h8v1.6H8z"/><path d="M8 18h5v1.6H8z"/></g><text x="1085.33" y="1237.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">entities-diff.yaml</text>
  <rect x="1250.67" y="1218" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1257.67,1226) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--info)"><path d="M2 3h8v6H2z"/><path d="M14 3h8v6h-8z"/><path d="M14 15h8v6h-8z"/><path d="M5.2 9h1.6v6.2H14v1.6H5.2z"/><path d="M10 5.2h4v1.6h-4z"/></g><text x="1280.67" y="1237.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">ER 図</text>
  <rect x="860" y="1256" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(867,1264) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--info)"><path d="M12 2c-4.4 0-8 1.3-8 3v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3z"/></g><text x="890" y="1275.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">DDL 案 db/migrations</text>
  <rect x="1055.33" y="1256" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1062.33,1264) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--warn)"><path d="M5 2h9l5 5v15H5z"/></g><text x="1085.33" y="1275.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">arch.md・adr.md</text>
  <rect x="1250.67" y="1256" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1257.67,1264) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--ok)"><path d="M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20z M12 4a8 8 0 1 1 0 16a8 8 0 1 1 0-16z"/><path d="M12 9.5a2.5 2.5 0 1 0 0 5a2.5 2.5 0 1 0 0-5z"/></g><text x="1280.67" y="1275.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Issue ai:model-gen</text>
  <rect x="860" y="1294" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(867,1302) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M9 16.2l-4.2-4.2-1.4 1.4L9 19 21 7l-1.4-1.4z"/></g><text x="890" y="1313.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">検証の記録・講評</text>
  <rect x="1055.33" y="1294" width="187.333" height="32" rx="3.2" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1062.33,1302) scale(0.666667,0.666667) translate(-0,-0)" fill="var(--muted)"><path d="M2 3h20v13.5H2z"/><path d="M9.5 17.5h5V20h-5z"/><path d="M6 20.5h12V22H6z"/></g><text x="1085.33" y="1313.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--text)">Pages の文書</text>
  <text x="760" y="1319.2" text-anchor="start" font-size="9" font-weight="700" fill="var(--accent2)">↑ 受託・SES から</text>
  <text x="1112" y="1341.2" text-anchor="start" font-size="9" fill="var(--muted)">札は行き来するもの（AI 駆動開発の将来像 §4）。プログラムの作り方は未設計</text>
  <rect x="20" y="1368" width="1432" height="84" rx="2.52" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="28" y="1374" width="124" height="72" rx="7.2" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.6"/><g transform="translate(79,1381) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--info)"><path d="M3 3h8v8H3z"/><path d="M13 3h8v8h-8z"/><path d="M3 13h8v8H3z"/><path d="M13 13h8v8h-8z"/></g><text x="90" y="1423.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">開発 / インフラ環境</text><text x="90" y="1437.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">AWS・Ubuntu・Docker</text>
  <rect x="176" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(230.889,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#ff9900"><path d="M6.763 10.036c0 .296.032.535.088.71.064.176.144.368.256.576.04.063.056.127.056.183 0 .08-.048.16-.152.24l-.503.335a.383.383 0 0 1-.208.072c-.08 0-.16-.04-.239-.112a2.47 2.47 0 0 1-.287-.375 6.18 6.18 0 0 1-.248-.471c-.622.734-1.405 1.101-2.347 1.101-.67 0-1.205-.191-1.596-.574-.391-.384-.59-.894-.59-1.533 0-.678.239-1.23.726-1.644.487-.415 1.133-.623 1.955-.623.272 0 .551.024.846.064.296.04.6.104.918.176v-.583c0-.607-.127-1.03-.375-1.277-.255-.248-.686-.367-1.3-.367-.28 0-.568.031-.863.103-.295.072-.583.16-.862.272a2.287 2.287 0 0 1-.28.104.488.488 0 0 1-.127.023c-.112 0-.168-.08-.168-.247v-.391c0-.128.016-.224.056-.28a.597.597 0 0 1 .224-.167c.279-.144.614-.264 1.005-.36a4.84 4.84 0 0 1 1.246-.151c.95 0 1.644.216 2.091.647.439.43.662 1.085.662 1.963v2.586zm-3.24 1.214c.263 0 .534-.048.822-.144.287-.096.543-.271.758-.51.128-.152.224-.32.272-.512.047-.191.08-.423.08-.694v-.335a6.66 6.66 0 0 0-.735-.136 6.02 6.02 0 0 0-.75-.048c-.535 0-.926.104-1.19.32-.263.215-.39.518-.39.917 0 .375.095.655.295.846.191.2.47.296.838.296zm6.41.862c-.144 0-.24-.024-.304-.08-.064-.048-.12-.16-.168-.311L7.586 5.55a1.398 1.398 0 0 1-.072-.32c0-.128.064-.2.191-.2h.783c.151 0 .255.025.31.08.065.048.113.16.16.312l1.342 5.284 1.245-5.284c.04-.16.088-.264.151-.312a.549.549 0 0 1 .32-.08h.638c.152 0 .256.025.32.08.063.048.12.16.151.312l1.261 5.348 1.381-5.348c.048-.16.104-.264.16-.312a.52.52 0 0 1 .311-.08h.743c.127 0 .2.065.2.2 0 .04-.009.08-.017.128a1.137 1.137 0 0 1-.056.2l-1.923 6.17c-.048.16-.104.263-.168.311a.51.51 0 0 1-.303.08h-.687c-.151 0-.255-.024-.32-.08-.063-.056-.119-.16-.15-.32l-1.238-5.148-1.23 5.14c-.04.16-.087.264-.15.32-.065.056-.177.08-.32.08zm10.256.215c-.415 0-.83-.048-1.229-.143-.399-.096-.71-.2-.918-.32-.128-.071-.215-.151-.247-.223a.563.563 0 0 1-.048-.224v-.407c0-.167.064-.247.183-.247.048 0 .096.008.144.024.048.016.12.048.2.08.271.12.566.215.878.279.319.064.63.096.95.096.502 0 .894-.088 1.165-.264a.86.86 0 0 0 .415-.758.777.777 0 0 0-.215-.559c-.144-.151-.416-.287-.807-.415l-1.157-.36c-.583-.183-1.014-.454-1.277-.813a1.902 1.902 0 0 1-.4-1.158c0-.335.073-.63.216-.886.144-.255.335-.479.575-.654.24-.184.51-.32.83-.415.32-.096.655-.136 1.006-.136.175 0 .359.008.535.032.183.024.35.056.518.088.16.04.312.08.455.127.144.048.256.096.336.144a.69.69 0 0 1 .24.2.43.43 0 0 1 .071.263v.375c0 .168-.064.256-.184.256a.83.83 0 0 1-.303-.096 3.652 3.652 0 0 0-1.532-.311c-.455 0-.815.071-1.062.223-.248.152-.375.383-.375.71 0 .224.08.416.24.567.159.152.454.304.877.44l1.134.358c.574.184.99.44 1.237.767.247.327.367.702.367 1.117 0 .343-.072.655-.207.926-.144.272-.336.511-.583.703-.248.2-.543.343-.886.447-.36.111-.734.167-1.142.167zM21.698 16.207c-2.626 1.94-6.442 2.969-9.722 2.969-4.598 0-8.74-1.7-11.87-4.526-.247-.223-.024-.527.272-.351 3.384 1.963 7.559 3.153 11.877 3.153 2.914 0 6.114-.607 9.06-1.852.439-.2.814.287.383.607zM22.792 14.961c-.336-.43-2.22-.207-3.074-.103-.255.032-.295-.192-.063-.36 1.5-1.053 3.967-.75 4.254-.399.287.36-.08 2.826-1.485 4.007-.215.184-.423.088-.327-.151.32-.79 1.03-2.57.695-2.994z"/></g><text x="241.889" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">AWS（東京）</text><text x="241.889" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">本番（D-12）</text>
  <rect x="317.778" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(372.667,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#e95420"><path d="M17.61.455a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zM12.92.8C8.923.777 5.137 2.941 3.148 6.451a4.5 4.5 0 0 1 .26-.007 4.92 4.92 0 0 1 2.585.737A8.316 8.316 0 0 1 12.688 3.6 4.944 4.944 0 0 1 13.723.834 11.008 11.008 0 0 0 12.92.8zm9.226 4.994a4.915 4.915 0 0 1-1.918 2.246 8.36 8.36 0 0 1-.273 8.303 4.89 4.89 0 0 1 1.632 2.54 11.156 11.156 0 0 0 .559-13.089zM3.41 7.932A3.41 3.41 0 0 0 0 11.342a3.41 3.41 0 0 0 3.41 3.409 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41zm2.027 7.866a4.908 4.908 0 0 1-2.915.358 11.1 11.1 0 0 0 7.991 6.698 11.234 11.234 0 0 0 2.422.249 4.879 4.879 0 0 1-.999-2.85 8.484 8.484 0 0 1-.836-.136 8.304 8.304 0 0 1-5.663-4.32zm11.405.928a3.41 3.41 0 0 0-3.41 3.41 3.41 3.41 0 0 0 3.41 3.41 3.41 3.41 0 0 0 3.41-3.41 3.41 3.41 0 0 0-3.41-3.41z" fill="#e95420"/></g><text x="383.667" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Ubuntu（Linux）</text><text x="383.667" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">OS・ミドル（仮置き）</text>
  <rect x="459.556" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(514.444,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#6172ff"><path d="M20.5 5A2.5 2.5 0 0 0 18 7.5 2.5 2.5 0 0 0 15.5 5H12v2a3 3 0 0 0 3 3h1.5v1.5H15A4.5 4.5 0 0 1 10.5 7V5H4a4 4 0 0 0-4 4v6a4 4 0 0 0 4 4h11a4 4 0 0 0 4-4v-5h2a3 3 0 0 0 3-3V5Z" fill="#6172ff"/></g><text x="525.444" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Docker</text><text x="525.444" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">開発環境で使う</text>
  <rect x="601.333" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(656.222,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" fill="var(--text)"/></g><text x="667.222" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">GitHub</text><text x="667.222" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">原本・Actions・Pages</text>
  <rect x="743.111" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(798,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#d97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z" fill="#d97757"/></g><text x="809" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Claude Code</text><text x="809" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">AI 駆動開発の作業場</text>
  <rect x="884.889" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(939.778,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="m12 1.608 12 20.784H0Z" fill="var(--text)"/></g><text x="950.778" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Vercel</text><text x="950.778" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">PoC 段階（D-12）</text>
  <rect x="1026.67" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1081.56,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#4169e1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z" fill="#4169e1"/></g><text x="1092.56" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">PostgreSQL</text><text x="1092.56" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">Aurora 互換</text>
  <rect x="1168.44" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1223.33,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="#3776ab"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088" fill="#3776ab"/></g><text x="1234.33" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Python</text><text x="1234.33" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">販売・新規のアプリ</text>
  <rect x="1310.22" y="1376" width="131.778" height="68" rx="6.8" fill="var(--bg)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1365.11,1383) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--text)"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z" fill="var(--text)"/></g><text x="1376.11" y="1423.2" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">Java（OpenJDK）</text><text x="1376.11" y="1436.2" text-anchor="middle" font-size="8.7" fill="var(--muted)">生産（仮置き・Q-38）</text>
  <rect x="20" y="1466" width="1432" height="70" rx="2.1" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4"/>
  <rect x="28" y="1472" width="124" height="58" rx="5.8" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.6"/><g transform="translate(79,1479) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="90" y="1507.6" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">請負・受託・SES</text><text x="90" y="1521.8" text-anchor="middle" font-size="9.7" fill="var(--muted)">ERP の外側の仕事</text>
  <rect x="176" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(183,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="210" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">ERP カスタマイズ</text><text x="210" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">アドオン環境に載せる</text>
  <rect x="431.6" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(438.6,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M13.5 2L4 14h6.5l-1.5 8 10-12.5h-6.5z"/></g><text x="465.6" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">現行レガシーの AX マイグレーション</text><text x="465.6" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">初期移行費用</text>
  <rect x="687.2" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(694.2,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="721.2" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">他新規開発</text><text x="721.2" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">受託追加開発</text>
  <rect x="942.8" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(949.8,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M8 3a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0-7z"/><path d="M1.5 20.5c0-4.2 2.9-7.3 6.5-7.3s6.5 3.1 6.5 7.3z"/><path d="M16.8 4.2a3 3 0 1 1 0 6a3 3 0 1 1 0-6z"/><path d="M15.6 12.6c3.7-.4 6.9 2.3 6.9 6.6h-6c0-2.7-.3-4.8-.9-6.6z"/></g><text x="976.8" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">SES</text><text x="976.8" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">業務知識を AI 駆動開発へ</text>
  <rect x="1198.4" y="1476" width="243.6" height="50" rx="5" fill="color-mix(in srgb,var(--ok) 15%,var(--bg2))" stroke="var(--ok)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1205.4,1491) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--accent2)"><path d="M8 6l-6 6 6 6 1.4-1.4L4.8 12l4.6-4.6z"/><path d="M16 6l6 6-6 6-1.4-1.4 4.6-4.6-4.6-4.6z"/><path d="M13.4 4h2.1l-4.9 16H8.5z"/></g><text x="1232.4" y="1497.8" text-anchor="start" font-size="10" font-weight="700" fill="var(--text)">AI 受託開発</text><text x="1232.4" y="1511.4" text-anchor="start" font-size="9.2" fill="var(--muted)">ERP を指す吹き出し（置き場所は解釈）</text>
  <text x="1506" y="50.8" text-anchor="start" font-size="10.5" font-weight="700" fill="var(--text)">数字（ブループリント）</text>
  <rect x="1506" y="542" width="214" height="106" rx="10.6" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1602,549) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1613" y="599.2" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">現状クラウドサービス</text><text x="1613" y="612.8" text-anchor="middle" font-size="9.2" fill="var(--muted)">6 億（@400 円/月）。年額かは未確認</text><text x="1613" y="626.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">830 社・18 万 Lic</text><text x="1613" y="640.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">勤怠・経費・明細から矢印</text>
  <rect x="1506" y="358" width="214" height="92" rx="9.2" fill="color-mix(in srgb,#d9534f 14%,var(--bg2))" stroke="#d9534f" stroke-width="1.8" filter="url(#shA20)"/><g transform="translate(1602,365) scale(0.916667,0.916667) translate(-0,-0)" fill="var(--ok)"><path d="M3 20.5h18V22H3z"/><path d="M4.5 12h3.5v7H4.5z"/><path d="M10.2 7h3.6v12h-3.6z"/><path d="M16 3h3.5v16H16z"/></g><text x="1613" y="414.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">目標 120 億 / 5 年以内</text><text x="1613" y="428.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">@8,000 円（20 倍）で同じ社数・Lic</text><text x="1613" y="442.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">なら 6 億 × 20（01 で検算）</text>
  <rect x="1506" y="1460" width="214" height="82" rx="8.2" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.3" filter="url(#shA20)"/><g transform="translate(1603,1467) scale(0.833333,0.833333) translate(-0,-0)" fill="var(--warn)"><path d="M7 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11z"/><path d="M11.5 10.7H22v2.6h-2v3.2h-2.6v-3.2h-5.9z"/></g><text x="1613" y="1506.8" text-anchor="middle" font-size="10" font-weight="700" fill="var(--text)">収益源</text><text x="1613" y="1520.4" text-anchor="middle" font-size="9.2" fill="var(--muted)">ライセンスフィー・初期移行費用</text><text x="1613" y="1534.0" text-anchor="middle" font-size="9.2" fill="var(--muted)">受託追加開発・AX コンサルフィー</text>
  <text x="893" y="1199.2" text-anchor="start" font-size="9" fill="var(--accent2)">還流: knowledge/ とタグ・task-log・Memory</text>
  <text x="1168" y="227.4" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--ok)">← 請負・受託から（将来の移行）</text>
  <text x="1360" y="405.2" text-anchor="start" font-size="9" font-weight="700" fill="var(--ok)">← 請負・受託から</text>
  <text x="20" y="1562.6" text-anchor="start" font-size="10" fill="var(--muted)">線: 緑の太線 = 本体が AX 化を支える（ブループリントの上向き矢印）　橙 = 入口・イベント・仕訳　青 = 同期 API・自分のスキーマ　緑 = 分析へ　赤 = 目標へ　紫 = AI 駆動開発（点線は過去の業務知識）　青の点線 = データ HUB への同期　｜　点線の箱 = 未確認・未決　★ = ブループリントの黄色網掛け</text>
  <text x="20" y="1582.6" text-anchor="start" font-size="10" fill="var(--muted)">ブループリントに無く本図で足したもの: 入口・横断の中身（システム構成・インフラ構成）、サービス HUB・データ HUB（データの置き場所と管理）、データモデル、AI 駆動開発（AI 駆動開発の将来像・システムインプリメント設計）、購買・店舗（Q-31）、SES と過去の業務知識</text>
  <text x="20" y="1602.6" text-anchor="start" font-size="10" fill="var(--muted)">緑の点線 = 請負・受託の仕事も将来 GrowthNow 本体と AX 化へつなげる（移行を見据える。何を・いつ・どう移すかは未設計）</text>
  <text x="658" y="1632.4" text-anchor="middle" font-size="9.5" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置:</text>
  <rect x="966" y="1620" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1008" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L1 利用者接点</text>
  <rect x="1054" y="1620" width="62" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1085" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">入口バー</text>
  <rect x="1120" y="1620" width="94" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1167" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L2 拡張・自動化</text>
  <rect x="1218" y="1620" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1260" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L3 業務アプリ</text>
  <rect x="1306" y="1620" width="96" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1354" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L4 サービス HUB</text>
  <rect x="1406" y="1620" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1448" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L5 データ基盤</text>
  <rect x="1494" y="1620" width="82" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1535" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L6 分析・活用</text>
  <rect x="1580" y="1620" width="74" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1617" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">L7 実行基盤</text>
  <rect x="1658" y="1620" width="62" height="18" rx="9" fill="var(--info)" stroke="var(--info)" stroke-width="1.3"/><text x="1689" y="1632.2" text-anchor="middle" font-size="9" font-weight="700" fill="#fefefe">横断 3 帯</text>
  <path d="M236,116 L236,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M378,116 L378,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M520,116 L520,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M662,116 L662,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M804,116 L804,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M946,116 L946,142" fill="none" stroke="var(--muted)" stroke-width="1.4"/>
  <path d="M784,362 L784,264" fill="none" stroke="var(--ok)" stroke-width="3" marker-end="url(#arA205)"/>
  <path d="M784,204 L784,176" fill="none" stroke="var(--ok)" stroke-width="3" marker-end="url(#arA205)"/>
  <path d="M878,264 L878,274" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA205)"/>
  <path d="M910,234 L940,234" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA205)"/>
  <path d="M1052,303 L1066,303" fill="none" stroke="#c9a800" stroke-width="1.6" marker-end="url(#arA200)"/>
  <path d="M1272,303 L1286,303" fill="none" stroke="#c9a800" stroke-width="1.6" marker-end="url(#arA200)"/>
  <path d="M301,458 L301,470" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA206)"/>
  <path d="M550,458 L550,470" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA206)"/>
  <path d="M799,458 L799,470" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA206)"/>
  <path d="M1072,458 L1072,470" fill="none" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arA206)"/>
  <path d="M366,504 L366,526" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M643,504 L643,526" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M880,504 L880,526" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M1124,504 L1124,526" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M266,654 L266,680" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M466,654 L466,680" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M906,654 L906,680" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arA206)"/>
  <path d="M184,574 L162,574 L162,945 L636,945 L636,932" fill="none" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arA203)"/>
  <path d="M920,719 L932,719" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA206)"/>
  <path d="M962,680 L962,670 L643,670 L643,654" fill="none" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#arA206)"/>
  <path d="M1198,604 L1506,604" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#arA204)"/>
  <path d="M676,758 L676,816" fill="none" stroke="var(--info)" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#arA203)"/>
  <path d="M346,874 L358,874" fill="none" stroke="var(--info)" stroke-width="1.5" marker-end="url(#arA203)"/>
  <path d="M706,825 L726,825" fill="none" stroke="var(--ok)" stroke-width="1.5" stroke-dasharray="6 4" marker-end="url(#arA205)"/>
  <path d="M896,825 L916,825" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA205)"/>
  <path d="M1086,825 L1106,825" fill="none" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arA205)"/>
  <path d="M1356,380 L1506,380" fill="none" stroke="#d9534f" stroke-width="1.6" marker-end="url(#arA201)"/>
  <path d="M790,1132 L812,1132" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M954,1132 L976,1132" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M1118,1132 L1140,1132" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M1282,1132 L1304,1132" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M1375,1168 L1375,1186 L883,1186 L883,1168" fill="none" stroke="var(--accent2)" stroke-width="1.4" stroke-dasharray="6 4" marker-end="url(#arA202)"/>
  <path d="M738.111,1476 L738.111,1300" fill="none" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#arA202)"/>
  <path d="M1021.67,1476 L1021.67,1345 L752.111,1345 L752.111,1300" fill="none" stroke="var(--accent2)" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#arA202)"/>
  <path d="M828,1218 L828,1168" fill="none" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arA202)"/>
  <path d="M1442,1501 L1506,1501" fill="none" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arA205)"/>
  <path d="M1442,1482 L1468,1482 L1468,392 L1356,392" fill="none" stroke="var(--ok)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arA205)"/>
  <path d="M1442,1492 L1488,1492 L1488,234 L1160,234" fill="none" stroke="var(--ok)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arA205)"/>
</svg>

<!-- /diagram:a-20 -->

### 1.2 システムアーキテクチャ全体図（図 A-01）— 何をどこに置くか

システムアーキテクチャ全体図は、全体イメージ詳細（図 A-20）の「GrowthNow 本体」の段を拡大し、**何をどこに置き、どこが何の正本になるか**を示す。本体の外の段は図の下に「本図の外」としてまとめた。

- **2 つの HUB**: サービス HUB（SoE・リアルタイムの中継点）とデータ HUB（SoR・時間・日次で同期した唯一の正式データ）（[データの置き場所と管理](architecture/05-data-future.md) §1.0）
- **未決**: サービス HUB の方式（案 A / B / 折衷。N21。図は両案に共通する機能だけを破線の枠に並べる）、マスタの登録の場所（N26）、データ HUB の置き場所（N27）、DWH・インフラ・テナント分離
- **決定**: D-13（「両方」で持つデータはデータ HUB が完全な正本。マスタもデータ HUB に置くのはデータの置き場所と管理 §1.0 からの解釈で、マスタを登録・変更する場所は未決（N26））、D-14（個別の取引はアプリが正本で、データ HUB へ同期）、D-15（データ HUB には業務ロジックの結果だけを残し、計算ロジックはアプリが持つ）
- **技術前提**: Python / PostgreSQL（オーナー確認済み）。生産管理は Java と仮置き（Q-38: 言語を Python に統一するか）

<!-- diagram:a-01 -->

<svg viewBox="0 0 1180 1050" role="img" aria-label="GrowthNow のシステムアーキテクチャ全体図。上に全体イメージ詳細（図 A-20）の段（ユーザー企業・AX 化・GrowthNow 本体・データモデル・AI 駆動開発・開発 / インフラ・請負）を並べ、GrowthNow 本体の段だけを拡大してアプリケーションの範囲を描く。本体の中は、入口（画面・企業 SSO・API ゲートウェイ）、左に業務アプリ（販売 Python ベータ、生産 Java と仮置き PoC、店舗・購買は Q-31、会計、HCM ほぼ完成、勤怠・経費・明細。群の分け方は仮で Q-39）、AWS と製品のアイコン付き。中央に 2 つの HUB（サービス HUB は SoE のリアルタイムの中継点で同期 API・共通トランザクション・イベント・仕訳ゲートウェイ、方式は N21 で未決。データ HUB は SoR の唯一の正式データ（両方で持つデータは完全な正本 D-13、マスタも置くのは解釈で N26、取引はアプリの正本から同期 D-14、残すのは業務ロジックの結果だけで計算ロジックはアプリ D-15）で Aurora PostgreSQL の hub（ゴールデンマスタ・伝票の連結）と確定取引の写し、S3 の原本、時間・日次で同期）、右に将来の分析（S3 データレイク、DWH は Q-32、Glue Data Catalog、組み込み BI）、下に横断 3 帯と要点。本図の外としてユーザー企業、AX 化（アドオン環境を含む）、データモデル、AI 駆動開発、開発 / インフラ環境（本番 AWS・PoC は Vercel。D-12）、請負・受託。" style="width:100%;height:auto;min-width:min(100%,991px);max-width:1180px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs><marker id="arEA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="arSA1" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <defs>
  <marker id="arA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNA1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shA1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlA1" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAA1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <text x="20" y="24" font-size="15" font-weight="700" fill="var(--text)">GrowthNow システムアーキテクチャ全体図 — 全体イメージ詳細（図 A-20）から「GrowthNow 本体」へ絞る</text>
  <text x="20" y="42" font-size="10" fill="var(--warn)">橙の破線＝まだ決まっていない要素。形は種別を表す（下の凡例）</text>
  <text x="20" y="80" font-size="10" font-weight="700" fill="var(--muted)">全体イメージ</text>
  <text x="20" y="94" font-size="9" fill="var(--muted)">詳細の段</text>
  <rect x="100" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="163.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">ユーザー企業</text>
  <rect x="236" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="299.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">AX 化</text>
  <rect x="372" y="64" width="230" height="36" rx="8" fill="color-mix(in srgb,var(--accent2) 22%,var(--bg2))" stroke="var(--accent2)" stroke-width="2.6"/>
  <text x="487.0" y="87" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">GrowthNow 本体（この図の範囲）</text>
  <rect x="612" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="675.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">データモデル</text>
  <rect x="748" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="811.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">AI 駆動開発</text>
  <rect x="884" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="947.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">開発 / インフラ</text>
  <rect x="1020" y="68" width="126" height="28" rx="7" fill="var(--bg3)" stroke="var(--border2)" opacity=".85"/>
  <text x="1083.0" y="86" text-anchor="middle" font-size="10" fill="var(--muted)">請負・受託</text>
  <path d="M372,100 L20,150 M602,100 L1160,150" fill="none" stroke="var(--accent2)" stroke-width="1.4" stroke-dasharray="6 5"/>
  <path d="M372,100 L20,150 L1160,150 L602,100 Z" fill="var(--accent2)" opacity=".06"/>
  <text x="590" y="136" text-anchor="middle" font-size="10" fill="var(--muted)">本体の段だけを拡大（アプリケーションの範囲）。ほかの段は図の下「本図の外」と全体イメージ詳細（図 A-20）で見る</text>
  <rect x="20" y="150" width="1140" height="682" rx="14" fill="none" stroke="var(--accent2)" stroke-width="2.4"/>
  <text x="36" y="172" font-size="13" font-weight="700" fill="var(--text)">GrowthNow 本体<tspan font-size="10" font-weight="400" fill="var(--muted)">　全業務アプリ ＋ 全データを保有（★）。AWS 上（D-12）・テナント方式</tspan></text>
  <path d="M46,186 H256 A10,10 0 0 1 266,196 V230 A10,10 0 0 1 256,240 H46 A10,10 0 0 1 36,230 V196 A10,10 0 0 1 46,186 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M36,200 H266" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="47" cy="193.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="56" cy="193.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <g transform="translate(44,214) scale(0.75) translate(-0,-0)"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z" fill="#3178c6"/></g>
  <text x="151.0" y="220" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">画面</text>
  <text x="151.0" y="234" text-anchor="middle" font-size="9" fill="var(--muted)">TypeScript（枠組みは未決）</text>
  <rect x="284" y="186" width="196" height="54" rx="10" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/>
  <g transform="translate(292,192) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#dd344c"/><path d="M48.385 21.006v-5.303c0-.922-.618-1.702-1.35-1.702H13.37c-.733 0-1.35.78-1.35 1.702v5.303h15.151v-4.002c0-.553.452-1.001 1.01-1.001h17.173c.558 0 1.01.448 1.01 1v4.003zm-4.04-3.002H29.193v12.384a8.6 8.6 0 0 1 4.533-3.985 4.42 4.42 0 0 1-.954-2.737c0-2.467 2.039-4.474 4.546-4.474 2.506 0 4.546 2.007 4.546 4.474a4.42 4.42 0 0 1-1.08 2.88 8.7 8.7 0 0 1 3.56 2.845zm-4.502 5.662c0-1.364-1.132-2.472-2.525-2.472s-2.525 1.108-2.525 2.472c0 .897.498 1.723 1.3 2.158a2.59 2.59 0 0 0 2.445-.001 2.46 2.46 0 0 0 1.305-2.157m8.543 9.349V23.008h-2.021v7.005h-1.713l-1.646.985a6.7 6.7 0 0 0-3.755-2.894 5.42 5.42 0 0 1-4.336 0 6.58 6.58 0 0 0-4.68 5.912h6.029v2.001h-8.082c-.558 0-1.01-.448-1.01-1v-12.01H12.02v14.31c0 .923.618 1.702 1.35 1.702h19.863v2.002H13.371c-1.859 0-3.371-1.662-3.371-3.703V15.703C10 13.66 11.512 12 13.37 12h33.665c1.858 0 3.37 1.661 3.37 3.703v17.312zm-5.08 13.979 5.626-5.574-1.429-1.415-4.912 4.866-2.115-2.095-1.429 1.415 2.83 2.803a1.014 1.014 0 0 0 1.428 0m2.011-11.031a7.58 7.58 0 0 1 5.833 4.057c.69 1.34.957 2.843.773 4.344a7.5 7.5 0 0 1-1.765 3.997 7.65 7.65 0 0 1-2.526 1.918 7.56 7.56 0 0 1-4.143.665 7.6 7.6 0 0 1-3.78-1.567 7.48 7.48 0 0 1-2.825-6.834 7.55 7.55 0 0 1 4.064-5.806 7.55 7.55 0 0 1 4.37-.774m3.181 16.124a9.7 9.7 0 0 0 3.196-2.426 9.5 9.5 0 0 0 2.235-5.056 9.46 9.46 0 0 0-.98-5.495 9.6 9.6 0 0 0-7.387-5.133 9.57 9.57 0 0 0-5.542.983 9.55 9.55 0 0 0-5.142 7.341c-.406 3.329.93 6.56 3.574 8.643A9.6 9.6 0 0 0 44.41 53c1.413 0 2.807-.31 4.088-.913M21.111 33.015h3.03v-2.002h-3.03zm-7.07 0h6.06v-2.002h-6.06zm0-5.004h9.09V26.01h-9.09z" fill="#fff"/></g>
  <text x="382.0" y="210" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">企業 SSO</text>
  <text x="382.0" y="224" text-anchor="middle" font-size="9" fill="var(--muted)">Cognito（SAML / OIDC）</text>
  <path d="M511,186 H1131 L1144,213.0 L1131,240 H511 L498,213.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="821.0" y="210" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">API ゲートウェイ — 同期の単一入口</text>
  <text x="821.0" y="224" text-anchor="middle" font-size="9" fill="var(--muted)">認証・テナント確定・監査・課金計測（自作 GW と仮置き。インフラ構成）</text>
  <line x1="266" y1="213" x2="282" y2="213" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="480" y1="213" x2="496" y2="213" stroke="var(--accent2)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <rect x="36" y="256" width="240" height="436" rx="14" fill="color-mix(in srgb,var(--accent2) 6%,var(--bg3))" stroke="var(--accent2)" stroke-width="1.6" opacity=".95"/>
  <rect x="36" y="256" width="240" height="34" rx="14" fill="var(--accent2)" opacity="1"/>
  <rect x="36" y="276" width="240" height="14" fill="var(--accent2)" opacity="1"/>
  <text x="50" y="279" font-size="13.5" font-weight="700" fill="#fff">業務アプリ</text>
  <text x="262" y="278" text-anchor="end" font-size="10" fill="#fff" opacity=".9">取引の正本（D-14）</text>
  <rect x="292" y="256" width="578" height="436" rx="14" fill="color-mix(in srgb,var(--accent) 6%,var(--bg3))" stroke="var(--accent)" stroke-width="1.6" opacity=".95"/>
  <rect x="292" y="256" width="578" height="34" rx="14" fill="var(--accent)" opacity="1"/>
  <rect x="292" y="276" width="578" height="14" fill="var(--accent)" opacity="1"/>
  <text x="306" y="279" font-size="13.5" font-weight="700" fill="#fff">連携 — 2 つの HUB</text>
  <text x="856" y="278" text-anchor="end" font-size="10" fill="#fff" opacity=".9">データの置き場所と管理 §1.0</text>
  <rect x="886" y="256" width="258" height="436" rx="14" fill="color-mix(in srgb,var(--ok) 6%,var(--bg3))" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="8 6" opacity=".55"/>
  <rect x="886" y="256" width="258" height="34" rx="14" fill="var(--ok)" opacity=".7"/>
  <rect x="886" y="276" width="258" height="14" fill="var(--ok)" opacity=".7"/>
  <text x="900" y="279" font-size="13.5" font-weight="700" fill="#fff">分析・活用</text>
  <text x="1130" y="278" text-anchor="end" font-size="10" fill="#fff" opacity=".9">将来</text>
  <text x="50" y="308" font-size="10" font-weight="700" fill="var(--accent2)">ERP</text>
  <path d="M60,314 H252 A10,10 0 0 1 262,324 V354 A10,10 0 0 1 252,364 H60 A10,10 0 0 1 50,354 V324 A10,10 0 0 1 60,314 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M50,328 H262" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="321.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="70" cy="321.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <g transform="translate(58,340) scale(0.75) translate(-0,-0)"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088" fill="#3776ab"/></g>
  <text x="156.0" y="346" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="156.0" y="360" text-anchor="middle" font-size="9" fill="var(--muted)">Python</text>
  <rect x="212" y="317" width="44" height="14" rx="7" fill="color-mix(in srgb,var(--accent) 20%,var(--bg2))" stroke="var(--accent)" stroke-width="1"/>
  <text x="234.0" y="327.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--accent)">ベータ</text>
  <path d="M60,368 H252 A10,10 0 0 1 262,378 V408 A10,10 0 0 1 252,418 H60 A10,10 0 0 1 50,408 V378 A10,10 0 0 1 60,368 Z" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="1.8"/><path d="M50,382 H262" stroke="var(--accent2)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="375.5" r="2.4" fill="var(--accent2)" opacity=".7"/><circle cx="70" cy="375.5" r="2.4" fill="var(--accent2)" opacity=".45"/>
  <g transform="translate(58,394) scale(0.75) translate(-0,-0)"><path d="M11.915 0 11.7.215C9.515 2.4 7.47 6.39 6.046 10.483c-1.064 1.024-3.633 2.81-3.711 3.551-.093.87 1.746 2.611 1.55 3.235-.198.625-1.304 1.408-1.014 1.939.1.188.823.011 1.277-.491a13.389 13.389 0 0 0-.017 2.14c.076.906.27 1.668.643 2.232.372.563.956.911 1.667.911.397 0 .727-.114 1.024-.264.298-.149.571-.33.91-.5.68-.34 1.634-.666 3.53-.604 1.903.062 2.872.39 3.559.704.687.314 1.15.664 1.925.664.767 0 1.395-.336 1.807-.9.412-.563.631-1.33.72-2.24.06-.623.055-1.32 0-2.066.454.45 1.117.604 1.213.424.29-.53-.816-1.314-1.013-1.937-.198-.624 1.642-2.366 1.549-3.236-.08-.748-2.707-2.568-3.748-3.586C16.428 6.374 14.308 2.394 12.13.215zm.175 6.038a2.95 2.95 0 0 1 2.943 2.942 2.95 2.95 0 0 1-2.943 2.943A2.95 2.95 0 0 1 9.148 8.98a2.95 2.95 0 0 1 2.942-2.942zM8.685 7.983a3.515 3.515 0 0 0-.145.997c0 1.951 1.6 3.55 3.55 3.55 1.95 0 3.55-1.598 3.55-3.55 0-.329-.046-.648-.132-.951.334.095.64.208.915.336a42.699 42.699 0 0 1 2.042 5.829c.678 2.545 1.01 4.92.846 6.607-.082.844-.29 1.51-.606 1.94-.315.431-.713.651-1.315.651-.593 0-.932-.27-1.673-.61-.741-.338-1.825-.694-3.792-.758-1.974-.064-3.073.293-3.821.669-.375.188-.659.373-.911.5s-.466.2-.752.2c-.53 0-.876-.209-1.16-.64-.285-.43-.474-1.101-.545-1.948-.141-1.693.176-4.069.823-6.614a43.155 43.155 0 0 1 1.934-5.783c.348-.167.749-.31 1.192-.425zm-3.382 4.362a.216.216 0 0 1 .13.031c-.166.56-.323 1.116-.463 1.665a33.849 33.849 0 0 0-.547 2.555 3.9 3.9 0 0 0-.2-.39c-.58-1.012-.914-1.642-1.16-2.08.315-.24 1.679-1.755 2.24-1.781zm13.394.01c.562.027 1.926 1.543 2.24 1.783-.246.438-.58 1.068-1.16 2.08a4.428 4.428 0 0 0-.163.309 32.354 32.354 0 0 0-.562-2.49 40.579 40.579 0 0 0-.482-1.652.216.216 0 0 1 .127-.03z" fill="var(--text)"/></g>
  <text x="156.0" y="400" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="156.0" y="414" text-anchor="middle" font-size="9" fill="var(--muted)">Java と仮置き（Q-38）</text>
  <rect x="224" y="371" width="32" height="14" rx="7" fill="color-mix(in srgb,var(--warn) 20%,var(--bg2))" stroke="var(--warn)" stroke-width="1"/>
  <text x="240.0" y="381.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--warn)">PoC</text>
  <path d="M60,422 H252 A10,10 0 0 1 262,432 V462 A10,10 0 0 1 252,472 H60 A10,10 0 0 1 50,462 V432 A10,10 0 0 1 60,422 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M50,436 H262" stroke="var(--warn)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="429.5" r="2.4" fill="var(--warn)" opacity=".7"/><circle cx="70" cy="429.5" r="2.4" fill="var(--warn)" opacity=".45"/>
  <text x="156.0" y="454" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">店舗管理・購買</text>
  <text x="156.0" y="468" text-anchor="middle" font-size="9" fill="var(--muted)">有無と中身は未確認（Q-31）</text>
  <text x="50" y="488" font-size="10" font-weight="700" fill="var(--accent2)">会計<tspan font-size="8.5" font-weight="400" fill="var(--warn)">　群の分け方は仮（Q-39）</tspan></text>
  <path d="M60,494 H252 A10,10 0 0 1 262,504 V534 A10,10 0 0 1 252,544 H60 A10,10 0 0 1 50,534 V504 A10,10 0 0 1 60,494 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M50,508 H262" stroke="var(--warn)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="501.5" r="2.4" fill="var(--warn)" opacity=".7"/><circle cx="70" cy="501.5" r="2.4" fill="var(--warn)" opacity=".45"/>
  <text x="156.0" y="526" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">会計</text>
  <text x="156.0" y="540" text-anchor="middle" font-size="9" fill="var(--muted)">仕訳を受ける側</text>
  <text x="50" y="560" font-size="10" font-weight="700" fill="var(--ok)">HCM</text>
  <path d="M60,566 H252 A10,10 0 0 1 262,576 V606 A10,10 0 0 1 252,616 H60 A10,10 0 0 1 50,606 V576 A10,10 0 0 1 60,566 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8"/><path d="M50,580 H262" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="573.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="70" cy="573.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="156.0" y="598" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">HCM</text>
  <text x="156.0" y="612" text-anchor="middle" font-size="9" fill="var(--muted)">人事・労務・評価・給与・タレント</text>
  <rect x="202" y="569" width="54" height="14" rx="7" fill="color-mix(in srgb,var(--ok) 20%,var(--bg2))" stroke="var(--ok)" stroke-width="1"/>
  <text x="229.0" y="579.5" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--ok)">ほぼ完成</text>
  <text x="50" y="632" font-size="10" font-weight="700" fill="var(--ok)">勤怠・経費・明細<tspan font-size="8.5" font-weight="400" fill="var(--warn)">　群は仮（Q-39）</tspan></text>
  <path d="M60,638 H252 A10,10 0 0 1 262,648 V678 A10,10 0 0 1 252,688 H60 A10,10 0 0 1 50,678 V648 A10,10 0 0 1 60,638 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M50,652 H262" stroke="var(--warn)" stroke-width="1.2" opacity=".55"/><circle cx="61" cy="645.5" r="2.4" fill="var(--warn)" opacity=".7"/><circle cx="70" cy="645.5" r="2.4" fill="var(--warn)" opacity=".45"/>
  <text x="156.0" y="670" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="156.0" y="684" text-anchor="middle" font-size="9" fill="var(--muted)">勤怠管理・経費管理・明細発行</text>
  <rect x="304" y="298" width="554" height="164" rx="10" fill="none" stroke="var(--warn)" stroke-width="1.4" stroke-dasharray="6 4"/>
  <text x="316" y="315" font-size="11" font-weight="700" fill="var(--text)">サービス HUB — SoE・リアルタイムの中継点<tspan font-size="9" font-weight="400" fill="var(--warn)">　方式（案 A / B / 折衷）は N21 で未決</tspan></text>
  <path d="M329,326 H475 L488,352.0 L475,378 H329 L316,352.0 Z" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8"/>
  <text x="402.0" y="342" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">同期 API</text>
  <text x="402.0" y="356" text-anchor="middle" font-size="9" fill="var(--muted)">REST＋JSON・OpenAPI</text>
  <text x="402.0" y="370" text-anchor="middle" font-size="9" fill="var(--muted)">認証は Cognito の JWT</text>
  <rect x="500" y="326" width="192" height="52" rx="10" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8"/>
  <text x="596.0" y="342" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="596.0" y="356" text-anchor="middle" font-size="9" fill="var(--muted)">7W2H で汎化（データモデル §5.6）</text>
  <text x="596.0" y="370" text-anchor="middle" font-size="9" fill="var(--muted)">採番・冪等・引当・与信残</text>
  <rect x="712" y="318" width="134" height="52" rx="8" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.1" opacity=".55"/><rect x="708" y="322" width="134" height="52" rx="8" fill="var(--bg3)" stroke="var(--info)" stroke-width="1.1" opacity=".55"/><rect x="704" y="326" width="134" height="52" rx="8" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8"/>
  <g transform="translate(712,332) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#e7157b"/><path d="M43.262 52c-1.566 0-2.84-1.264-2.84-2.818s1.274-2.818 2.84-2.818 2.839 1.264 2.839 2.818S44.827 52 43.26 52m-6.718-13H28.4l-4.072-7 4.072-7h8.144l4.072 7zM22.746 17.636c-1.566 0-2.84-1.264-2.84-2.818S21.18 12 22.746 12s2.84 1.264 2.84 2.818-1.275 2.818-2.84 2.818m20.516 26.728c-.542 0-1.055.109-1.543.272l-3.103-5.198 4.036-6.938c.18-.31.18-.69 0-1l-4.654-8c-.18-.31-.512-.5-.873-.5h-8.324l-2.777-4.651c.963-.881 1.576-2.132 1.576-3.531 0-2.656-2.177-4.818-4.854-4.818s-4.855 2.162-4.855 4.818c0 2.657 2.177 4.818 4.855 4.818.542 0 1.055-.109 1.542-.272l2.566 4.295-4.561 7.841c-.18.31-.18.69 0 1l4.653 8c.18.31.512.5.873.5h9.306c.026 0 .05-.008.075-.01l2.783 4.661c-.962.881-1.575 2.132-1.575 3.531 0 2.656 2.177 4.818 4.854 4.818s4.854-2.162 4.854-4.818c0-2.657-2.177-4.818-4.854-4.818m4.672-18.728c-1.566 0-2.84-1.264-2.84-2.818S46.367 20 47.933 20c1.564 0 2.839 1.264 2.839 2.818s-1.275 2.818-2.84 2.818m3.045.903c1.094-.884 1.809-2.214 1.809-3.721 0-2.656-2.177-4.818-4.854-4.818a4.8 4.8 0 0 0-1.8.353l-2.73-3.921c-.189-.27-.499-.432-.83-.432h-9.067v2h8.54l2.41 3.466a4.78 4.78 0 0 0-1.379 3.352c0 2.657 2.178 4.818 4.856 4.818.434 0 .848-.075 1.25-.182L51.83 32l-3.85 6.616 1.746 1 4.139-7.116c.18-.31.18-.69 0-1zM17.71 43.636c-1.566 0-2.84-1.264-2.84-2.818S16.142 38 17.708 38c1.564 0 2.839 1.264 2.839 2.818s-1.275 2.818-2.84 2.818m2.913 1.011c1.17-.88 1.94-2.261 1.94-3.829 0-2.656-2.177-4.818-4.854-4.818-.7 0-1.364.155-1.965.421L13.17 32l4.472-7.689-1.745-1-4.763 8.189c-.18.31-.18.69 0 1l2.974 5.114c-.771.854-1.256 1.969-1.256 3.204 0 2.657 2.178 4.818 4.855 4.818.368 0 .723-.048 1.066-.125l2.821 4.057c.189.27.498.432.83.432h9.067v-2h-8.537z" fill="#fff"/></g>
  <g transform="translate(733,332) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#e7157b"/><path d="m23.847 35.514 1.999-2.95a.98.98 0 0 0 .002-1.096l-2-2.976-1.665 1.092.96 1.429h-3.127v1.975h3.136l-.967 1.427zm17.996-.002 2-2.964a.98.98 0 0 0 0-1.096l-2-2.962-1.664 1.095.964 1.429h-3.131v1.975h3.13l-.963 1.427zM28.494 32c0 1.485-.232 2.896-.667 4.154a13.4 13.4 0 0 1 4.188-.654c1.44 0 2.879.218 4.188.654-.434-1.258-.667-2.669-.667-4.154 0-1.483.233-2.894.667-4.152-2.62.872-5.755.872-8.376 0 .435 1.258.667 2.669.667 4.152m-4.19 7.62a.98.98 0 0 1 0-1.397c1.372-1.356 2.19-3.682 2.19-6.223 0-2.539-.818-4.865-2.19-6.221a.98.98 0 0 1 0-1.397 1.007 1.007 0 0 1 1.413 0c2.942 2.907 9.654 2.907 12.597 0a1.007 1.007 0 0 1 1.414 0 .98.98 0 0 1 0 1.397c-1.373 1.356-2.193 3.682-2.193 6.221s.82 4.867 2.193 6.223a.98.98 0 0 1 0 1.397 1 1 0 0 1-.707.29 1 1 0 0 1-.707-.29c-2.943-2.907-9.655-2.907-12.597 0a1.007 1.007 0 0 1-1.414 0m26.969-9.357a2.5 2.5 0 0 0-1.764-.722 2.5 2.5 0 0 0-1.763.722 2.43 2.43 0 0 0-.731 1.741c0 .66.26 1.278.73 1.743a2.52 2.52 0 0 0 3.528 0 2.446 2.446 0 0 0 0-3.484m1.413 4.88a4.5 4.5 0 0 1-3.177 1.3 4.5 4.5 0 0 1-3.177-1.3 4.38 4.38 0 0 1-1.317-3.139c0-1.185.468-2.3 1.317-3.139a4.5 4.5 0 0 1 3.177-1.3c1.2 0 2.329.462 3.177 1.301a4.406 4.406 0 0 1 0 6.277M16.254 30.28a2.5 2.5 0 0 0-1.762-.721c-.667 0-1.293.256-1.765.72a2.447 2.447 0 0 0 0 3.486c.942.929 2.586.93 3.527 0a2.447 2.447 0 0 0 0-3.485m1.414 4.881a4.5 4.5 0 0 1-3.176 1.3 4.5 4.5 0 0 1-3.178-1.3 4.407 4.407 0 0 1 0-6.278 4.5 4.5 0 0 1 3.178-1.3c1.2 0 2.328.462 3.176 1.3a4.407 4.407 0 0 1 0 6.278m25.763 8.175c-6.329 6.253-16.627 6.253-22.956 0-1.634-1.614-2.651-3.275-3.513-5.732l-1.89.647c.968 2.762 2.125 4.64 3.99 6.481C22.616 48.245 27.284 50 31.952 50c4.67 0 9.338-1.755 12.892-5.268 1.989-1.964 3.22-3.904 4.111-6.485l-1.891-.64c-.788 2.279-1.874 3.991-3.633 5.729M16.96 26.399l-1.887-.649c.96-2.728 2.153-4.667 3.993-6.484 7.105-7.021 18.667-7.021 25.772 0 1.943 1.919 3.211 3.919 4.114 6.484l-1.887.649c-.81-2.3-1.899-4.016-3.64-5.737-6.327-6.25-16.62-6.25-22.946 0-1.633 1.614-2.653 3.277-3.519 5.737" fill="#fff"/></g>
  <text x="775.0" y="342" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">イベント</text>
  <text x="775.0" y="356" text-anchor="middle" font-size="9" fill="var(--muted)">Outbox →</text>
  <text x="775.0" y="370" text-anchor="middle" font-size="9" fill="var(--muted)">EventBridge・SQS（仮）</text>
  <rect x="704" y="394" width="142" height="44" rx="10" fill="var(--bg2)" stroke="var(--info)" stroke-width="1.8"/>
  <text x="775.0" y="413" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="775.0" y="427" text-anchor="middle" font-size="9" fill="var(--muted)">仕訳は 1 経路だけ</text>
  <text x="316" y="398" font-size="9" fill="var(--warn)">中は両案に共通する機能の並び。サービスの</text>
  <text x="316" y="410" font-size="9" fill="var(--warn)">切り方・入口の位置・MDM との関係は描かない</text>
  <text x="316" y="438" font-size="9" fill="var(--muted)">アプリどうしは直接つながず、ここを通す</text>
  <text x="316" y="451" font-size="9" fill="var(--muted)">（P2P のスパゲッティを避ける）</text>
  <line x1="488" y1="352" x2="498" y2="352" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="692" y1="352" x2="702" y2="352" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="775" y1="378" x2="775" y2="392" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <rect x="304" y="476" width="554" height="204" rx="10" fill="none" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="316" y="493" font-size="11" font-weight="700" fill="var(--text)">データ HUB — SoR・唯一の正式データ</text>
  <text x="316" y="514" font-size="9" fill="var(--muted)">業務ロジックの結果だけを残す</text>
  <text x="316" y="527" font-size="9" fill="var(--muted)">（計算ロジックはアプリ。D-15）</text>
  <text x="316" y="540" font-size="9" fill="var(--muted)">両方は完全な正本（D-13）</text>
  <text x="316" y="553" font-size="9" fill="var(--muted)">取引はアプリの正本から同期（D-14）</text>
  <text x="316" y="566" font-size="9" fill="var(--muted)">置き場所 N27・登録の場所 N26</text>
  <path d="M329,588 H475 L488,612.0 L475,636 H329 L316,612.0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="402.0" y="609" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">ハブサービス（MDM）</text>
  <text x="402.0" y="623" text-anchor="middle" font-size="9" fill="var(--muted)">ゴールデンの配信</text>
  <path d="M500,513 a100.0,11 0 0 1 200,0 v120 a100.0,11 0 0 1 -200,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="600.0" cy="513" rx="100.0" ry="11" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <g transform="translate(508,522) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#c925d1"/><path d="M36.213 16.011h-2.016v-2.005h2.016V12h2.017v2.006h2.016v2.005H38.23v2.006h-2.017zm9.074 8.023h-2.016v-2.006h2.016v-2.005h2.016v2.005h2.017v2.006h-2.017v2.006h-2.016v-2.006m-3.434 22.64c-1.495-3.292-4.482-6.263-7.792-7.75 3.31-1.487 6.297-4.459 7.792-7.75 1.494 3.291 4.482 6.263 7.791 7.75-3.31 1.487-6.297 4.458-7.79 7.75m12.139-8.753c-5.202 0-11.13-5.898-11.13-11.071 0-.555-.452-1.003-1.009-1.003s-1.008.448-1.008 1.003c0 5.173-5.93 11.071-11.13 11.071-.558 0-1.009.448-1.009 1.003s.45 1.003 1.008 1.003c5.202 0 11.13 5.898 11.13 11.07 0 .554.452 1.003 1.01 1.003.556 0 1.007-.45 1.007-1.003 0-5.172 5.93-11.07 11.13-11.07.558 0 1.009-.45 1.009-1.003 0-.555-.45-1.003-1.008-1.003m-31.39-19.904c6.85 0 10.587 1.988 10.587 3.008s-3.737 3.009-10.586 3.009-10.587-1.988-10.587-3.009 3.737-3.008 10.587-3.008m-.35 15.15c-5.012 0-8.62-1.063-10.236-2.19v-7.113c2.367 1.433 6.487 2.176 10.587 2.176s8.22-.743 10.586-2.176v6.484c-1.016 1.406-5.247 2.819-10.936 2.819M33.19 45.975c0 1.435-4.126 3.52-10.59 3.52-6.46 0-10.583-2.085-10.583-3.52v-4.407c2.258 1.354 6.014 2.192 10.276 2.192 2.942 0 5.786-.413 8.01-1.166l-.651-1.898c-2.019.682-4.633 1.058-7.359 1.058-5.39 0-9.252-1.402-10.276-2.76v-5.707c2.411 1.176 6.113 1.885 10.237 1.885 3.92 0 8.34-.725 10.936-2.269v2.162h2.016v-14.04c0-3.292-6.34-5.014-12.602-5.014S10 17.733 10 21.025v24.95c0 3.59 6.49 5.526 12.598 5.526 6.112 0 12.607-1.937 12.607-5.526v-2.887h-2.016z" fill="#fff"/></g>
  <g transform="translate(529,522) scale(0.75) translate(-0,-0)"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z" fill="#4169e1"/></g>
  <text x="600.0" y="555" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Aurora PostgreSQL</text>
  <text x="600.0" y="569" text-anchor="middle" font-size="9" fill="var(--muted)">1 クラスタ（Q-02・Q-03）</text>
  <text x="600.0" y="583" text-anchor="middle" font-size="9" fill="var(--muted)">hub ゴールデンマスタ・</text>
  <text x="600.0" y="597" text-anchor="middle" font-size="9" fill="var(--muted)">伝票の連結（在庫は両方。N27）</text>
  <text x="600.0" y="611" text-anchor="middle" font-size="9" fill="var(--muted)">確定取引の結果（正本はアプリ）</text>
  <path d="M716,515 a65.0,9 0 0 1 130,0 l-11.7,46 a53.3,7.6 0 0 1 -106.6,0 Z" fill="var(--bg2)" stroke="var(--accent)" stroke-width="1.8"/><ellipse cx="781.0" cy="515" rx="65.0" ry="9" fill="var(--bg3)" stroke="var(--accent)" stroke-width="1.8"/>
  <g transform="translate(724,526) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g>
  <text x="781.0" y="541" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">S3（原本）</text>
  <text x="781.0" y="555" text-anchor="middle" font-size="9" fill="var(--muted)">画像・動画・帳票</text>
  <text x="716" y="594" font-size="8.5" fill="var(--muted)">同じクラスタに各アプリの</text>
  <text x="716" y="607" font-size="8.5" fill="var(--muted)">スキーマ sales・production・</text>
  <text x="716" y="620" font-size="8.5" fill="var(--muted)">hcm・accounting・ext・</text>
  <text x="716" y="633" font-size="8.5" fill="var(--muted)">integration（インフラ構成の</text>
  <text x="716" y="646" font-size="8.5" fill="var(--muted)">仮置き。N27）</text>
  <line x1="488" y1="612" x2="498" y2="596" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <path d="M560,240 V248 H156 V256" fill="none" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="760" y1="240" x2="760" y2="297" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="262" y1="336" x2="314" y2="350" stroke="var(--info)" stroke-width="1.8" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <path d="M704,416 H284 V519 H264" fill="none" stroke="var(--info)" stroke-width="1.8" marker-end="url(#arEA1)"/>
  <line x1="262" y1="591" x2="314" y2="612" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" marker-start="url(#arSA1)" marker-end="url(#arEA1)"/>
  <line x1="660" y1="378" x2="660" y2="504" stroke="var(--accent)" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <text x="666" y="482" font-size="8.5" fill="var(--accent)">同期</text>
  <path d="M700,576 H878 V332 H898" fill="none" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#arEA1)"/>
  <path d="M900,309 a115.0,9 0 0 1 230,0 l-20.7,44 a94.3,7.6 0 0 1 -188.6,0 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/><ellipse cx="1015.0" cy="309" rx="115.0" ry="9" fill="var(--bg3)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <g transform="translate(908,320) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#7aa116"/><path d="m47.759 33.948.234-1.817c2.173 1.254 2.849 1.99 3.044 2.293-.324.061-1.205.085-3.278-.476M30.499 21c-10.374 0-17.117-2.512-17.5-4.304v-.185c.35-1.119 6.14-4.51 17.5-4.51 11.34 0 17.133 3.38 17.5 4.504v.111C47.725 18.446 40.962 21 30.5 21m15.319 12.362c-4.765-1.565-10.906-4.383-13.224-5.474a2.09 2.09 0 0 0-2.082-1.982A2.097 2.097 0 0 0 28.418 28c0 1.154.94 2.094 2.094 2.094.457 0 .877-.152 1.22-.4 2.4 1.128 8.887 4.104 13.826 5.686l-1.721 13.344C43.583 50.352 38.919 52 30.497 52c-8.425 0-13.092-1.648-13.342-3.249l-3.72-28.937C16.945 21.915 23.749 23 30.5 23c6.75 0 13.554-1.085 17.065-3.185zM50 16.5c0-3.069-8.34-6.5-19.5-6.5S11 13.431 11 16.5v.543l4.174 31.99C15.874 53.516 26.123 54 30.497 54c4.372 0 14.616-.484 15.32-4.993l1.684-13.06c1.277.332 2.31.51 3.115.508.99 0 1.657-.252 2.08-.758.35-.416.489-.94.389-1.476-.228-1.22-1.682-2.509-4.715-4.177l-.1-.055L50 17.044z" fill="#fff"/></g>
  <text x="1015.0" y="334" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">S3 データレイク</text>
  <text x="1015.0" y="348" text-anchor="middle" font-size="9" fill="var(--muted)">Iceberg</text>
  <path d="M900,383 a115.0,11 0 0 1 230,0 v46 a115.0,11 0 0 1 -230,0 Z" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/><ellipse cx="1015.0" cy="383" rx="115.0" ry="11" fill="var(--bg3)" stroke="var(--warn)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <g transform="translate(908,392) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M40.419 28.025c-.7 0-1.271-.569-1.271-1.269a1.271 1.271 0 0 1 2.542 0c0 .7-.571 1.269-1.271 1.269m-3.784 9.063c-.7 0-1.27-.569-1.27-1.268a1.27 1.27 0 0 1 2.54 0 1.27 1.27 0 0 1-1.27 1.268m-9.081-1.511c-.7 0-1.27-.568-1.27-1.268a1.27 1.27 0 0 1 2.54 0c0 .7-.57 1.268-1.27 1.268m-3.783 8.308a1.27 1.27 0 0 1-1.271-1.267 1.271 1.271 0 0 1 2.541 0 1.27 1.27 0 0 1-1.27 1.267m16.648-20.392a3.27 3.27 0 0 0-3.271 3.263c0 1.04.499 1.957 1.259 2.555l-1.301 3.293c-.155-.023-.31-.047-.471-.047a3.27 3.27 0 0 0-3.022 2.026l-2.826-.642a3.26 3.26 0 0 0-6.503.368c0 .79.293 1.504.762 2.07l-1.273 2.974h-.002a3.27 3.27 0 0 0-3.271 3.265 3.27 3.27 0 0 0 6.541 0c0-1.087-.54-2.045-1.36-2.638l1.075-2.516c.257.064.521.109.798.109 1.222 0 2.278-.68 2.839-1.674l3.076.698a3.27 3.27 0 0 0 3.166 2.487 3.27 3.27 0 0 0 3.27-3.264c0-.917-.383-1.744-.996-2.337l1.373-3.476c.046.002.09.014.137.014a3.27 3.27 0 0 0 3.271-3.265 3.27 3.27 0 0 0-3.271-3.263M32 52.004c-8.055 0-13-2.376-13-4.08V19.354c2.768 1.946 7.991 2.972 13 2.972s10.232-1.026 13-2.972v28.568c0 1.705-4.945 4.081-13 4.081m0-40.008c8.055 0 13 2.428 13 4.168s-4.945 4.167-13 4.167-13-2.427-13-4.167 4.945-4.168 13-4.168m15 4.168C47 12.16 39.272 10 32 10c-7.271 0-15 2.16-15 6.164l.002.02H17v31.74C17 51.87 24.729 54 32 54c7.272 0 15-2.13 15-6.077v-31.74h-.002z" fill="#fff"/></g>
  <text x="1015.0" y="409" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">DWH・クエリ基盤</text>
  <text x="1015.0" y="423" text-anchor="middle" font-size="9" fill="var(--muted)">Redshift Serverless が候補（Q-32）</text>
  <rect x="900" y="450" width="230" height="44" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <g transform="translate(908,456) scale(0.28125) translate(-0,-0)" fill-rule="evenodd"><path d="M0 0h64v64H0z" fill="#8c4fff"/><path d="M26.99 18.043h1v-1.006h-1zm-1.997 1.005v-3.016c0-.555.447-1.005.999-1.005h2.997c.552 0 .998.45.998 1.005v3.016c0 .555-.446 1.005-.998 1.005h-2.997c-.552 0-.999-.45-.999-1.005m7.99-6.032h1v-1.005h-1zm-1.997 1.005v-3.016c0-.555.447-1.005 1-1.005h2.996c.552 0 .999.45.999 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.552 0-.999-.45-.999-1.006m3.996 7.038h.999v-1.006h-1zm-1-3.016h2.997c.553 0 1 .45 1 1.005v3.016c0 .555-.447 1.006-1 1.006h-2.996c-.553 0-1-.45-1-1.006v-3.016c0-.555.447-1.005 1-1.005m-10.361 8.436c-.339-.055-.644-.111-.94-.168l8.137 12.286c.11.165.168.36.168.558v2.283c1.047.286 2.024.29 2.997.015v-2.298c0-.199.059-.394.169-.559l8.163-12.286c-.3.057-.61.114-.95.169-2.446.388-5.681.61-8.88.61-3.198 0-6.43-.222-8.864-.61m-4.112-1.33c-.341-.305-.509-.653-.509-1.067 0-1.285 2.112-2.838 12.172-2.948l.021 2.01c-4.632.051-7.763.514-9.3.929 1.763.477 5.517 1.005 10.592 1.005 4.813 0 8.443-.473 10.317-.929-.827-.192-2.056-.413-3.798-.627l.243-1.996c6.245.768 6.753 1.612 6.753 2.556 0 .413-.169.76-.51 1.065L35.98 39.46v2.71c0 .41-.247.78-.626.933a7.4 7.4 0 0 1-2.813.563c-.943 0-1.905-.184-2.9-.553a1.01 1.01 0 0 1-.652-.943V39.46zm18.387 22.656c.158.369.083.796-.19 1.089l-4.494 4.791a1 1 0 0 1-1.455 0l-4.494-4.791a1.01 1.01 0 0 1-.19-1.089 1 1 0 0 1 .917-.607h1.997v-2.01h1.998v3.015c0 .555-.446 1.006-.999 1.006h-.68l2.179 2.322 2.178-2.322h-.68c-.553 0-1-.45-1-1.006v-3.016h1.999v2.01h1.997c.399 0 .76.24.917.608" fill="#fff"/></g>
  <text x="1015.0" y="469" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">Glue Data Catalog</text>
  <text x="1015.0" y="483" text-anchor="middle" font-size="9" fill="var(--muted)">意味の正本・原本は GitHub（N7）</text>
  <path d="M910,504 H1120 A10,10 0 0 1 1130,514 V550 A10,10 0 0 1 1120,560 H910 A10,10 0 0 1 900,550 V514 A10,10 0 0 1 910,504 Z" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M900,518 H1130" stroke="var(--ok)" stroke-width="1.2" opacity=".55"/><circle cx="911" cy="511.5" r="2.4" fill="var(--ok)" opacity=".7"/><circle cx="920" cy="511.5" r="2.4" fill="var(--ok)" opacity=".45"/>
  <text x="1015.0" y="539" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">組み込み BI</text>
  <text x="1015.0" y="553" text-anchor="middle" font-size="9" fill="var(--muted)">「BI ツール不要」の実体</text>
  <rect x="900" y="570" width="230" height="40" rx="10" fill="var(--bg2)" stroke="var(--ok)" stroke-width="1.8" stroke-dasharray="6 4"/>
  <text x="1015.0" y="587" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--text)">非構造データ処理</text>
  <text x="1015.0" y="601" text-anchor="middle" font-size="9" fill="var(--muted)">OCR・文字起こし</text>
  <text x="900" y="632" font-size="8.5" fill="var(--muted)">作るかどうか・バッチか CDC か・</text>
  <text x="900" y="645" font-size="8.5" fill="var(--muted)">指標定義（Q-06）から決める</text>
  <rect x="36" y="704" width="360" height="44" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-dasharray="6 4"/>
  <text x="216" y="723" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text>
  <text x="216" y="738" text-anchor="middle" font-size="9" fill="var(--muted)">入口で確定・Aurora で RLS（方式は Q-03）</text>
  <rect x="408" y="704" width="360" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="588" y="723" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">B 監査・記録・法令</text>
  <text x="588" y="738" text-anchor="middle" font-size="9" fill="var(--muted)">操作記録・電帳法・改ざん防止（S3 Object Lock）</text>
  <rect x="780" y="704" width="360" height="44" rx="9" fill="var(--bg2)" stroke="var(--border2)"/>
  <text x="960" y="723" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">C 運用</text>
  <text x="960" y="738" text-anchor="middle" font-size="9" fill="var(--muted)">ジョブ（締め・夜間）・監視・リリース</text>
  <text x="36" y="772" font-size="10.5" font-weight="700" fill="var(--text)">この構成の要点</text>
  <text x="36" y="790" font-size="9.5" fill="var(--muted)">・各アプリは自分の取引の正本を持ち、データ HUB へ同期する（D-14）。アプリどうしは直接つながず、リアルタイムが要る共通の取引はサービス HUB の同期 API を通す</text>
  <text x="36" y="806" font-size="9.5" fill="var(--muted)">・データ HUB は、アプリの業務ロジックの結果だけを時間・日次で集めた唯一の正式データ（計算ロジックはアプリ。D-15）。両方で持つデータは完全な正本（D-13。マスタも置くのは解釈で N26）、取引の正本はアプリ（D-14）</text>
  <text x="36" y="822" font-size="9.5" fill="var(--muted)">・仕訳は「イベント → 仕訳ゲートウェイ → 会計」の 1 経路だけ。マスタの参照は基準日を必須にする（履歴が崩れるため）</text>
  <text x="20" y="862" font-size="10.5" font-weight="700" fill="var(--text)">本図の外</text>
  <text x="20" y="876" font-size="9" fill="var(--muted)">全体イメージ詳細の</text>
  <text x="20" y="888" font-size="9" fill="var(--muted)">ほかの段</text>
  <rect x="128" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="210" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">ユーザー企業</text>
  <text x="210" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">A〜E 社・AI・市場</text>
  <rect x="300" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--warn)" stroke-dasharray="6 4"/>
  <text x="382" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">AX 化（アドオン環境を含む）</text>
  <text x="382" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">AI は Claude Code・改修 Q-01</text>
  <rect x="472" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="554" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">データモデル</text>
  <text x="554" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">マスタと取引</text>
  <rect x="644" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="726" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">AI 駆動開発</text>
  <text x="726" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">Claude Code → GitHub → AWS</text>
  <rect x="816" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="898" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">開発 / インフラ環境</text>
  <text x="898" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">本番 AWS・PoC は Vercel（D-12）</text>
  <rect x="988" y="848" width="164" height="40" rx="8" fill="var(--bg3)" stroke="var(--border2)"/>
  <text x="1070" y="865" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text)">請負・受託</text>
  <text x="1070" y="879" text-anchor="middle" font-size="8" fill="var(--muted)">将来は本体・AX 化へ</text>
  <text x="20" y="958" font-size="10.5" font-weight="700" fill="var(--text)">形の意味</text>
  <path d="M96,944 H106 A10,10 0 0 1 116,954 V954 A10,10 0 0 1 106,964 H96 A10,10 0 0 1 86,954 V954 A10,10 0 0 1 96,944 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><path d="M86,958 H116" stroke="var(--muted)" stroke-width="1.2" opacity=".55"/><circle cx="97" cy="951.5" r="2.4" fill="var(--muted)" opacity=".7"/><circle cx="106" cy="951.5" r="2.4" fill="var(--muted)" opacity=".45"/>
  <text x="124" y="958" font-size="10" fill="var(--muted)">アプリ</text>
  <path d="M262,955 a15.0,11 0 0 1 30,0 v-2 a15.0,11 0 0 1 -30,0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><ellipse cx="277.0" cy="955" rx="15.0" ry="11" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="300" y="958" font-size="10" fill="var(--muted)">データベース</text>
  <path d="M438,953 a15.0,9 0 0 1 30,0 l-2.7,2 a12.3,7.6 0 0 1 -24.6,0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/><ellipse cx="453.0" cy="953" rx="15.0" ry="9" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="476" y="958" font-size="10" fill="var(--muted)">ストレージ</text>
  <path d="M627,944 H631 L644,954.0 L631,964 H627 L614,954.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="652" y="958" font-size="10" fill="var(--muted)">IF・ゲートウェイ</text>
  <rect x="798" y="936" width="22" height="20" rx="8" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.1" opacity=".55"/><rect x="794" y="940" width="22" height="20" rx="8" fill="var(--bg3)" stroke="var(--muted)" stroke-width="1.1" opacity=".55"/><rect x="790" y="944" width="22" height="20" rx="8" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="828" y="958" font-size="10" fill="var(--muted)">イベント・キュー</text>
  <rect x="966" y="944" width="30" height="20" rx="10" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.8"/>
  <text x="1004" y="958" font-size="10" fill="var(--muted)">処理</text>
  <text x="20" y="986" font-size="10.5" font-weight="700" fill="var(--text)">色の意味</text>
  <rect x="86" y="976" width="13" height="13" rx="4" fill="var(--accent2)"/>
  <text x="105" y="986" font-size="10" fill="var(--muted)">業務アプリ・入口</text>
  <rect x="276" y="976" width="13" height="13" rx="4" fill="var(--info)"/>
  <text x="295" y="986" font-size="10" fill="var(--muted)">サービス HUB</text>
  <rect x="466" y="976" width="13" height="13" rx="4" fill="var(--accent)"/>
  <text x="485" y="986" font-size="10" fill="var(--muted)">データ HUB・連携</text>
  <rect x="656" y="976" width="13" height="13" rx="4" fill="var(--ok)"/>
  <text x="675" y="986" font-size="10" fill="var(--muted)">分析（将来）</text>
  <rect x="846" y="976" width="13" height="13" rx="4" fill="var(--warn)"/>
  <text x="865" y="986" font-size="10" fill="var(--muted)">未決・PoC</text>
  <text x="20" y="1006" font-size="9.5" fill="var(--muted)">バッジはアプリの成熟度。点線の矢印は時間・日次の同期と分析へのコピー（方式は未決）。アプリと HUB の線は代表だけを描いた。★ = ブループリントの黄色網掛け。<tspan fill="var(--warn)">連携機能はどのアプリでも未実装</tspan></text>
<text x="398.0" y="1037.0" text-anchor="end" font-size="9.5" fill="var(--muted)">システム構成のレイヤー（図 A-19）での位置:</text><rect x="406.0" y="1024.0" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="448" y="1036.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L1 利用者接点</text><rect x="494.0" y="1024.0" width="62" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="525" y="1036.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">入口バー</text><rect x="560.0" y="1024.0" width="94" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)"/><text x="607" y="1036.5" text-anchor="middle" font-size="9" font-weight="400" fill="var(--muted)">L2 拡張・自動化</text><rect x="658.0" y="1024.0" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="700" y="1036.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L3 業務アプリ</text><rect x="746.0" y="1024.0" width="96" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="794" y="1036.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L4 サービス HUB</text><rect x="846.0" y="1024.0" width="84" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="888" y="1036.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L5 データ基盤</text><rect x="934.0" y="1024.0" width="82" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="975" y="1036.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">L6 分析・活用</text><rect x="1020.0" y="1024.0" width="74" height="18" rx="9" fill="var(--bg3)" stroke="var(--border2)"/><text x="1057" y="1036.5" text-anchor="middle" font-size="9" font-weight="400" fill="var(--muted)">L7 実行基盤</text><rect x="1098.0" y="1024.0" width="62" height="18" rx="9" fill="var(--info)" stroke="var(--info)"/><text x="1129" y="1036.5" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">横断 3 帯</text>
</svg>

<!-- /diagram:a-01 -->

### 1.3 A-01 から運営に効くこと

| # | 読み取り | 運営への効き方 |
|---|---|---|
| 1 | **残っている仕事の本体は連携層**（中央の 2 つの HUB）。モジュールの作り込みではない | 要件定義・概要設計は、連携層に重心を置く |
| 2 | **橙の破線と「未決」表記の箇所はまだ決まっていない**（サービス HUB の方式 N21 / インフラ / DWH / 顧客改修の線引き / 店舗・購買 / 会計・経費・明細発行の位置づけ / テナント分離の方式）。**図の中に N 番号で示した箇所**（データ HUB の置き場所・同期間隔 N27、マスタの登録の場所 N26）も未決。食い違いの正は D-13・D-14 で決定 | 未決のまま進める前提で、§11 の台帳運用に乗せる |
| 3 | モジュールごとに成熟度が違う（HCM ほぼ完成 / 販売管理ベータ / 生産管理 PoC） | **同じ扱いで工数を見積もらない** |

### 1.4 詳細はアーキテクチャ文書で管理する

**本ガイドに置くのはシステムアーキテクチャ全体図（図 A-01）と全体イメージ詳細（図 A-20）だけ。** 製品構成・データベース・連携・クラウド配置は書き足さない。

| 読む文書 | 知りたいこと |
|---|---|
| [アーキテクチャ全体像](architecture/00-overview.md) | 製品構成（業務アプリと 2 つの HUB）、いまどこまでできているか |
| [ビジネスアーキテクチャ](architecture/01-business.md) | 業務のどこが減り、何が売上になるか |
| [システム構成](architecture/02-system.md) | 正本の所在、連携方式、データベース、レイヤー、既存アプリの組み込み |
| [インフラ構成](architecture/03-infrastructure.md) | 使う技術と AWS のサービス、外部とのつなぎ方、ファイルのやり取り、データの流れ |

---

## 2. 体制と役割

**体制はまだ決まっていない**（Q-25: 実際の体制。2026-12-17 時点で未決）。§2.1 の体制図は役割の箱だけを置いた仮置きで、人の割り当ては Q-25 で決める。AI の役割は §2.3 に補足として書く。

### 2.1 体制図（仮置き）

**図 H-02** 体制図（仮置き）

<!-- diagram:h-02 -->

<svg viewBox="0 0 920 572" role="img" aria-label="体制図（仮置き）。上から決裁者、PJ 責任者、PM の順に並び、PM の下に業務・要件、アーキテクチャ、開発、品質・レビュー、インフラ・運用の 5 つの役割が並ぶ。PJ 責任者の左に顧客・ユーザー企業を破線で置く。すべての箱の担当は未定。5 つの役割の下に、「作る」を受け持つ AI（Claude Code / Claude）の帯と、CI・レビュー・記録の仕組みの帯がある。" style="width:100%;height:auto;min-width:720px;max-width:920px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <text x="30" y="22" font-size="12" font-weight="700" fill="var(--warn)">仮置き — 役割の箱だけ。人の割り当て・兼務・決裁の経路は未定（Q-25: 実際の体制 / Q-26: 投資判断の決裁）</text>
  <rect x="340" y="38" width="240" height="70" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="460.0" y="59" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">決裁者</text>
  <text x="460.0" y="78" text-anchor="middle" font-size="10.5" fill="var(--muted)">投資判断・顧客合意</text>
  <text x="460.0" y="97" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="340" y="128" width="240" height="70" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="460.0" y="149" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">PJ 責任者</text>
  <text x="460.0" y="168" text-anchor="middle" font-size="10.5" fill="var(--muted)">範囲・優先順位・トレードオフ</text>
  <text x="460.0" y="187" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="30" y="128" width="220" height="70" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4" stroke-dasharray="5 4"/>
  <text x="140.0" y="149" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">顧客・ユーザー企業</text>
  <text x="140.0" y="168" text-anchor="middle" font-size="10.5" fill="var(--muted)">要件の確認・受け入れ</text>
  <text x="140" y="186" text-anchor="middle" font-size="10.5" fill="var(--muted)">（案件が決まってから）</text>
  <rect x="340" y="218" width="240" height="70" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="460.0" y="239" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">PM</text>
  <text x="460.0" y="258" text-anchor="middle" font-size="10.5" fill="var(--muted)">進捗・課題・リスク・未決の台帳</text>
  <text x="460.0" y="277" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <line x1="460" y1="108" x2="460" y2="128" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="460" y1="198" x2="460" y2="218" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="250" y1="163" x2="340" y2="163" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="5 4"/>
  <line x1="460" y1="288" x2="460" y2="304" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="110" y1="304" x2="810" y2="304" stroke="var(--muted)" stroke-width="1.5"/>
  <line x1="110" y1="304" x2="110" y2="318" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="30" y="318" width="160" height="74" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="110.0" y="339" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">業務・要件</text>
  <text x="110.0" y="358" text-anchor="middle" font-size="10.5" fill="var(--muted)">業務とデータの知識</text>
  <text x="110.0" y="381" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <line x1="110" y1="392" x2="110" y2="420" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="2 4"/>
  <line x1="285" y1="304" x2="285" y2="318" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="205" y="318" width="160" height="74" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="285.0" y="339" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">アーキテクチャ</text>
  <text x="285.0" y="358" text-anchor="middle" font-size="10.5" fill="var(--muted)">方式・データモデル</text>
  <text x="285.0" y="381" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <line x1="285" y1="392" x2="285" y2="420" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="2 4"/>
  <line x1="460" y1="304" x2="460" y2="318" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="380" y="318" width="160" height="74" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="460.0" y="339" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">開発</text>
  <text x="460.0" y="358" text-anchor="middle" font-size="10.5" fill="var(--muted)">AI への指示と確認</text>
  <text x="460.0" y="381" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <line x1="460" y1="392" x2="460" y2="420" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="2 4"/>
  <line x1="635" y1="304" x2="635" y2="318" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="555" y="318" width="160" height="74" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="635.0" y="339" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">品質・レビュー</text>
  <text x="635.0" y="358" text-anchor="middle" font-size="10.5" fill="var(--muted)">受け入れ・人が見る変更</text>
  <text x="635.0" y="381" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <line x1="635" y1="392" x2="635" y2="420" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="2 4"/>
  <line x1="810" y1="304" x2="810" y2="318" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="730" y="318" width="160" height="74" rx="9" fill="var(--bg2)" stroke="var(--border2)" stroke-width="1.4"/>
  <text x="810.0" y="339" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">インフラ・運用</text>
  <text x="810.0" y="358" text-anchor="middle" font-size="10.5" fill="var(--muted)">AWS・引渡し</text>
  <text x="810.0" y="381" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <line x1="810" y1="392" x2="810" y2="420" stroke="var(--accent2)" stroke-width="1.5" stroke-dasharray="2 4"/>
  <rect x="30" y="420" width="860" height="62" rx="10" fill="color-mix(in srgb,var(--accent2) 8%,var(--bg2))" stroke="var(--accent2)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <text x="460" y="442" text-anchor="middle" font-size="13" font-weight="700" fill="var(--accent2)">AI（開発は Claude Code。製品の中の AI は Claude Code と Claude、D-11）</text>
  <text x="460" y="460" text-anchor="middle" font-size="10.5" fill="var(--muted)">各チームの「作る」を受け持つ。直近は案まで作り人が承認する（AI 駆動開発のブループリント。図 A-10）</text>
  <text x="460" y="476" text-anchor="middle" font-size="10.5" fill="var(--muted)">近い将来は人へ回す例外以外を自動で流す素案（GrowthNow のソフトウェアファクトリー。図 A-24・N33: 人へ回す例外の範囲）</text>
  <rect x="30" y="494" width="860" height="40" rx="10" fill="var(--bg3)" stroke="var(--border2)" stroke-width="1.2"/>
  <text x="460" y="519" text-anchor="middle" font-size="12" fill="var(--text)"><tspan font-weight="700">仕組み</tspan> — CI・機械 / 構造 / 独立レビュー（L0〜L2）・記録（未決事項台帳・task-log）</text>
  <text x="460" y="558" text-anchor="middle" font-size="10.5" fill="var(--muted)">箱は役割で、人数ではない。1 人が複数の箱を兼ねてよいが、誰が兼ねるかを含め人の割り当ては Q-25（実際の体制）で決める</text>
</svg>

<!-- /diagram:h-02 -->

- 箱は役割であり、人数ではない。1 人が複数の箱を兼ねてよいが、誰が兼ねるかは Q-25 で決める
- 未決事項台帳の「決める人」（企画・業務・アーキ・営業・オーナー・笹尾）と体制図の箱をどう対応させるかは、Q-25 で決める。いまの箱の切り方は仮置きで、オーナー未確認
- 顧客・ユーザー企業との接点は、案件が決まってから描く

### 2.2 人と AI の分担

| 区分 | 担当 | 具体 |
|---|---|---|
| **決める** | 人 | 範囲、優先順位、トレードオフ、投資判断、顧客合意 |
| **確かめる** | 人 + 仕組み | 証拠の確認、受入判定、統制系変更のレビュー |
| **作る** | AI | 調査、設計案、実装、文書、図、テスト |
| **回す** | 仕組み | CI、レビュー、公開、記録 |

> **人の仕事は減るが、難しくなる。** 「どこまでを AI に任せ、どこで引き取るか」の設計が主業務になるため、**判断の質がそのまま成果物の質**になる。

表は人と AI の分担の型だ。知識からデータモデルを作る流れで AI がどこまでやるかは、直近と近い将来で変わる（§2.3）。

### 2.3 補足 — AI の役割（2026-12-17 時点）

| 項目 | いまの状態 | 出典 |
|---|---|---|
| 開発で使う AI | Claude Code | [インプリメント設計「AI 駆動開発の環境」](implementation/01-claude-code.md) |
| 製品の中の AI | Claude Code と Claude（チャット形式のものをカスタマイズして使う）に寄せる。呼ぶ経路とカスタマイズの形は未決 | D-11 |
| AI の役割の実体 | Subagent 定義・Skill・ルール（§2.5） | [システムインプリメント設計](system-implementation-design.md) |

AI に任せる範囲は、直近と近い将来で変わる（[AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §2.3）。

| | 直近（AI 駆動開発のブループリント。図 A-10・G1〜G2） | 近い将来（GrowthNow のソフトウェアファクトリー。図 A-24・G3 以降。**素案**で、まだ作っていない） |
|---|---|---|
| AI がやる範囲 | データモデルと構成の**案**まで | 設計 → 開発 → テスト → リリース → 打鍵 → 運用を AI のループで回す案 |
| 人の主な仕事 | 依頼を書く・案を読む・承認する（毎回） | 知識ベースの整理、次のアプリの仕様と事業、打鍵の結果の確認、例外の判断 |
| 人が見るところ | すべての PR | ループが止めて呼んだ例外、打鍵の結果、仕様、ラインを直す改善案の PR |
| 前提・未決 | N7（定義の原本）・N10（知識の形式）・N11（知識のリポジトリ）・N13（再現テストの合格基準）・N14（データスチュワード） | 直近に加えて N31（過去案件の知識を読ませる範囲）・N32（ラインの置き場所）・N33（人へ回す例外の範囲）・N34（知識と記録の共有） |

- **任せないこと（直近）**: 区分（ゴールデン／個別）の確定、未決事項の決定、main へのマージ、知識の削除（AI 駆動開発の将来像 §1.2）
- **近い将来へは一度に移らない。** 全部の変更を人が見るところから始め、自動の検査で足りると分かった種類から人の確認を外す（AI 駆動開発の将来像 §9.6）
- いまの ERP 文書は、すべてオーナーがマージしている

### 2.4 開発のループ

**誰が・いつ・どこで・何を使って**作るのかを 1 枚にしたもの。

**レビューの指摘**と**記録**が次の周回の入力になるため、ループで描いている。ループは**入れ子**だ。

| | 何が回るか | どれくらい回るか |
|---|---|---|
| **外側** | 案件の周回（決める → 作る → 検証 → レビュー → 公開 → 動かす） | 案件ごと |
| **内側** | やり直しの周回（CI/CD・L0/L1/L2） | **1 周の中で何度も** |

中心の**記録**（未決事項台帳 / task-log / Case Bank）が、周回をまたいで残る唯一のものだ。ここが更新されないと、**同じ議論と同じ失敗を繰り返す**。

<!-- diagram:o-07 -->

<svg viewBox="0 0 900 806" role="img" aria-label="開発のループ図。決める・作る・検証する・レビューする・公開する・動かすの 6 段が円環に並び、最後から最初へ戻って次の開発につながる。内側には作ると検証を往復するやり直しのループがあり、中心には周回をまたいで残る記録が置かれている。" style="width:100%;height:auto;min-width:min(100%,738px);max-width:900px;display:block;margin:4px auto;font-family:system-ui,sans-serif">
  <defs>
  <marker id="arL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker>
  <marker id="arAL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--accent2)"/></marker>
  <marker id="arWL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--warn)"/></marker>
  <marker id="arNL" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--ng)"/></marker>
  <filter id="shL" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.18"/></filter>
  <filter id="shlL" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="5" stdDeviation="8" flood-opacity="0.16"/></filter>
  <linearGradient id="gAL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--bg4)"/><stop offset="1" stop-color="var(--bg3)"/></linearGradient>
  </defs>
  <path d="M559.7,137.1 A272,272 0 0,1 615.0,169.8" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="615" y="107" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">依頼</text>
  <path d="M719.8,351.2 A272,272 0 0,1 719.8,420.8" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="774" y="386" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">成果物</text>
  <path d="M615.0,602.2 A272,272 0 0,1 559.7,634.9" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="615" y="665" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">合格したら</text>
  <path d="M340.3,634.9 A272,272 0 0,1 285.0,602.2" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="285" y="665" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">承認</text>
  <path d="M180.2,420.8 A272,272 0 0,1 180.2,351.2" fill="none" stroke="var(--muted)" stroke-width="2" marker-end="url(#arL)"/>
  <text x="126" y="386" text-anchor="middle" font-size="10" font-weight="400" fill="var(--muted)">配信</text>
  <path d="M285.0,169.8 A272,272 0 0,1 340.3,137.1" fill="none" stroke="var(--accent2)" stroke-width="2.6" stroke-dasharray="7 5" marker-end="url(#arAL)"/>
  <text x="285" y="107" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent2)">次の開発へ</text>
  <path d="M620,460 C598,386 598,386 620,312" fill="none" stroke="var(--warn)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#arWL)"/>
  <text x="634" y="382" font-size="10" font-weight="700" fill="var(--warn)">不合格なら直す</text>
  <text x="634" y="397" font-size="9" fill="var(--muted)">何度でも回る</text>
  <circle cx="450" cy="386" r="102" fill="var(--bg3)" stroke="var(--border2)" stroke-width="2" filter="url(#shlL)"/>
  <circle cx="450" cy="342" r="19" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.12"><ellipse cx="450" cy="336.11" rx="7.7748" ry="3.0627999999999997"/><path d="M442.2252,336.11 v11.78 a7.7748,3.0627999999999997 0 0 0 15.5496,0 v-11.78"/><path d="M442.2252,342 a7.7748,3.0627999999999997 0 0 0 15.5496,0"/></g>
  <text x="450" y="384" text-anchor="middle" font-size="13" font-weight="700" fill="var(--text)">記録</text>
  <text x="450" y="404" text-anchor="middle" font-size="9.5" fill="var(--muted)">未決事項台帳</text>
  <text x="450" y="420" text-anchor="middle" font-size="9.5" fill="var(--muted)">task-log / Case Bank</text>
  <text x="450" y="444" text-anchor="middle" font-size="9" fill="var(--accent2)">周回ごとに更新され</text>
  <text x="450" y="458" text-anchor="middle" font-size="9" fill="var(--accent2)">次の入力になる</text>
  <rect x="344" y="60" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="361" cy="77" r="12" fill="var(--accent2)"/>
  <text x="361" y="81" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">1</text>
  <circle cx="382.0" cy="120.0" r="18" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.46" stroke-linecap="round"><circle cx="382.0" cy="115.3128" r="3.7944000000000004"/><path d="M375.0808,128.0352 a6.9192,6.472799999999999 0 0 1 13.8384,0"/></g>
  <text x="410" y="108" font-size="14" font-weight="700" fill="var(--text)">決める</text>
  <text x="410" y="126" font-size="9.5" fill="var(--muted)">人 / 手元</text>
  <rect x="408" y="136" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--accent2) 13%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="475" y="151" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">未決事項台帳・論点</text>
  <rect x="580" y="196" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="597" cy="213" r="12" fill="var(--accent)"/>
  <text x="597" y="217" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">2</text>
  <circle cx="617.5589098293674" cy="256.0" r="18" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.01" stroke-linecap="round"><circle cx="617.5589098293674" cy="256.0" r="6.9192"/><path d="M610.6397098293673,256.0 h13.8384"/><path d="M617.5589098293674,249.0808 v13.8384"/><circle cx="617.5589098293674" cy="256.0" r="2.0088" fill="var(--accent)" stroke="none"/></g>
  <text x="646" y="244" font-size="14" font-weight="700" fill="var(--text)">作る</text>
  <text x="646" y="262" font-size="9.5" fill="var(--muted)">AI / 手元</text>
  <rect x="644" y="272" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--accent) 13%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="711" y="287" text-anchor="middle" font-size="8.0" font-weight="700" fill="var(--accent)">Skill / Subagent / Memory</text>
  <rect x="580" y="468" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--accent)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="597" cy="485" r="12" fill="var(--accent)"/>
  <text x="597" y="489" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">3</text>
  <circle cx="617.5589098293674" cy="528.0" r="18" fill="color-mix(in srgb,var(--accent) 16%,transparent)" stroke="var(--accent)" stroke-width="1.6"/><g fill="none" stroke="var(--accent)" stroke-width="2.01" stroke-linejoin="round"><path d="M617.5589098293674,519.072 l6.9192,2.9016 v5.58 a10.044,10.044 0 0 1 -6.9192,9.3744 a10.044,10.044 0 0 1 -6.9192,-9.3744 v-5.58 Z"/></g>
  <text x="646" y="516" font-size="14" font-weight="700" fill="var(--text)">検証する</text>
  <text x="646" y="534" font-size="9.5" fill="var(--muted)">AI＋仕組み / CI</text>
  <rect x="644" y="544" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--accent) 13%,transparent)" stroke="var(--accent)" stroke-width="1"/>
  <text x="711" y="559" text-anchor="middle" font-size="8.0" font-weight="700" fill="var(--accent)">L0 → L1 → L2 / Playwright</text>
  <rect x="344" y="604" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--accent2)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="361" cy="621" r="12" fill="var(--accent2)"/>
  <text x="361" y="625" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">4</text>
  <circle cx="382.0" cy="664.0" r="18" fill="color-mix(in srgb,var(--accent2) 16%,transparent)" stroke="var(--accent2)" stroke-width="1.6"/><g fill="none" stroke="var(--accent2)" stroke-width="2.46" stroke-linecap="round"><circle cx="382.0" cy="659.3128" r="3.7944000000000004"/><path d="M375.0808,672.0352 a6.9192,6.472799999999999 0 0 1 13.8384,0"/></g>
  <text x="410" y="652" font-size="14" font-weight="700" fill="var(--text)">レビューする</text>
  <text x="410" y="670" font-size="9.5" fill="var(--muted)">人 / GitHub</text>
  <rect x="408" y="680" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--accent2) 13%,transparent)" stroke="var(--accent2)" stroke-width="1"/>
  <text x="475" y="695" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--accent2)">PR レビュー・受入判定</text>
  <rect x="108" y="468" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--ok)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="125" cy="485" r="12" fill="var(--ok)"/>
  <text x="125" y="489" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">5</text>
  <circle cx="146.44109017063266" cy="528.0" r="18" fill="color-mix(in srgb,var(--ok) 16%,transparent)" stroke="var(--ok)" stroke-width="1.6"/><g fill="none" stroke="var(--ok)" stroke-width="2.12" stroke-linecap="round"><circle cx="140.86109017063265" cy="521.862" r="2.5668"/><circle cx="140.86109017063265" cy="534.9192" r="2.5668"/><circle cx="152.91389017063267" cy="521.862" r="2.5668"/><path d="M140.86109017063265,524.4288 V532.3524"/><path d="M152.91389017063267,524.4288 v3.5712 a5.022,5.022 0 0 1 -5.022,5.022 h-2.0088"/></g>
  <text x="174" y="516" font-size="14" font-weight="700" fill="var(--text)">公開する</text>
  <text x="174" y="534" font-size="9.5" fill="var(--muted)">仕組み / GitHub</text>
  <rect x="172" y="544" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--ok) 13%,transparent)" stroke="var(--ok)" stroke-width="1"/>
  <text x="239" y="559" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--ok)">Actions / Pages</text>
  <rect x="108" y="196" width="212" height="108" rx="13" fill="var(--bg2)" stroke="var(--info)" stroke-width="2.2" filter="url(#shL)"/>
  <circle cx="125" cy="213" r="12" fill="var(--info)"/>
  <text x="125" y="217" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">6</text>
  <circle cx="146.4410901706327" cy="255.99999999999997" r="18" fill="color-mix(in srgb,var(--info) 16%,transparent)" stroke="var(--info)" stroke-width="1.6"/><g fill="none" stroke="var(--info)" stroke-width="1.90"><rect x="137.73629017063269" y="246.84879999999998" width="17.4096" height="4.6872" rx="1.2276"/><circle cx="140.6378901706327" cy="249.1924" r="0.7812000000000001" fill="var(--info)" stroke="none"/><rect x="137.73629017063269" y="253.54479999999998" width="17.4096" height="4.6872" rx="1.2276"/><circle cx="140.6378901706327" cy="255.8884" r="0.7812000000000001" fill="var(--info)" stroke="none"/><rect x="137.73629017063269" y="260.2407999999999" width="17.4096" height="4.6872" rx="1.2276"/><circle cx="140.6378901706327" cy="262.58439999999996" r="0.7812000000000001" fill="var(--info)" stroke="none"/></g>
  <text x="174" y="244" font-size="14" font-weight="700" fill="var(--text)">動かす・学ぶ</text>
  <text x="174" y="262" font-size="9.5" fill="var(--muted)">クラウド / 記録</text>
  <rect x="172" y="272" width="134" height="21" rx="10.5" fill="color-mix(in srgb,var(--info) 13%,transparent)" stroke="var(--info)" stroke-width="1"/>
  <text x="239" y="287" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--info)">稼働・task-log・Case Bank</text>
  <text x="24" y="774" font-size="11.5" font-weight="700" fill="var(--text)">凡例</text>
  <rect x="80" y="762" width="14" height="14" rx="4" fill="var(--accent2)"/>
  <text x="102" y="774" font-size="11" fill="var(--muted)">人が担う</text>
  <rect x="264" y="762" width="14" height="14" rx="4" fill="var(--accent)"/>
  <text x="286" y="774" font-size="11" fill="var(--muted)">AI が担う</text>
  <rect x="448" y="762" width="14" height="14" rx="4" fill="var(--ok)"/>
  <text x="470" y="774" font-size="11" fill="var(--muted)">仕組みが自動で担う</text>
  <rect x="632" y="762" width="14" height="14" rx="4" fill="var(--info)"/>
  <text x="654" y="774" font-size="11" fill="var(--muted)">実行環境・記録</text>
  <text x="24" y="794" font-size="10" fill="var(--muted)">外側＝案件の周回（レビューの指摘と記録が次の入力になる）／内側＝やり直しの周回（CI/CD・L0/L1/L2。1 周の中で何度も回る）</text>
</svg>

<!-- /diagram:o-07 -->

### 2.5 ロール定義の置き場所

| ロール記述 | 置き場所 | 版管理 |
|---|---|---|
| AI の役割 | Subagent 定義（`.claude/agents/*.md`） | Git |
| 工程の手順 | Skill（`SKILL.md`） | Git |
| 守らせたい制約 | `CLAUDE.md` / `rules/` | Git |
| 人の役割 | 本ガイド §2.1 体制図 + §2.2 | Git（MD 原本） |

**人の体制図と AI の体制定義を別管理にしないこと。** 片方だけ更新されると、誰も気づかないまま分担がズレる。

---

## 3. PJ 進め方

### 3.1 フェーズとゲート

| # | フェーズ | 主な成果物 | 抜けるための条件（ゲート） |
|---|---|---|---|
| 0 | 立ち上げ | リポジトリ初期構成、ルール、体制 | 標準資産が配置され、AI が規約どおりに動くことを 1 件で確認 |
| 1 | 要件定義 | 要件定義書、外部 IF 一覧、未決台帳 | **スコープの対象外が書かれている** |
| 2 | 概要設計 | アーキ方針、データモデル、方式 | 未検証事項が列挙されている |
| 3 | 詳細設計 | 詳細設計書、IF 定義 | 受入条件が書けている |
| 4 | 実装 | コード、テスト | CI 緑 + 受入条件の証拠 |
| 5 | リリース | デプロイ、手順 | ロールバック手順が実在する |
| 6 | 運用 | 監視、ポストモーテム | — |

> **ゲート条件を「できていること」ではなく「書かれていること」で定義している。** 曖昧な完了宣言を止めるためだ（§12）。

スコープの扱いは §5、品質の基準は §13、運用・保守への引き渡しは §17 にある。各フェーズの詳しい進め方（会議・成果物の承認の流れ）は 2/1 以降に書く。

---

## 4. 進捗管理

| 単位 | 方法 | 頻度 |
|---|---|---|
| 日 | 作業記録（タスクログ） | 都度 |
| 週 | 進捗・決定事項・未決の更新を HTML 配信 | 週次 |
| フェーズ | ゲート判定 | フェーズ末 |

**週次配信には「今週決まったこと」と「今週も決まらなかったこと」を両方載せること。** 後者が溜まっているときほど、進んでいるように見えて止まっている。

---

## 5. 変更・スコープ管理

### 5.1 スコープの扱い

**対象を書くだけでは足りず、対象外を明記する。** 本件のように案件が未確定で製品構想が大きい場合、境界を書かないと要件は際限なく広がる。

### 5.2 変更の受け付け

> **枠のみ。中身は 2/1 以降に書く**（2026-12-17 時点）。

決めること（案）:

- 要件・仕様の変更を誰が受け付け、影響（工数・スケジュール・他の成果物）を誰が見積もるか
- 変更を承認する人と、承認の記録の置き場所（決まったことは §11 の決定記録に残す）
- 製品リリース後に顧客から来る改修の受け付けとの関係（[インプリメント設計「顧客からの改修受付」](implementation/07-change-intake.md)）

---

## 6. 文書管理

### 6.1 原本は Markdown、Git 管理

| 形式 | 役割 |
|---|---|
| **Markdown** | **原本**。Git で差分管理 |
| HTML | 読む用。MD から自動生成。GitHub Pages |
| MS365 | 承認・社外提示用。MD から書き出す |

**手で二重管理しないこと。** MS365 側を直接編集すると原本が 2 つになり、必ず食い違う。

### 6.2 使い分け

| 文書 | 形式 | 理由 |
|---|---|---|
| 技術文書・標準・台帳 | HTML | 更新が頻繁。差分が要る |
| 要件定義書 | MD 原本 → Word | 承認が要る |
| 企画・投資判断資料 | MD 原本 → PowerPoint | 社内提示 |
| 一覧・集計 | MD/YAML 原本 → Excel | 既に `/company-sheet` がある |

> **Word / PowerPoint の生成は未整備**（Q-10 / Q-11: Word・PowerPoint の生成をどう実現するか）。Office 系は Excel（xlsx）のみで、実績は 1 本だ。

### 6.3 文書の鮮度

**更新されない文書は害になる。** 「いつ時点の情報か」を全文書の冒頭に置き、古いものは古いと分かるようにする。

---

## 7. コミュニケーション管理

> **枠のみ。中身は 2/1 以降に書く**（2026-12-17 時点）。

関係者の間で、何を・いつ・どの経路で伝えるかを定める。

決めること（案）:

- 会議体（定例・レビュー・判断の場）と頻度
- 連絡の経路の使い分け（チャット・メール・GitHub の Issue / PR）
- 社内・顧客への報告の形式と頻度（週次の配信は §4）
- 関係者（ステークホルダー）の一覧と、それぞれに伝えること

---

## 8. 課題管理

> **枠のみ。中身は 2/1 以降に書く**（2026-12-17 時点）。

**課題はすでに起きている問題**を指す（言葉の定義。運用の規則ではない）。

決めること（案）:

- 課題の記録先（GitHub の Issue にするか、台帳にするか）
- 担当・期限・状態の持ち方
- リスク（§10）・未決（§11）と分けて扱うか、どう行き来させるか（課題が判断を要するときに未決へ起票する 等）

---

## 9. 障害管理

> **枠のみ。中身は 2/1 以降に書く**（2026-12-17 時点）。

本番・検証・開発の各環境で起きた障害の扱いを定める。

決めること（案）:

- 障害の区分（重大度）と、連絡・初動の流れ
- 原因の調査と再発防止の記録（ポストモーテム）
- AI が自動で回す部分（近い将来のライン。§2.3）で起きた障害を、誰がどう止めるか
- 運用に入った後の障害対応を、引き渡し（§17）で運用・保守の側へ移すか


---

## 10. リスク管理

> **枠のみ。中身は 2/1 以降に書く**（2026-12-17 時点）。

**リスクはまだ起きていない問題**を指す（言葉の定義。運用の規則ではない）。

決めること（案）:

- リスクの洗い出しの頻度と記録先
- 影響・発生しやすさの評価と、対応（避ける・減らす・移す・受け入れる）
- AI 駆動開発に固有のリスク（AI の誤り・ルールの書き換え・知識の混入）の扱い
- 起きたリスクを課題（§8）へ移す手順

---

## 11. 意思決定と未決管理

### 11.1 未決事項は隠さず台帳にする

未決事項は [未決事項台帳](open-questions.md) に一元管理し、**HTML で公開**する。

| 列 | 意味 |
|---|---|
| ID | 追跡用 |
| 問い | **疑問形で書く**（「〜の検討」ではなく「〜をどうするか」） |
| なぜ要るか | これが決まらないと何が止まるか |
| 決める人 | 空欄にしない |
| 期限 | 空欄にしない |
| 状態 | 未決 / 決定 / 保留（理由つき） |

### 11.2 決まったことは決定記録に残す

決定は台帳から消さず、**決定日・決定者・理由**とともに残す。理由が無いと同じ議論を繰り返すためだ。

### 11.3 未決のまま次工程へ進んでよい

**未決がはみ出すことは許容する。** ただし次の 2 つを満たすこと。

1. 台帳に載っていること
2. その未決が**どの成果物の前提になっているか**が分かること

載っていない未決は、「決まった」ものとして扱われる。

---

## 12. レビュー管理

### 12.1 完了は主張ではなく証拠で判定する

> AI の「終わりました」は事実ではなく、ただの主張である。

**実測（2026-08-16）**: 本リポジトリの `status: completed` のタスク記録 **237 件のうち、未検証事項を書いていたのは 18 件（7.6%）**。**92.4% が、確認していないことを書かないまま「完了」と記録していた。**

対策として、完了報告に次を必須とする。

| 必須項目 | 内容 |
|---|---|
| 証拠 | テスト結果、実行ログ、生成物のパス |
| **未検証事項** | 確認していないことを**独立した項目として**書く |
| 既知の制約 | 動くが使えない条件 |

**「未検証事項: なし」と書く場合は、なぜ無いと言えるかを書くこと。**

### 12.2 不確実さを分量で埋めない

自信のない箇所ほど説明が長くなる傾向がある。**丁寧な説明は検証の証ではない。** 確認していないことは、説明を足すのではなく一行で申告する。

### 12.3 人が見るべき変更

**全部を人が見るのは不可能で、全部を AI に任せるのも危険だ。** 線引きを定義する。

| 必ず人が見る | 理由 |
|---|---|
| ルール・規約・エージェント定義 | **AI の挙動そのものが変わる** |
| 権限・認証・秘密情報 | 取り返しがつかない |
| データモデル・マイグレーション | 後から戻せない |
| 外部に出る変更 | 公開・送信・課金。影響が外部に及ぶ |

> **実測（2026-08-09）**: 統制系（hooks / rules / CLAUDE.md / skills）を含む PR が 60 件中 10 件（16.7%）あり、**そのすべてが機械レビューも人間レビューも通っていなかった**。AI が自分を縛るルールを自分で書き換えている状態だ。

### 12.4 自動マージの条件

レビューを通さずに自動マージしないこと。**ただし「レビュー通過 = 実用可」ではない**（§12.1）。

---

## 13. 品質管理

> **枠のみ。中身は 2/1 以降に書く**（2026-12-17 時点）。

レビュー（§12）は品質を確かめる手段の 1 つにすぎない。この章では、何をもって品質が足りているとするかを定める。

決めること（案）:

- テストの方針（単体・結合・受け入れ・性能。AI が書くテストを誰がどう確かめるか）
- 品質の指標と目標値
- 受け入れの基準（フェーズのゲート §3.1 の「受入条件」の書き方）
- 機械の検査（CI・L0）と独立レビュー（L2）の位置づけ（[システムインプリメント設計](system-implementation-design.md)の仕組みとの対応）

---

## 14. ツール管理（AI / クラウド）

### 14.1 使うツール

| 区分 | ツール | いまの状態 |
|---|---|---|
| AI | Claude Code（開発）/ Claude Code と Claude（製品の中の AI、D-11） | 開発で使用中 |
| ソース・タスク | GitHub（`gh` コマンド・Issue・Projects・Actions） | 使用中 |
| クラウド | 本番は AWS、PoC 段階は Vercel（D-12） | 選び方は[インプリメント設計「クラウド」](implementation/04-cloud.md) |
| 開発環境 | Ubuntu と Docker | 決定（D-21） |
| 文書の承認・社外提示 | MS365（Word / PowerPoint / Excel） | 生成は Excel のみ（§6.2） |

ツールの追加・版の固定・利用者の権限・契約（ライセンス）の管理は、2/1 以降に書く。

### 14.2 GitHub 運用

#### 原則

- 操作は **`gh` コマンド**で行う（画面操作は再現性が無く、AI も実行できない）
- ファイル生成を伴う作業は**ブランチ + PR**
- ブランチ名・コミットメッセージは規約に従う（AI が守れる形で書く）
- Issue / Projects でタスクを可視化する

#### PR に必ず書くこと

| 項目 | 理由 |
|---|---|
| 何を変えたか | — |
| **何を確認していないか** | §12 |
| レビュー結果 | 機械 / 構造 / 内容の結果。判断の根拠 |
| 関連 Issue | 追跡 |

自動マージの条件は §12.4 にある。

### 14.3 標準化資産の管理

AI 駆動開発では、Skill・Subagent・ルール・Memory 自体が**成果物であり資産**だ。

| 資産 | 管理 |
|---|---|
| Skill / Subagent | Git。真ソースとランタイムの同期を定期確認 |
| ルール | Git。変更は人のレビュー必須（§12.3） |
| Memory | 事実のみ。古くなったら消す |
| ハーネス（Skill・Subagent・hooks・ルール） | 汎用版のリポジトリから写して配り、版は `.harness/lock.yaml` で追う。直しは同期の PR で届ける（D-20） |

> **実測（2026-12-07）**: 本リポジトリは真ソース（`plugins/`）とランタイム（`.claude/skills/`）が **3 件ずれて**いる。**「同期する」と規約に書いてあるのに守られていない。** 手動コピーに頼る設計自体を見直す必要がある（Q-07: 手動コピー同期をやめるか）。

詳細は[システムインプリメント設計](system-implementation-design.md)。

---

## 15. セキュリティ・情報管理

> **枠のみ。中身は 2/1 以降に書く**（2026-12-17 時点）。

顧客の情報と、AI に渡してよい情報の線引きを定める。AI を使う PJ では、ここが決まらないと知識を取り込めない。

決めること（案）:

- 顧客の業務データ（値）の扱い（いまは AI に**読ませない**。AI 駆動開発の将来像 §3.3）
- 過去の受託開発・SES の業務知識を、どの範囲まで AI に読ませてよいか（N31）
- 開発の知識と実行の記録を、案件・顧客をまたいで共有してよいか（N34）
- 権限・認証・秘密情報の管理（変更は人が見る。§12.3）
- 情報の区分（社外秘・顧客限定 等）と、公開してよい範囲（いまの ERP 文書は GitHub Pages で公開している）

---

## 16. コスト管理

| 対象 | 考え方 |
|---|---|
| AI 実行コスト | 並列実行は便利だが消費が大きい。既定は単体、並列は明示指定時 |
| クラウド | AWS / Vercel の選択基準は[インプリメント設計「クラウド」](implementation/04-cloud.md) §2 |
| 人のコスト | **レビュー待ちが最大のコスト**。判断の期限を台帳に入れる |

---

## 17. 運用・保守への引渡し管理

> **枠のみ。中身は 2/1 以降に書く**（2026-12-17 時点）。

開発から運用・保守へ、何を渡せば引き渡したとするかを定める（フェーズの 5 リリース → 6 運用。§3.1）。

決めること（案）:

- 引き渡すもの（運用手順・監視・障害対応の連絡先・既知の制約・残っている未決）
- 引き渡しの判定（誰が受け取り、何を確かめたら完了か）
- 保守の体制（障害対応 §9・顧客からの改修の受け付け §5.2）
- AI のライン（近い将来。§2.3）を運用する側に、Skill・ルール・記録をどう渡すか

---

## 関連

- [アーキテクチャ全体像](architecture/00-overview.md)
- [システムインプリメント設計](system-implementation-design.md)
- [未決事項台帳](open-questions.md)
- [成果物一覧](requirements-deliverables.md)
- [図の棚卸し（5W2H）](diagram-inventory.md)
