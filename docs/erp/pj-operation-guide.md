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

**案件が決まっていない段階のガイドである。** 特定案件の運営手順ではなく、**案件が来たときにそのまま持ち込める運営の型**を定める。

従来の PJ 運営ガイドと決定的に違うのは、**作業者の多くが AI になる**ことだ。**本ガイドは人が読む運営ガイドだが、中身は AI 駆動開発の形に合わせて PJ を進めるための決めごとである。**

開発の形は、直近と近い将来の 2 段で置く（[AI 駆動開発の将来像](architecture/06-ai-driven-future.md) §2）。2 段をどの仕組みで作るかは、[システムインプリメント設計](system-implementation-design.md)にある。本ガイドはこの 2 段に合わせて運営を決める（要約は §2.3）。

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


本書は「どう進めるか」にあたる。図の一覧は[図の棚卸し](diagram-inventory.md)にある。

---

## 1. アーキテクチャ全体図（ブループリント）

GrowthNow の全体像を 2 枚の図で示す。**§1.1 の全体イメージ詳細（図 A-20）が一番大きな概要**、**§1.2 のシステムアーキテクチャ全体図（図 A-01）が「何をどこに置き、どこが何の正本になるか」**の構成図だ。以降の体制・ゲート・未決管理は、すべて「これを作る」前提だ。

### 1.1 GrowthNow 全体イメージ詳細（図 A-20）— 一番大きな概要

全体イメージ詳細は、ブループリント（オーナー提供の PDF）の配置のまま、AX 化・GrowthNow 本体・データモデル・AI 駆動開発・開発 / インフラ・請負・受託・SES と、右列の数字（現状・目標・収益源）を 1 枚にした**素案**だ。段ごとの中身は [アーキテクチャ全体像](architecture/00-overview.md) §1.3。

**図 A-20** GrowthNow 全体イメージ詳細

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

### 1.2 システムアーキテクチャ全体図（図 A-01）— 何をどこに置くか

システムアーキテクチャ全体図は、全体イメージ詳細（図 A-20）の「GrowthNow 本体」の段を拡大し、**何をどこに置き、どこが何の正本になるか**を示す。図の部品と想定の技術は、[アーキテクチャ全体像](architecture/00-overview.md) §1.2 の表にある。

- **2 つの HUB**: サービス HUB（SoE・リアルタイムの中継点）とデータ HUB（SoR・時間・日次で同期した唯一の正式データ）（[データの置き場所と管理](architecture/05-data-future.md) §1.0）
- **未決**
   - サービス HUB の方式（案 A / B / 折衷。N21）。図は両案に共通する機能だけを並べる
   - マスタの登録の場所（N26）とデータ HUB の置き場所（N27）
   - DWH・インフラ・テナント分離
- **決定**
   - 「両方」で持つデータは、データ HUB が完全な正本（D-13）。マスタもデータ HUB に置くのはデータの置き場所と管理 §1.0 からの解釈で、マスタを登録・変更する場所は未決（N26）
   - 個別の取引はアプリが正本で、データ HUB へ同期する（D-14）
   - データ HUB には業務ロジックの結果だけを残し、計算ロジックはアプリが持つ（D-15）
- **技術前提**: Python / PostgreSQL（オーナー確認済み）。生産管理は Java と仮置き（言語を Python に統一するか: Q-38）

<!-- diagram:a-01 -->

<svg viewBox="0 -28 1084 1054" role="img" aria-label="GrowthNow 本体の構成。利用者は画面と企業 SSO と API ゲートウェイを通って業務アプリを使う。アプリどうしは直接つながず、すぐに要る処理はサービス HUB、確定した取引とマスタはデータ HUB を通す。分析は将来。本体は AWS の上に置く。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aAR" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bAR" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="1" y="84" width="1082" height="888" rx="12" fill="color-mix(in srgb,var(--accent) 5%,var(--bg3))" stroke="var(--accent)" stroke-width="1.8"/>
  <g><title>AWS Cloud</title><rect x="10.0" y="90.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(13.1,93.1) scale(0.395) translate(-0,-0)"><g id="ARi0Icon-Architecture-Group/32/AWS-Cloud-logo_32" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <rect id="ARi0Rectangle" fill="#242F3E" x="0" y="0" width="40" height="40"></rect> <path d="M32.6982,23.9008 C33.0592,24.3698 32.2982,26.2998 31.9572,27.1638 C31.8532,27.4258 32.0752,27.5288 32.3072,27.3318 C33.8202,26.0478 34.2122,23.3568 33.9012,22.9688 C33.5942,22.5828 30.9502,22.2518 29.3382,23.4008 C29.0892,23.5778 29.1322,23.8218 29.4072,23.7898 C30.3152,23.6778 32.3382,23.4328 32.6982,23.9008 L32.6982,23.9008 Z M31.8562,25.9098 C32.3742,25.5318 31.9302,24.9688 31.4022,25.1898 C27.8892,26.6538 24.0752,27.3628 20.6022,27.3628 C15.4592,27.3628 10.4752,25.9738 6.4462,23.6678 C6.0942,23.4658 5.8332,23.8228 6.1272,24.0818 C9.8602,27.3978 14.7962,29.3908 20.2742,29.3908 C24.1842,29.3908 28.7252,28.1828 31.8562,25.9098 L31.8562,25.9098 Z M29.7122,20.6948 C29.2142,20.6948 28.7272,20.6418 28.2532,20.5338 C27.7772,20.4248 27.4132,20.3018 27.1602,20.1608 C27.0052,20.0768 26.9082,19.9888 26.8692,19.9028 C26.8312,19.8148 26.8112,19.7288 26.8112,19.6428 L26.8112,19.1738 C26.8112,18.9798 26.8842,18.8808 27.0272,18.8808 C27.0822,18.8808 27.1402,18.8938 27.2002,18.9138 C27.2612,18.9368 27.3412,18.9688 27.4412,19.0118 C27.7612,19.1528 28.1082,19.2598 28.4852,19.3358 C28.8612,19.4108 29.2362,19.4488 29.6112,19.4488 C30.2082,19.4488 30.6692,19.3468 30.9952,19.1408 C31.3222,18.9368 31.4842,18.6458 31.4842,18.2678 C31.4842,18.0078 31.3992,17.7928 31.2272,17.6188 C31.0562,17.4448 30.7382,17.2858 30.2752,17.1338 L28.9002,16.7128 C28.2032,16.4968 27.6982,16.1838 27.3832,15.7748 C27.0682,15.3628 26.9112,14.9158 26.9112,14.4278 C26.9112,14.0408 26.9962,13.6988 27.1692,13.4008 C27.3392,13.1038 27.5642,12.8508 27.8452,12.6398 C28.1302,12.4298 28.4592,12.2718 28.8342,12.1618 C29.2082,12.0548 29.6062,11.9998 30.0262,11.9998 C30.2362,11.9998 30.4492,12.0138 30.6662,12.0408 C30.8812,12.0668 31.0852,12.1028 31.2782,12.1458 C31.4712,12.1908 31.6512,12.2388 31.8162,12.2918 C31.9822,12.3468 32.1142,12.4008 32.2152,12.4538 C32.3462,12.5288 32.4392,12.6048 32.4962,12.6808 C32.5512,12.7558 32.5792,12.8578 32.5792,12.9888 L32.5792,13.4248 C32.5792,13.6198 32.5072,13.7158 32.3622,13.7158 C32.2852,13.7158 32.1652,13.6798 31.9982,13.6038 C31.4582,13.3648 30.8482,13.2478 30.1772,13.2478 C29.6352,13.2478 29.2142,13.3338 28.9162,13.5058 C28.6172,13.6798 28.4682,13.9548 28.4682,14.3328 C28.4682,14.5908 28.5622,14.8098 28.7512,14.9878 C28.9392,15.1658 29.2862,15.3358 29.7952,15.4988 L31.1372,15.9208 C31.8222,16.1348 32.3112,16.4328 32.6032,16.8088 C32.8972,17.1878 33.0442,17.6188 33.0442,18.1038 C33.0442,18.5048 32.9612,18.8638 32.7942,19.1818 C32.6282,19.5008 32.3992,19.7718 32.1052,19.9988 C31.8132,20.2258 31.4632,20.3978 31.0542,20.5168 C30.6442,20.6368 30.1972,20.6948 29.7122,20.6948 L29.7122,20.6948 Z M17.5472,20.4508 C17.3812,20.4508 17.2602,20.4238 17.1822,20.3638 C17.1042,20.3028 17.0382,20.1828 16.9832,19.9988 L14.7612,12.8418 C14.7082,12.6578 14.6792,12.5348 14.6792,12.4708 C14.6792,12.3198 14.7572,12.2438 14.9122,12.2438 L15.8392,12.2438 C16.0162,12.2438 16.1402,12.2738 16.2132,12.3338 C16.2842,12.3918 16.3472,12.5118 16.4022,12.6978 L17.9932,18.8178 L19.4702,12.6978 C19.5142,12.5118 19.5742,12.3918 19.6512,12.3338 C19.7282,12.2738 19.8552,12.2438 20.0312,12.2438 L20.7962,12.2438 C20.9712,12.2438 21.0982,12.2738 21.1762,12.3338 C21.2532,12.3918 21.3142,12.5118 21.3582,12.6978 L22.8512,18.8988 L24.4912,12.6978 C24.5462,12.5118 24.6092,12.3918 24.6812,12.3338 C24.7542,12.2738 24.8772,12.2438 25.0542,12.2438 L25.9322,12.2438 C26.0882,12.2438 26.1652,12.3198 26.1652,12.4708 C26.1652,12.5118 26.1582,12.5618 26.1492,12.6148 C26.1362,12.6708 26.1162,12.7458 26.0812,12.8418 L23.7952,19.9988 C23.7402,20.1828 23.6732,20.3028 23.5952,20.3638 C23.5182,20.4238 23.3962,20.4508 23.2312,20.4508 L22.4182,20.4508 C22.2422,20.4508 22.1152,20.4208 22.0382,20.3568 C21.9612,20.2918 21.9002,20.1658 21.8562,19.9838 L20.3802,14.0238 L18.9232,19.9838 C18.8792,20.1658 18.8172,20.2918 18.7402,20.3568 C18.6622,20.4208 18.5362,20.4508 18.3592,20.4508 L17.5472,20.4508 Z M9.9392,19.4488 C10.2502,19.4488 10.5752,19.3918 10.9182,19.2788 C11.2602,19.1648 11.5582,18.9688 11.8122,18.6868 C11.9682,18.5148 12.0742,18.3178 12.1362,18.0958 C12.1962,17.8758 12.2252,17.6088 12.2252,17.2948 L12.2252,16.9068 C11.9512,16.8418 11.6612,16.7908 11.3562,16.7528 C11.0522,16.7158 10.7572,16.6958 10.4692,16.6958 C9.8402,16.6958 9.3692,16.8198 9.0612,17.0688 C8.7522,17.3168 8.5962,17.6718 8.5962,18.1388 C8.5962,18.5698 8.7132,18.8948 8.9452,19.1168 C9.1772,19.3388 9.5092,19.4488 9.9392,19.4488 L9.9392,19.4488 Z M13.7852,18.0408 C13.7852,18.3858 13.8202,18.6598 13.8922,18.8658 C13.9652,19.0718 14.0672,19.2938 14.1992,19.5298 C14.2432,19.6058 14.2652,19.6758 14.2652,19.7388 C14.2652,19.8378 14.2042,19.9298 14.0832,20.0148 L13.4862,20.4048 C13.3982,20.4578 13.3152,20.4858 13.2382,20.4858 C13.1372,20.4858 13.0442,20.4428 12.9562,20.3568 C12.8222,20.2258 12.7102,20.0838 12.6172,19.9268 C12.5212,19.7708 12.4252,19.5878 12.3262,19.3828 C11.5852,20.2358 10.6582,20.6628 9.5422,20.6628 C8.7462,20.6628 8.1162,20.4428 7.6512,19.9988 C7.1882,19.5568 6.9562,18.9628 6.9562,18.2188 C6.9562,17.4318 7.2432,16.7958 7.8192,16.3158 C8.3922,15.8358 9.1672,15.5948 10.1382,15.5948 C10.4592,15.5948 10.7932,15.6198 11.1412,15.6678 C11.4882,15.7158 11.8512,15.7848 12.2252,15.8708 L12.2252,15.1918 C12.2252,14.4898 12.0782,13.9958 11.7792,13.7088 C11.4812,13.4228 10.9682,13.2808 10.2392,13.2808 C9.9062,13.2808 9.5662,13.3198 9.2182,13.4008 C8.8712,13.4818 8.5302,13.5868 8.1992,13.7158 C8.0442,13.7808 7.9332,13.8218 7.8682,13.8378 C7.8022,13.8538 7.7522,13.8618 7.7192,13.8618 C7.5872,13.8618 7.5192,13.7658 7.5192,13.5698 L7.5192,13.1178 C7.5192,12.9658 7.5432,12.8578 7.5872,12.7948 C7.6312,12.7288 7.7192,12.6638 7.8522,12.5998 C8.1832,12.4368 8.5812,12.2968 9.0442,12.1788 C9.5092,12.0598 10.0002,11.9998 10.5202,11.9998 C11.6462,11.9998 12.4722,12.2528 12.9972,12.7528 C13.5212,13.2548 13.7852,14.0128 13.7852,15.0278 L13.7852,18.0408 Z" id="ARi0Fill-1" fill="#FFFFFF"></path> </g></g></g>
  <rect x="8" y="120" width="1068" height="82" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="236" width="1068" height="134" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <line x1="150" y1="262" x2="598" y2="262" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="610" y1="262" x2="751.333" y2="262" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="763.333" y1="262" x2="904.667" y2="262" stroke="var(--muted)" stroke-width="1.6"/>
  <line x1="916.667" y1="262" x2="1058" y2="262" stroke="var(--muted)" stroke-width="1.6"/>
  <rect x="8" y="430" width="1068" height="112" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="8" y="602" width="1068" height="150" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M322.0,615.0 A283.0,7.0 0 0 1 888.0,615.0 V739.0 A283.0,7.0 0 0 1 322.0,739.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="2"/><path d="M322.0,615.0 A283.0,7.0 0 0 0 888.0,615.0" fill="none" stroke="var(--accent)" stroke-width="2"/>
  <g><title>Amazon Aurora</title><rect x="334.0" y="625.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(337.1,628.1) scale(0.24688) translate(-0,-0)"><g id="ARi1Icon-Architecture/48/Arch_Amazon-Aurora_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi1Icon-Architecture-BG/48/Database" fill="#C925D1"> <rect id="ARi1Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M36.2132007,16.011332 L34.1968006,16.011332 L34.1968006,14.005666 L36.2132007,14.005666 L36.2132007,12 L38.2296008,12 L38.2296008,14.005666 L40.2460008,14.005666 L40.2460008,16.011332 L38.2296008,16.011332 L38.2296008,18.016998 L36.2132007,18.016998 L36.2132007,16.011332 Z M45.2870009,24.033996 L43.2706009,24.033996 L43.2706009,22.02833 L45.2870009,22.02833 L45.2870009,20.022664 L47.303401,20.022664 L47.303401,22.02833 L49.319801,22.02833 L49.319801,24.033996 L47.303401,24.033996 L47.303401,25.036829 L47.303401,26.039662 L45.2870009,26.039662 L45.2870009,25.036829 L45.2870009,24.033996 Z M41.8530716,46.6739539 C40.357911,43.3816532 37.3706143,40.4112618 34.0606936,38.9240605 C37.3706143,37.4368591 40.357911,34.4654649 41.8530716,31.1731642 C43.3472241,34.4654649 46.3345208,37.4368591 49.6444415,38.9240605 C46.3345208,40.4112618 43.3472241,43.3816532 41.8530716,46.6739539 L41.8530716,46.6739539 Z M53.9918,37.9212275 C48.790496,37.9212275 42.8612717,32.0225637 42.8612717,26.8499511 C42.8612717,26.2953845 42.4095981,25.8471181 41.8530716,25.8471181 C41.295537,25.8471181 40.8448716,26.2953845 40.8448716,26.8499511 C40.8448716,32.0225637 34.9156473,37.9212275 29.7143433,37.9212275 C29.1568087,37.9212275 28.7061433,38.3694938 28.7061433,38.9240605 C28.7061433,39.4776243 29.1568087,39.9268935 29.7143433,39.9268935 C34.9156473,39.9268935 40.8448716,45.8245544 40.8448716,50.997167 C40.8448716,51.5507308 41.295537,52 41.8530716,52 C42.4095981,52 42.8612717,51.5507308 42.8612717,50.997167 C42.8612717,45.8245544 48.790496,39.9268935 53.9918,39.9268935 C54.5493346,39.9268935 55,39.4776243 55,38.9240605 C55,38.3694938 54.5493346,37.9212275 53.9918,37.9212275 L53.9918,37.9212275 Z M22.6025003,18.016998 C29.4522113,18.016998 33.1886006,20.004613 33.1886006,21.025497 C33.1886006,22.046381 29.4522113,24.033996 22.6025003,24.033996 C15.7527894,24.033996 12.0164001,22.046381 12.0164001,21.025497 C12.0164001,20.004613 15.7527894,18.016998 22.6025003,18.016998 L22.6025003,18.016998 Z M22.2526549,33.1667962 C17.2398844,33.1667962 13.6315365,32.1037932 12.0164001,30.9776118 L12.0164001,23.8635144 C14.3826455,25.2965628 18.503159,26.039662 22.6025003,26.039662 C26.7018416,26.039662 30.8223552,25.2965628 33.1886006,23.8635144 L33.1886006,30.3478326 C32.1733432,31.7538045 27.9419277,33.1667962 22.2526549,33.1667962 L22.2526549,33.1667962 Z M33.1886006,45.9749793 C33.1886006,47.4100333 29.0630461,49.4949232 22.5984675,49.4949232 C16.13893,49.4949232 12.0164001,47.4100333 12.0164001,45.9749793 L12.0164001,41.5675283 C14.2737599,42.9223557 18.0303132,43.7597212 22.2919747,43.7597212 C25.2339024,43.7597212 28.0780347,43.346554 30.3011157,42.5944293 L29.6508267,40.6960664 C27.6324103,41.3779928 25.0181476,41.7540552 22.2919747,41.7540552 C16.9011292,41.7540552 13.0397231,40.3520947 12.0164001,38.9932559 L12.0164001,33.2871362 C14.4270063,34.4634593 18.1291168,35.1724622 22.2526549,35.1724622 C26.1735448,35.1724622 30.5934937,34.4474139 33.1886006,32.9030511 L33.1886006,35.0651591 L35.2050007,35.0651591 L35.2050007,21.025497 C35.2050007,17.7331963 28.8654389,16.011332 22.6025003,16.011332 C16.3395618,16.011332 10,17.7331963 10,21.025497 L10,45.9749793 C10,49.5641186 16.4907918,51.5005892 22.5984675,51.5005892 C28.7101761,51.5005892 35.2050007,49.5641186 35.2050007,45.9749793 L35.2050007,43.0878231 L33.1886006,43.0878231 L33.1886006,45.9749793 Z" id="ARi1Amazon-Aurora_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>PostgreSQL</title><rect x="360.0" y="625.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(363.1,628.1) scale(0.65833) translate(-0,-0)"><g fill="#4169E1"><path d="M23.5594 14.7228a.5269.5269 0 0 0-.0563-.1191c-.139-.2632-.4768-.3418-1.0074-.2321-1.6533.3411-2.2935.1312-2.5256-.0191 1.342-2.0482 2.445-4.522 3.0411-6.8297.2714-1.0507.7982-3.5237.1222-4.7316a1.5641 1.5641 0 0 0-.1509-.235C21.6931.9086 19.8007.0248 17.5099.0005c-1.4947-.0158-2.7705.3461-3.1161.4794a9.449 9.449 0 0 0-.5159-.0816 8.044 8.044 0 0 0-1.3114-.1278c-1.1822-.0184-2.2038.2642-3.0498.8406-.8573-.3211-4.7888-1.645-7.2219.0788C.9359 2.1526.3086 3.8733.4302 6.3043c.0409.818.5069 3.334 1.2423 5.7436.4598 1.5065.9387 2.7019 1.4334 3.582.553.9942 1.1259 1.5933 1.7143 1.7895.4474.1491 1.1327.1441 1.8581-.7279.8012-.9635 1.5903-1.8258 1.9446-2.2069.4351.2355.9064.3625 1.39.3772a.0569.0569 0 0 0 .0004.0041 11.0312 11.0312 0 0 0-.2472.3054c-.3389.4302-.4094.5197-1.5002.7443-.3102.064-1.1344.2339-1.1464.8115-.0025.1224.0329.2309.0919.3268.2269.4231.9216.6097 1.015.6331 1.3345.3335 2.5044.092 3.3714-.6787-.017 2.231.0775 4.4174.3454 5.0874.2212.5529.7618 1.9045 2.4692 1.9043.2505 0 .5263-.0291.8296-.0941 1.7819-.3821 2.5557-1.1696 2.855-2.9059.1503-.8707.4016-2.8753.5388-4.1012.0169-.0703.0357-.1207.057-.1362.0007-.0005.0697-.0471.4272.0307a.3673.3673 0 0 0 .0443.0068l.2539.0223.0149.001c.8468.0384 1.9114-.1426 2.5312-.4308.6438-.2988 1.8057-1.0323 1.5951-1.6698zM2.371 11.8765c-.7435-2.4358-1.1779-4.8851-1.2123-5.5719-.1086-2.1714.4171-3.6829 1.5623-4.4927 1.8367-1.2986 4.8398-.5408 6.108-.13-.0032.0032-.0066.0061-.0098.0094-2.0238 2.044-1.9758 5.536-1.9708 5.7495-.0002.0823.0066.1989.0162.3593.0348.5873.0996 1.6804-.0735 2.9184-.1609 1.1504.1937 2.2764.9728 3.0892.0806.0841.1648.1631.2518.2374-.3468.3714-1.1004 1.1926-1.9025 2.1576-.5677.6825-.9597.5517-1.0886.5087-.3919-.1307-.813-.5871-1.2381-1.3223-.4796-.839-.9635-2.0317-1.4155-3.5126zm6.0072 5.0871c-.1711-.0428-.3271-.1132-.4322-.1772.0889-.0394.2374-.0902.4833-.1409 1.2833-.2641 1.4815-.4506 1.9143-1.0002.0992-.126.2116-.2687.3673-.4426a.3549.3549 0 0 0 .0737-.1298c.1708-.1513.2724-.1099.4369-.0417.156.0646.3078.26.3695.4752.0291.1016.0619.2945-.0452.4444-.9043 1.2658-2.2216 1.2494-3.1676 1.0128zm2.094-3.988-.0525.141c-.133.3566-.2567.6881-.3334 1.003-.6674-.0021-1.3168-.2872-1.8105-.8024-.6279-.6551-.9131-1.5664-.7825-2.5004.1828-1.3079.1153-2.4468.079-3.0586-.005-.0857-.0095-.1607-.0122-.2199.2957-.2621 1.6659-.9962 2.6429-.7724.4459.1022.7176.4057.8305.928.5846 2.7038.0774 3.8307-.3302 4.7363-.084.1866-.1633.3629-.2311.5454zm7.3637 4.5725c-.0169.1768-.0358.376-.0618.5959l-.146.4383a.3547.3547 0 0 0-.0182.1077c-.0059.4747-.054.6489-.115.8693-.0634.2292-.1353.4891-.1794 1.0575-.11 1.4143-.8782 2.2267-2.4172 2.5565-1.5155.3251-1.7843-.4968-2.0212-1.2217a6.5824 6.5824 0 0 0-.0769-.2266c-.2154-.5858-.1911-1.4119-.1574-2.5551.0165-.5612-.0249-1.9013-.3302-2.6462.0044-.2932.0106-.5909.019-.8918a.3529.3529 0 0 0-.0153-.1126 1.4927 1.4927 0 0 0-.0439-.208c-.1226-.4283-.4213-.7866-.7797-.9351-.1424-.059-.4038-.1672-.7178-.0869.067-.276.1831-.5875.309-.9249l.0529-.142c.0595-.16.134-.3257.213-.5012.4265-.9476 1.0106-2.2453.3766-5.1772-.2374-1.0981-1.0304-1.6343-2.2324-1.5098-.7207.0746-1.3799.3654-1.7088.5321a5.6716 5.6716 0 0 0-.1958.1041c.0918-1.1064.4386-3.1741 1.7357-4.4823a4.0306 4.0306 0 0 1 .3033-.276.3532.3532 0 0 0 .1447-.0644c.7524-.5706 1.6945-.8506 2.802-.8325.4091.0067.8017.0339 1.1742.081 1.939.3544 3.2439 1.4468 4.0359 2.3827.8143.9623 1.2552 1.9315 1.4312 2.4543-1.3232-.1346-2.2234.1268-2.6797.779-.9926 1.4189.543 4.1729 1.2811 5.4964.1353.2426.2522.4522.2889.5413.2403.5825.5515.9713.7787 1.2552.0696.087.1372.1714.1885.245-.4008.1155-1.1208.3825-1.0552 1.717-.0123.1563-.0423.4469-.0834.8148-.0461.2077-.0702.4603-.0994.7662zm.8905-1.6211c-.0405-.8316.2691-.9185.5967-1.0105a2.8566 2.8566 0 0 0 .135-.0406 1.202 1.202 0 0 0 .1342.103c.5703.3765 1.5823.4213 3.0068.1344-.2016.1769-.5189.3994-.9533.6011-.4098.1903-1.0957.333-1.7473.3636-.7197.0336-1.0859-.0807-1.1721-.151zm.5695-9.2712c-.0059.3508-.0542.6692-.1054 1.0017-.055.3576-.112.7274-.1264 1.1762-.0142.4368.0404.8909.0932 1.3301.1066.887.216 1.8003-.2075 2.7014a3.5272 3.5272 0 0 1-.1876-.3856c-.0527-.1276-.1669-.3326-.3251-.6162-.6156-1.1041-2.0574-3.6896-1.3193-4.7446.3795-.5427 1.3408-.5661 2.1781-.463zm.2284 7.0137a12.3762 12.3762 0 0 0-.0853-.1074l-.0355-.0444c.7262-1.1995.5842-2.3862.4578-3.4385-.0519-.4318-.1009-.8396-.0885-1.2226.0129-.4061.0666-.7543.1185-1.0911.0639-.415.1288-.8443.1109-1.3505.0134-.0531.0188-.1158.0118-.1902-.0457-.4855-.5999-1.938-1.7294-3.253-.6076-.7073-1.4896-1.4972-2.6889-2.0395.5251-.1066 1.2328-.2035 2.0244-.1859 2.0515.0456 3.6746.8135 4.8242 2.2824a.908.908 0 0 1 .0667.1002c.7231 1.3556-.2762 6.2751-2.9867 10.5405zm-8.8166-6.1162c-.025.1794-.3089.4225-.6211.4225a.5821.5821 0 0 1-.0809-.0056c-.1873-.026-.3765-.144-.5059-.3156-.0458-.0605-.1203-.178-.1055-.2844.0055-.0401.0261-.0985.0925-.1488.1182-.0894.3518-.1226.6096-.0867.3163.0441.6426.1938.6113.4186zm7.9305-.4114c.0111.0792-.049.201-.1531.3102-.0683.0717-.212.1961-.4079.2232a.5456.5456 0 0 1-.075.0052c-.2935 0-.5414-.2344-.5607-.3717-.024-.1765.2641-.3106.5611-.352.297-.0414.6111.0088.6356.1851z"/></g></g></g>
  <rect x="8" y="796" width="1068" height="100" rx="4" fill="var(--bg4)" stroke="var(--muted)" stroke-width="1.2"/>
  <rect x="8" y="908" width="1068" height="56" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M291.333 52 L291.333 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M604 52 L604 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M916.667 52 L916.667 130" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M432.667 161 L462.667 161" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M745.333 161 L775.333 161" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M916.667 192 L916.667 236" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M253.75 370 L253.75 446" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)" marker-start="url(#bAR)"/>
  <path d="M487.25 370 L487.25 446" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)" marker-start="url(#bAR)"/>
  <path d="M651 446 L651 370" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M954.25 446 L954.25 388 L727.333 388 L727.333 360" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M357.5 486 L383.5 486" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M591 486 L617 486" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M824.5 486 L850.5 486" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M487.25 526 L487.25 572 L605 572 L605 608" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M1069 370 L1069 572 L789.667 572 L789.667 609.696" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M190 650 L190 572 L140 572 L140 370" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <path d="M286 688 L322 688" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aAR)"/>
  <path d="M605 746 L605 796" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <text x="16" y="20" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L1 利用者接点</text>
  <text x="16" y="40" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">利用者</text>
  <rect x="150" y="4" width="282.667" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(157.0,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="305.333" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">社員・店舗スタッフ</text>
  <text x="305.333" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">画面から使う</text>
  <rect x="462.667" y="4" width="282.667" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(469.7,18.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="618" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客企業の利用者</text>
  <text x="618" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自社の ID で入る</text>
  <rect x="775.3" y="4.0" width="282.7" height="48.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/><path d="M781.3,4.0 V52.0 M1052.0,4.0 V52.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.3"/>
  <text x="916.667" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">外部システム・取引先</text>
  <text x="916.667" y="41" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">API で受け渡す</text>
  <text x="40" y="106" text-anchor="start" font-size="14" font-weight="700" fill="var(--accent)">GrowthNow 本体</text>
  <text x="302" y="106" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">全業務アプリと全データを持つ</text>
  <text x="616" y="106" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">本番は AWS（D-12）・テナント方式</text>
  <text x="16" y="140" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L1・入口バー</text>
  <text x="16" y="160" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">入口</text>
  <rect x="150.0" y="130.0" width="282.7" height="62.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M150.0,140.0 H432.7" fill="none" stroke="var(--accent)" stroke-width="1.3"/><circle cx="156.0" cy="135.0" r="1.4" fill="var(--accent)"/><circle cx="161.0" cy="135.0" r="1.4" fill="var(--accent)"/><circle cx="166.0" cy="135.0" r="1.4" fill="var(--accent)"/>
  <g><title>TypeScript</title><rect x="156.0" y="155.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,158.6) scale(0.65833) translate(-0,-0)"><g fill="#3178C6"><path d="M1.125 0C.502 0 0 .502 0 1.125v21.75C0 23.498.502 24 1.125 24h21.75c.623 0 1.125-.502 1.125-1.125V1.125C24 .502 23.498 0 22.875 0zm17.363 9.75c.612 0 1.154.037 1.627.111a6.38 6.38 0 0 1 1.306.34v2.458a3.95 3.95 0 0 0-.643-.361 5.093 5.093 0 0 0-.717-.26 5.453 5.453 0 0 0-1.426-.2c-.3 0-.573.028-.819.086a2.1 2.1 0 0 0-.623.242c-.17.104-.3.229-.393.374a.888.888 0 0 0-.14.49c0 .196.053.373.156.529.104.156.252.304.443.444s.423.276.696.41c.273.135.582.274.926.416.47.197.892.407 1.266.628.374.222.695.473.963.753.268.279.472.598.614.957.142.359.214.776.214 1.253 0 .657-.125 1.21-.373 1.656a3.033 3.033 0 0 1-1.012 1.085 4.38 4.38 0 0 1-1.487.596c-.566.12-1.163.18-1.79.18a9.916 9.916 0 0 1-1.84-.164 5.544 5.544 0 0 1-1.512-.493v-2.63a5.033 5.033 0 0 0 3.237 1.2c.333 0 .624-.03.872-.09.249-.06.456-.144.623-.25.166-.108.29-.234.373-.38a1.023 1.023 0 0 0-.074-1.089 2.12 2.12 0 0 0-.537-.5 5.597 5.597 0 0 0-.807-.444 27.72 27.72 0 0 0-1.007-.436c-.918-.383-1.602-.852-2.053-1.405-.45-.553-.676-1.222-.676-2.005 0-.614.123-1.141.369-1.582.246-.441.58-.804 1.004-1.089a4.494 4.494 0 0 1 1.47-.629 7.536 7.536 0 0 1 1.77-.201zm-15.113.188h9.563v2.166H9.506v9.646H6.789v-9.646H3.375z"/></g></g></g>
  <text x="305.333" y="162.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">画面</text>
  <text x="305.333" y="179.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">TypeScript（枠組みは未決）</text>
  <rect x="462.7" y="130.0" width="282.7" height="62.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><g transform="translate(729.3,133.0)"><circle cx="3.50" cy="6.00" r="2.50" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 6.00 H11.50 M9.50 6.00 V8.50 M11.50 6.00 V8.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g><title>Amazon Cognito</title><rect x="468.7" y="150.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(471.7,153.1) scale(0.24688) translate(-0,-0)"><g id="ARi2Icon-Architecture/48/Arch_Amazon-Cognito_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi2Icon-Architecture-BG/48/Security-Identity-Compliance" fill="#DD344C"> <rect id="ARi2Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M48.3851357,21.0063704 L48.3851357,15.7026189 C48.3851357,14.780967 47.766933,14.0014156 47.034585,14.0014156 L13.370821,14.0014156 C12.638473,14.0014156 12.0202703,14.780967 12.0202703,15.7026189 L12.0202703,21.0063704 L27.1722975,21.0063704 L27.1722975,17.0035391 C27.1722975,16.4511484 27.623828,16.0028313 28.1824327,16.0028313 L45.3547302,16.0028313 C45.913335,16.0028313 46.3648654,16.4511484 46.3648654,17.0035391 L46.3648654,21.0063704 L48.3851357,21.0063704 Z M44.3445951,18.0042469 L29.1925678,18.0042469 L29.1925678,30.3880062 C30.1532064,28.5877328 31.7471996,27.158722 33.7260544,26.4031876 C33.1189632,25.6316419 32.7724868,24.6739645 32.7724868,23.6662517 C32.7724868,21.1985063 34.8109395,19.1920871 37.318095,19.1920871 C39.8242403,19.1920871 41.8637032,21.1985063 41.8637032,23.6662517 C41.8637032,24.7400112 41.4657099,25.7517268 40.7838687,26.5452881 C42.1970478,27.1607234 43.4364836,28.1454199 44.3445951,29.3913012 L44.3445951,18.0042469 Z M39.8434329,23.6662517 C39.8434329,22.302287 38.7110714,21.1935027 37.318095,21.1935027 C35.9251186,21.1935027 34.7927571,22.302287 34.7927571,23.6662517 C34.7927571,24.5628859 35.2907537,25.3894706 36.0938112,25.8237778 C36.8453517,26.2290645 37.7726558,26.2360694 38.5383383,25.8227771 C39.343416,25.3894706 39.8434329,24.5628859 39.8434329,23.6662517 L39.8434329,23.6662517 Z M48.3861458,33.0148642 L48.3851357,23.007786 L46.3648654,23.007786 L46.3648654,30.0127407 L44.6516762,30.0127407 L43.006166,30.9984379 C42.1596728,29.6134583 40.8050815,28.5737229 39.2514937,28.1043909 C37.8766997,28.7108198 36.271595,28.7048156 34.9149835,28.1043909 C32.2532774,28.9059579 30.40473,31.2636255 30.2350273,34.015572 L36.2635139,34.015572 L36.2635139,36.0169876 L28.1824327,36.0169876 C27.623828,36.0169876 27.1722975,35.5686705 27.1722975,35.0162798 L27.1722975,23.007786 L12.0202703,23.007786 L12.0202703,37.3179078 C12.0202703,38.2395597 12.638473,39.0191111 13.370821,39.0191111 L33.2331084,39.0191111 L33.2331084,41.0205267 L13.370821,41.0205267 C11.5121723,41.0205267 10,39.3593517 10,37.3179078 L10,15.7026189 C10,13.661175 11.5121723,12 13.370821,12 L47.034585,12 C48.8932337,12 50.405406,13.661175 50.405406,15.7026189 L50.405406,33.0148642 L48.3861458,33.0148642 Z M43.305166,46.9937517 L48.9316188,41.4198091 L47.5032877,40.0048083 L42.5910005,44.8712504 L40.4757775,42.7757682 L39.0474464,44.1907691 L41.8768349,46.9937517 C42.0657302,47.1818847 42.3223045,47.2869591 42.5910005,47.2869591 C42.8586863,47.2869591 43.1152606,47.1818847 43.305166,46.9937517 L43.305166,46.9937517 Z M45.3173552,35.9629494 L45.3173552,35.9629494 C47.8174397,36.2661639 49.9983215,37.7822362 51.1498756,40.0198189 C51.8397979,41.3597667 52.1074837,42.8628298 51.922629,44.3638915 C51.7418148,45.8489419 51.1316932,47.2319201 50.1579229,48.3607186 C49.4659803,49.1642869 48.5922134,49.8277562 47.6315749,50.2790754 C46.3456728,50.8855044 44.9143113,51.1166679 43.4890106,50.9435454 C42.1051255,50.7764272 40.7980106,50.2340436 39.7090849,49.3774377 C37.6181051,47.7302726 36.5615038,45.1744649 36.8837369,42.5426033 C37.1877876,40.0548437 38.7070308,37.8853091 40.9475106,36.7374973 C42.019264,36.1891094 43.1950613,35.9079105 44.3930816,35.9079105 C44.7001627,35.9079105 45.0082539,35.9259232 45.3173552,35.9629494 L45.3173552,35.9629494 Z M48.4982708,52.0873545 C49.7134634,51.5159503 50.8195614,50.6763564 51.6943384,49.660638 C52.9267033,48.2306265 53.6994567,46.48239 53.9287574,44.6050621 C54.1610885,42.7077201 53.8226932,40.8073759 52.9499364,39.1101755 C51.4923114,36.2791731 48.7306019,34.3598155 45.5618079,33.9765444 C43.6496221,33.7423788 41.7293552,34.0846208 40.0202065,34.9602402 C37.1847572,36.4112665 35.26247,39.156208 34.8776085,42.3014327 C34.4715341,45.6297869 35.8079429,48.8600718 38.4524768,50.9435454 C39.8323214,52.0303141 41.4899532,52.7178004 43.2445579,52.9299505 C43.6334599,52.9769837 44.0233721,53 44.4102539,53 C45.823433,53 47.2174195,52.6907813 48.4982708,52.0873545 L48.4982708,52.0873545 Z M21.1114866,33.0148642 L24.1418921,33.0148642 L24.1418921,31.0134485 L21.1114866,31.0134485 L21.1114866,33.0148642 Z M14.0405406,33.0148642 L20.1013515,33.0148642 L20.1013515,31.0134485 L14.0405406,31.0134485 L14.0405406,33.0148642 Z M14.0405406,28.0113251 L23.1317569,28.0113251 L23.1317569,26.0099094 L14.0405406,26.0099094 L14.0405406,28.0113251 Z" id="ARi2Amazon-Cognito_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="610.5" y="148.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">企業 SSO</text>
  <text x="610.5" y="165.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Amazon Cognito</text>
  <text x="610.5" y="182.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">SAML / OIDC</text>
  <rect x="779.3" y="130.0" width="274.7" height="62.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="775.3" y="156.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="1053.0" y="156.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="916.667" y="148.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">API ゲートウェイ</text>
  <text x="916.667" y="165.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ただ 1 つの入口。認証・テナント</text>
  <text x="916.667" y="182.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">確定・監査・課金計測（自作・仮）</text>
  <rect x="983.2" y="118" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1018.6" y="131.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-03</text>
  <text x="16" y="256" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L3 業務アプリ</text>
  <text x="16" y="276" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">業務アプリ</text>
  <text x="16" y="294" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（取引の正本）</text>
  <rect x="150.0" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Python</title><rect x="156.0" y="309.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,312.1) scale(0.65833) translate(-0,-0)"><g fill="#3776AB"><path d="M11.858 0c-.978.005-1.913.088-2.736.234C6.7.662 6.26 1.558 6.26 3.21v2.182h5.725v.727H4.111c-1.664 0-3.121 1-3.577 2.903-.526 2.181-.549 3.542 0 5.82.407 1.694 1.379 2.902 3.043 2.902h1.969v-2.616c0-1.89 1.635-3.557 3.576-3.557h5.72c1.591 0 2.862-1.31 2.862-2.91v-5.45c0-1.553-1.309-2.718-2.863-2.977A18 18 0 0 0 11.858 0M8.762 1.755c.591 0 1.074.491 1.074 1.095 0 .601-.483 1.087-1.074 1.087A1.08 1.08 0 0 1 7.688 2.85c0-.604.48-1.095 1.074-1.095m9.656 4.364v2.543c0 1.971-1.671 3.63-3.577 3.63H9.122c-1.566 0-2.862 1.34-2.862 2.91v5.452c0 1.551 1.349 2.464 2.862 2.91 1.813.532 3.55.628 5.72 0 1.44-.418 2.862-1.258 2.862-2.91V18.47h-5.719v-.727h8.582c1.664 0 2.284-1.16 2.862-2.903.598-1.793.573-3.518 0-5.819-.41-1.656-1.196-2.903-2.862-2.903zm-3.216 13.807a1.08 1.08 0 0 1 1.074 1.088c0 .604-.48 1.094-1.074 1.094-.592 0-1.075-.49-1.075-1.094 0-.601.483-1.088 1.075-1.088"/></g></g></g>
  <text x="234.667" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">販売管理</text>
  <text x="234.667" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ベータ版</text>
  <text x="234.667" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Python</text>
  <rect x="303.3" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="374" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">生産管理</text>
  <text x="374" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">PoC</text>
  <text x="374" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Java と仮置き</text>
  <rect x="369.867" y="268" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="405.267" y="281.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-38</text>
  <rect x="456.7" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="527.333" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">店舗管理・購買</text>
  <text x="527.333" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">有無と中身は</text>
  <text x="527.333" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="523.2" y="268" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="558.6" y="281.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-31</text>
  <rect x="610.0" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="680.667" y="307.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">会計</text>
  <text x="680.667" y="324.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">仕訳を受ける側</text>
  <text x="680.667" y="341.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="676.533" y="268" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="711.933" y="281.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <rect x="763.3" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="834" y="307" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人事・労務・評価</text>
  <text x="834" y="325" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">給与・タレント</text>
  <text x="834" y="342" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ほぼ完成</text>
  <rect x="916.7" y="280.0" width="141.3" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="987.333" y="316" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">勤怠・経費・明細</text>
  <text x="987.333" y="333" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">未確認</text>
  <rect x="983.2" y="268" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="1018.6" y="281.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-39</text>
  <text x="152" y="256" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">ERP</text>
  <text x="612" y="256" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">会計</text>
  <text x="765.333" y="256" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">HCM</text>
  <text x="918.667" y="256" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">勤怠・経費・明細</text>
  <text x="16" y="450" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L4 サービス HUB</text>
  <text x="16" y="470" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">すぐに要る</text>
  <text x="16" y="488" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">共通の処理</text>
  <rect x="32.16" y="507" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="64.08" y="520.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N21</text>
  <rect x="154.0" y="446.0" width="199.5" height="80.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="150.0" y="481.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><rect x="352.5" y="481.5" width="5" height="9.0" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="253.75" y="473.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">同期 API</text>
  <text x="253.75" y="490.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">REST + JSON・OpenAPI</text>
  <text x="253.75" y="507.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">認証は Cognito の JWT</text>
  <rect x="383.5" y="446.0" width="207.5" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="487.25" y="473.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通トランザクション</text>
  <text x="487.25" y="490.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">採番・二重の防止・</text>
  <text x="487.25" y="507.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">引当・与信の残り</text>
  <path d="M625.0,446.0 H816.5 A8.0,40.0 0 0 1 816.5,526.0 H625.0 A8.0,40.0 0 0 1 625.0,446.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/><path d="M816.5,446.0 A8.0,40.0 0 0 0 816.5,526.0" fill="none" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon EventBridge</title><rect x="631.0" y="462.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(634.1,465.6) scale(0.24688) translate(-0,-0)"><g id="ARi3Icon-Architecture/48/Arch_Amazon-EventBridge_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi3Icon-Architecture-BG/48/Application-Integration" fill="#E7157B"> <rect id="ARi3Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M43.2617752,52 C41.6961147,52 40.4226302,50.736 40.4226302,49.182 C40.4226302,47.628 41.6961147,46.364 43.2617752,46.364 C44.8274357,46.364 46.1009202,47.628 46.1009202,49.182 C46.1009202,50.736 44.8274357,52 43.2617752,52 L43.2617752,52 Z M36.5437415,39 L28.4000902,39 L24.3277608,32 L28.4000902,25 L36.5437415,25 L40.6160709,32 L36.5437415,39 Z M22.7459802,17.636 C21.1803197,17.636 19.9058277,16.372 19.9058277,14.818 C19.9058277,13.264 21.1803197,12 22.7459802,12 C24.3106333,12 25.5851253,13.264 25.5851253,14.818 C25.5851253,16.372 24.3106333,17.636 22.7459802,17.636 L22.7459802,17.636 Z M43.2617752,44.364 C42.7197383,44.364 42.206919,44.473 41.7192872,44.636 L38.6161763,39.438 L42.6522355,32.5 C42.8315712,32.19 42.8315712,31.81 42.6522355,31.5 L37.9975691,23.5 C37.8182335,23.19 37.4857573,23 37.125071,23 L28.8010766,23 L26.0243968,18.349 C26.9865627,17.468 27.6001324,16.217 27.6001324,14.818 C27.6001324,12.162 25.4229172,10 22.7459802,10 C20.0680358,10 17.8908206,12.162 17.8908206,14.818 C17.8908206,17.475 20.0680358,19.636 22.7459802,19.636 C23.2880172,19.636 23.8008365,19.527 24.2884682,19.364 L26.8535722,23.659 L22.2926036,31.5 C22.1122605,31.81 22.1122605,32.19 22.2926036,32.5 L26.9462626,40.5 C27.1255982,40.81 27.4580744,41 27.8187607,41 L37.125071,41 C37.1512661,41 37.1754462,40.992 37.1996263,40.99 L39.9833586,45.651 C39.0211927,46.532 38.4076231,47.783 38.4076231,49.182 C38.4076231,51.838 40.5848382,54 43.2617752,54 C45.9387122,54 48.1159273,51.838 48.1159273,49.182 C48.1159273,46.525 45.9387122,44.364 43.2617752,44.364 L43.2617752,44.364 Z M47.9335692,25.636 C46.3679087,25.636 45.0934167,24.372 45.0934167,22.818 C45.0934167,21.264 46.3679087,20 47.9335692,20 C49.4982222,20 50.7727142,21.264 50.7727142,22.818 C50.7727142,24.372 49.4982222,25.636 47.9335692,25.636 L47.9335692,25.636 Z M50.9792525,26.539 C52.0734013,25.655 52.7877213,24.325 52.7877213,22.818 C52.7877213,20.162 50.6105062,18 47.9335692,18 C47.2958194,18 46.6903098,18.13 46.1331603,18.353 L43.4048407,14.432 C43.21543,14.162 42.9051189,14 42.5746578,14 L33.5071257,14 L33.5071257,16 L42.0467259,16 L44.4576819,19.466 C43.6083564,20.334 43.0784096,21.515 43.0784096,22.818 C43.0784096,25.475 45.2556247,27.636 47.9335692,27.636 C48.3678032,27.636 48.7818872,27.561 49.1838811,27.454 L51.8295855,32 L47.9809219,38.616 L49.725918,39.616 L53.8647426,32.5 C54.0450858,32.19 54.0450858,31.81 53.8647426,31.5 L50.9792525,26.539 Z M17.7084624,43.636 C16.1428019,43.636 14.8683099,42.372 14.8683099,40.818 C14.8683099,39.264 16.1428019,38 17.7084624,38 C19.2731155,38 20.5476075,39.264 20.5476075,40.818 C20.5476075,42.372 19.2731155,43.636 17.7084624,43.636 L17.7084624,43.636 Z M20.6221627,44.647 C21.7928819,43.767 22.5626146,42.386 22.5626146,40.818 C22.5626146,38.162 20.3853994,36 17.7084624,36 C17.00724,36 16.3443026,36.155 15.742823,36.421 L13.1706664,32 L17.6429747,24.311 L15.8979785,23.311 L11.1345017,31.5 C10.9551661,31.81 10.9551661,32.19 11.1345017,32.5 L14.1086522,37.614 C13.337912,38.468 12.8533028,39.583 12.8533028,40.818 C12.8533028,43.475 15.030518,45.636 17.7084624,45.636 C18.0762012,45.636 18.4308425,45.588 18.7744012,45.511 L21.5954112,49.568 C21.7838143,49.838 22.0931179,50 22.4245866,50 L31.4921186,50 L31.4921186,48 L22.9545335,48 L20.6221627,44.647 Z" id="ARi3AWS-EventBridge_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <g><title>Amazon SQS</title><rect x="631.0" y="487.5" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(634.1,490.6) scale(0.24688) translate(-0,-0)"><g id="ARi4Icon-Architecture/48/Arch_Amazon-Simple-Queue-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi4Icon-Architecture-BG/48/Application-Integration" fill="#E7157B"> <rect id="ARi4Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M23.8465384,35.5138695 L25.8460385,32.5644909 C26.0709823,32.2326117 26.071982,31.7999835 25.848038,31.4681044 L23.8485379,28.492057 L22.1829543,29.5835048 L23.1427143,31.0127583 L20.0164959,31.0127583 L20.0164959,32.9882295 L23.1517121,32.9882295 L22.1849538,34.4145197 L23.8465384,35.5138695 Z M41.8430392,35.511894 L43.8425394,32.5476994 C44.0664834,32.2158202 44.0664834,31.7841798 43.8425394,31.4523006 L41.8430392,28.4900815 L40.1794551,29.5854803 L41.1432142,31.013746 L38.011997,31.013746 L38.011997,32.9892172 L41.1422144,32.9892172 L40.1794551,34.4164952 L41.8430392,35.511894 Z M28.4943764,32.0004939 C28.4943764,33.4850605 28.2624344,34.895547 27.8265434,36.1539221 C29.1372157,35.7183307 30.575856,35.5000412 32.0154961,35.5000412 C33.4541365,35.5000412 34.8937766,35.7183307 36.2034491,36.1539221 C35.7685579,34.895547 35.5356161,33.4850605 35.5356161,32.0004939 C35.5356161,30.516915 35.7685579,29.1064285 36.2034491,27.8480533 C33.5831042,28.7202239 30.447888,28.7202239 27.8265434,27.8480533 C28.2624344,29.1064285 28.4943764,30.516915 28.4943764,32.0004939 L28.4943764,32.0004939 Z M24.3034241,39.6198864 C24.1084729,39.427278 24.0104974,39.1744176 24.0104974,38.9215573 C24.0104974,38.668697 24.1084729,38.4158367 24.3034241,38.2232282 C25.676081,36.8670672 26.4948763,34.5409499 26.4948763,32.0004939 C26.4948763,29.4610256 25.676081,27.1349082 24.3034241,25.7787472 C24.1084729,25.5861388 24.0104974,25.3332785 24.0104974,25.0804181 C24.0104974,24.8275578 24.1084729,24.5746975 24.3034241,24.3820891 C24.6943264,23.9958844 25.3261685,23.9958844 25.7170707,24.3820891 C28.6593352,27.288995 35.3706573,27.288995 38.3139215,24.3820891 C38.703824,23.9958844 39.3366658,23.9958844 39.7275681,24.3820891 C39.9225194,24.5746975 40.0204949,24.8275578 40.0204949,25.0804181 C40.0204949,25.3332785 39.9225194,25.5861388 39.7275681,25.7787472 C38.3549113,27.1349082 37.5351162,29.4610256 37.5351162,32.0004939 C37.5351162,34.5409499 38.3549113,36.8670672 39.7275681,38.2232282 C39.9225194,38.4158367 40.0204949,38.668697 40.0204949,38.9215573 C40.0204949,39.1744176 39.9225194,39.427278 39.7275681,39.6198864 C39.5316171,39.8134826 39.2766808,39.9092929 39.0207448,39.9092929 C38.7648088,39.9092929 38.5088728,39.8134826 38.3139215,39.6198864 C35.3706573,36.7129805 28.6593352,36.7129805 25.7170707,39.6198864 C25.3261685,40.006091 24.6943264,40.006091 24.3034241,39.6198864 L24.3034241,39.6198864 Z M51.2726818,30.2630669 C50.8017996,29.7968557 50.1749563,29.5410322 49.5091227,29.5410322 C48.8432892,29.5410322 48.2164459,29.7968557 47.7455636,30.2630669 C47.2746813,30.7282904 47.0147463,31.3466129 47.0147463,32.0044448 C47.0147463,32.6632645 47.2746813,33.281587 47.7455636,33.7468104 C48.7183204,34.7078772 50.299925,34.7078772 51.2726818,33.7468104 C52.2444389,32.7867314 52.2444389,31.2231459 51.2726818,30.2630669 L51.2726818,30.2630669 Z M52.6863284,35.1434686 C51.8105474,36.008725 50.6588353,36.4423409 49.5091227,36.4423409 C48.3594101,36.4423409 47.2076981,36.008725 46.331917,35.1434686 C45.4831292,34.3058688 45.0152462,33.1907153 45.0152462,32.0044448 C45.0152462,30.8191621 45.4831292,29.7040086 46.331917,28.865421 C47.1807048,28.0268335 48.3094226,27.565561 49.5091227,27.565561 C50.7088228,27.565561 51.8375406,28.0268335 52.6863284,28.8664088 C54.4378905,30.5959338 54.4378905,33.4129558 52.6863284,35.1434686 L52.6863284,35.1434686 Z M16.2544364,30.2798584 C15.7845539,29.8146349 15.1577106,29.5588114 14.491877,29.5588114 C13.8250437,29.5588114 13.1992002,29.8146349 12.7273182,30.2798584 C11.7555611,31.2409252 11.7555611,32.8035229 12.7273182,33.7645897 C13.6690827,34.6940489 15.3126718,34.6950366 16.2544364,33.7645897 C17.2261935,32.8035229 17.2261935,31.2409252 16.2544364,30.2798584 L16.2544364,30.2798584 Z M17.668083,35.1612478 C16.8202949,35.9998354 15.6915771,36.4611079 14.491877,36.4611079 C13.2901775,36.4611079 12.1624594,35.9998354 11.3136716,35.1612478 C9.56210947,33.430735 9.56210947,30.6147008 11.3136716,28.8832003 C12.1624594,28.0446127 13.2901775,27.5833402 14.491877,27.5833402 C15.6915771,27.5833402 16.8202949,28.0446127 17.668083,28.8832003 C19.4196451,30.6147008 19.4196451,33.430735 17.668083,35.1612478 L17.668083,35.1612478 Z M43.4306423,43.3357478 C37.1022244,49.589102 26.8037991,49.589102 20.4753812,43.3357478 C18.8407898,41.7217878 17.824044,40.0614042 16.9622594,37.603918 L15.0727318,38.2508848 C16.0404899,41.0125936 17.1972007,42.8912668 19.0617346,44.732406 C22.615846,48.2447938 27.2836791,50 31.9525119,50 C36.6213447,50 41.2901775,48.2447938 44.8442889,44.732406 C46.8327918,42.7677998 48.0634841,40.8278871 48.9552612,38.2469339 L47.0637341,37.607869 C46.275931,39.8855873 45.1902024,41.5983208 43.4306423,43.3357478 L43.4306423,43.3357478 Z M16.9612597,26.3990452 L15.0737316,25.7501029 C16.0334916,23.0219771 17.2271932,21.0830521 19.0667333,19.2656186 C26.171957,12.2447938 37.7340665,12.2447938 44.8392902,19.2656186 C46.7818045,21.1847889 48.0504874,23.1849535 48.9532617,25.7501029 L47.0657336,26.3990452 C46.255936,24.0986089 45.1672082,22.3829122 43.4256436,20.6622767 C37.0992252,14.4128735 26.8067983,14.4128735 20.4803799,20.6622767 C18.8467883,22.2762367 17.8270432,23.9385958 16.9612597,26.3990452 L16.9612597,26.3990452 Z" id="ARi4AWS-Simple-Queue-Service_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="731.75" y="473.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">イベント</text>
  <text x="731.75" y="490.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Outbox から送る</text>
  <text x="731.75" y="507.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">EventBridge・SQS（仮）</text>
  <rect x="850.5" y="446.0" width="207.5" height="80.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="954.25" y="473.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕訳ゲートウェイ</text>
  <text x="954.25" y="490.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務の結果を仕訳にする</text>
  <text x="954.25" y="507.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">会計への道は 1 本だけ</text>
  <text x="16" y="622" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L5 データ基盤</text>
  <text x="16" y="642" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">データ HUB</text>
  <text x="16" y="660" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（唯一の</text>
  <text x="16" y="678" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">正式データ）</text>
  <rect x="150.0" y="650.0" width="136.0" height="76.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <text x="218" y="675" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">ハブサービス</text>
  <text x="218" y="693" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">（MDM）</text>
  <text x="218" y="710" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">マスタを配る</text>
  <rect x="218.16" y="638" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="250.08" y="651.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N26</text>
  <text x="392" y="641" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">Amazon Aurora PostgreSQL</text>
  <text x="620" y="641" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">1 クラスタと仮置き（Q-02）</text>
  <rect x="334" y="654" width="172.667" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="420.333" y="689" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">共通マスタ</text>
  <text x="420.333" y="706" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本はここ（案）</text>
  <rect x="518.667" y="654" width="172.667" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="605" y="672" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">「両方」で持つ記録</text>
  <text x="605" y="689" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本はここ</text>
  <text x="605" y="706" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">在庫・引当（案）</text>
  <text x="605" y="723" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">与信の残り（未決 N22）</text>
  <rect x="703.333" y="654" width="172.667" height="78" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="789.667" y="680.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">確定した取引</text>
  <text x="789.667" y="697.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">正本はアプリ。結果を</text>
  <text x="789.667" y="714.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">ここに集める</text>
  <rect x="812.16" y="627" width="63.84" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="844.08" y="640.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N27</text>
  <path d="M906.0,656.0 V726.0 H1058.0 V656.0 H969.8 L960.7,650.0 H909.0 L906.0,656.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.3"/>
  <g><title>Amazon S3</title><rect x="912.0" y="680.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(915.1,683.1) scale(0.24688) translate(-0,-0)"><g id="ARi5Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi5Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="ARi5Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="ARi5Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="ARi5Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="996" y="678.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Amazon S3</text>
  <text x="996" y="695.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本（画像・</text>
  <text x="996" y="712.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">動画・帳票）</text>
  <text x="16" y="816" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">L6 分析・活用</text>
  <text x="16" y="836" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">分析</text>
  <text x="16" y="854" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">（将来）</text>
  <path d="M150.0,814.0 V886.0 H322.0 V814.0 H222.2 L211.9,808.0 H153.0 L150.0,814.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <g><title>Amazon S3</title><rect x="156.0" y="839.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(159.1,842.1) scale(0.24688) translate(-0,-0)"><g id="ARi6Icon-Architecture/48/Arch_Amazon-Simple-Storage-Service_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi6Icon-Architecture-BG/48/Storage" fill="#7AA116"> <rect id="ARi6Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <g id="ARi6Icon-Service/48/Amazon-Simple-Storage-Service_48" transform="translate(10.999800, 10.000200)" fill="#FFFFFF"> <path d="M36.759,23.948 L36.993,22.131 C39.166,23.385 39.842,24.121 40.037,24.424 C39.713,24.485 38.832,24.509 36.759,23.948 L36.759,23.948 Z M19.5,11 C9.125,11 2.382,8.488 2,6.696 L2,6.511 C2.349,5.392 8.14,2 19.5,2 C30.84,2 36.632,5.381 37,6.505 L37,6.616 C36.724,8.446 29.961,11 19.5,11 L19.5,11 Z M34.818,23.362 C30.053,21.797 23.912,18.979 21.594,17.888 C21.535,16.786 20.628,15.906 19.512,15.906 C18.358,15.906 17.418,16.845 17.418,18 C17.418,19.154 18.358,20.094 19.512,20.094 C19.969,20.094 20.389,19.942 20.733,19.693 C23.132,20.822 29.619,23.798 34.558,25.38 L32.837,38.724 C32.583,40.352 27.919,42 19.497,42 C11.072,42 6.405,40.352 6.155,38.751 L2.435,9.814 C5.945,11.915 12.749,13 19.5,13 C26.25,13 33.054,11.915 36.565,9.815 L34.818,23.362 Z M39,6.5 C39,3.431 30.661,0 19.5,0 C8.339,0 -3.55271368e-15,3.431 -3.55271368e-15,6.5 L-3.55271368e-15,7.043 L4.174,39.033 C4.875,43.516 15.123,44 19.497,44 C23.869,44 34.113,43.516 34.818,39.007 L36.501,25.947 C37.778,26.279 38.812,26.456 39.616,26.455 C40.606,26.455 41.273,26.203 41.697,25.697 C42.047,25.281 42.185,24.756 42.085,24.221 C41.857,23 40.403,21.712 37.37,20.044 L37.27,19.989 L39,7.044 L39,6.5 Z" id="ARi6Amazon-Simple-Storage-Service-Icon_48_Squid"></path> </g> </g></g></g>
  <text x="250" y="846" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">データレイク</text>
  <text x="250" y="863" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">S3・Iceberg</text>
  <path d="M334.0,815.0 A86.0,7.0 0 0 1 506.0,815.0 V879.0 A86.0,7.0 0 0 1 334.0,879.0 Z" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M334.0,815.0 A86.0,7.0 0 0 0 506.0,815.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <text x="420" y="841" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">DWH</text>
  <text x="420" y="858" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Redshift</text>
  <text x="420" y="875" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Serverless が候補</text>
  <rect x="431.2" y="796" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="466.6" y="809.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-32</text>
  <rect x="518.0" y="808.0" width="172.0" height="78.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/>
  <g><title>AWS Glue</title><rect x="524.0" y="836.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(527.1,839.1) scale(0.24688) translate(-0,-0)"><g id="ARi7Icon-Architecture/48/Arch_AWS-Glue_48" stroke="none" stroke-width="1" fill="none" fill-rule="evenodd"> <g id="ARi7Icon-Architecture-BG/48/Analytics" fill="#8C4FFF"> <rect id="ARi7Rectangle" x="0" y="0" width="64" height="64"></rect> </g> <path d="M26.9908253,18.0427729 L27.9896785,18.0427729 L27.9896785,17.0374263 L26.9908253,17.0374263 L26.9908253,18.0427729 Z M24.993119,19.0481195 L24.993119,16.0320797 C24.993119,15.4771284 25.4396064,15.0267331 25.9919722,15.0267331 L28.9885317,15.0267331 C29.5408975,15.0267331 29.9873849,15.4771284 29.9873849,16.0320797 L29.9873849,19.0481195 C29.9873849,19.6030709 29.5408975,20.0534662 28.9885317,20.0534662 L25.9919722,20.0534662 C25.4396064,20.0534662 24.993119,19.6030709 24.993119,19.0481195 L24.993119,19.0481195 Z M32.9839444,13.0160398 L33.9827975,13.0160398 L33.9827975,12.0106932 L32.9839444,12.0106932 L32.9839444,13.0160398 Z M30.986238,14.0213865 L30.986238,11.0053466 C30.986238,10.4503953 31.4327254,10 31.9850912,10 L34.9816507,10 C35.5340165,10 35.9805039,10.4503953 35.9805039,11.0053466 L35.9805039,14.0213865 C35.9805039,14.5763378 35.5340165,15.0267331 34.9816507,15.0267331 L31.9850912,15.0267331 C31.4327254,15.0267331 30.986238,14.5763378 30.986238,14.0213865 L30.986238,14.0213865 Z M34.9816507,21.0588128 L35.9805039,21.0588128 L35.9805039,20.0534662 L34.9816507,20.0534662 L34.9816507,21.0588128 Z M33.9827975,18.0427729 L36.979357,18.0427729 C37.5317228,18.0427729 37.9782102,18.4931682 37.9782102,19.0481195 L37.9782102,22.0641594 C37.9782102,22.6191107 37.5317228,23.069506 36.979357,23.069506 L33.9827975,23.069506 C33.4304317,23.069506 32.9839444,22.6191107 32.9839444,22.0641594 L32.9839444,19.0481195 C32.9839444,18.4931682 33.4304317,18.0427729 33.9827975,18.0427729 L33.9827975,18.0427729 Z M23.6206948,26.4786364 C23.2820835,26.4243477 22.9774333,26.3680483 22.6807739,26.3107435 L30.8184307,38.5970845 C30.9273057,38.7619613 30.986238,38.9569986 30.986238,39.1550519 L30.986238,41.438194 C32.0330361,41.7237125 33.0099145,41.7277339 33.9827975,41.4532742 L33.9827975,39.1550519 C33.9827975,38.9559932 34.0417299,38.760956 34.1516037,38.5960791 L42.3152307,26.3097382 C42.0145759,26.3670429 41.7059302,26.4243477 41.3643224,26.4786364 C38.9191299,26.8667002 35.6838445,27.0888818 32.4845178,27.0888818 C29.2871888,27.0888818 26.0558988,26.8667002 23.6206948,26.4786364 L23.6206948,26.4786364 Z M19.5094151,25.1485628 C19.1678073,24.8439428 19,24.4960929 19,24.0818901 C19,22.7970571 21.1115756,21.2437966 31.1720247,21.1342138 L31.1930006,23.144907 C26.5613185,23.1951743 23.4299138,23.6576338 21.8936776,24.0728419 C23.6556546,24.5503816 27.4103437,25.0781885 32.4845178,25.0781885 C37.2979912,25.0781885 40.9278236,24.6046703 42.8016722,24.1492483 C41.9746217,23.9572271 40.7460323,23.7360508 39.0040324,23.521912 L39.2467537,21.526299 C45.4915837,22.2943838 46,23.1378696 46,24.0818901 C46,24.4950875 45.8311938,24.8429374 45.4905849,25.1465521 L35.9805039,39.4606772 L35.9805039,42.1710917 C35.9805039,42.5812731 35.7327883,42.9512407 35.3542229,43.1040534 C34.4262883,43.4790477 33.4933595,43.6670475 32.5414524,43.6670475 C31.5975362,43.6670475 30.6356406,43.483069 29.6417817,43.1141068 C29.2502312,42.9683316 28.9885317,42.5923319 28.9885317,42.1710917 L28.9885317,39.4596719 L19.5094151,25.1485628 Z M37.8963042,47.8050542 C38.054123,48.1740164 37.9792091,48.6012887 37.7065221,48.8938445 L33.2116829,53.6853265 C33.0219008,53.8863958 32.7592024,54 32.4845178,54 C32.2098332,54 31.9471348,53.8863958 31.7573527,53.6853265 L27.2625134,48.8938445 C26.9898265,48.6012887 26.9149125,48.1740164 27.0727313,47.8050542 C27.2305501,47.4360919 27.5911361,47.1978248 27.9896785,47.1978248 L29.9873849,47.1978248 L29.9873849,45.1871316 L31.9850912,45.1871316 L31.9850912,48.2031714 C31.9850912,48.7581227 31.5386038,49.208518 30.986238,49.208518 L30.306019,49.208518 L32.4845178,51.5308687 L34.6630165,49.208518 L33.9827975,49.208518 C33.4304317,49.208518 32.9839444,48.7581227 32.9839444,48.2031714 L32.9839444,45.1871316 L34.9816507,45.1871316 L34.9816507,47.1978248 L36.979357,47.1978248 C37.3778994,47.1978248 37.7384854,47.4360919 37.8963042,47.8050542 L37.8963042,47.8050542 Z" id="ARi7AWS-Glue_Icon_48_Squid" fill="#FFFFFF"></path> </g></g></g>
  <text x="618" y="834.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">意味の目録</text>
  <text x="618" y="851.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">Glue Data Catalog</text>
  <text x="618" y="868.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">原本は GitHub</text>
  <rect x="629.12" y="796" width="56.88" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="657.56" y="809.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 N7</text>
  <rect x="702.0" y="808.0" width="172.0" height="78.0" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><path d="M702.0,818.0 H874.0" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><circle cx="708.0" cy="813.0" r="1.4" fill="var(--muted)"/><circle cx="713.0" cy="813.0" r="1.4" fill="var(--muted)"/><circle cx="718.0" cy="813.0" r="1.4" fill="var(--muted)"/>
  <text x="788" y="848.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">組み込み BI</text>
  <text x="788" y="865.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">「BI 不要」の実体</text>
  <rect x="886.0" y="808.0" width="172.0" height="78.0" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><rect x="889.0" y="811.0" width="166.0" height="72.0" rx="2" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="5 4"/><g transform="translate(1042.0,811.0)"><circle cx="6.00" cy="6.00" r="3.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6.00" cy="6.00" r="1.20" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M9.60,6.00 L11.40,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.40,6.00 L0.60,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,9.60 L6.00,11.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,2.40 L6.00,0.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,8.55 L9.82,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,8.55 L2.18,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,3.45 L9.82,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,3.45 L2.18,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="965" y="843" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">非構造データ処理</text>
  <text x="965" y="860" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">OCR・文字起こし</text>
  <text x="16" y="928" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">横断 3 帯</text>
  <text x="16" y="948" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">全部に効く</text>
  <rect x="150.0" y="915.0" width="294.7" height="42.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><g transform="translate(428.7,918.0)"><circle cx="3.50" cy="6.00" r="2.50" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 6.00 H11.50 M9.50 6.00 V8.50 M11.50 6.00 V8.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="160" y="932" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">A 認証・認可・テナント</text>
  <text x="160" y="949" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">Aurora の行の権限（RLS）</text>
  <rect x="349.867" y="903" width="70.8" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="385.267" y="916.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決 Q-03</text>
  <rect x="456.7" y="915.0" width="294.7" height="42.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/>
  <text x="466.667" y="932" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">B 監査・記録・法令</text>
  <text x="466.667" y="949" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">操作記録・電帳法・S3 Object Lock</text>
  <rect x="763.3" y="915.0" width="294.7" height="42.0" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.3"/><g transform="translate(1042.0,918.0)"><path d="M1.00 10.00 A5.00 5.00 0.00 0.00 1.00 11.00 10.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 10.00 L8.80 5.60 M2.50 7.00 L3.40 7.60 M6.00 4.60 V5.60 M9.50 7.00 L8.60 7.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="773.333" y="932" text-anchor="start" font-size="14" font-weight="700" fill="var(--text)">C 運用</text>
  <text x="773.333" y="949" text-anchor="start" font-size="12" font-weight="400" fill="var(--muted)">締めと夜間のジョブ・監視・リリース</text>
  <text x="924.667" y="222" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">認証した要求だけを通す</text>
  <text x="261.75" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">すぐに照会・更新</text>
  <text x="495.25" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">引当・残の更新</text>
  <text x="659" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">変更の知らせ</text>
  <text x="962.25" y="404" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">仕訳を会計へ</text>
  <text x="613" y="592" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">確定した分を同期</text>
  <text x="797.667" y="592" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">アプリの確定した取引を同期</text>
  <text x="198" y="592" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">マスタを配信</text>
  <text x="613" y="778" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">写しを送る</text>
  <text x="10" y="994" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50.0" y="980.0" width="26.0" height="20.0" rx="2" fill="color-mix(in srgb,var(--info,#4f6fa8) 13%,var(--bg2))" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/><path d="M56.0,980.0 V1000.0 M70.0,980.0 V1000.0" fill="none" stroke="var(--info,#4f6fa8)" stroke-width="1.2"/>
  <text x="82" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">外のシステム</text>
  <rect x="172.0" y="980.0" width="26.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M172.0,986.7 H198.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/><circle cx="178.0" cy="983.3" r="1.4" fill="var(--accent)"/><circle cx="183.0" cy="983.3" r="1.4" fill="var(--accent)"/><circle cx="188.0" cy="983.3" r="1.4" fill="var(--accent)"/>
  <text x="204" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">画面</text>
  <rect x="246.0" y="980.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(256.0,983.0)"><circle cx="3.50" cy="6.00" r="2.50" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 6.00 H11.50 M9.50 6.00 V8.50 M11.50 6.00 V8.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="278" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">認証</text>
  <rect x="324.0" y="980.0" width="18.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="320.0" y="986.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="341.0" y="986.7" width="5" height="6.7" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="352" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">API</text>
  <rect x="390.9" y="980.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="422.88" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">アプリ・処理</text>
  <path d="M517.2,980.0 H534.5 A4.3,10.0 0 0 1 534.5,1000.0 H517.2 A4.3,10.0 0 0 1 517.2,980.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M534.5,980.0 A4.3,10.0 0 0 0 534.5,1000.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="544.88" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">イベント（キュー）</text>
  <path d="M670.9,984.0 A13.0,4.0 0 0 1 696.9,984.0 V996.0 A13.0,4.0 0 0 1 670.9,996.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><path d="M670.9,984.0 A13.0,4.0 0 0 0 696.9,984.0" fill="none" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="702.88" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">DB</text>
  <path d="M734.8,984.0 V1000.0 H760.8 V984.0 H745.7 L744.2,980.0 H737.8 L734.8,984.0 Z" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="766.8" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">ファイルの置き場</text>
  <rect x="880.8" y="980.0" width="26.0" height="20.0" rx="3" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><rect x="883.8" y="983.0" width="20.0" height="14.0" rx="2" fill="none" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(890.8,983.0)"><circle cx="6.00" cy="6.00" r="3.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6.00" cy="6.00" r="1.20" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M9.60,6.00 L11.40,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.40,6.00 L0.60,6.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,9.60 L6.00,11.40" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00,2.40 L6.00,0.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,8.55 L9.82,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,8.55 L2.18,9.82" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M8.55,3.45 L9.82,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M3.45,3.45 L2.18,2.18" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="912.8" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">バッチ</text>
  <rect x="966.8" y="980.0" width="26.0" height="20.0" rx="4" fill="color-mix(in srgb,var(--accent) 14%,var(--bg2))" stroke="var(--accent)" stroke-width="1.2"/><g transform="translate(976.8,983.0)"><path d="M1.00 10.00 A5.00 5.00 0.00 0.00 1.00 11.00 10.00" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/><path d="M6.00 10.00 L8.80 5.60 M2.50 7.00 L3.40 7.60 M6.00 4.60 V5.60 M9.50 7.00 L8.60 7.60" fill="none" stroke="var(--muted)" stroke-width="1.10" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="998.8" y="994" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">監視・運用</text>
  <rect x="50" y="1006" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="82" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">将来作る</text>
  <rect x="148.0" y="1005" width="36" height="18" rx="9" fill="var(--bg2)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="166.0" y="1018.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">未決</text>
  <text x="190" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">未決。番号は下の表</text>
  <rect x="334.0" y="1005" width="22" height="18" rx="3" fill="none" stroke="var(--muted)" stroke-width="1.2"/><path d="M316.0 1014 L334.0 1014" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aAR)"/>
  <text x="362" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">枠に着く線 = 枠の中の全部が相手</text>
  <path d="M568.88 1014 L602.88 1014" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aAR)"/>
  <text x="608.88" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">すぐにやり取りする</text>
  <path d="M734.88 1014 L768.88 1014" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aAR)"/>
  <text x="774.88" y="1018" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">時間・日次で写す</text>
</svg>

<!-- /diagram:a-01 -->

### 1.3 A-01 から運営に効くこと

| # | 読み取り | 運営への効き方 |
|---|---|---|
| 1 | **残っている仕事の本体は連携層**（中央の 2 つの HUB）。モジュールの作り込みではない | 要件定義・概要設計は、連携層に重心を置く |
| 2 | **図の「未決」の札と、表の下に挙げる箇所はまだ決まっていない** | 未決のまま進める前提で、§11 の台帳運用に乗せる |
| 3 | モジュールごとに成熟度が違う（HCM ほぼ完成 / 販売管理ベータ / 生産管理 PoC） | **同じ扱いで工数を見積もらない** |

読み取り 2 の未決の箇所は次のとおり。

- サービス HUB の方式（N21）・インフラ・DWH・顧客改修の線引き・店舗と購買・会計と経費と明細発行の位置づけ・テナント分離の方式
- 図の中に N 番号で示した箇所。データ HUB の置き場所と同期間隔（N27）、マスタの登録の場所（N26）

食い違いの正は D-13・D-14 で決定した。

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

**体制はまだ決まっていない**。実際の体制（Q-25）は 2026-12-17 時点で未決だ。§2.1 の体制図は役割の箱だけを置いた仮置きで、人の割り当てはこの問いで決める。AI の役割は §2.3 に補足として書く。

### 2.1 体制図（仮置き）

図 H-02 は指揮の上下の案を示す。上から決裁者、PJ 責任者、PM、5 つの役割の順で、下の帯は「作る」を受け持つ AI と、確かめて記録する仕組みだ。

**図 H-02** 体制図（仮置き）

<!-- diagram:h-02 -->

<svg viewBox="0 -28 1084 642" role="img" aria-label="体制図（仮置き）。上から決裁者、PJ 責任者、PM の順に並び、PM の下に業務・要件、アーキテクチャ、開発、品質・レビュー、インフラ・運用の 5 つの役割が並ぶ。PJ 責任者の左に顧客・ユーザー企業を破線で置く。顧客のほかの箱の担当はすべて未定。5 つの役割の下に、「作る」を受け持つ AI（Claude Code / Claude）の帯と、CI・レビュー・記録の仕組みの帯がある。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aH02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bH02" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <path d="M542 100 L542 122" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M542 192 L542 214" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M300 157 L402 157" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4"/>
  <path d="M542 301 L100 301 L100 318" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M100 388 L100 410" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M542 301 L321 301 L321 318" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M321 388 L321 410" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M542 284 L542 318" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M542 388 L542 410" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M542 301 L763 301 L763 318" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M763 388 L763 410" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M542 301 L984 301 L984 318" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <path d="M984 388 L984 410" fill="none" stroke="var(--muted)" stroke-width="1.6"/>
  <text x="0" y="14" text-anchor="start" font-size="12" font-weight="700" fill="var(--warn)">仮置き。役割の箱だけで、人の割り当て・兼務・決裁の経路は未定（Q-25: 実際の体制 / Q-26: 投資判断の決裁）</text>
  <rect x="402" y="30" width="280" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="542" y="61" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">決裁者</text>
  <text x="542" y="78" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">投資判断・顧客合意</text>
  <text x="542" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="402" y="122" width="280" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="542" y="153" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PJ 責任者</text>
  <text x="542" y="170" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">範囲・優先順位・トレードオフ</text>
  <text x="542" y="186" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="402" y="214" width="280" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="542" y="245" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PM</text>
  <text x="542" y="262" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">進捗・課題・リスク・未決の台帳</text>
  <text x="542" y="278" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="40" y="122" width="260" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="170" y="144.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">顧客・ユーザー企業</text>
  <text x="170" y="161.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">要件の確認・受け入れ</text>
  <text x="170" y="178.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">（案件が決まってから）</text>
  <rect x="0" y="410" width="1084" height="72" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="6.0" y="435.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(9.1,438.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="556" y="433.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI（開発は Claude Code。製品の中の AI は Claude Code と Claude、D-11）</text>
  <text x="556" y="450.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">各チームの「作る」を受け持つ。直近は案まで作り人が承認する（AI 駆動開発のブループリント。図 A-10）</text>
  <text x="556" y="467.5" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">近い将来は、人へ回す例外以外を自動で流す素案（GrowthNow のソフトウェアファクトリー。図 A-24。例外の範囲は N33）</text>
  <rect x="0" y="318" width="200" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="100" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">業務・要件</text>
  <text x="100" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">業務とデータの知識</text>
  <text x="100" y="382" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="221" y="318" width="200" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="321" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">アーキテクチャ</text>
  <text x="321" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">方式・データモデル</text>
  <text x="321" y="382" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="442" y="318" width="200" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="542" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">開発</text>
  <text x="542" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AI への指示と確認</text>
  <text x="542" y="382" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="663" y="318" width="200" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="763" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">品質・レビュー</text>
  <text x="763" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">受け入れ・人が見る変更</text>
  <text x="763" y="382" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="884" y="318" width="200" height="70" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="984" y="349" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">インフラ・運用</text>
  <text x="984" y="366" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">AWS・引渡し</text>
  <text x="984" y="382" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">担当: 未定</text>
  <rect x="0" y="496" width="1084" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="542" y="518" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕組み</text>
  <text x="542" y="535" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">CI・機械 / 構造 / 独立レビュー（L0〜L2）・記録（未決事項台帳・task-log）</text>
  <text x="542" y="570" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)">箱は役割で、人数ではない（1 人が複数の箱を兼ねてよい）。誰が兼ねるかを含め、人の割り当ては実際の体制（Q-25）で決める</text>
  <text x="10" y="596" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <rect x="50" y="584" width="26" height="16" rx="3" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="6 4"/>
  <text x="82" y="596" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">案件が決まってから</text>
  <path d="M208 592 h34" stroke="var(--muted)" stroke-width="1.6" fill="none"/>
  <text x="248" y="596" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">指揮の上下（案。AI の帯へは「作る」の受け持ち）</text>
  <path d="M550.88 592 h34" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4"/>
  <text x="590.88" y="596" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">そのときの接点</text>
</svg>

<!-- /diagram:h-02 -->

- 箱は役割であり、人数ではない。1 人が複数の箱を兼ねてよいが、誰が兼ねるかは Q-25 で決める
- 未決事項台帳の「決める人」（企画・業務・アーキ・営業・オーナー）と体制図の箱をどう対応させるかは、Q-25 で決める。いまの箱の切り方は仮置きで、オーナー未確認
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
| 前提・未決 | 定義の原本（N7）・知識の形式（N10）・知識のリポジトリ（N11）・再現テストの合格基準（N13）・データスチュワード（N14） | 直近に加えて、過去案件の知識を読ませる範囲（N31）・ラインの置き場所（N32）・人へ回す例外の範囲（N33）・知識と記録の共有（N34） |

- **任せないこと（直近）**: 区分（ゴールデン／個別）の確定、未決事項の決定、main へのマージ、知識の削除（AI 駆動開発の将来像 §1.2）
- **近い将来へは一度に移らない。** 全部の変更を人が見るところから始め、自動の検査で足りると分かった種類から人の確認を外す（[ソフトウェアファクトリーの検討](architecture/10-software-factory.md) §6）
- いまの ERP 文書は、すべてオーナーがマージしている

### 2.4 開発のループ

図は**誰が・いつ・どこで・何を使って**作るのかを 1 枚にしたものだ。左から右へ 6 つの工程が進み（いつ）、下の段が誰が・どこで・何を使ってを示す。

**レビューの指摘**と**記録**が次の周回の入力になるため、破線の戻りでループにしている。ループは**入れ子**だ。

| | 何が回るか | どれくらい回るか |
|---|---|---|
| **外側** | 案件の周回（決める → 作る → 検証 → レビュー → 公開 → 動かす） | 案件ごと |
| **内側** | やり直しの周回（CI/CD・L0/L1/L2） | **1 周の中で何度も** |

図の一番下の段の**記録**（未決事項台帳 / task-log / Case Bank）が、周回をまたいで残る唯一のものだ。ここが更新されないと、**同じ議論と同じ失敗を繰り返す**。

<!-- diagram:o-07 -->

<svg viewBox="0 -28 1084 442" role="img" aria-label="開発のループ。左から、決める、作る、検証する、レビューする、公開する、動かす・学ぶの 6 つの工程が並び、工程ごとに誰が・どこで・何を使ってを升目で示す。工程の間は依頼、成果物、合格したら、承認、配信で進む。外側の周回は 6 から 1 へ次の開発として戻り、内側の周回は 3 の検証で不合格なら 2 に戻って直す。下に、周回ごとに更新され次の入力になる記録（未決事項台帳、task-log、Case Bank）がある。" style="width:100%;height:auto;min-width:1084px;max-width:1084px;display:block;margin:0 auto;overflow:visible;font-family:inherit">
  <defs><marker id="aO07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="var(--muted)"/></marker><marker id="bO07" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M10 0 L0 5 L10 10 z" fill="var(--muted)"/></marker></defs>
  <rect x="0" y="156" width="72" height="56" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="216" width="72" height="36" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="256" width="72" height="56" rx="4" fill="var(--bg4)" stroke="none"/>
  <rect x="0" y="324" width="72" height="52" rx="4" fill="var(--bg4)" stroke="none"/>
  <path d="M210 118 L278 118" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO07)"/>
  <path d="M378 118 L446 118" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO07)"/>
  <path d="M546 118 L614 118" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO07)"/>
  <path d="M714 118 L782 118" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO07)"/>
  <path d="M882 118 L950 118" fill="none" stroke="var(--muted)" stroke-width="1.6" marker-end="url(#aO07)"/>
  <path d="M496 94 L496 66 L328 66 L328 94" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aO07)"/>
  <path d="M1000 94 L1000 24 L160 24 L160 94" fill="none" stroke="var(--muted)" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#aO07)"/>
  <rect x="110" y="94" width="100" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="160" y="122.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">決める</text>
  <circle cx="116" cy="90" r="9" fill="var(--text)"/>
  <text x="116" y="94.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <rect x="278" y="94" width="100" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="328" y="122.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">作る</text>
  <circle cx="284" cy="90" r="9" fill="var(--text)"/>
  <text x="284" y="94.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">2</text>
  <rect x="446" y="94" width="100" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="496" y="122.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">検証する</text>
  <circle cx="452" cy="90" r="9" fill="var(--text)"/>
  <text x="452" y="94.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">3</text>
  <rect x="614" y="94" width="100" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="664" y="122.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">レビューする</text>
  <circle cx="620" cy="90" r="9" fill="var(--text)"/>
  <text x="620" y="94.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">4</text>
  <rect x="782" y="94" width="100" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="832" y="122.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">公開する</text>
  <circle cx="788" cy="90" r="9" fill="var(--text)"/>
  <text x="788" y="94.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">5</text>
  <rect x="950" y="94" width="100" height="48" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1000" y="122.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">動かす・学ぶ</text>
  <circle cx="956" cy="90" r="9" fill="var(--text)"/>
  <text x="956" y="94.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">6</text>
  <text x="244" y="111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">依頼</text>
  <text x="412" y="111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">成果物</text>
  <text x="580" y="111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">合格したら</text>
  <text x="748" y="111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">承認</text>
  <text x="916" y="111" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">配信</text>
  <text x="412" y="58" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">内側の周回（CI/CD・L0/L1/L2）: 不合格なら直す。1 周の中で何度でも回る</text>
  <text x="580" y="16" text-anchor="middle" font-size="12" font-weight="400" fill="var(--text)" paint-order="stroke" stroke="var(--bg3)" stroke-width="5" stroke-linejoin="round">外側の周回（案件ごと）: 次の開発へ。レビューの指摘と記録が次の入力になる</text>
  <text x="36" y="188.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">誰が</text>
  <text x="36" y="238.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">どこで</text>
  <text x="36" y="288.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">何を使って</text>
  <text x="36" y="354.5" text-anchor="middle" font-size="12" font-weight="700" fill="var(--text)">記録</text>
  <rect x="78" y="156" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(85.0,174.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="174" y="188.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <rect x="246" y="156" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g><title>Claude</title><rect x="252.0" y="173.0" width="22.0" height="22.0" rx="4.4" fill="#ffffff" stroke="var(--border)" stroke-width="1"/><g transform="translate(255.1,176.1) scale(0.65833) translate(-0,-0)"><g fill="#D97757"><path d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></g></g></g>
  <text x="342" y="188.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI</text>
  <rect x="414" y="156" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="496" y="188.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">AI＋仕組み</text>
  <rect x="582" y="156" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <g transform="translate(589.0,174.0)"><circle cx="10.00" cy="5.67" r="4.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/><path d="M2.00 19.17 Q2.50 11.00 10.00 11.00 Q17.50 11.00 18.00 19.17" fill="none" stroke="var(--text)" stroke-width="1.83" stroke-linecap="round" stroke-linejoin="round"/></g>
  <text x="678" y="188.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">人</text>
  <rect x="750" y="156" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="832" y="180" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">仕組み</text>
  <text x="832" y="197" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">自動で担う</text>
  <rect x="918" y="156" width="164" height="96" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1000" y="200" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">クラウド / 記録</text>
  <text x="1000" y="217" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">実行環境・記録</text>
  <rect x="78" y="216" width="164" height="36" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="160" y="238.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">手元</text>
  <rect x="246" y="216" width="164" height="36" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="328" y="238.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">手元</text>
  <rect x="414" y="216" width="164" height="36" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="496" y="238.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">CI</text>
  <rect x="582" y="216" width="164" height="36" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="664" y="238.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <rect x="750" y="216" width="164" height="36" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="832" y="238.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">GitHub</text>
  <rect x="78" y="256" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="160" y="288.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未決事項台帳・論点</text>
  <rect x="246" y="256" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="328" y="279.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Skill / Subagent /</text>
  <text x="328" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Memory</text>
  <rect x="414" y="256" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="496" y="279.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">L0 → L1 → L2 /</text>
  <text x="496" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Playwright</text>
  <rect x="582" y="256" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="664" y="288.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">PR レビュー・受入判定</text>
  <rect x="750" y="256" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="832" y="288.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Actions / Pages</text>
  <rect x="918" y="256" width="164" height="56" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="1000" y="279.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">稼働・task-log・</text>
  <text x="1000" y="297.5" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">Case Bank</text>
  <rect x="78" y="324" width="1006" height="52" rx="4" fill="var(--bg2)" stroke="var(--muted)" stroke-width="1.2"/>
  <text x="581" y="346" text-anchor="middle" font-size="14" font-weight="700" fill="var(--text)">未決事項台帳 / task-log / Case Bank</text>
  <text x="581" y="363" text-anchor="middle" font-size="12" font-weight="400" fill="var(--muted)">周回ごとに更新され次の入力になる</text>
  <text x="10" y="402" text-anchor="start" font-size="12" font-weight="700" fill="var(--muted)">凡例</text>
  <circle cx="59" cy="398" r="9.5" fill="var(--text)"/><text x="59" y="402.3" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bg2)">1</text>
  <text x="74" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">工程の順</text>
  <path d="M140.0 398 L174.0 398" stroke="var(--muted)" stroke-width="1.6" fill="none" marker-end="url(#aO07)"/>
  <text x="180" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">次の工程へ進む</text>
  <path d="M282.0 398 L316.0 398" stroke="var(--muted)" stroke-width="1.6" fill="none" stroke-dasharray="6 4" marker-end="url(#aO07)"/>
  <text x="322" y="402" text-anchor="start" font-size="12" font-weight="400" fill="var(--text)">戻り（次の周回・やり直し）</text>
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

> **Word / PowerPoint の生成は未整備**で、どう実現するかは未決だ（Q-10 / Q-11）。Office 系は Excel（xlsx）のみで、実績は 1 本だ。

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

**実測（2026-08-16）**: 本リポジトリの `status: completed` のタスク記録 **237 件のうち、未検証事項を書いていたのは 18 件（7.6%）**。**残る 92.4% は、確認していないことを書かずに「完了」と記録していた。**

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

> **実測（2026-12-07）**: 本リポジトリは真ソース（`plugins/`）とランタイム（`.claude/skills/`）が **3 件ずれて**いる。**「同期する」と規約に書いてあるのに守られていない。** 手動コピーに頼る設計自体を見直す必要がある（手動コピー同期をやめるかは未決。Q-07）。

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
